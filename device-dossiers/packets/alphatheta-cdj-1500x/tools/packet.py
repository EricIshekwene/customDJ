"""CDJ-1500X packet. Run:  MEASURE_KIT=<kit folder> python3 packet.py   (needs the private raw folder; see sources.json)

x from the left end, y from the rear edge of the plan (the screen end) toward the player, z above the desk.
The rear and front drawings are orthographic; so is the maker's rear render (11.90 px/mm over the whole height), so all rear places are true.
The upper shell is one slab bent by 10 degrees: level deck at z 87.5, screen part rising to z 116.5 at the rear. The rear panel with the
sockets does not stand at the rear edge but 72 mm in, under the overhang (face_y)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "alphatheta-cdj-1500x"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
M, Q = "manual/CDJ-1500X_User_Manual.pdf", "manual/CDJ-1500X_Quick_Start_Guide.pdf"
P.source("M14", M, page=14, title="User manual p.14: top view drawing", tag="drw", tol=0.2)
P.source("M16", M, page=16, title="User manual p.16: front view drawing", tag="drw", tol=0.15)
P.source("M17", M, page=17, title="User manual p.17: rear view with the names of the sockets", tag="drw", tol=0.2)
P.source("M31", M, page=31, title="User manual p.31: how the cord hook is used")
P.source("M48", M, page=48, title="User manual p.48: NFC touch point")
P.source("M110", M, page=110, title="User manual p.110: colour of the front LED and other settings")
P.source("M123", M, page=123, title="User manual p.123: specifications")
P.source("Q2", Q, page=2, title="Quick start guide p.2: rear view drawing and accessories", tag="drw", tol=0.15)
for k, f, t in (
    ("FLAT", "chucklevins_618acb98", "Maker render, straight-on top view, 3300 px"),
    ("ANGLE", "chucklevins_d817b2b9", "Maker render, three-quarter view, 3300 px"),
    ("FRONTA", "chucklevins_f3f24e26", "Maker render from the front and above, 3300 px"),
    ("LOW", "chucklevins_8740de3e", "Maker render, low front view, empty USB bay, 3300 px"),
    ("LOWUSB", "chucklevins_855de014", "Maker render, low front view, two USB sticks in the bay, 3300 px"),
    ("REAR", "chucklevins_466598ad", "Maker render, straight rear view, 3300 px"),
    ("LIGHT", "chucklevins_790e5410", "Maker render, top view with the light screen theme"),
    (
        "WOOD",
        "thedjhookup_CDJ-1500X_prm_angle_side-panel_260622.jpg",
        "Maker render with the optional wooden side panels, 3300 px",
    ),
    ("PAGE4", "energyson_cdj-1500x_3b62e7.png", "Maker renders, rear and front on one sheet"),
    ("R_TOP", "djworx_CDJ-1500X-Review_01", "Real unit from above, switched off (review)"),
    ("R_KEYS", "djworx_CDJ-1500X-Review_04", "Real unit, SHIFT, CUE, PLAY/PAUSE and jog edge close up (review)"),
    ("R_USB", "digitaldjtips_usb-1500x", "Real unit, USB bay, EJECT and NFC plate (review)"),
    ("R_NFC", "digitaldjtips_nfc-1500x", "Real unit, phone at the NFC plate (review)"),
    ("R_BAY", "co_Screenshot-2026-06-15-at-4.03.02", "Real unit, front, video still"),
    ("R_FRONT", "musictech_AlphaTheta-CDJ-1500X-2-credit", "Real unit, front with the lit USB bay (press photo)"),
    ("R_SCREEN", "musictech_AlphaTheta-CDJ-1500X-3-credit", "Real unit from the front, keys, knobs, jog, fader (press photo)"),
    ("R_HAND", "musictech_AlphaTheta-CDJ-1500X-1-credit", "Real unit, screen, knob and lit jog display (press photo)"),
    ("R_HERO", "musictech_AlphaTheta-CDJ-1500X-hero", "Real unit from the front left (press photo)"),
    ("R_ROW", "co_Screenshot-2026-06-16-at-2.19.54", "Real unit, screen and hot cue row, video still"),
    ("PAGE_WAVE", "alphatheta_cdj1500x_features_hotspot_3", "Screen content: waveform page, 2560 x 1600"),
    ("PAGE_BROWSE", "alphatheta_cdj1500x_features_hotspot_2", "Screen content: browse page"),
    ("CASE1", "bigcommerce_IMG_9823", "Real unit in a carry case, from the front"),
):
    P.source(k, next(r["file"] for r in P.saved if f in r["file"]), title=t)
T, F, R = P.drawing("work/top.json", "M14"), P.drawing("work/front.json", "M16"), P.drawing("work/rear.json", "Q2")
top = lambda v, how=None, tol=0.2: drw(v, "M14", how, tol)
fro = lambda v, how=None, tol=0.15: drw(v, "M16", how, tol)
rea = lambda v, how=None, tol=0.15: drw(v, "Q2", how, tol)
rph = lambda v, how=None, tol=0.15: photo(v, "REAR", how or "orthographic render, 11.90 px/mm", tol)
ang = lambda v, how, tol=0.4, src="ANGLE": photo(v, src, how, tol)

# ---- frame ---------------------------------------------------------------------------------------------------------------
W, D, H, FOOT = pub(252.1, "M123"), pub(374.7, "M123"), pub(116.5, "M123"), fro(2.0, "F3184: underside of the case")
DECK, BEND, LEAN = 87.5, 170.8, 10.0
SN, CS, TN = math.sin(math.radians(LEAN)), math.cos(math.radians(LEAN)), math.tan(math.radians(LEAN))
HX, HY = float(W) / 2, float(D) / 2
P.slope(
    [(0, 116.5), (6.3, 116.5), (BEND, DECK), (374.7, DECK)],
    "M14+M16",
    note="Level deck, then the screen part leans 10.0 degrees toward the player. Proof: the same screen corners in the top and in the front drawing (picture area z 113.59 at y 23.1 and z 89.95 at y 157.2) and both solved pictures (screen content fits within 0.1 mm). From y 0 to y 5.9 there is no top face: the rear wall leans out below it.",
    tol=0.2,
)
P.identity = dict(
    brand="AlphaTheta",
    model="CDJ-1500X",
    maker="AlphaTheta Corporation",
    category="media-player",
    decks=1,
    mixer_channels=0,
    year_released=pub(2026, "M123", "manual and launch news of June and July 2026"),
    status="current",
    naming='Show as "in the style of a single-deck DJ multi player"; never as the maker\'s product.',
    colours=["dark grey"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(3.04, "F11986: all four corners in plan", 0.1),
    published=dict(width_mm=W, depth_mm=D, height_mm=H, weight_kg=pub(3.6, "M123")),
    measured=dict(
        deck_above_desk_mm=fro(DECK, "level part of the top"),
        highest_point_mm=fro(116.51, "rear edge of the screen frame"),
        knob_top_mm=fro(105.3),
        jog_top_mm=fro(99.5),
        rear_panel_behind_rear_edge_mm=photo(
            72.0, "REAR", "the underside, sloping 10 degrees, can be seen down to z 69.1 before the panel hides it", 2.0
        ),
    ),
    feet=dict(
        count=4,
        size_mm=[20, 12],
        centres_mm=[[37.75, 354], [214.35, 354], [37.75, 76], [214.35, 76]],
        note="front edge of the front pair measured (y 360); length and rear pair are estimates",
    ),
    engine=dict(
        body_color="#1d1d1f",
        face_color="#1f1f21",
        top_color="#202022",
        legend_color="#dcdcdc",
        legend_dim_color="#a8a8aa",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="upper shell",
        material="plastic (est)",
        finish="fine matt grain, dark neutral grey",
        color="#202022",
        src="FLAT+R_TOP",
    ),
    dict(
        part="lower case, front insert, rear panel",
        material="plastic (est)",
        finish="coarser grain with fine light specks, a little lighter than the shell",
        color="#29292b",
        src="LOW+REAR",
    ),
    dict(part="screen", material="glass", finish="mirror gloss black", color="#050506", src="FLAT+R_TOP"),
    dict(part="knobs", material="aluminium look (est)", finish="satin silver, fluted", color="#96999e", src="LOW"),
    dict(
        part="jog top",
        material="plastic (est)",
        finish="satin dark grey, lighter than the deck in the same light",
        color="#28282a",
        src="FLAT",
    ),
]
P.specs = dict(
    power="DC 12 V 3 A over USB-C; adapter with USB-C, 45 W class",
    standby_w=0.3,
    weight_kg=3.6,
    display="10.1-inch colour touchscreen",
    audio_out="AUDIO OUT, RCA pair, 2.0 Vrms",
    link="LAN, RJ45",
    usb="USB 1 type C and USB 2 type A in the front bay, USB-C to a computer at the rear",
    jog="round display with 72 marks in the middle",
    price_usd=1699,
)
P.io = [
    dict(panel="rear", what="power in, USB type C", count=1),
    dict(panel="rear", what="AUDIO OUT, RCA", count=2),
    dict(panel="rear", what="LINK, RJ45", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="rear", what="computer, USB type C", count=1),
    dict(panel="front", what="USB 1, type C, in the bay", count=1),
    dict(panel="front", what="USB 2, type A, in the bay", count=1),
    dict(panel="front", what="NFC touch point", count=1),
]

# ---- helpers -------------------------------------------------------------------------------------------------------------
X, Y = lambda x: round(float(x) - HX, 3), lambda y: round(float(y) - HY, 3)


def XZ(L, z0=0):
    return [[X(a), round(b - z0, 3)] for a, b in L]


def YZ(L, z0=0):
    return [[Y(a), round(b - z0, 3)] for a, b in L]


def XY(L):
    return [[X(a), Y(b)] for a, b in L]


def mirx(L):
    return L + [[252.1 - a, b] for a, b in L[::-1]]


def end(L, z0=0, w=700, x=HX):
    return dict(pts=YZ(L, z0), d=w, turn=90, at=[X(x), 0, 0])  # outline [y, z] pulled along the width


def across(L, y0, y1, z0=0):
    return dict(pts=XZ(L, z0), d=round(y1 - y0, 3), at=[0, Y((y0 + y1) / 2), 0])  # outline [x, z] pulled along the depth


def slab(x0, x1, y0, y1, z0, z1, r=0, base=0):
    return dict(
        box=[round(x1 - x0, 3), round(y1 - y0, 3), round(z1 - z0, 3)],
        r=r,
        at=[X((x0 + x1) / 2), Y((y0 + y1) / 2), round(z0 - base, 3)],
    )


def cut(q, **k):
    return dict(q, cut=True, **k)


def arc(cx, cy, r, a0, a1, n=6):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


glassz = lambda y: DECK + (BEND - y) * TN
under = lambda y, d=0: 82.92 - TN * y - d  # the lower edge of the shell under the screen part
BACK, UP = [0, -1, 0], [0, round(SN, 5), round(CS, 5)]


def out(id, i, key="outlines", d=R, sx=1):
    return [[round(a, 2), round(b, 2)] for a, b in d[i].pts] if hasattr(d[i], "pts") else None


RAWJ = {k: {f["id"]: f for f in json.load(open(f"{RAW}/work/{k}.json"))["features"]} for k in ("top", "front", "rear")}


def pts(k, *ids):
    """true outlines of drawn signs, [x, y] on the top, [x, z] on front and rear"""
    L = []
    for i in ids:
        f = RAWJ[k][i]
        q = f.get("pts") or [[f["x0"], f["y0"]], [f["x1"], f["y0"]], [f["x1"], f["y1"]], [f["x0"], f["y1"]]]
        L.append([[round(a, 2), round(b, 2)] for a, b in q])
    return L


def box_of(k, *ids):
    f = [RAWJ[k][i] for i in ids]
    return [
        round(min(q["x0"] for q in f), 2),
        round(min(q["y0"] for q in f), 2),
        round(max(q["x1"] for q in f), 2),
        round(max(q["y1"] for q in f), 2),
    ]


TACT = dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact switch travel", 0.3))
GREY, CASE = "#202022", "#29292b"

# ==== upper shell =========================================================================================================
WALL = 2.5
SIDE = [
    [0.0, 82.92],
    [5.87, 116.08],
    [6.3, 116.5],
    [BEND, DECK],
    [374.3, DECK],
    [374.7, 87.1],
    [374.7, 53.33],
    [373.88, 52.5],
    [167.5, 52.5],
    [0.83, 81.96],
]
IN = [[2.9, 81.0], [8.6, 113.1], [BEND, 84.4], [372.2, 84.4], [372.2, 40], [2.9, 40]]
ARCH = mirx([[61.0, 45], [61.78, 53.33], [63.17, 54.32], [65.02, 59.46], [66.9, 62.1], [70.83, 63.32]])
CAPS = [(35.66, 88.02), (184.78, 64.16), (338.72, 64.0)]
openings = [
    dict(
        box=[246.1, round((171.04 - 8.46) / CS, 2), 12],
        r=1.1,
        at=[0, Y(89.75), round(glassz(89.75) - 4 * CS, 3)],
        axis=UP,
        cut=True,
    )
]
shell = [
    dict(end(SIDE, w=252.1), within=[dict(box=[252.1, 374.7, 130], r=3.04)]),
    cut(end(IN, w=252.1 - 2 * WALL)),
    cut(across(ARCH, 368, 380)),
] + openings
shell += [cut(slab(0.8, 251.3, 171.5, 374.1, 80, 90, 2.4))]
for y, z in CAPS:
    for x, a in ((0, [1, 0, 0]), (252.1, [-1, 0, 0])):
        shell.append(dict(cyl=[9.1, 1.2], at=[X(x), Y(y), z], axis=a, cut=True))
shell.append(cut(slab(212.55, 231.35, 373.6, 376, 61.95, 80.75)))
P.part(
    "upper_shell",
    "Upper shell: deck, screen frame and skirt in one moulding",
    "chassis",
    dict(w=W, d=D, h=fro(64.0, "from the lower edge of the skirt, z 52.5, to the rear edge, z 116.5")),
    dims=dict(
        lean_deg=drw(10.0, "M14+M16", "picture area in both drawings: 23.64 lower over 134.09", 0.1),
        bend_y=top(BEND, "where the screen part starts", 0.3),
        deck_z=fro(DECK),
        skirt_edge_z=fro(52.5),
        skirt_h=fro(35.0),
        edge_round=fro(0.4, "top edge of the front wall"),
        lower_edge_chamfer=rea(0.83, "F1, F137: all round the lower edge"),
        wall=rea(WALL, "end wall seen from the rear: x 0 to 2.5", 0.1),
        rear_wall_lean_deg=drw(10.0, "M14+Q2", "upper edge y 5.87, lower edge y 0", 0.3),
        rear_wall_z=[rea(82.92), rea(116.5)],
        slab_thickness=drw(34.4, "M16+Q2", "square to the face, the same under the deck and under the screen", 0.5),
        lower_kink_y=ang(167.5, "lower edge of the right end laid flat", 0.8),
        screen_opening_w=top(246.1, "F12037, F12039"),
        screen_opening_d=top(162.58, "in plan: y 8.46 to 171.04"),
        screen_opening_r=top(1.1),
        frame_w=top(3.0, "left and right of the screen opening"),
        arch_x=[fro(61.8), fro(190.3)],
        arch_top_z=fro(63.32),
        side_cap_hole_dia=ang(9.1, "fitted ellipses, three caps", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="shell, heights from the desk: end outline pulled across the width, corners rounded in plan, hollow from below, then every opening cut",
        c="drw",
        src="M14+M16+Q2+ANGLE",
        tol=0.3,
        solids=shell,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour=GREY,
    finish="fine matt grain, dark neutral grey, no gloss",
    detail=[
        "One slab about 34 mm thick, bent by 10 degrees: seen from the end, the lower edge runs parallel to the top face, first level, then rising to the rear.",
        "The rear wall stands square to the screen, so it leans out toward the desk by 5.9 mm; it carries a large maker sign, left blank.",
        "The front wall has a wide arch over the USB bay.",
        "Three round caps, flush, in each end wall: two in line at z 64, one behind the screen at z 88. They close the holes for the optional wooden side panels.",
        "The lower edge has a 0.8 mm chamfer that catches light.",
    ],
    refs=[
        ("M14", "plan"),
        ("M16", "front with the arch"),
        ("Q2", "rear wall and lower edges"),
        ("ANGLE", "right end with its caps"),
        ("LOW", "front wall"),
        ("R_TOP", "grain on a real unit"),
    ],
    build=[
        "Pull the end outline (SIDE in this script) across the full width.",
        "Round the four upright corners by 3.04 mm.",
        "Hollow it from below, wall 2.5 mm.",
        "Cut the arch into the front wall, the screen opening square to the leaning face, the pocket for the NFC plate and the six cap holes.",
        "Sink the deck 2 mm for the deck sheet, which carries openings and print.",
    ],
    unknown=["ribs and screw posts inside", "true thickness of the deck"],
)
P.place("upper_shell", "body", HX, HY, 0)
P.part(
    "deck_sheet",
    "Deck with its openings",
    "plate",
    dict(
        w=top(250.4, "level part, inside the rounded edge"),
        d=top(202.5, "bend to front edge"),
        h=est(2.0, "thickness of the modelled sheet; the moulding behind it cannot be seen", 0.8),
        corner_r=top(2.4, "follows the plan corners", 0.3),
    ),
    look=dict(type="plate"),
    material="plastic, part of the upper shell",
    colour=GREY,
    finish="fine matt grain",
    detail=[
        "Not a piece of its own: the level face of the upper shell, given as a sheet so that openings and print can be cut into it."
    ],
    refs=[("M14", "openings"), ("FLAT", "from above"), ("R_TOP", "on a real unit")],
    build=["Flat sheet, one opening for every key, the jog well and the fader well.", "Lay it flush into the shell."],
)
P.place("deck_sheet", "body.deck", HX, top(272.8, "middle"), DECK - 2, parent="body")
P.part(
    "side_cap",
    "Round cap in the end wall",
    "lamp",
    dict(dia=ang(8.7, "inner edge of the dark ring", 0.2), h=est(1.1, "depth of the hole not visible", 0.5)),
    dims=dict(gap_w=ang(0.2, "dark ring", 0.1), chamfer=ang(0.25, "bright line on the hole edge", 0.1)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=[dict(cyl=[8.7, 1.1], bevel=0.1)], c="photo", src="ANGLE", tol=0.2),
    material="plastic (est)",
    colour=GREY,
    finish="as the shell",
    refs=[
        ("ANGLE", "three on the right end"),
        ("LOW", "the same three from the front"),
        ("WOOD", "the wooden panels cover them"),
    ],
    detail=[
        "Flush with the wall; only a dark ring and a fine bright edge show.",
        "They are taken out to screw on the optional wooden side panels.",
    ],
    build=["Flat disc in a hole of 9.1 mm."],
    unknown=["the screw thread behind it"],
)
P.parts["side_cap"]["kind"] = "other"
for n, (y, z) in enumerate(CAPS):
    P.place(
        "side_cap",
        f"body.cap_right_{n + 1}",
        251.0 + 0.0,
        ang(y, "fitted ellipse", 0.3),
        ang(z, "fitted ellipse", 0.3),
        face="right",
        parent="body",
    )
    P.place(
        "side_cap",
        f"body.cap_left_{n + 1}",
        1.1,
        est(y, "left end taken as the mirror image of the right one: no picture shows it", 1),
        est(z, "as on the right", 1),
        face="left",
        parent="body",
    )

# ==== screen ==============================================================================================================
GL, PA = 1.1, (217.36, 134.09 / CS)
P.part(
    "screen_glass",
    "Cover glass over the whole screen part",
    "panel",
    dict(
        w=top(243.4, "F4479: x 4.37 to 247.73"),
        d=drw(162.6, "M14", "y 9.80 to 169.90 in plan, divided by cos 10", 0.3),
        h=est(GL, "usual cover glass of a touchscreen", 0.4),
        corner_r=top(0.5, "small", 0.3),
    ),
    dims=dict(
        window_w=top(PA[0], "picture area"),
        window_d=drw(round(PA[1], 2), "M14", "picture area 134.09 in plan", 0.3),
        below_frame=ang(0.3, "bright line and dark gap along the frame", 0.2),
        gap_w=top(1.35, "opening line to glass line", 0.1),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.3,
        solids=[
            dict(box=[243.4, 162.6, GL], r=0.5, bevel=0.15),
            dict(box=[PA[0], round(PA[1], 2), 5], at=[0, round((90.125 - 89.85) / CS, 2), -2], cut=True),
        ],
    ),
    material="glass",
    colour="#050506",
    finish="mirror gloss, black behind",
    refs=[("M14", "outline"), ("FLAT", "from above"), ("R_TOP", "switched off, on a real unit"), ("ANGLE", "edge gap")],
    detail=[
        "One black glass over the full width; no key and no print on it.",
        "A dark gap of about 1.3 mm runs between glass and frame, a thin bright edge line on the glass.",
        "The front edge lies in the bend of the shell, 0.8 mm behind the deck.",
    ],
    build=["Flat sheet with a tiny bevel, let into the leaning opening 0.3 mm below the frame."],
)
P.place("screen_glass", "screen.glass", HX, 89.85, -(GL + 0.3), on_top=True, parent="body")
P.part(
    "gasket",
    "Dark gap round the glass",
    "ring",
    dict(w=top(246.0, "opening"), d=drw(165.0, "M14", "162.58 in plan", 0.3), h=est(1.0, "depth of the gap not visible", 0.6)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.3,
        solids=[dict(box=[246.0, 165.0, 1.0], r=1.1), dict(box=[243.4, 162.6, 4], r=0.5, at=[0, 0, -1], cut=True)],
    ),
    look=dict(type="plate"),
    material="foam or shadow gap (est)",
    colour="#070708",
    finish="matt black",
    refs=[("M14", "double line"), ("ANGLE", "dark line at the front left corner"), ("LOW", "right edge")],
    detail=["May be an empty gap; modelled as a dark strip."],
    build=["Flat frame round the glass."],
)
P.place("gasket", "screen.gasket", HX, 89.75, -1.8, on_top=True, parent="body")
P.part(
    "display",
    "Touchscreen, 10.1 inch",
    "display",
    dict(
        w=top(PA[0], "picture area"),
        d=drw(round(PA[1], 2), "M14", "picture area 134.09 in plan", 0.3),
        h=est(0.0, "level with the glass", 0.1),
    ),
    dims=dict(diagonal_mm=drw(256.5, "M14", "from both sides: 10.10 inch", 0.5), pixels=[1280, 800]),
    look=dict(type="display", style="lcd"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M14",
        tol=0.3,
        solids=[dict(box=[PA[0], round(PA[1], 2), GL], at=[0, 0, -(GL + 0.3)], colour="#0a0b0d")],
    ),
    material="LCD behind glass",
    colour="#0a0b0d",
    finish="mirror gloss; black when off",
    refs=[
        ("M14", "picture area"),
        ("PAGE_WAVE", "page while playing, 16:10"),
        ("PAGE_BROWSE", "browse page"),
        ("R_ROW", "on a real unit"),
        ("FLAT", "dark theme"),
        ("LIGHT", "light theme"),
    ],
    detail=["16 : 10 picture; its sides 217.4 x 136.2 mm give 10.1 inch.", "Dark and light theme."],
    build=["Picture plane level with the glass."],
    unknown=["the pixel count is taken from the 2560 x 1600 pages of the maker, half size"],
)
P.put(
    "display",
    "screen",
    (top(126.05), top(90.125, "middle of the picture area in plan")),
    "screen",
    "Touchscreen",
    manual_ref="Touch screen",
)

# ==== lower case ==========================================================================================================
OUTL = mirx(
    [
        [3.10, 72],
        [3.48, 53.28],
        [3.65, 51.64],
        [9.49, 18.52],
        [10.21, 15.02],
        [11.68, 11.1],
        [14.06, 7.67],
        [17.21, 4.93],
        [20.93, 3.05],
        [25.04, 2.15],
        [29.19, 2.0],
    ]
)
INF = mirx(
    [
        [6.4, 80],
        [7.06, 52.5],
        [12.94, 19.13],
        [13.6, 15.92],
        [14.74, 12.8],
        [16.14, 10.62],
        [17.94, 8.77],
        [20.06, 7.28],
        [22.43, 6.24],
        [25.79, 5.6],
        [29.19, 5.5],
    ]
)
INR = mirx(
    [[6.23, 80], [6.26, 52.75], [12.26, 19.02], [13.0, 15.5], [14.3, 11.9], [16.7, 8.6], [19.9, 6.3], [24.0, 5.1], [29.18, 4.84]]
)
Z0 = 2.0
CSIDE = [[62.4, 2.0], [57.3, 71.66], [74, 68.7], [78, 68.7], [166, 54.5], [371.65, 54.5], [371.65, 52.5], [367.25, 2.0]]
RY = 72.0  # rear panel
case = [
    dict(across(OUTL, -20, 400, Z0), within=[end(CSIDE, Z0)]),
    cut(across(INF, RY + 4, 420, Z0)),
    cut(across(INR, 40, RY + 5, Z0)),
]
P.part(
    "lower_case",
    "Lower case: tray with a thin rim",
    "panel",
    dict(
        w=fro(245.9, "widest, under the skirt"),
        d=ang(314.35, "rear edge y 57.3 to front edge y 371.65, both at the top", 1.0),
        h=fro(69.7, "underside z 2.0 to the rear ears z 71.7"),
    ),
    dims=dict(
        underside_w=fro(193.7, "flat part, F3184"),
        end_lean_deg=fro(10.0, "x 3.65 at z 51.6, 9.49 at z 18.5", 0.1),
        corner_r=fro(19.7, "between underside and ends", 0.3),
        rim_w=fro(3.45, "front, F3185 to F3192", 0.1),
        rim_w_rear=rea(2.84, "F100 to F123", 0.1),
        front_top_y=ang(371.65, "left edge and rim seam at four heights; the drawing gives their x", 0.5, "LOW"),
        front_low_y=ang(367.25, "the same line drawn on to z 2", 0.5),
        rear_top_y=ang(57.3, "rear outline in the solved picture", 0.8),
        rear_low_y=ang(62.4, "the same, drawn on to z 2", 1.0),
        end_lean_front_deg=ang(5.0, "front edge", 0.4),
        end_lean_rear_deg=ang(4.2, "rear edge", 0.8),
    ),
    profile=dict(
        kind="solids", what="tray, heights from its underside, z 2.0", c="drw", src="M16+Q2+ANGLE", tol=0.5, solids=case
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour=CASE,
    finish="sandy grain with fine light specks, slightly lighter than the shell",
    detail=[
        "Seen from the front: a tray with ends that lean in by 10 degrees and big round lower corners of 19.7 mm.",
        "Front and rear edge lean in toward the desk as well, by about 5 and 4 degrees.",
        "Only its thin rim shows at the front and at the rear; the front insert and the rear panel are let into it.",
        "It ends 57 mm in front of the rear edge of the unit: the screen part hangs over free.",
        "It stands about 3.5 mm inside the skirt of the upper shell.",
    ],
    refs=[
        ("M16", "front outline and rim"),
        ("Q2", "rear outline and rim"),
        ("ANGLE", "right end and rear edge"),
        ("LOW", "front rim"),
        ("REAR", "rear rim and ears"),
    ],
    build=[
        "Pull the front outline (OUTL) along the depth.",
        "Keep only what lies inside the end outline (CSIDE).",
        "Cut out the inside, leaving the rim.",
    ],
    unknown=["the underside: no picture shows it"],
)
P.place("lower_case", "body.lower", HX, HY, 2.0, parent="body")

# front insert with the USB bay
FP = lambda x: 372.16 - 0.139 * (x if x < HX else 252.1 - x)  # its face in plan
corner = [[62.0, round(FP(62.0), 2)], [63.9, 362.95], [65.3, 361.75], [66.05, 360.1], [66.19, 358.8]]
bayL = corner + [[68.39, 319.5]] + arc(74.39, 319.5, 6, 180, 270)[1:]
plan = [[4.0, FP(4.0)]] + bayL + [[252.1 - a, b] for a, b in bayL[::-1]] + [[248.1, FP(4.0)], [248.1, 303], [4.0, 303]]
FLOOR = (
    [[303, 5.5], [303, 16.0], [313.5, 16.0]]
    + [[319.5 + b, z] for b, z in ((-5.54, 13.7), (-4.24, 11.76), (-2.3, 10.46), (0, 10.0))]
    + [[359.4, 7.7], [361.6, 7.5], [363.0, 7.1], [367.3, 5.75], [367.3, 5.5]]
)
Z1 = 5.5
RIMY = [[300, 5.5], [300, 60], [372.15, 60], [367.4, 5.5]]  # not beyond the leaning rim


def fillet(right):
    """round corner, radius 6, between side wall and floor of the bay, along both slants: the floor falls 3.3 degrees toward the player, the walls open by 3.2"""
    q = (
        [[-1, -1], [-1, 6]]
        + [[round(6 - 6 * math.cos(math.radians(a)), 3), round(6 - 6 * math.sin(math.radians(a)), 3)] for a in range(0, 91, 9)]
        + [[6, -1]]
    )
    return dict(
        pts=[[-a, b] for a, b in q[::-1]] if right else q,
        d=45.2,
        at=[X(252.1 - 67.47) if right else X(67.47), Y(336), round(9.05 - Z1, 3)],
        axis=[0, 0.0575, 0.9983],
        turn=-3.2 if right else 3.2,
    )


ins = [
    dict(xy=XY(plan), h=46.8, at=[0, 0, 0], within=[across(INF, 200, 420, Z1), end(RIMY, Z1)]),
    fillet(False),
    fillet(True),
    dict(end(FLOOR, Z1, 240), within=[across(INF, 200, 420, Z1)]),
]
EJ = (38.89, 29.885)
YAW = math.degrees(math.atan(0.139))
ins += [
    dict(box=[16.0, 7.98, 8], r=1.3, at=[X(EJ[0]), Y(FP(EJ[0]) - 5), round(EJ[1] - Z1, 3)], axis=[0.1357, 0.9907, 0], cut=True)
]
WX = lambda y: 66.187 + (358.8 - y) * 0.0553  # left wall of the bay
YS = 358.8 - 9.16
ins += [
    dict(box=[9.0, 3.83, 7], r=1.3, at=[X(WX(YS) + 0.6), Y(YS), round(42.0 - Z1, 3)], axis=[-1, 0, 0], cut=True),
    dict(box=[14.05, 8.1, 7], r=1.5, at=[X(WX(YS) + 0.6), Y(YS), round(26.0 - Z1, 3)], axis=[-1, 0, 0], cut=True),
]
P.part(
    "front_insert",
    "Front insert with the USB bay",
    "panel",
    dict(
        w=fro(238.0, "between the rims at z 52.5"),
        d=ang(68.0, "face to the back of the bay, plus the modelled 10 mm behind it", 3, "LOW"),
        h=fro(46.8, "z 5.5 to 52.3"),
    ),
    dims=dict(
        bay_w_front=fro(119.7, "F11984 to F11785: x 66.19 to 185.92"),
        bay_w_back=fro(115.3, "F11789 to F11784: x 68.39 to 183.72"),
        bay_mouth_w=fro(125.1, "outer end of the round edges: 63.5 to 188.6"),
        bay_depth=ang(
            45.3,
            "face plane at the bay to its back wall; the ports, 9.0 and 14.05 wide, give the scale of the leaning wall",
            2.0,
            "LOW",
        ),
        bay_back_y=ang(313.5, "both side fillets and the floor fillet", 2.0, "LOW"),
        bay_corner_r=fro(6.0, "back corners and floor", 0.1),
        bay_edge_r=fro(2.7, "upright edges at the mouth", 0.2),
        floor_z_front=fro(7.4),
        floor_z_back=fro(10.0),
        face_yaw_deg=ang(7.9, "letters USB 1, USB 2 and EJECT; the front drawing gives their x", 0.6, "LOW"),
        face_y_at_bay=ang(363.4, "the same letters", 0.4, "LOW"),
        lip_z=fro(5.5, "rim line, F1095"),
        eject_opening_w=fro(15.98),
        eject_opening_h=fro(7.98),
        eject_opening_r=fro(1.29),
    ),
    profile=dict(
        kind="solids",
        what="heights from its lower edge, z 5.5; plan outline pulled up, floor wedge added, openings cut",
        c="drw",
        src="M16+LOW+ANGLE",
        tol=0.8,
        solids=ins,
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=CASE,
    finish="sandy grain with fine light specks",
    refs=[
        ("M16", "all edges from the front"),
        ("LOW", "bay, ports and folds"),
        ("ANGLE", "floor and left wall"),
        ("FRONTA", "floor from above"),
        ("R_FRONT", "lit, on a real unit"),
        ("R_BAY", "dark, on a real unit"),
    ],
    detail=[
        "Both halves of its face run back toward the bay by about 8 degrees, so the floor of the bay comes forward as a wedge between face and rim: nothing at the outer corners, about 4 mm at the bay.",
        "Its face twists a little: at the outer end it leans with the rim, 5 degrees, at the bay it is almost upright (0.7 degrees).",
        "It meets the rim level, with only a hair-thin dark seam and a fine bright edge.",
        "The bay walls open toward the front: 115.3 wide at the back, 119.7 at the front.",
        "The floor falls from z 10.0 at the back to 7.4 at the mouth.",
        "All inner corners of the bay are round, radius 6, also along the floor.",
    ],
    build=[
        "Pull the plan outline with the bay up from z 5.5 to 52.3.",
        "Add the floor as an end outline.",
        "Trim everything to the inner line of the rim.",
        "Cut the EJECT opening square to the slanted face and the two ports into the left wall of the bay.",
    ],
    unknown=["how the insert is screwed on"],
)
P.place("front_insert", "body.front_insert", HX, HY, Z1, parent="body")
LID0 = 52.3
LX0, LX1 = 58.0, 194.1
HOOD = [
    [58.0, 52.3],
    [58.0, 66],
    [73.0, 66],
    [73.0, 62.3],
    [71.03, 62.3],
    [68.2, 61.4],
    [66.31, 59.04],
    [64.4, 53.74],
    [64.2, 52.3],
]
lid = [
    end([[303, 52.3], [303, 66], [371.9, 66], [371.9, 62.3], [366, 62.3], [315.4, 56.9], [313.6, 52.3]], LID0, LX1 - LX0),
    across(HOOD, 303.05, 371.85, LID0),
    across([[252.1 - a, b] for a, b in HOOD[::-1]], 303.05, 371.85, LID0),
]
P.part(
    "bay_ceiling",
    "Ceiling of the USB bay",
    "panel",
    dict(
        w=est(136.1, "hidden behind the skirt; only the hollow shows", 4),
        d=est(68.9, "as the bay", 3),
        h=est(13.7, "hollow 10.0 deep plus a wall", 2),
    ),
    dims=dict(
        hollow_w=fro(107.0, "level part at the front", 0.5),
        top_z_front=fro(62.3, "F1103, F1105"),
        top_z_back=fro(56.9, "F1104"),
        lower_edge_z=fro(52.3, "F1106: dark gap line between ceiling and walls"),
    ),
    profile=dict(kind="solids", what="heights from its lower edge, z 52.3", c="drw", src="M16", tol=0.8, solids=lid),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=GREY,
    finish="smooth matt, no specks",
    refs=[("M16", "edges"), ("LOW", "ceiling and gap line"), ("R_USB", "on a real unit")],
    detail=[
        "A separate shallow hood over the bay: 10 mm high behind the arch, 4.6 mm at the back.",
        "A fine dark gap at z 52.3 divides it from the bay walls.",
    ],
    build=["Block with a rounded hollow that gets lower toward the back."],
    unknown=["the light source above the bay; it cannot be seen"],
)
P.place("bay_ceiling", "body.bay_ceiling", HX, HY, LID0, parent="body")

# rear: panel under the overhang, underside of the screen part
RZ0 = 5.81
RIN = mirx(
    [
        [7.80, 69.13],
        [7.30, 67.61],
        [7.30, 53.35],
        [7.39, 52.27],
        [13.59, 17.13],
        [14.4, 13.6],
        [16.2, 10.3],
        [18.9, 7.8],
        [22.6, 6.2],
        [27.08, 5.81],
    ]
)
rh = lambda x, z, dia, deep=9: dict(cyl=[dia, deep], at=[X(x), Y(RY + deep - 1), round(z - RZ0, 3)], axis=BACK, cut=True)
rb = lambda x0, x1, z0, z1, r=0.5, deep=9: dict(
    box=[round(x1 - x0, 3), round(z1 - z0, 3), deep],
    r=r,
    at=[X((x0 + x1) / 2), Y(RY + deep - 1), round((z0 + z1) / 2 - RZ0, 3)],
    axis=BACK,
    cut=True,
)
SCREWS = [(236.1, 61.0), (178.7, 61.0), (126.05, 61.0), (73.4, 61.0), (16.0, 61.0), (190.65, 29.15), (55.05, 29.15)]
RCA = ((146.17, 31.28), (132.18, 31.28))
RCAH = [rh(x, z, 14.4) for x, z in RCA] + [rb(134.5, 143.8, 27.2, 35.2, 0.3)]
panel = (
    [across(RIN, RY, RY + 2.5, RZ0)]
    + [dict(cyl=[7.9, 0.8], at=[X(x), Y(RY + 0.7), round(z - RZ0, 3)], axis=BACK, cut=True) for x, z in SCREWS]
    + [
        rb(200.49, 218.89, 40.41, 56.01, 0.4),
        rb(90.0, 109.0, 24.1, 39.1, 0.5),
        rb(70.0, 73.1, 27.36, 34.46, 0.4),
        rb(69.2, 73.9, 26.56, 35.26, 0.5, 1.6),
        rb(170.28, 178.98, 25.01, 27.71, 1.3),
        rb(34.87, 43.57, 25.01, 27.71, 1.3),
    ]
    + RCAH
)
P.part(
    "rear_panel",
    "Rear panel with the sockets",
    "panel",
    dict(w=rea(237.5, "F164: x 7.30 to 244.80"), d=est(2.5, "thickness not visible", 0.8), h=rea(63.3, "z 5.81 to 69.13")),
    dims=dict(
        behind_rear_edge=photo(RY, "REAR", "see body: how far the sloping underside can be seen", 2.0),
        corner_r=rea(16.0, "lower corners", 1.0),
        top_bevel=rea(1.0, "F35 to F33"),
        screw_recess_dia=rph(7.9),
        kensington_recess=[rea(4.7), rea(8.7)],
        rj45_opening=[rph(19.0), rph(15.0)],
        rca_opening_dia=rph(14.4, "two circles, joined"),
        usb_c_opening=[rea(8.7), rea(2.7)],
        power_opening=[rea(18.4), rea(15.6)],
    ),
    profile=dict(kind="solids", what="heights from its lower edge, z 5.81", c="drw", src="Q2+REAR", tol=0.3, solids=panel),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=CASE,
    finish="sandy grain with fine light specks",
    refs=[("Q2", "outline and openings"), ("REAR", "close, orthographic"), ("PAGE4", "the same view"), ("M17", "names")],
    detail=[
        "Let into the rim of the lower case, about 14 mm deep, 72 mm in from the rear edge of the unit.",
        "All sockets, the power key and the cord hook stand on it.",
        "White print; AUDIO OUT and LINK sit in white frames with a solid lower bar.",
    ],
    build=["Outline (RIN) pulled 2.5 mm deep.", "Cut seven round screw recesses and every socket opening."],
    unknown=["whether it leans by the same 4 degrees as the rim", "depth behind the rim: 14 mm, within 2"],
)
P.place("rear_panel", "body.rear_panel", HX, HY, RZ0, parent="body")
UY0, UY1 = 3.4, 100.0
uz = lambda y: 81.85 - TN * y
REC = [(224.0, 13.3), (126.05, 13.3), (28.1, 13.3), (169.1, 51.9), (83.0, 51.9), (236.1, 65.9), (16.0, 65.9)]
UB = 60.0
soff = [end([[UY0, uz(UY0)], [UY1, uz(UY1)], [UY1, uz(UY1) + 2], [UY0, uz(UY0) + 2]], UB, 244.9)] + [
    dict(cyl=[9.0, 1.7], at=[X(x), Y(y), round(uz(y) - 0.2 - UB, 3)], axis=UP, cut=True) for x, y in REC
]
P.part(
    "underside_cover",
    "Underside of the screen part",
    "panel",
    dict(
        w=rea(244.9, "F115: x 3.60 to 248.50"),
        d=est(96.6, "visible to the rear panel, 69 mm; the rest is hidden", 8),
        h=est(19.0, "height it takes up while leaning 10 degrees", 2),
    ),
    dims=dict(
        lean_deg=drw(10.0, "Q2", "parallel to the screen", 0.3),
        recess_count=rph(7, "counted", 0),
        recess_dia=rph(9.0, None, 0.3),
        recess_y=[photo(v, "REAR", "from their height on the 10 degree face", 1.5) for v in (13.3, 51.9, 65.9)],
        rear_edge_z=rea(81.28),
    ),
    profile=dict(kind="solids", what="heights from z 60", c="drw", src="Q2+REAR", tol=0.6, solids=soff),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=CASE,
    finish="sandy grain with fine light specks",
    refs=[("REAR", "seen from the rear"), ("Q2", "edges"), ("PAGE4", "the same view")],
    detail=[
        "Closes the screen part from below, let in 1 mm behind the rear wall.",
        "Seven round screw recesses: three near the rear edge, two in the middle, two in front near the ends.",
    ],
    build=["Flat plate, leaning 10 degrees like the screen.", "Cut seven shallow round recesses."],
    unknown=["depth of the recesses", "the part in front of the rear panel is hidden"],
)
P.place("underside_cover", "body.underside_cover", HX, HY, UB, parent="body")
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=fro(20.0, "x 27.75 to 47.75"),
        d=est(12.0, "only the front face is seen; usual for the maker's players", 6),
        h=FOOT,
        corner_r=fro(1.5, "upright edges", 0.3),
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0f0f10",
    finish="matt",
    refs=[
        ("M16", "width and height"),
        ("Q2", "the rear pair, same places from the side"),
        ("LOW", "front face of the front pair"),
        ("REAR", "the rear pair"),
    ],
    detail=["Low oblong foot, front face at y 360."],
    build=["Rounded box."],
    unknown=["its length along the unit"],
)
for i, x in (("left", 37.75), ("right", 214.35)):
    P.place(
        "foot",
        f"foot.front_{i}",
        fro(x),
        ang(354.0, "front face at y 360.0 in the solved picture; middle with the estimated length", 3, "LOW"),
        0,
        parent="body",
    )
    P.place(
        "foot",
        f"foot.rear_{i}",
        rea(x),
        est(76.0, "rear pair is seen from the rear only; taken as far in from the edge as the front pair", 10),
        0,
        parent="body",
    )


# ==== keys and knobs on the deck ==========================================================================================
def key(
    id,
    name,
    size,
    rz_or_inset,
    refs,
    op,
    colour=GREY,
    light=None,
    detail=(),
    kind="button",
    style="flat",
    dims=None,
    extra=(),
    build=None,
    src="M14+M16",
    **kw,
):
    P.part(
        id,
        name,
        kind,
        size,
        look=dict(type="button", style=style, cap_color=colour, **({"light": light["colour"]} if light else {})),
        dims=dict(op, **(dims or {})),
        profile=dict(kind="solids", solids=[rz_or_inset] + list(extra), c="drw", src=src, tol=0.15, base="height 0 = deck"),
        material="plastic (est)",
        colour=colour,
        finish="matt, as the deck",
        light=light,
        motion=TACT,
        refs=refs,
        detail=list(detail),
        build=build or ["Rounded shape with a bevelled top edge.", "Leave a dark gap to the deck."],
        **kw,
    )


AMBER, GREEN = "#ffa028", "#35e04a"
key(
    "key_delete",
    "DELETE key",
    dict(dia=top(8.94), h=fro(1.0, "key line above the deck", 0.1)),
    dict(rz=[[0, -3], [4.47, -3], [4.47, 0.55], [4.03, 1.0], [0, 1.0]]),
    [("M14", "three circles"), ("ANGLE", "bevel and gap"), ("FLAT", "from above"), ("R_TOP", "on a real unit")],
    dict(opening_dia=top(9.69)),
    dims=dict(top_dia=top(8.06)),
    detail=["Round, not lit, no sign on it."],
)
P.part(
    "wake_led",
    "Small round window beside DELETE",
    "led",
    dict(dia=top(1.36), h=est(0.1, "level with the deck", 0.1)),
    dims=dict(opening_dia=top(1.81)),
    look=dict(type="led", style="dot"),
    profile=dict(kind="solids", solids=[dict(cyl=[1.36, 1.1], at=[0, 0, -1.0])], c="drw", src="M14", tol=0.1),
    material="clear plastic (est)",
    colour="#8d8d90",
    finish="milky",
    light=dict(colour="#ffffff", where="whole window (est)"),
    refs=[("M14", "two circles"), ("ANGLE", "close"), ("FLAT", "from above")],
    detail=["The manual names it the standby indicator."],
    build=["Short pin, level with the deck."],
    unknown=["its colour when lit"],
)
HCP = dict(inset=[[0, -3], [0, 0.55], [0.63, 1.0]], w=16.26, d=10.56, r=0.6)
key(
    "key_hotcue",
    "HOT CUE key",
    dict(w=top(16.26), d=top(10.56), h=fro(1.0, "key line above the deck", 0.1), corner_r=top(0.6)),
    HCP,
    [
        ("M14", "opening, edge and top"),
        ("M16", "height"),
        ("FLAT", "letters lit amber"),
        ("R_ROW", "on a real unit"),
        ("ANGLE", "bevel"),
    ],
    dict(opening_w=top(18.0), opening_d=top(12.29), opening_corner_r=top(2.0)),
    dims=dict(top_w=top(15.0), top_d=top(9.3)),
    light=dict(colour="#ff9318", where="the letter at the upper left; the key colour can follow the cue (manual)"),
    detail=["Matt grey key, only its letter shines.", "Dark gap of 0.87 mm all round."],
)
OPB = dict(gap_w=top(0.95, "opening line to key", 0.1))
HB = arc(221.04, 185.39, 3.9, 90, 270, 12)
TB = arc(239.04, 185.39, 3.9, -90, 90, 12)


def half(L, cx, h0, h1):
    return dict(xy=[[round(a - cx, 3), round(b - 185.39, 3)] for a, b in L], h=round(h1 - h0, 3), at=[0, 0, h0])


inn = lambda L, cx, d: [[cx + (a - cx) * (1 - 2 * d / 11.26), 185.39 + (b - 185.39) * (1 - 2 * d / 7.8)] for a, b in L]
backL = HB + [[227.9, 181.49], [228.4, 181.99], [228.4, 188.79], [227.9, 189.29]]
tagL = TB + [[232.19, 189.29], [231.69, 188.79], [231.69, 181.99], [232.19, 181.49]]


def halfkey(id, name, L, cx, extra, refs, detail):
    key(
        id,
        name,
        dict(w=top(11.26), d=top(7.8), h=fro(1.0, "key line above the deck", 0.1)),
        half(L, cx, -3, 0.6),
        refs,
        {},
        dims=OPB,
        extra=[half(inn(L, cx, 0.5), cx, 0.6, 1.0)] + extra,
        detail=detail,
        build=["Half of a stadium, straight inner end.", "Bevel the top edge by 0.45 mm."],
    )


halfkey(
    "key_back",
    "BACK key",
    backL,
    222.77,
    [dict(box=[3.0, 0.99, 1.3], r=0.45, at=[round(221.04 - 222.77, 2), 0, 0])],
    [("M14", "outline and the raised dash"), ("FLAT", "from above"), ("ANGLE", "dash"), ("R_SCREEN", "on a real unit")],
    ["A raised dash, 3.0 x 1.0 and 0.3 high, for the finger."],
)
halfkey(
    "key_tag",
    "TAG TRACK key",
    tagL,
    237.31,
    [],
    [("M14", "outline"), ("FLAT", "from above"), ("R_SCREEN", "on a real unit")],
    ["Mirror image of BACK, without the dash."],
)
P.part(
    "well_pair",
    "Opening of BACK and TAG TRACK with its rib",
    "ring",
    dict(w=top(27.69, "x 216.20 to 243.89"), d=top(9.69), h=est(2.0, "thickness of the modelled sheet", 0.8)),
    dims=dict(
        opening_w=top(27.69),
        opening_d=top(9.69),
        opening_corner_r=top(4.84),
        rib_w=photo(0.7, "FLAT", "light bar between both keys", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[27.65, 9.65, 0.4], r=4.8, at=[0, 0, -2.6], colour="#050506"),
            dict(box=[0.7, 9.69, 2.4], at=[0, 0, -2.4]),
        ],
        c="drw",
        src="M14",
        tol=0.2,
    ),
    look=dict(type="label"),
    material="plastic, part of the upper shell",
    colour=GREY,
    finish="as the deck",
    refs=[("M14", "opening lines"), ("FLAT", "rib"), ("ANGLE", "both keys")],
    detail=["Not a piece of its own: a thin rib of the shell between two openings."],
    build=["Leave a 0.7 mm rib in the middle of the stadium opening."],
)
key(
    "key_shift",
    "SHIFT key",
    dict(w=top(20.17), d=top(8.38), h=fro(1.0, "key line above the deck", 0.1), corner_r=top(4.19)),
    dict(inset=[[0, -3], [0, 0.4], [0.79, 1.0]], w=20.17, d=8.38, r=4.19),
    [("M14", "four stadium lines"), ("R_KEYS", "close, on a real unit"), ("ANGLE", "bevel"), ("FLAT", "from above")],
    dict(opening_w=top(21.29), opening_d=top(9.48), opening_corner_r=top(4.74)),
    dims=dict(top_w=top(18.6), top_d=top(6.8), printed_frame_w=top(16.98), printed_frame_d=top(5.19)),
    detail=["White word in a white capsule line, not lit."],
)
TR = dict(rz=[[0, -3], [12.725, -3], [12.725, 0.45], [12.2, 1.0], [0, 1.0]])
key(
    "key_cue",
    "CUE key",
    dict(dia=top(25.45), h=fro(1.0, "key line above the deck", 0.1)),
    TR,
    [("M14", "three circles"), ("R_KEYS", "close, on a real unit"), ("FRONTA", "bevel and lit word"), ("FLAT", "from above")],
    dict(opening_dia=top(27.09)),
    dims=dict(top_dia=top(24.4)),
    light=dict(colour=AMBER, where="the word CUE; the small sign under it is white"),
    detail=[
        "Flat matt disc as grey as the deck; only the word shines amber.",
        "A small white capsule with a back-to-start sign stands under the word.",
    ],
)
key(
    "key_play",
    "PLAY/PAUSE key",
    dict(dia=top(25.45), h=fro(1.0, "key line above the deck", 0.1)),
    TR,
    [("M14", "three circles"), ("R_KEYS", "close, on a real unit"), ("FRONTA", "bevel and lit sign"), ("FLAT", "from above")],
    dict(opening_dia=top(27.09)),
    dims=dict(top_dia=top(24.4)),
    light=dict(colour=GREEN, where="the sign"),
    detail=["Flat matt disc as grey as the deck; only the sign shines green."],
)
KB = [
    [0, 1.17],
    [8.4, 1.17],
    [9.45, 2.2],
    [9.0, 16.3],
    [8.75, 16.55],
    [8.42, 16.85],
    [7.45, 17.8],
    [7.05, 17.8],
    [5.475, 16.76],
    [0, 16.76],
]
fl = [
    dict(
        cyl=[0.62, 12.6],
        at=[round(9.33 * math.sin(math.radians(6 * k)), 3), round(-9.33 * math.cos(math.radians(6 * k)), 3), 5.6],
        cut=True,
        axis=[round(-0.0319 * math.sin(math.radians(6 * k)), 4), round(0.0319 * math.cos(math.radians(6 * k)), 4), 1],
    )
    for k in range(60)
]
P.part(
    "knob",
    "Knob, turn and press (BEAT LOOP, BROWSE)",
    "encoder",
    dict(dia=fro(18.9, "widest, 2.2 above the deck"), h=fro(17.8, "z 87.5 to 105.3")),
    dims=dict(
        gap_under=fro(1.17, "shows the shaft", 0.1),
        shaft_dia=photo(6.0, "LOW", "dark post under the knob", 0.5),
        dia_at_shoulder=fro(18.0),
        shoulder_ring_dia=fro(16.84),
        top_ring_dia=[top(14.85, "outer edge of the funnel"), top(10.95, "sunk disc")],
        disc_depth=ang(1.0, "far edge of the disc", 0.3),
        flute_count=photo(60, "FLAT", "counted by its period round both knobs", 0),
        flute_w=est(0.62, "60 flutes on 18.4 mm with narrow lands", 0.2),
        flute_from_h=fro(5.6, "flutes run out here", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=KB, colour="#9a9da2", metal=True)]
        + fl
        + [
            dict(cyl=[10.95, 0.06], at=[0, 0, 16.76], colour="#232325"),
            dict(rz=[[0, 1.1], [8.42, 1.1], [8.42, 1.2], [9.47, 2.22], [9.44, 2.35], [0, 2.3]], colour="#1c1d1f"),
            dict(cyl=[6.0, 4], at=[0, 0, -2.5], colour="#1b1b1c"),
        ],
        rz=KB,
        c="drw",
        src="M16+M14",
        tol=0.15,
        base="height 0 = deck",
    ),
    look=dict(type="encoder", style="encoder fluted metal", cap_color="#9a9da2", cap_top="#232325", ribs=60),
    material="aluminium or metal-coated plastic (est)",
    colour="#9a9da2",
    finish="satin silver, 60 fine flutes that run out to a smooth foot; polished ring on top round a sunk dark grey disc",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel", 0.3)),
    refs=[
        ("M16", "outline"),
        ("M14", "rings from above"),
        ("LOW", "flutes, dark foot and shaft"),
        ("ANGLE", "funnel and disc"),
        ("R_SCREEN", "on a real unit"),
        ("R_TOP", "bright top ring with teeth, on a real unit"),
    ],
    detail=[
        "Slightly wider at the foot than at the top.",
        "The top is a bright ring that falls as a funnel to a sunk dark disc.",
        "A dark chamfer at the foot and a 1.2 mm gap over the deck.",
        "No pointer: it turns without end and can be pressed.",
        "On real units the teeth stand out as small bright dots round the edge of the top ring.",
    ],
    build=[
        "Turn the outline.",
        "Cut 60 narrow round flutes from the shoulder down to 5.6 mm, running out.",
        "Set the dark disc 1 mm deep into the funnel.",
        "Darken the foot chamfer.",
    ],
)
deck = "deck"
P.put(
    "key_delete",
    "deck.delete",
    (top(22.05), top(185.38)),
    deck,
    "Delete a hot cue or loop",
    label="DELETE",
    manual_ref="DELETE button",
)
P.put("wake_led", "deck.standby", (top(11.06), top(185.38)), deck, "Standby indicator", manual_ref="Standby indicator")
for i, c in enumerate("ABCDEFGH"):
    P.put(
        "key_hotcue",
        f"deck.hot_cue_{c.lower()}",
        (top(round(52.56 + 146.99 / 7 * i, 2)), top(185.38)),
        deck,
        f"Hot cue {c}",
        cap_text=c,
        group_label="HOT CUE",
        light="#ff9318",
        manual_ref="HOT CUE (A to H) buttons",
    )
P.place("well_pair", "deck.well_pair", top(230.045), top(185.39), DECK, parent="body.deck")
P.put("key_back", "deck.back", (top(222.77), top(185.39)), deck, "Back", label="BACK", manual_ref="BACK button")
P.put(
    "key_tag", "deck.tag_track", (top(237.31), top(185.39)), deck, "Tag track", label="TAG TRACK", manual_ref="TAG TRACK button"
)
P.put(
    "knob",
    "deck.beat_loop",
    (top(22.05), top(213.7)),
    deck,
    "Beat loop length, press to loop",
    label="BEAT LOOP",
    sublabel="RELOOP",
    manual_ref="BEAT LOOP control",
)
P.put(
    "knob",
    "deck.browse",
    (top(230.03), top(213.7)),
    deck,
    "Browse, press to choose",
    label="BROWSE",
    manual_ref="Rotary selector",
)
P.put("key_shift", "deck.shift", (top(25.06), top(278.18)), deck, "Shift", cap_text="SHIFT", manual_ref="SHIFT button")
P.put("key_cue", "deck.cue", (top(25.06), top(311.68)), deck, "Cue", cap_text="CUE", light=AMBER, manual_ref="CUE button")
P.put(
    "key_play",
    "deck.play",
    (top(25.06), top(351.70)),
    deck,
    "Play and pause",
    printed_sign="play_pause",
    light=GREEN,
    manual_ref="PLAY/PAUSE button",
)

# ==== jog wheel ===========================================================================================================
J = (top(126.05), top(282.93))
P.part(
    "jog_well",
    "Dark gap round the jog wheel",
    "ring",
    dict(dia=top(156.08), h=est(4.0, "the gap is black; its floor is not seen", 3)),
    dims=dict(opening_dia=top(156.08), gap_w=top(1.4, "opening to the wheel", 0.2)),
    profile=dict(kind="solids", solids=[dict(cyl=[156.0, 0.5], at=[0, 0, -4.0])], c="est", src="M14", tol=2),
    look=dict(type="label"),
    material="plastic (est)",
    colour="#060607",
    finish="matt black",
    refs=[("M14", "circle"), ("FLAT", "black ring"), ("ANGLE", "black ring"), ("R_KEYS", "on a real unit")],
    detail=["Straight-edged round opening; the wheel stands in it with 1.4 mm play."],
    build=["Dark disc below the deck."],
    unknown=["true depth"],
)
P.place("jog_well", "deck.jog_well", *J, DECK, parent="body.deck")
R0, R1, HJ = 76.0, 67.0, 12.0
lean = math.degrees(math.atan((R0 - R1) / (HJ - 0.4)))
rows = [
    dict(
        r=round(75.2 - 1.03 * k, 2),
        count=180,
        first_deg=k % 2,
        dia=1.75,
        top_dia=0.35,
        z=round((R0 - (75.2 - 1.03 * k)) / (R0 - R1) * (HJ - 0.4) + 0.2, 2),
        rise=0.62,
        lean_deg=round(lean, 1),
    )
    for k in range(9)
]
P.part(
    "jog_rim",
    "Jog wheel rim with diamond knurl",
    "jog",
    dict(dia=top(153.1, "widest, at the deck"), h=fro(HJ, "z 87.5 to 99.5")),
    dims=dict(
        top_edge_dia=top(134.0, "inner end of the knurl", 0.4),
        slope_deg=fro(37.8, "from the upright: 9.3 in over 12.0 up", 0.8),
        knurl_around=photo(180, "FLAT", "counted by its period at four radii", 0),
        knurl_rows=photo(9, "FLAT", "dark rows between r 67.4 and 75.3, 1.03 apart", 1),
        tooth_height=est(0.6, "from the ragged edge against the top", 0.2),
        ring_dia=[photo(128.5, "FLAT", "dark seam", 0.2), photo(133.8, "FLAT", "ragged edge", 0.3)],
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [31.6, -3.4],
                    [76.4, -3.4],
                    [76.4, -0.1],
                    [R0, 0],
                    [R1, HJ - 0.4],
                    [66.9, HJ],
                    [64.4, HJ],
                    [64.4, HJ - 0.5],
                    [31.6, HJ - 0.5],
                    [31.6, -3.4],
                ]
            )
        ],
        dots=rows,
        c="drw",
        src="M14+M16+FLAT",
        tol=0.4,
        base="height 0 = deck",
    ),
    look=dict(type="jog_wheel", style="knurled", rim_color="#1b1b1d", dot_color="#1f1f21", top_color="#28282a"),
    material="plastic (est)",
    colour="#1d1d1f",
    finish="satin dark grey; the knurl looks darker than the top",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the top senses the hand"),
    refs=[
        ("M16", "outline"),
        ("M14", "circles"),
        ("FRONTA", "knurl from the front"),
        ("ANGLE", "knurl close"),
        ("R_KEYS", "knurl on a real unit"),
        ("FLAT", "from above"),
    ],
    detail=[
        "The flank slopes in by 38 degrees and is covered by a diamond knurl: 180 teeth round, about 9 rows, every second row turned by one degree.",
        "Each tooth is a small four-sided pyramid.",
        "A flat plain ring, 2.7 mm wide, lies between knurl and seam; its outer edge is ragged by the teeth.",
    ],
    build=[
        "Turn the sloping flank.",
        "Cut two sets of crossing grooves, 180 each, 45 degrees left and right, or set 180 x 9 small pyramids.",
        "Add the plain ring on top.",
    ],
)
P.put("jog_rim", "deck.jog", J, deck, "Jog wheel", manual_ref="Jog dial")
P.part(
    "jog_plate",
    "Top plate of the jog wheel",
    "plate",
    dict(dia=photo(128.2, "FLAT", "inside the seam", 0.2), h=est(0.8, "edge not visible", 0.4)),
    dims=dict(hole_dia=top(62.9, "edge of the display glass", 0.2), seam_w=photo(0.35, "FLAT", "dark line at r 64.2", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[31.45, 0], [64.1, 0], [64.1, 0.8], [31.45, 0.8], [31.45, 0]])],
        c="photo",
        src="FLAT+M16",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic or coated metal (est)",
    colour="#28282a",
    finish="plain satin dark grey, no print, no lines",
    refs=[("FLAT", "from above"), ("ANGLE", "seam"), ("R_TOP", "on a real unit"), ("R_HERO", "on a real unit")],
    detail=["Level with the ring round it; only a fine dark seam between.", "Quite plain: no print, no finger dent."],
    build=["Flat ring with a sharp hole for the display glass."],
)
P.place("jog_plate", "deck.jog_plate", *J, DECK + HJ - 0.8, parent="deck.jog")
tick = []
for k in range(36):
    for s in (-1, 1):
        a = 10 * k + s * 2.12
        q = [(20.0, -1.17), (26.25, -1.12), (26.25, 1.12), (20.0, 1.17)]
        lit = k == 4
        tick.append(
            dict(
                xy=[[round(r * math.sin(math.radians(a + b)), 3), round(-r * math.cos(math.radians(a + b)), 3)] for r, b in q],
                h=0.08,
                at=[0, 0, 2.95],
                colour="#f4f4f4" if lit else "#3d3d3f",
                **({"glow": 1.0} if lit else {}),
            )
        )
P.part(
    "jog_display",
    "Round display in the jog wheel",
    "display",
    dict(
        dia=top(62.26),
        h=ang(
            7.3,
            "glass top z 99.5, picture z 94.8 (fitted on the marks in two solved pictures: 7.3 and 7.2 above the deck), black pot below",
            0.3,
        ),
    ),
    dims=dict(
        ring_inner_dia=photo(40.0, "FLAT", "inner end of the marks", 0.1),
        ring_outer_dia=photo(52.5, "FLAT", "outer end of the marks", 0.1),
        mark_count=photo(72, "FLAT", "counted: 36 pairs", 0),
        pair_pitch_deg=photo(10, "FLAT", None, 0),
        mark_offset_deg=photo(2.12, "FLAT", "each side of the middle of a pair", 0.1),
        mark_w_deg=photo(2.3, "FLAT", None, 0.1),
        picture_dia=photo(54.4, "FLAT", "edge of the black mask", 0.3),
        picture_below_glass=ang(4.7, "see h", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[62.2, 0.3], at=[0, 0, 0], colour="#020203"),
            dict(cyl=[54.4, 0.4], at=[0, 0, 2.55], colour="#08080a"),
            dict(rz=[[27.2, 0.3], [31.1, 0.3], [31.1, 7.0], [30.6, 7.0], [27.2, 3.2], [27.2, 0.3]], colour="#030304"),
        ]
        + tick
        + [dict(cyl=[62.2, 0.45], at=[0, 0, 7.05], colour="#0c0c0e", alpha=0.18)],
        c="photo",
        src="FLAT+ANGLE+M14",
        tol=0.3,
        base="4.7 mm above the deck",
    ),
    look=dict(type="display", style="round ring", light="#ffffff"),
    material="display behind a flat clear cover",
    colour="#050506",
    finish="mirror gloss cover, black behind",
    light=dict(
        colour="#ffffff", where="the marks: a white pair turns with the record; the whole ring can also light blue (press photos)"
    ),
    refs=[
        ("FLAT", "marks from above"),
        ("ANGLE", "deep behind the glass"),
        ("FRONTA", "black wall of the pot"),
        ("R_HAND", "lit blue on a real unit"),
        ("M14", "edge"),
    ],
    detail=[
        "A flat clear cover, level with the top of the wheel; the picture lies 4.7 mm deeper in a black pot.",
        "72 radial marks in 36 pairs form a ring; two of them, side by side, are white and show the play position.",
        "The middle stays black.",
    ],
    build=[
        "Black pot, black disc 4.7 mm below the cover.",
        "Set the 72 marks by angle: 10 k plus and minus 2.12 degrees.",
        "Clear cover on top.",
    ],
    unknown=["whether the middle can show pictures; no source shows it"],
)
P.place("jog_display", "deck.jog_display", *J, round(DECK + HJ - 7.5, 2), parent="deck.jog")

# ==== tempo slider ========================================================================================================
SX, SY = 230.045, 298.175
FL = -3.7
P.part(
    "tempo_well",
    "Sunk field of the tempo slider",
    "panel",
    dict(w=top(21.71), d=top(125.71), h=est(5.7, "depth of the field plus a 2 mm floor", 0.8), corner_r=top(2.25)),
    dims=dict(
        opening_w=top(21.71),
        opening_d=top(125.71),
        opening_corner_r=top(2.25),
        floor_w=top(20.2),
        floor_d=top(124.2),
        depth=photo(3.7, "FRONTA", "rear and front end of the slot in two solved pictures: 3.8, 3.6, 3.5", 0.3),
        slot_w=top(2.62),
        slot_len=top(106.91),
        floor_corner_round=photo(1.0, "FRONTA", "shade along the foot of the walls", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[21.68, 125.68, 5.7], r=2.25, at=[0, 0, -5.7]),
            dict(
                inset=[[1.9, FL], [1.2, FL + 0.25], [0.76, FL + 1.0], [0.45, -0.3], [0, 0], [0, 1]],
                w=21.71,
                d=125.71,
                r=2.25,
                cut=True,
            ),
            dict(box=[2.62, 106.91, 9], r=0.2, at=[0, 0, -8], cut=True),
            dict(box=[2.6, 106.9, 0.3], at=[0, 0, -7.4], colour="#030303"),
        ],
        c="drw",
        src="M14+FRONTA",
        tol=0.3,
        base="height 0 = deck",
    ),
    look=dict(type="plate"),
    material="plastic, part of the upper shell (est)",
    colour="#1e1e20",
    finish="fine matt grain, as the deck",
    refs=[("M14", "both lines and the slot"), ("FRONTA", "depth and walls"), ("ANGLE", "left wall"), ("R_TOP", "on a real unit")],
    detail=["A long tray, 3.7 mm deep, with steep walls and a soft foot; the slot runs in the middle."],
    build=["Sink the tray with a 0.45 mm edge bevel.", "Cut the slot through its floor."],
)
P.place("tempo_well", "deck.tempo_well", top(SX), top(SY), DECK, parent="body.deck")
SAD = [
    [-10, -2.6],
    [-10, -0.75],
    [-9.75, -0.45],
    [-8.6, -0.05],
    [-7.2, 0.8],
    [-6.0, 1.95],
    [-5.0, 3.5],
    [-4.2, 5.3],
    [-3.75, 7.0],
    [-3.6, 8.2],
    [-3.3, 8.6],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=top(18.0),
            d=top(20.0),
            h=fro(8.6, "z 96.1, above the deck; 12.3 above the floor of the field"),
            color="#1a1a1c",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        ridge_w=top(7.0, "y 294.68 to 301.68"),
        line_w=top(1.0, "y 297.7 to 298.7"),
        lip_top=photo(-0.5, "FRONTA", "upper edge of the front lip, below the deck", 0.3),
        foot=photo(-2.6, "FRONTA", "lower edge, about 1 mm over the floor", 0.4),
        edge_round=top(0.5, None, 0.2),
    ),
    look=dict(type="pitch_fader", style="pitch_100"),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=SAD + [[-a, b] for a, b in SAD[::-1]], d=18.0, turn=90),
            dict(box=[16.9, 1.0, 0.1], at=[0, 0, 8.55], colour="#f2f2f2", glow=0.2),
            dict(box=[2.0, 2.4, 5], at=[0, 0, -7.4], colour="#6f7073", metal=True),
        ],
        c="drw",
        src="M14+M16+ANGLE",
        tol=0.4,
        base="height 0 = deck",
    ),
    material="plastic (est)",
    colour="#1a1a1c",
    finish="satin dark grey, white line",
    motion=dict(kind="slide", axis="y", travel_mm=top(100.0, "minus sign to plus sign on the scale", 0.5)),
    refs=[
        ("M14", "plan"),
        ("M16", "height"),
        ("ANGLE", "hollow sides"),
        ("LOW", "from the front"),
        ("R_SCREEN", "on a real unit"),
    ],
    detail=[
        "Seen from the end: a flat ridge, 7 mm wide, that falls on both sides in a hollow curve to a thin lip.",
        "The lips dive below the deck into the field.",
        "White line across the middle of the ridge, 16.9 mm long.",
    ],
    build=[
        "End outline: lip, hollow curve, flat ridge; pull it 18 mm wide.",
        "Round every edge by 0.4 mm.",
        "White line on the ridge.",
    ],
    unknown=["spring or detent at zero"],
)
P.put(
    "tempo_cap",
    "deck.tempo",
    (top(SX), top(298.18)),
    deck,
    "Tempo slider",
    slot=dict(x=top(SX), y0=top(244.72), y1=top(351.63), w=top(2.62)),
    manual_ref="TEMPO slider",
)

# ==== front ===============================================================================================================
fy = lambda x: round(FP(x), 2)
EJH = 0.7
P.part(
    "key_eject",
    "EJECT key",
    "button",
    dict(w=fro(15.22), hgt=fro(7.22), h=ang(EJH, "its letters lie so far in front of the face", 0.4, "LOW"), corner_r=fro(0.9)),
    dims=dict(
        opening_w_front=fro(15.98),
        opening_h_front=fro(7.98),
        top_w=fro(14.06),
        top_h=fro(6.05),
        yaw_deg=ang(7.9, "follows the slanted face", 0.8, "LOW"),
    ),
    look=dict(type="button", style="rubber", cap_color="#1f1f21"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -4], [0, EJH - 0.5], [0.58, EJH]], w=7.22, d=15.22, r=0.9, axis=[0.1377, 0, 0.9905])],
        c="drw",
        src="M16+LOW",
        tol=0.3,
        base="height 0 = face of the front insert",
    ),
    material="plastic (est)",
    colour="#1f1f21",
    finish="smooth satin, darker than the case",
    motion=dict(kind="press", axis="y", travel_mm=est(0.5, "usual tact switch travel", 0.3)),
    refs=[("M16", "outlines"), ("LOW", "bevel and gap"), ("R_USB", "on a real unit"), ("R_FRONT", "on a real unit")],
    detail=["White word on the key.", "Dark gap of 0.38 mm all round."],
    build=["Rounded box with a bevel of 0.6 mm."],
)
P.put(
    "key_eject",
    "front.eject",
    (fro(EJ[0]), fro(EJ[1])),
    "front",
    "Eject: stop a USB device",
    face="front",
    face_y=fy(EJ[0]),
    d=7.22,
    cap_text="EJECT",
    manual_ref="EJECT button",
)
NF = (221.95, 71.35)
P.part(
    "nfc_plate",
    "NFC touch point",
    "panel",
    dict(w=fro(18.8), hgt=fro(18.8), h=est(1.0, "plate let into the skirt", 0.4), corner_r=fro(0.65)),
    dims=dict(proud=photo(0.05, "LOW", "fine bright edge line; practically flush", 0.1)),
    look=dict(type="plate"),
    profile=dict(kind="solids", solids=[dict(box=[18.7, 18.7, 1.05], r=0.65, bevel=0.12)], c="drw", src="M16", tol=0.15),
    material="clear plate, black behind (est)",
    colour="#030304",
    finish="mirror gloss black, white print",
    refs=[
        ("M16", "outline and signs"),
        ("LOW", "close"),
        ("R_NFC", "phone in front of it"),
        ("R_USB", "on a real unit"),
        ("M48", "use"),
    ],
    detail=[
        "White signs: four corner brackets and a phone with a partner sign in it, which stays blank.",
        "A small light bar shines at the bottom.",
    ],
    build=["Square plate with small round corners, flush in the skirt."],
)
P.place("nfc_plate", "front.nfc", fro(NF[0]), D - 1.0, fro(NF[1]), face="front", parent="body")
P.part(
    "nfc_led",
    "Light bar of the NFC touch point",
    "led",
    dict(w=fro(2.8), hgt=fro(1.0), h=est(0.1, "behind the plate, shown flush", 0.1), corner_r=fro(0.2)),
    look=dict(type="led", style="bar"),
    profile=dict(
        kind="solids", solids=[dict(box=[2.8, 1.0, 0.1], r=0.2, glow=1.0, colour="#ffffff")], c="drw", src="M16", tol=0.1
    ),
    material="light window",
    colour="#ffffff",
    finish="shines through the plate",
    light=dict(colour="#ffffff", where="whole bar"),
    refs=[("M16", "outline F12146"), ("LOW", "lit white"), ("R_USB", "on a real unit")],
    detail=["Window behind the black plate, not a raised piece."],
    build=["Flat glowing bar."],
)
P.put("nfc_led", "front.nfc_light", (fro(221.97), fro(63.67)), "front", "NFC light", face="front", face_y=374.76)
S1 = dict(
    material="metal shell, plastic tongue",
    refs=[("M16", "height and place"), ("LOW", "both ports"), ("R_USB", "with a stick"), ("LOWUSB", "with two sticks")],
)
P.part(
    "usb_c_bay",
    "USB 1 socket, type C, in the left wall of the bay",
    "socket",
    dict(
        w=fro(9.0, "opening along the wall, from its slant"),
        hgt=fro(3.83, "z 40.1 to 43.9"),
        h=est(0.1, "sits 1 mm behind the wall face", 0.1),
    ),
    look=dict(type="socket", style="usb_c"),
    standard="usb-c-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.94, 3.2, 5], r=1.55, at=[0, 0, -6.0], colour="#a9abad", metal=True),
            dict(box=[8.3, 2.55, 5], r=1.25, at=[0, 0, -5.4], cut=True),
            dict(box=[6.7, 0.7, 4], at=[0, 0, -5.8], colour="#141416"),
        ],
        c="drw",
        src="M16",
        tol=0.3,
    ),
    colour="#a9abad",
    finish="nickel",
    detail=[
        "Points to the right, into the bay; 5 V 1.5 A.",
        "Its metal shell lies 1 mm behind the wall, inside a wider dark opening.",
    ],
    build=["Stadium shell with a tongue, let in behind the wall."],
    unknown=["depth"],
    **S1,
)
P.part(
    "usb_a_bay",
    "USB 2 socket, type A, in the left wall of the bay",
    "socket",
    dict(
        w=fro(14.05, "opening along the wall, from its slant"),
        hgt=fro(8.1, "z 21.95 to 30.05"),
        h=est(0.1, "sits 1 mm behind the wall face", 0.1),
    ),
    look=dict(type="socket", style="usb_a"),
    standard="usb-a-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[13.2, 5.8, 8], r=0.4, at=[0, 0, -9.0], colour="#c4c6c8", metal=True),
            dict(box=[12.5, 5.1, 8], r=0.3, at=[0, 0, -8.5], cut=True),
            dict(box=[10.4, 0.5, 1.2], at=[0, -3.05, -2.2], colour="#c4c6c8", metal=True),
            dict(box=[10.4, 0.5, 1.2], at=[0, 3.05, -2.2], colour="#c4c6c8", metal=True),
            dict(box=[11.1, 1.9, 7], at=[0, -1.3, -8.8], colour="#141416"),
        ],
        c="drw",
        src="M16",
        tol=0.4,
    ),
    colour="#c4c6c8",
    finish="nickel",
    detail=[
        "Points to the right, into the bay; 5 V 1 A.",
        "Its metal shell lies 1 mm behind the wall and has flared lips above and below and a tab at the inner end.",
    ],
    build=["Metal shell with a tongue, let in behind the wall."],
    unknown=["depth"],
    **S1,
)
P.place(
    "usb_c_bay",
    "front.usb1_socket",
    round(WX(YS), 2),
    ang(YS, "from its place on the slant of the wall", 1.5, "LOW"),
    fro(42.0),
    axis=[1, 0.0553, 0],
    parent="body.front_insert",
)
P.place(
    "usb_a_bay",
    "front.usb2_socket",
    round(WX(YS), 2),
    ang(YS, "from its place on the slant of the wall", 1.5, "LOW"),
    fro(26.0),
    axis=[1, 0.0553, 0],
    parent="body.front_insert",
)
P.part(
    "bay_label",
    "Rating plate in the bay",
    "label",
    dict(
        w=ang(15.4, "both ends in the solved picture, with their x from the front drawing", 0.7, "LOW"),
        hgt=fro(25.0, "z 20.64 to 45.64"),
        h=est(0.3, "thin plate, let in", 0.2),
        corner_r=fro(1.0),
    ),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=[dict(box=[15.4, 25.0, 0.3], r=1.0)], c="drw", src="M16+LOW", tol=0.8),
    material="printed plastic (est)",
    colour="#151516",
    finish="glossy, smooth, darker than the wall; a fine bright line on its front edge",
    refs=[("M16", "height"), ("LOW", "plate and words"), ("LOWUSB", "partly covered")],
    detail=["Two lines of white print: 5V (DC sign) 1.5A at the height of USB 1, 5V (DC sign) 1A at the height of USB 2."],
    build=["Thin plate with round corners on the left wall of the bay, 28 mm behind the start of the wall."],
)
YL = 330.0
P.place(
    "bay_label",
    "front.bay_label",
    round(WX(YL) + 0.05, 2),
    ang(YL, "both ends on the slant of the wall", 2, "LOW"),
    fro(33.14),
    axis=[1, 0.0553, 0],
    parent="body.front_insert",
)
P.control_of(
    ["front.usb1_socket"],
    "front.usb1",
    (fro(66.7), fro(42.0)),
    "front",
    "USB 1, type C, in the bay",
    "socket",
    face="front",
    style="usb_c",
    w=4,
    hgt=3.83,
    h=0,
    protrude=0,
    z=42.0,
    y=round(YS, 1),
    face_y=round(YS, 1),
    manual_ref="USB 1 port",
)
P.control_of(
    ["front.usb2_socket"],
    "front.usb2",
    (fro(66.7), fro(26.0)),
    "front",
    "USB 2, type A, in the bay",
    "socket",
    face="front",
    style="usb_a",
    w=4,
    hgt=8.1,
    h=0,
    protrude=0,
    z=26.0,
    y=round(YS, 1),
    face_y=round(YS, 1),
    manual_ref="USB 2 port",
)
P.part(
    "bay_light",
    "Front LED above the bay",
    "lamp",
    dict(
        w=est(60.0, "not visible; only its light on walls and floor", 40),
        d=est(3.0, "not visible", 2),
        h=est(0.5, "not visible", 0.4),
    ),
    look=dict(type="lamp", style="line"),
    profile=dict(kind="solids", solids=[dict(box=[60, 3, 0.5], glow=1.0, colour="#ffb14a")], c="est", src="LOW", tol=20),
    material="light window (est)",
    colour="#ffb14a",
    finish="glows",
    light=dict(colour="#ffb14a", where="washes the whole bay; colour (12 to choose from) and brightness are set in the menu"),
    refs=[("LOW", "amber wash on walls and floor"), ("R_FRONT", "on a real unit"), ("M110", "settings")],
    detail=["The lamp itself cannot be seen on any picture; place and size are guesses, the light on the walls is what counts."],
    build=["Unseen area light under the ceiling, amber, pointing down."],
    unknown=["place, size and number of the lamps"],
)
P.place(
    "bay_light",
    "front.bay_light",
    HX,
    est(330.0, "brightest near the back wall", 15),
    est(58.0, "under the ceiling", 3),
    parent="body.bay_ceiling",
    shown=False,
    note="no picture shows the lamp: use it as an unseen light, not as a visible strip",
)


# ==== rear ================================================================================================================
def rput(part, id, x, z, name, **kw):
    P.put(part, id, (x, z), "rear", name, face="rear", face_y=RY, **kw)


P.part(
    "power_frame",
    "Frame of the power key",
    "bezel",
    dict(w=rea(21.4), hgt=rea(17.2), h=rph(0.6, "bright and dark edges", 0.4), corner_r=rea(0.5)),
    dims=dict(inner_w=rea(16.2), inner_h=rea(12.0)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[18.36, 15.56, 5.2], r=0.4, at=[0, 0, -5.0]),
            dict(box=[16.9, 12.9, 9], r=0.8, at=[0, 0, -7], cut=True),
            dict(box=[2.2, 15.7, 0.4], r=0.2, at=[-9.45, 0, 0.1]),
            dict(box=[2.2, 15.7, 0.4], r=0.2, at=[9.45, 0, 0.1]),
        ],
        c="drw",
        src="Q2+REAR",
        tol=0.3,
    ),
    material="plastic (est)",
    colour="#1b1b1d",
    finish="smooth satin",
    refs=[("Q2", "lines"), ("REAR", "close")],
    detail=["A square collar with two upright guard bars, left and right."],
    build=["Frame with a deep dark opening.", "Two upright bars."],
)
P.place("power_frame", "rear.power_frame", rea(209.7), RY, rea(48.21), face="rear", parent="body.rear_panel")
P.part(
    "key_power",
    "Power key",
    "button",
    dict(w=rph(15.6), hgt=rph(11.1), h=est(0.5, "about level with the frame", 0.6), corner_r=rph(1.2)),
    look=dict(type="button", style="rubber", cap_color="#232325"),
    profile=dict(
        kind="solids", solids=[dict(inset=[[0, -4], [0, 0], [0.5, 0.5]], w=15.6, d=11.1, r=1.2)], c="photo", src="REAR", tol=0.3
    ),
    material="plastic (est)",
    colour="#232325",
    finish="smooth satin",
    motion=dict(kind="press", axis="y", travel_mm=est(2.0, "push switch", 1)),
    refs=[("REAR", "close"), ("Q2", "outline F209"), ("M17", "name")],
    detail=["Plain key, the power sign is printed above it on the panel."],
    build=["Rounded box in the frame."],
    unknown=["whether it latches"],
)
rput("key_power", "rear.power", rea(209.7), rea(48.21), "Power", d=11.1, printed_sign="power sign", manual_ref="power button")
HK = [[-8.815, 0.0], [-8.82, 8.2], [-8.35, 11.7], [-5.2, 20.0], [-4.3, 21.0], [-3.2, 21.5]]
HKP = [[a, round(b - 10.75, 3)] for a, b in HK] + [[-a, round(b - 10.75, 3)] for a, b in HK[::-1]]
flip = [[a, -b] for a, b in HKP]
P.part(
    "cord_hook",
    "Cord hook",
    "other",
    dict(
        w=rea(17.63, "F165"),
        hgt=rea(21.5, "F165: z 10.51 to 32.01"),
        h=est(7.0, "not seen from the side; the manual drawing shows a cable under it", 3),
    ),
    dims=dict(screw_seat_w=rea(9.0, "F248"), screw_seat_z=rea(14.7)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=flip, h=7.0),
            dict(box=[9.0, 6.0, 9], at=[0, 9.55, 3.0], cut=True),
            dict(cyl=[9.0, 9], at=[0, 6.55, 3.0], cut=True),
            dict(pts=[[7.36, 7.2], [11.2, 7.2], [11.2, 3.9]], d=30, turn=90, cut=True),
            dict(box=[30, 9.0, 3.5], at=[0, -7.5, -0.1], cut=True),
        ],
        c="drw",
        src="Q2",
        tol=0.5,
    ),
    material="plastic (est)",
    colour="#29292b",
    finish="smooth matt",
    refs=[("Q2", "outline"), ("REAR", "close"), ("M31", "how the cable is laid in")],
    detail=["House-shaped tongue, held by one screw at its foot; the cable of the adapter is clamped behind it."],
    build=[
        "Outline pulled 7 mm deep.",
        "Round seat for the screw, open below.",
        "Slant the front face over the lowest 3.4 mm.",
        "Free space for the cable behind the upper half.",
    ],
    unknown=["its depth and the true shape behind"],
)
P.place("cord_hook", "rear.cord_hook", rea(209.7), RY, rea(21.26), face="rear", parent="body.rear_panel")


def phillips(d, L, wd, washer=None):
    q = [dict(rz=[[0, -1.5], [d / 2, -1.5], [d / 2, 0.2], [d / 2 * 0.8, 0.75], [d / 2 * 0.4, 1.05], [0, 1.15]])] + [
        dict(box=[a, b, 2], at=[0, 0, 0.1], cut=True) for a, b in ((L, wd), (wd, L))
    ]
    return ([dict(cyl=[washer, 0.5], at=[0, 0, -0.5], colour="#101011")] if washer else []) + q


P.part(
    "screw_rear",
    "Screw of the rear panel",
    "screw",
    dict(dia=rph(6.2, "head"), h=est(1.15, "round head, seen from above only", 0.4)),
    dims=dict(cross_len=rph(3.8), cross_w=rph(0.8)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=phillips(6.2, 3.8, 0.8), c="photo", src="REAR", tol=0.3),
    material="steel, blackened (est)",
    colour="#1a1a1b",
    finish="satin black",
    refs=[("REAR", "seven of them"), ("PAGE4", "the same view")],
    detail=["Round head with a cross slot, sits in a round recess of 7.9 mm."],
    build=["Domed head, cross slot."],
    unknown=["thread; about M3 by the head"],
)
for n, (x, z) in enumerate(SCREWS):
    P.place("screw_rear", f"rear.screw_{n + 1}", rph(x), RY + 0.8, rph(z), face="rear", parent="body.rear_panel")
P.part(
    "screw_hook",
    "Screw of the cord hook",
    "screw",
    dict(dia=rph(5.4, "head"), h=est(1.15, "round head, seen from above only", 0.4)),
    dims=dict(washer_dia=rph(8.0), cross_len=rph(4.0), cross_w=rph(0.8)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=phillips(5.4, 4.0, 0.8, 8.0), c="photo", src="REAR", tol=0.3),
    material="steel, blackened (est)",
    colour="#1a1a1b",
    finish="satin black",
    refs=[("REAR", "close"), ("Q2", "circle F246")],
    detail=["Round head with a fixed washer."],
    build=["Domed head, cross slot, washer."],
    unknown=["thread"],
)
P.place("screw_hook", "rear.screw_hook", rea(209.7), RY - 3.6, rea(14.71), face="rear", parent="rear.cord_hook")
P.part(
    "usb_c_rear",
    "USB type C socket at the rear",
    "socket",
    dict(w=rea(8.7), hgt=rea(2.7), h=est(0.1, "level with the panel", 0.2)),
    dims=dict(tongue_w=rea(6.26), tongue_h=rea(0.7)),
    look=dict(type="socket", style="usb_c"),
    standard="usb-c-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.7, 2.7, 6], r=1.3, at=[0, 0, -5.9], colour="#b9bbbd", metal=True),
            dict(box=[8.1, 2.1, 6], r=1.0, at=[0, 0, -5.2], cut=True),
            dict(box=[6.26, 0.7, 5], at=[0, 0, -5.4], colour="#151517"),
        ],
        c="drw",
        src="Q2",
        tol=0.2,
    ),
    material="metal shell, plastic tongue",
    colour="#b9bbbd",
    finish="nickel",
    refs=[("Q2", "outlines"), ("REAR", "close"), ("M17", "names")],
    detail=["A thick white stadium line is printed round it."],
    build=["Stadium shell with a tongue."],
)
rput(
    "usb_c_rear", "rear.dc_in", rea(174.63), rea(26.36), "Power in, USB-C", printed_sign="plug sign", manual_ref="DC IN terminal"
)
rput(
    "usb_c_rear",
    "rear.usb_pc",
    rea(39.22),
    rea(26.36),
    "USB-C to a computer",
    printed_sign="computer sign",
    manual_ref="USB port",
)
P.part(
    "rca_plate",
    "Metal plate behind both RCA sockets",
    "plate",
    dict(w=rph(26.6), hgt=rph(12.7), h=est(0.5, "sheet metal", 0.2)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[12.6, 0.5], at=[-6.995, 0, 0]),
            dict(cyl=[12.6, 0.5], at=[6.995, 0, 0]),
            dict(box=[14, 7.0, 0.5], at=[0, -0.35, 0]),
        ],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="tin-plated steel (est)",
    colour="#9aa2a2",
    finish="satin metal",
    refs=[("REAR", "grey plate in the opening"), ("Q2", "circles")],
    detail=["Shows as a grey ring and web round the two sockets, a little below the panel."],
    build=["Two discs joined by a web."],
)
P.place("rca_plate", "rear.rca_plate", rea(139.18), RY + 1.6, rea(31.28), face="rear", parent="body.rear_panel")
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=rea(8.3, "metal sleeve"), h=est(7.5, "usual length of an RCA sleeve; no side picture", 1.5)),
    dims=dict(insert_dia=rph(6.2), bore_dia=rea(3.2), collar_dia=rea(10.0), body_dia=rea(11.3)),
    look=dict(type="socket", style="rca", ring_color="#d8b45a"),
    standard="rca-panel-jack",
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.2, 6.6], at=[0, 0, 0]),
            dict(cyl=[11.3, 1.5], at=[0, 0, -1.1], colour="#1c1c1e"),
            dict(cyl=[10.0, 1.2], at=[0, 0, 0], colour="#242426"),
            dict(
                rz=[[3.1, 0], [4.15, 0], [4.15, 7.3], [3.95, 7.5], [3.3, 7.5], [3.1, 7.3], [3.1, 0]], colour="#d8b45a", metal=True
            ),
            dict(cyl=[3.2, 6], at=[0, 0, 1.5], colour="#050505"),
        ],
        c="drw",
        src="Q2+REAR",
        tol=0.3,
    ),
    material="gold-coloured metal sleeve, plastic insert",
    colour="#e9e6e0",
    finish="polished sleeve",
    refs=[("Q2", "four circles"), ("REAR", "colours"), ("M17", "name")],
    detail=["Gold-coloured sleeve; insert red for R, white for L."],
    build=["Sleeve, coloured insert, dark bore."],
    unknown=["length"],
)
rput(
    "rca",
    "rear.out_r",
    rea(146.17),
    rea(31.28),
    "AUDIO OUT, right",
    style="rca_red",
    insert_color="#d81414",
    label="R",
    group_label="AUDIO OUT",
    manual_ref="AUDIO OUT terminals",
)
rput(
    "rca",
    "rear.out_l",
    rea(132.18),
    rea(31.28),
    "AUDIO OUT, left",
    style="rca_white",
    insert_color="#ecebe8",
    label="L",
    group_label="AUDIO OUT",
    manual_ref="AUDIO OUT terminals",
)
JK = [
    [-6.2, -5.5],
    [6.2, -5.5],
    [6.2, 1.9],
    [3.6, 1.9],
    [3.6, 3.5],
    [1.85, 3.5],
    [1.85, 5.1],
    [-1.85, 5.1],
    [-1.85, 3.5],
    [-3.6, 3.5],
    [-3.6, 1.9],
    [-6.2, 1.9],
]
jack = (
    [
        dict(box=[16.0, 13.6, 12], r=0.2, at=[0, 0, -12.2]),
        dict(xy=[[a, round(-b - 0.2, 2)] for a, b in JK], h=11, at=[0, 0, -11], cut=True),
        dict(xy=[[round(a * 0.97, 2), round(-b * 0.97 - 0.2, 2)] for a, b in JK], h=8.6, at=[0, 0, -11.3], colour="#0c0c0d"),
    ]
    + [dict(box=[0.45, 1.9, 0.4], at=[round(-4.2 + 1.2 * k, 2), 4.2, -2.7], colour="#c9a227", metal=True) for k in range(8)]
    + [dict(box=[1.0, 11.0, 0.4], at=[s * 8.95, 0, -1.4], colour="#8d9292", metal=True) for s in (-1, 1)]
)
P.part(
    "rj45",
    "LINK socket, RJ45",
    "socket",
    dict(w=rph(16.0), hgt=rph(13.6), h=est(0.1, "about level with the panel", 0.3)),
    dims=dict(
        opening_w_rear=rph(19.0),
        opening_h_rear=rph(15.0),
        bay_w=rph(12.4),
        contact_count=rph(8, "counted", 0),
        contact_pitch=rph(1.2),
    ),
    look=dict(type="socket", style="rj45"),
    standard="rj45-receptacle",
    profile=dict(kind="solids", solids=jack, c="photo", src="REAR+Q2", tol=0.3),
    material="metal shell (est)",
    colour="#d6d6d8",
    finish="bright, light grey",
    refs=[("REAR", "close"), ("Q2", "outlines F205, F206"), ("M17", "name")],
    detail=["Light shell in a dark opening; latch notch on top, eight gold contacts at the bottom."],
    build=["Box with a stepped opening, latch side up.", "Eight contacts."],
)
rput("rj45", "rear.link", rph(99.5), rph(31.4), "LINK, network", label="LINK", manual_ref="LINK terminal")
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=rea(3.1), hgt=rea(7.1), h=est(0.05, "a hole", 0.05)),
    dims=dict(recess_w=rea(4.7), recess_h=rea(8.7), recess_depth=est(0.6, "narrow light edge", 0.3)),
    look=dict(type="socket", style="kensington"),
    standard="kensington-slot",
    profile=dict(
        kind="solids", solids=[dict(box=[3.06, 7.06, 0.5], r=0.4, at=[0, 0, -2.4], colour="#020202")], c="drw", src="Q2", tol=0.1
    ),
    material="opening in the panel",
    colour="#020202",
    finish="dark",
    refs=[("Q2", "both outlines"), ("REAR", "close"), ("M17", "name")],
    detail=["Upright slot in a shallow recess."],
    build=["Cut the recess, then the slot."],
)
rput(
    "kensington",
    "rear.lock",
    rea(71.55),
    rea(30.91),
    "Security slot",
    printed_sign="lock sign",
    manual_ref="Kensington security slot",
)


# ==== printing ============================================================================================================
def frame(rect, src, line_mm, corner_r, **kw):
    """a printed line round a field, corners rounded; rect = outer edge"""
    e = float(line_mm) / 2
    x0, y0, x1, y1 = rect[0] + e, rect[1] + e, rect[2] - e, rect[3] - e
    q = max(0.02, corner_r - e)
    L = (
        arc(x0 + q, y0 + q, q, 180, 270)
        + arc(x1 - q, y0 + q, q, 270, 360)
        + arc(x1 - q, y1 - q, q, 0, 90)
        + arc(x0 + q, y1 - q, q, 90, 180)
    )
    P.print(
        "printed_path",
        rect,
        src,
        points=[[round(a, 2), round(b, 2)] for a, b in L + L[:1]],
        line_mm=line_mm,
        corner_r=corner_r,
        shape="closed line with round corners",
        **kw,
    )


WHITE, LET = "#e4e4e4", dict(color="#e4e4e4", font="Helvetica-like, medium")
P.text("DELETE", [14.96, 175.32, 29.32, 177.84], "M14", **LET)
P.text("HOT CUE", [117.69, 174.04, 134.55, 176.67], "M14", **LET)
P.text("BACK", [219.12, 175.85, 227.39, 177.96], "M14", **LET)
P.text("TAG", [233.88, 174.16, 239.58, 176.26], "M14", **LET)
P.text("TRACK", [231.73, 177.15, 241.92, 179.26], "M14", **LET)
P.text("BEAT LOOP", [11.29, 196.69, 33.0, 199.33], "M14", **LET)
P.text("BROWSE", [221.94, 196.67, 238.45, 199.30], "M14", **LET)
P.print(
    "printed_line",
    [29.68, 185.26, 40.78, 185.56],
    "M14",
    color=WHITE,
    note="joins DELETE with HOT CUE A; on the drawing and on real units, missing on the maker's renders",
)
P.text("RELOOP", [16.19, 229.69, 28.21, 231.80], "M14", color=WHITE)
frame([13.33, 228.67, 30.83, 232.83], "M14", line_mm=0.26, corner_r=2.08, color=WHITE)
P.text("SHIFT", [19.57, 276.88, 30.63, 279.52], "M14", level=1.0, color=WHITE)
frame([16.55, 275.62, 33.53, 280.81], "M14", line_mm=0.26, corner_r=2.59, level=1.0, color=WHITE)
P.text("CUE", [20.41, 310.07, 29.56, 313.23], "M14", level=1.0, color=AMBER)
frame([22.43, 317.2, 27.63, 319.78], "M14", line_mm=0.22, corner_r=1.29, level=1.0, color=WHITE)
P.print(
    "printed_icon",
    [24.1, 317.85, 26.0, 319.13],
    "M14",
    icon="back to start: bar and triangle to the left",
    level=1.0,
    color=WHITE,
    outlines=[
        [[24.1, 317.85], [24.35, 317.85], [24.35, 319.13], [24.1, 319.13]],
        [[26.0, 317.85], [26.0, 319.13], [24.4, 318.49]],
    ],
)
P.print(
    "printed_icon",
    [20.68, 350.35, 29.49, 353.03],
    "M14",
    icon="play triangle, stroke, two bars",
    level=1.0,
    color=GREEN,
    outlines=[
        q
        for q in pts(
            "top",
            *[
                k
                for k, f in RAWJ["top"].items()
                if f["x0"] > 20.6 and f["x1"] < 29.6 and f["y0"] > 350.2 and f["y1"] < 353.2 and f["w"] > 0.4
            ],
        )
        if len(q) > 2
    ][:4],
)
for i, (c, x0, x1) in enumerate(
    (
        ("A", 46.84, 49.13),
        ("B", 67.86, 69.84),
        ("C", 88.69, 90.86),
        ("D", 109.85, 111.89),
        ("E", 130.85, 132.59),
        ("F", 151.84, 153.49),
        ("G", 172.70, 174.90),
        ("H", 193.86, 195.79),
    )
):
    P.text(c, [x0, 182.44, x1, 184.84], "M14", level=1.0, color="#ff9318")
P.text("CDJ-1500X", [216.18, 365.53, 244.27, 369.23], "M14", color=WHITE, note="model name; bold")
P.print(
    "printed_dots",
    [215.25, 251.75, 215.85, 344.48],
    "M14",
    points=[[215.55, round(252.05 + 2.8 * k, 2)] for k in range(16)] + [[215.55, round(302.18 + 2.8 * k, 2)] for k in range(16)],
    dot_mm=top(0.6),
    color=WHITE,
)
P.print("printed_line", [214.43, 247.99, 216.66, 248.37], "M14", color=WHITE)
P.text("0", [214.69, 296.88, 216.40, 299.44], "M14", color=WHITE)
P.print(
    "printed_lines",
    [214.36, 346.97, 216.74, 349.36],
    "M14",
    points=[[214.36, 348.17, 216.74, 348.17], [215.55, 346.97, 215.55, 349.36]],
    line_mm=0.4,
    color=WHITE,
)
# front: y counts up from the desk
P.brand([115.5, 66.3, 136.6, 83.4], "M16", "maker sign and name on the skirt, silver", face="front")
P.brand([115.4, 90.7, 136.8, 108.4], "Q2", "large maker sign on the leaning rear wall, silver", face="rear")
sl = dict(face_y=round(FP(57.4), 2), yaw_deg=7.9)
P.text("EJECT", [33.6, 28.78, 44.36, 31.16], "M16", face="front", color=WHITE, face_y=round(FP(38.9) + EJH, 2), yaw_deg=7.9)
P.text("USB", [53.08, 40.74, 58.24, 42.59], "M16", face="front", color=WHITE, **sl)
P.text("1", [59.64, 40.78, 60.9, 43.75], "M16", face="front", color=WHITE, **sl)
P.text("USB", [53.08, 24.71, 58.24, 26.56], "M16", face="front", color=WHITE, **sl)
P.text("2", [59.76, 24.76, 61.79, 27.78], "M16", face="front", color=WHITE, **sl)
PL = dict(face="right", color="#efe9e4", face_x=round(WX(329.65) + 0.3, 2), yaw_deg=3.2)
for z, v0, d0, a0, a1, amp in ((40.9, 332.3, 329.7, 323.1, 329.15, "1.5A"), (24.85, 331.0, 328.5, 324.3, 327.95, "1A")):
    P.text("5V", [v0, z, round(v0 + 3.9, 2), round(z + 2.15, 2)], "LOW", note="on the rating plate in the USB bay", **PL)
    P.text(amp, [a0, z, a1, round(z + 2.15, 2)], "LOW", note="on the rating plate in the USB bay", **PL)
    P.print(
        "printed_icon",
        [d0, round(z + 0.48, 2), round(d0 + 2.0, 2), round(z + 1.57, 2)],
        "LOW",
        icon="direct current: a bar over three dashes",
        outlines=[
            [[round(d0 + a, 2), round(z + b, 2)] for a, b in q]
            for q in (
                [[0, 1.19], [2, 1.19], [2, 1.57], [0, 1.57]],
                *[[[k, 0.48], [k + 0.5, 0.48], [k + 0.5, 0.78], [k, 0.78]] for k in (0, 0.75, 1.5)],
            )
        ],
        **PL,
    )
P.plane(
    "bay_floor",
    (66.2, 319.5, 10.0),
    round(math.degrees(math.atan(2.3 / 39.9)), 2),
    (119.7, 39.97),
    "M16+LOW",
    "floor of the USB bay",
    tol=0.5,
)
disc = lambda x, y, r: [
    [round(x + r * math.cos(math.radians(a)), 2), round(y + r * math.sin(math.radians(a)), 2)] for a in range(0, 360, 15)
]
P.print(
    "printed_icon",
    [87.9, 355.65, 98.15, 360.5],
    "FRONTA",
    on="bay_floor",
    icon="USB trident lying on its side: disc at the left, arrow to the right, rear arm ends in a small disc, front arm in a small square",
    color="#efe9e4",
    outlines=[
        disc(88.9, 358.08, 1.03),
        [[89.5, 357.82], [97.0, 357.82], [97.0, 358.36], [89.5, 358.36]],
        [[96.95, 357.34], [98.15, 358.08], [96.95, 358.83]],
        disc(94.2, 356.3, 0.64),
        [[90.6, 358.0], [92.05, 356.32], [92.35, 356.05], [93.9, 356.05], [93.9, 356.57], [92.5, 356.6], [91.3, 358.0]],
        [[94.95, 359.22], [96.2, 359.22], [96.2, 360.5], [94.95, 360.5]],
        [[91.6, 358.2], [92.3, 358.2], [93.75, 359.63], [95.0, 359.63], [95.0, 360.12], [93.5, 360.12], [93.2, 359.95]],
    ],
)
q = 1.4
BR = (
    lambda x0, z0, sx, sz: [[x0, z0 + sz * 2.5], [x0, z0 + sz * q]]
    + [
        [round(x0 + sx * q * (1 - math.cos(math.radians(a))), 2), round(z0 + sz * q * (1 - math.sin(math.radians(a))), 2)]
        for a in (22.5, 45, 67.5)
    ]
    + [[x0 + sx * q, z0], [x0 + sx * 2.5, z0]]
)
for x0, z0, sx, sz in ((213.98, 79.33, 1, -1), (229.96, 79.33, -1, -1), (213.98, 63.35, 1, 1), (229.96, 63.35, -1, 1)):
    P.print(
        "printed_path",
        [min(x0, x0 + 2.5 * sx), min(z0, z0 + 2.5 * sz), max(x0, x0 + 2.5 * sx), max(z0, z0 + 2.5 * sz)],
        "M16",
        face="front",
        points=BR(x0, z0, sx, sz),
        line_mm=0.52,
        color="#f0f0f0",
    )
frame([219.18, 66.88, 224.83, 76.40], "M16", face="front", line_mm=0.3, corner_r=0.7, color="#f0f0f0")
P.print("printed_fill", [220.96, 75.62, 223.05, 76.14], "M16", face="front", color="#f0f0f0", corner_r=0.2)
P.brand([220.3, 69.8, 223.7, 73.4], "M16", "partner sign inside the phone", face="front")
# rear
rp = dict(face="rear", face_y=RY)
GR = "#c9c9c9"
P.print(
    "printed_icon",
    box_of("rear", "F193", "F194"),
    "Q2",
    icon="power: open ring and bar",
    color=GR,
    outlines=pts("rear", "F193", "F194"),
    **rp,
)
P.print("printed_icon", box_of("rear", "F195"), "Q2", icon="mains plug", color=GR, outlines=pts("rear", "F195"), **rp)
P.print(
    "printed_icon",
    [70.09, 39.90, 73.18, 44.34],
    "Q2",
    icon="padlock, upright, with the letter K left open",
    color=GR,
    outlines=[[[70.09, 39.9], [73.18, 39.9], [73.18, 42.7], [70.09, 42.7]]],
    **rp,
)
P.print(
    "printed_path",
    [70.6, 42.7, 72.7, 44.34],
    "Q2",
    points=[[70.78, 42.7], [70.78, 43.2], [71.02, 43.75], [71.63, 44.05], [72.24, 43.75], [72.48, 43.2], [72.48, 42.7]],
    line_mm=0.5,
    color=GR,
    **rp,
)
frame([36.5, 36.62, 41.76, 39.68], "Q2", line_mm=0.28, corner_r=0.05, color=GR, **rp)
P.print("printed_icon", box_of("rear", "F199"), "Q2", icon="laptop base", color=GR, outlines=pts("rear", "F199"), **rp)
for x0, x1 in ((168.72, 180.54), (33.22, 45.05)):
    frame([x0, 23.23, x1, 29.28], "Q2", line_mm=0.7, corner_r=3.02, color=GR, **rp)
for x0, x1, t, a, b in ((121.36, 157.76, "AUDIO OUT", 130.17, 148.96), (87.66, 111.45, "LINK", 95.81, 103.30)):
    frame([x0, 14.7, x1, 44.33], "Q2", line_mm=0.4, corner_r=0.3, color=GR, **rp)
    P.print("printed_fill", [x0, 14.7, x1, 19.2], "Q2", color=GR, corner_r=1.3, note="only the lower corners are round", **rp)
    P.text(t, [a, 15.64, b, 18.2], "Q2", color="#2b2b2d", note="letters left open: the panel shows through", **rp)
P.text("R", [150.96, 38.98, 152.6, 40.93], "Q2", color=GR, **rp)
P.text("L", [126.7, 38.98, 128.04, 40.93], "Q2", color=GR, **rp)

# the same depth once more as level: mm in front of (+) or behind (-) the outer wall
for side, key, wall, out_ in (("front", "face_y", 374.7, 1), ("rear", "face_y", 0.0, -1), ("right", "face_x", 252.1, 1)):
    for f in P.prints[side]:
        if key in f:
            f["level"] = round((f[key] - wall) * out_, 2)

# ==== proof ===============================================================================================================
P.check("depth of the top drawing", 374.69, 374.7, "M123", 0.3)
P.check("height of the front drawing", 116.5, 116.5, "M123", 0.3)
P.check("height of the rear drawing", 116.51, 116.5, "M123", 0.3)
P.check("screen diagonal, inch", 10.10, 10.1, "M123", 0.8)
P.flat_file("FLAT", "work/flat.json", note="straight-on render laid on the measured layout")
for k, f in (("ANGLE", "ang"), ("FRONTA", "fa"), ("LOW", "low")):
    P.camera_file(k, f"work/cam-{f}.json")
P.gaps = [
    "The maker's renders differ from the drawing and from real units in two small prints; drawing and real units agree and are used here: a thin line joins DELETE with HOT CUE A, and the frame round RELOOP is 17.5 wide (render: 21.1).",
    "Knob colour: silver on the renders and on press photos from the front; on one real photo from above the sides look dark, probably because they mirror the deck.",
    "Ceiling of the USB bay: its hollow is drawn, its outer width and depth are hidden and estimated. Front LED: its light is seen, the lamp is not, so its size and place are guesses and it is left out of the normal view.",
    "Turned-away sites, not read: guitarcenter.com, musiciansfriend.com, bhphotovideo.com, zzounds.com, fullcompass.com, reverb.com, thomann, kirstein.de; links are kept in images.json. Yahoo Auctions Japan and eBay were not searched.",
    "Height of the hot cue keys: 1.0 in the front drawing, 1.4 to 1.5 in both solved pictures; the drawing is used.",
    "The straight-on check names four pieces: both knobs and the tempo cap stand high and show their lit or shaded side, and SHIFT was matched on its bevel; laid over the picture by eye its four lines sit on the edges.",
    "No picture of the underside, of the inside, of the left end or of a straight right end was found (looked on the maker's site, the shops and reviews in images.json, and a used-unit search). Bottom, inside: unknown. Right: read off the solved three-quarter view, where the whole right end is seen. Left: taken as its mirror image.",
    "The length of the feet and the place of the rear pair are estimates.",
    "Depth of the rear panel under the overhang is worked out from how far the sloping underside can be seen: 72 mm, within 2.",
    "Not found: materials, screw threads, service manual, spare part numbers.",
    "Depth of cord hook and RCA sockets: no side picture of the rear, estimates.",
    "The slanted face of the front insert is read from its letters in one solved picture, within 0.5; whether it twists as described is drawn from two edges.",
    "The lamp over the USB bay cannot be seen; only its light.",
    "Supplied but not measured: AC adapter with cord, audio cable, LAN cable (no picture with a scale). Optional wooden side panels WSP-1500X: seen on one render, not part of the unit.",
    "The rear pictures are orthographic, so no camera is solved for them; the rear is checked by laying it flat.",
]
P.brief = dict(
    summary="A slim single-deck player in dark grey: a slab bent by 10 degrees with one black glass screen over the whole rear half, a knurled jog wheel with a small round display, two silver knobs and an amber lit USB bay under the front edge.",
    start_from="cdj-3000x for the round jog display and the key gaps; the tempo cap has its own hollow shape. Every outline here was read from this unit's own drawings.",
    new_shapes=[
        "Upper shell as one bent slab that hangs 72 mm over the rear panel.",
        "USB bay with slanted front faces and a wedge-shaped floor lip.",
        "Jog flank with a true diamond knurl, 180 round.",
        "Knob with a funnel top and 60 flutes that run out.",
        "Prints with face_y or face_x lie on panels that stand inside the outer wall (rear panel at y 72, front insert, plate in the USB bay), yaw_deg turns them with the slanted face; do not put them on the outer wall.",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops.",
    "CUE: sets and calls the cue point; with SHIFT back to the start of the track.",
    "HOT CUE A to H: call stored points; DELETE with a letter removes one.",
    "BEAT LOOP: turn for the length, press for a loop; with SHIFT reloop.",
    "BROWSE: turn and press to choose a track; BACK steps back; TAG TRACK marks a track.",
    "Jog wheel: touch the top to scratch, turn the rim to bend the speed.",
    "TEMPO: minus at the rear, plus toward the player.",
    "EJECT: hold before a USB device is pulled out.",
    "NFC point: hold a phone on it to log in.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
