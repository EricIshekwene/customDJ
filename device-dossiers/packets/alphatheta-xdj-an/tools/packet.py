"""XDJ-AN packet. Run:  MEASURE_KIT=<kit folder> python3 packet.py   (needs the private raw folder; see sources.json)

Places: x from the left end, y from the main rear wall toward the player (the screen housing hangs over that wall: its y is negative),
z above the desk. Scale: the maker's straight-on pictures of the top, the front and the rear have the same 4.702 pixels per mm and no
perspective (all circles are round within 0.3 %). Everything on the screen housing lies on the plane 'screen', 10 degrees down toward the player.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "alphatheta-xdj-an"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
UM = "manual/XDJ-AN_User_Manual.pdf"
for k, p, t in (
    ("M19", 19, "User manual p.19: top panel and names"),
    ("M20", 20, "User manual p.20: front panel"),
    ("M21", 21, "User manual p.21: rear panel"),
    ("M22", 22, "User manual p.22: touchscreen"),
    ("M40", 40, "User manual p.40: browse section"),
    ("M54", 54, "User manual p.54: deck section"),
    ("M93", 93, "User manual p.93: channel and master section"),
    ("M98", 98, "User manual p.98: headphones section"),
    ("M101", 101, "User manual p.101: microphone"),
    ("M107", 107, "User manual p.107: Beat FX section"),
    ("M135", 135, "User manual p.135: specifications, size and weight"),
    ("M137", 137, "User manual p.137: specifications, sockets"),
):
    P.source(k, UM, page=p, title=t)
P.source(
    "TOP",
    "djtechtools_xdj-an-main-01.jpg",
    title="Maker render, straight-on top view, 3300 px, 4.702 px per mm",
    tag="photo",
    tol=0.15,
)
P.source(
    "DIAG",
    "diagram_XDJ-AN_p1.jpg",
    title="Hardware diagram: maker picture from straight above, 5645 px wide (it is squeezed 7 % in depth; corrected here)",
    tag="photo",
    tol=0.2,
)
P.source(
    "FRONT", "djtechtools_xdj-an-gallery-04-front.jpg", title="Maker render, straight front view, 3300 px", tag="photo", tol=0.15
)
P.source(
    "REAR", "djtechtools_xdj-an-gallery-03-rear.jpg", title="Maker render, straight rear view, 3300 px", tag="photo", tol=0.15
)
for k, f, t in (
    ("HERO", "djtechtools_xdj-an-gallery-01-angle.jpg", "Maker render, three-quarter view, 3300 px"),
    ("FRONTANGLE", "djtechtools_xdj-an-gallery-02-frontangle.jpg", "Maker render, high front view, 3300 px"),
    ("HIGH", "futurecdn_U6pArX3UMVCDZnaWwVs9U6.jpg", "Maker render, high front view, 3083 px"),
    ("OUTLINE", "alphatheta_xdjan_spec_outline.webp", "Maker line drawing of the top, small"),
    ("R_PHONES", "alphatheta_XDJAN6569.webp", "Real unit, headphones section close up"),
    ("R_SCREEN", "alphatheta_XDJAN6614.webp", "Real unit, screen housing and mixer"),
    ("R_DECK", "alphatheta_XDJAN6676.webp", "Real unit, right deck and screen"),
    ("R_REAR", "alphatheta_XDJ-AN-news-05.webp", "Real unit, rear corner with the USB side, close"),
    ("R_REAR2", "alphatheta_xdjan_discover_img_02.webp", "Real unit, rear corner with the USB side"),
    ("R_REAR3", "pcdn_XDJAN6603-chroma3-1.jpg", "Real unit, rear corner from low down: side and underside of the screen housing"),
    ("R_REARIO", "co_Screenshot-2026-07-08-at-4.10.36-pm.png", "Real unit, rear with the audio sockets, from a review film"),
    ("R_FADERS", "alphatheta_xdjan_discover_img_08.webp", "Real unit, faders, BEAT FX, CUE and PLAY"),
    ("R_END", "alphatheta_xdjan_discover_img_10.webp", "Real unit, right end and tempo slider"),
    ("R_MIXER", "alphatheta_xdjan_discover_img_05.webp", "Real unit, mixer and left deck"),
    ("R_PLAY", "alphatheta_XDJ-AN-news-07.webp", "Real unit at work, from the rear"),
    ("R_ROOM", "alphatheta_XDJ-AN-news-04-1.webp", "Real unit on a shelf, high view"),
    ("R_TOUCH", "musictech_AlphaTheta-XDJ-AN-2-credit-press_1400x1050.jpg", "Real unit, screen housing with its left side wall"),
    ("R_SHOP1", "co_20260726_180013948-edited.jpg", "Shop photo, headphones keys unlit, COLOR knob and fader"),
    ("R_SHOP2", "co_20260726_175959136.jpg", "Shop photo, MIC section, pads and left deck, unlit"),
    ("R_SHOP3", "co_20260726_175928404-2.jpg", "Shop photo, DECK SETTINGS screen and browse knob"),
    ("R_SHOP4", "co_20260726_175938546-1.jpg", "Shop photo, MIXER SETTINGS screen and key"),
    ("R_SHOP5", "co_20260726_175627352.jpg", "Shop photo, gloss plate and pads of the right deck"),
    ("R_TEST1", "co_Screenshot-2026-07-08-at-4.28.08-pm.png", "Real unit, right half of the mixer, from a review film"),
    ("R_TEST2", "co_Screenshot-2026-07-08-at-4.29.43-pm.png", "Real unit, right side of the screen housing"),
    ("R_TEST3", "co_Screenshot-2026-07-08-at-4.02.01-pm.png", "Real unit, whole screen housing from above"),
    ("SCREEN1", "alphatheta_xdjan_features_hotspot_3.webp", "Maker picture of the play screen"),
):
    P.source(k, f, title=t)
P.source(
    "SHOPSPEC",
    url="https://thedjhookup.com/collections/new/products/alphatheta-xdj-an",
    title="Shop page with the specifications: 7-inch touchscreen, WSVGA 1024 x 600",
    kind="page",
)
P.source(
    "RR",
    url="https://store-pdowf1mync.mybigcommerce.com/content/pdf/XDJ-RR.pdf",
    title="Sister unit XDJ-RR: exploded view; the same family of knobs and caps",
    kind="page",
)
T = P.drawing("work/top.json", "TOP")

# ---- frame and helpers ---------------------------------------------------------------------------------------------------
W, D = pub(638, "M135"), photo(298.65, "TOP", "main body, rear wall to front wall", 0.15)
H, FOOT = photo(55.9, "FRONT", "top face; 55.97 in the rear view", 0.12), photo(
    5.96, "REAR", "underside of the tray above the desk", 0.1
)
HX, HY = float(W) / 2, float(D) / 2
top_ = lambda v, how=None, tol=0.15: photo(v, "TOP", how, tol)
rear = lambda v, how=None, tol=0.12: photo(v, "REAR", how, tol)
front = lambda v, how=None, tol=0.12: photo(v, "FRONT", how, tol)


def at(x, y, how="middle, plan", tol=0.12):
    return top_(x, how, tol), top_(y, how, tol)


def rat(x, z, how="middle, straight rear view", tol=0.12):
    return rear(x, how, tol), rear(z, how, tol)


X, Y = lambda x: round(float(x) - HX, 2), lambda y: round(float(y) - HY, 2)
XZ, YZ = lambda L: [[X(a), b] for a, b in L], lambda L: [[Y(a), b] for a, b in L]
mir = lambda L: L + [[-a, b] for a, b in L[::-1]]
rnd = lambda L: [[round(a, 3), round(b, 3)] for a, b in L]


def rrect(w, d, r, n=5):
    out = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        out += [
            [
                round(sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 2),
                round(sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 2),
            ]
            for i in range(n + 1)
        ]
    return out


def shift(L, dx, dy):
    return [[round(a + dx, 2), round(b + dy, 2)] for a, b in L]


def circle(x, y, dia, n=48):
    return [
        [round(x + dia / 2 * math.cos(2 * math.pi * i / n), 2), round(y + dia / 2 * math.sin(2 * math.pi * i / n), 2)]
        for i in range(n)
    ]


def around(n, r, first=0):
    return [
        (r * math.sin(math.radians(first + 360 * k / n)), -r * math.cos(math.radians(first + 360 * k / n)), first + 360 * k / n)
        for k in range(n)
    ]


def solids(*q, src, tol=0.2, c="photo", **kw):
    return dict(kind="solids", solids=[s for s in q if s], c=c, src=src, tol=tol, **kw)


BACK = [0, -1, 0]
WHT, GREY, ORANGE, GREEN, BLUE, TEAL, RED = "#e6e6e6", "#8c8c8c", "#ffa31f", "#35d936", "#2f62ff", "#22d9ae", "#f0421f"
FACE, KEYB = "#1d1d1e", "#141415"
TACT = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3))
SHEET = est(2.0, "thickness of the modelled sheet; no picture shows the wall from inside", 0.8)

# ---- unit ----------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="AlphaTheta",
    model="XDJ-AN",
    maker="AlphaTheta Corporation",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=pub(2026, "M135", "manual (c) 2026, launch news of July 2026"),
    status="current",
    naming='Show as "in the style of a compact two-deck all-in-one DJ system"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top_(3.5, "all four corners in plan", 0.3),
    published=dict(
        width_mm=pub(638, "M135"),
        depth_mm=pub(
            359.2,
            "M135",
            "rear edge of the screen housing (60.55 behind the rear wall) to the headphone socket (0.23 in front of the front wall)",
        ),
        height_mm=pub(89.9, "M135", "desk to the top of the browse knob"),
        weight_kg=pub(5.2, "M135"),
    ),
    measured=dict(
        overall_height_mm=rear(
            88.69, "highest point: rim of the browse knob; 1.2 lower than the published height, see the gaps", 0.15
        ),
        housing_overhang_rear_mm=top_(60.55),
        upper_shell_lower_edge_z=rear(17.1),
        tray_upper_edge_z=rear(16.45),
        top_edge_bevel=front(0.5, "both ends"),
        screen_plane=dict(
            tilt_deg=photo(10.0, "FRONT", "height against plan of the frame line, front and rear side: 19.60 over 110.96", 0.1),
            rear_edge_y=top_(-56.55),
            rear_edge_z=front(80.70),
            front_edge_y=top_(67.15),
            front_edge_z=front(58.89),
        ),
    ),
    feet=dict(
        count=5,
        size_mm=[40, 20],
        centres_mm=[[54.6, 24], [583.4, 24], [54.6, 274], [583.4, 274], [319, 150]],
        note="width and x measured on the rear and front view; depth, y and the count of five are estimates",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color=FACE,
        top_color=FACE,
        legend_color="#dcdcdc",
        legend_dim_color="#8c8c8c",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 230], finish="matt, very fine sparkling grain"),
        dict(id="mixer", x=[230, 407.7], finish="the same face, two engraved lines at its sides"),
        dict(id="deck_right", x=[407.7, 638], finish="matt, very fine sparkling grain"),
    ],
)
P.materials = [
    dict(
        part="upper shell: top face, front, both ends",
        material="ABS plastic (est)",
        finish="matt with a very fine grain; close up it sparkles a little; warm dark grey in daylight",
        color=FACE,
        src="TOP+HERO+R_PHONES+R_FADERS",
    ),
    dict(
        part="two plates at the rear left and right",
        material="acrylic plate (est)",
        finish="mirror gloss black",
        color="#0a0a0a",
        src="HERO+R_REAR",
    ),
    dict(
        part="bottom tray, socket panels, rear wall, lower part of the screen housing",
        material="ABS plastic (est)",
        finish="fine matt grain",
        color="#1b1b1c",
        src="REAR+R_REAR3",
    ),
    dict(
        part="screen housing, upper part",
        material="ABS plastic (est)",
        finish="gloss black walls, bright thin edge round the glass",
        color="#0c0c0d",
        src="HERO+R_REAR2",
    ),
    dict(
        part="touch screen glass",
        material="glass (est)",
        finish="mirror gloss black, a thin line framed round the display",
        color="#050506",
        src="HERO+R_TOUCH",
    ),
    dict(part="jog wheel top", material="ABS plastic (est)", finish="satin, dark grey", color="#2c2c2d", src="TOP+R_END"),
]
P.specs = dict(
    power="DC 9 V 3.0 A over USB type C, adapter 5/9/12/15 V 3 A, 20 V 2.25 A",
    weight_kg=5.2,
    display="7-inch colour touch screen",
    audio_out="MASTER 1 XLR pair, MASTER 2 RCA pair, PHONES 3.5 mm",
    audio_in="MIC 6.35 mm TRS",
    usb="3 x USB type C: stick (5 V 1.5 A), computer or phone, power",
    wireless="Wi-Fi a/b/g/n/ac, Bluetooth, own 2.4 GHz headphone link",
    jog="touch top, 132.3 mm",
    pads="8 flat keys for each deck",
    software="rekordbox and other DJ software",
)
P.io = [
    dict(panel="rear", what="MASTER 1 out, XLR male", count=2),
    dict(panel="rear", what="MASTER 2 out, RCA", count=2),
    dict(panel="rear", what="MIC in, 6.35 mm TRS", count=1),
    dict(panel="rear", what="USB type C, stick", count=1),
    dict(panel="rear", what="USB type C, computer or phone", count=1),
    dict(panel="rear", what="USB type C, power", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="PHONES, 3.5 mm stereo mini", count=1),
]
P.check(
    "overall depth: rear edge of the screen housing to the headphone socket, straight top picture",
    298.65 + 60.55 + 0.23,
    359.2,
    "M135",
    0.3,
)
P.check("overall height: highest line of the straight rear picture (browse knob)", 88.69, 89.9, "M135", 1.5)
P.check(
    "touch display, corner to corner: 154.1 x 86.0 on a real unit against the published 7 inches",
    round(math.hypot(154.1, 86.0), 1),
    177.8,
    "SHOPSPEC",
    2,
)
P.check(
    "width of the body, straight rear and front picture at 4.702 pixels per mm (this scale was set by the published width)",
    637.9,
    638,
    "M135",
    0.1,
)


# ==== case ================================================================================================================
def well(x0, x1, y0, y1, z0, r=0, z1=60):
    return dict(box=[round(x1 - x0, 2), round(y1 - y0, 2), z1 - z0], r=r, at=[X((x0 + x1) / 2), Y((y0 + y1) / 2), z0], cut=True)


ENDS = [[0, 17.1], [0, 55.4], [0.5, 55.9], [637.5, 55.9], [638, 55.4], [638, 17.1]]
SIDE = [[0, 17.1], [0, 55.5], [0.4, 55.9], [298.2, 55.9], [298.65, 55.4], [298.65, 17.1]]
GL, GR, FP = (1.3, 187.75, 1.2, 62.95), (450.25, 636.75, 1.2, 62.95), (0.5, 637.5, 63.05, 298.15)


def rear_cut(L, d=3.0):
    return dict(pts=XZ(L), d=d + 1, at=[0, Y(d / 2 - 0.5), 0], cut=True)


shell = [
    dict(pts=XZ(ENDS), d=float(D), within=[dict(pts=YZ(SIDE), d=700, turn=90), dict(box=[638, 298.65, 60], r=3.5)]),
    dict(box=[633.0, 293.65, 48], r=1.5, at=[0, 0, 5.9], cut=True),
    *[well(*b, 53.9, z1=57) for b in (GL, GR)],
    well(0.5, 637.5, 63.05, 298.15, 53.9, r=3.0, z1=57),
    well(186, 452, 1.2, 66, 53.9, z1=57),
    rear_cut([[12.3, 10], [12.3, 49.2], [13.0, 51.0], [14.8, 51.7], [623.2, 51.7], [625.0, 51.0], [625.7, 49.2], [625.7, 10]]),
    rear_cut([[188.6, 10], [188.6, 60], [449.4, 60], [449.4, 10]]),
    dict(cyl=[6.8, 8], at=[X(253.0), Y(294), 35.4], axis=[0, 1, 0], cut=True),
]
P.part(
    "upper_shell",
    "Upper shell: top face, front and both ends, one moulding",
    "chassis",
    dict(w=W, d=D, h=round(55.9 - 17.1, 2)),
    dims=dict(
        wall=est(2.5, "usual wall of such a moulding; the inside is not seen", 0.8),
        lower_edge_z=rear(17.1),
        top_edge_bevel=front(0.5),
        corner_r=top_(3.5, None, 0.3),
        seam_to_tray=rear(0.65, "dark line from z 16.45 to 17.1"),
        rear_strip_over_panels_z=[rear(51.7), rear(55.9)],
        rear_corner_strip_w=rear(12.3, "beside the socket panels"),
    ),
    profile=solids(
        *shell,
        src="REAR+FRONT+TOP",
        what="heights from the desk: outline seen from the front and from the end, both intersected, then hollowed; the rear openings for the socket panels are cut",
    ),
    look=dict(type="chassis"),
    material="ABS plastic (est)",
    colour="#1b1b1c",
    finish="matt, very fine grain that sparkles a little; thin bright bevel along all top edges",
    detail=[
        "Plain box: the front and both ends are upright, no lean.",
        "The front wall is empty but for the headphone socket and its raised sign.",
        "At the rear only a strip 4.2 mm high over the socket panels and 12.3 mm wide corners belong to it.",
    ],
    refs=[
        ("REAR", "outline from the rear"),
        ("FRONT", "outline from the front"),
        ("TOP", "plan"),
        ("HERO", "front and right end"),
        ("R_END", "right end of a real unit"),
        ("R_REAR2", "rear corner of a real unit"),
    ],
    build=[
        "Box with 3.5 mm upright corners and a 0.5 mm bevel along the top.",
        "Hollow it from below.",
        "Sink the top so that the face and the two gloss plates lie flush.",
        "Cut the rear openings.",
    ],
    unknown=[
        "wall thickness",
        "ribs and posts on the inside",
        "whether the top face is one piece with the walls (no seam is seen)",
    ],
)
P.place("upper_shell", "body", HX, HY, 0)


def plate(id, name, b, **kw):
    P.part(
        id,
        name,
        "plate",
        dict(
            w=top_(b[1] - b[0], "edge lines"),
            d=top_(b[3] - b[2], "edge lines"),
            h=kw.pop("h", SHEET),
            corner_r=kw.pop("r", est(0.5, "small, seen on the render", 0.4)),
        ),
        look=dict(type="plate"),
        **kw,
    )


plate(
    "top_face",
    "Matt top face of both decks and the mixer",
    FP,
    r=top_(3.0, "front corners", 0.4),
    colour=FACE,
    finish="matt, very fine sparkling grain",
    material="ABS plastic, part of the upper shell",
    dims=dict(
        groove_w=top_(
            0.5, "engraved lines at x 230.0 and 407.7, round HEADPHONES and BEAT FX and round both tempo sliders", 0.12
        ),
        groove_depth=est(0.4, "dark line with a bright side on the renders", 0.25),
    ),
    refs=[
        ("TOP", "plan"),
        ("HERO", "grain and engraved lines"),
        ("R_PHONES", "grain and engraved lines close up on a real unit"),
        ("R_FADERS", "on a real unit"),
    ],
    detail=[
        "Not a piece of its own: the top of the upper shell, given as a sheet so that openings and print can be cut into it.",
        "Engraved lines 0.5 mm wide, see the prints with the word engraved: cut them 0.4 deep instead of printing them.",
    ],
    build=[
        "Flat sheet, every opening cut at the place of its key, knob or slot.",
        "Engrave the six lines.",
        "Lay it flush into the upper shell.",
    ],
)
GP = dict(
    h=est(1.5, "usual acrylic plate", 0.5),
    material="acrylic plate (est)",
    colour="#0a0a0a",
    finish="mirror gloss black",
    build=["Flat sheet with its openings.", "Lay it flush into the upper shell, a thin bright line shows at its front edge."],
)
plate(
    "gloss_plate_mic",
    "Gloss plate at the rear left (MIC)",
    GL,
    refs=[("TOP", "outline"), ("HERO", "mirrors the MIC knob"), ("R_SHOP2", "on a real unit")],
    detail=["Reaches from the left end to the screen housing, flush with the matt face."],
    **GP,
)
plate(
    "gloss_plate_master",
    "Gloss plate at the rear right (MASTER LEVEL, power)",
    GR,
    refs=[
        ("TOP", "outline"),
        ("HERO", "mirrors the MASTER LEVEL knob"),
        ("R_REAR", "on a real unit"),
        ("R_SHOP5", "on a real unit"),
    ],
    detail=["Reaches from the screen housing to the right end, flush with the matt face."],
    **GP,
)
P.place("top_face", "body.face", top_((FP[0] + FP[1]) / 2), top_((FP[2] + FP[3]) / 2), H - 2.0, parent="body")
for i, n, b in (("gloss_plate_mic", "mic.plate", GL), ("gloss_plate_master", "master.plate", GR)):
    P.place(i, n, top_((b[0] + b[1]) / 2), top_((b[2] + b[3]) / 2), H - 1.5, parent="body")

EDGE = [[5.5, 5.96], [4.37, 6.7], [3.52, 8.2], [2.8, 9.9], [2.11, 11.6], [1.42, 13.3], [0.98, 14.4], [0.94, 16.45]]
half = lambda L, w: L + [[round(w - a, 2), b] for a, b in L[::-1]]
tray = [
    dict(
        pts=XZ(half(EDGE, 638)),
        d=296.8,
        within=[dict(pts=YZ(half(EDGE, 298.65)), d=700, turn=90), dict(box=[636.2, 296.8, 40], r=3.0)],
    ),
    dict(box=[613.4, 6.0, 40], at=[0, Y(0), 0], cut=True),
    dict(box=[632, 291, 20], at=[0, 0, 8.4], cut=True),
    *[
        dict(box=b, at=a, colour="#050506")
        for b, a in (
            ([628, 1.5, 5], [0, Y(294.6), 14.3]),
            ([1.5, 285, 5], [X(4.7), 0, 14.3]),
            ([1.5, 285, 5], [X(633.3), 0, 14.3]),
            ([9.0, 1.5, 5], [X(8.0), Y(6.3), 14.3]),
            ([9.0, 1.5, 5], [X(630.0), Y(6.3), 14.3]),
        )
    ],
]
P.part(
    "bottom_tray",
    "Bottom tray",
    "panel",
    dict(
        w=rear(636.12, "upper edge"),
        d=est(296.8, "the same step behind the upper shell as at the ends", 0.5),
        h=rear(10.5, "z 5.96 to 16.45"),
    ),
    dims=dict(
        underside_z=rear(5.96),
        step_behind_shell=rear(0.94, "at each end"),
        slope_run=rear(3.6, "at each end: from 0.94 at z 14.4 to 4.6 at the underside", 0.2),
        slope_deg_from_upright=rear(24, "x 1.42 at z 13.3 to 3.52 at z 8.2", 2),
        floor_thickness=est(2.4, "not seen", 1),
    ),
    profile=solids(*tray, src="REAR+FRONT", tol=0.3, what="heights from the desk; both outlines intersected"),
    look=dict(type="chassis"),
    material="ABS plastic (est)",
    colour="#151516",
    finish="fine matt grain",
    detail=[
        "Its side walls run inward under the upper shell with a slope, so the unit seems to float.",
        "Behind the thin gap to the upper shell stands an inner lip, so the gap looks dark (est).",
        "The front has the same slope: a dark band in the front view, z 6 to 16.4.",
        "At the rear it is open between the corners: there stand the two socket panels and the middle wall.",
    ],
    refs=[
        ("REAR", "both corners"),
        ("FRONT", "both corners and the dark band"),
        ("HERO", "front edge"),
        ("R_REAR3", "corner on a real unit"),
        ("R_REAR", "corner on a real unit"),
    ],
    build=["Shared body of the front outline and the side outline.", "Cut the rear open.", "Hollow it from above."],
    unknown=["the whole underside: screws, vents, label, grips; no picture from below was found"],
)
P.place("bottom_tray", "body.bottom", HX, HY, 0, parent="body")

rh = lambda x, z, dia: dict(cyl=[dia, 9], at=[X(x), Y(6), z], axis=BACK, cut=True)


def rb(x, z, w, h, r):
    return dict(box=[w, h, 9], r=r, at=[X(x), Y(6), z], axis=BACK, cut=True)


def slab(x0, x1, corner, tl):  # outline of a socket panel; corner = the outer side with its round upper corner
    a, b = (x0, x1) if corner == "x0" else (x1, x0)
    s = 1 if corner == "x0" else -1
    return [[a, 5.96], [a, tl - 2.3], [a + s * 0.7, tl - 0.7], [a + s * 2.3, tl], [b, tl], [b, 5.96]]


def rear_panel(id, name, x0, x1, corner, cuts, refs, detail, extra=()):
    cx = (x0 + x1) / 2
    move = lambda q: dict(q, at=[round(q["at"][0] - X(cx), 2), round(q["at"][1] - Y(1.3), 2), q["at"][2]])
    P.part(
        id,
        name,
        "panel",
        dict(w=rear(x1 - x0), d=est(2.6, "usual wall", 0.8), h=rear(51.0 - 5.96)),
        dims=dict(
            top_edge_z=rear(51.0),
            groove_round_it=rear(0.7, "dark line above and at the outer side", 0.15),
            corner_r=rear(2.3, None, 0.4),
            **dict(extra),
        ),
        profile=solids(
            dict(pts=[[round(a - cx, 2), b] for a, b in slab(x0, x1, corner, 51.0)], d=2.6),
            *[move(c) for c in cuts],
            src="REAR",
            what="heights from the desk",
        ),
        look=dict(type="plate"),
        material="ABS plastic (est), one piece with the bottom tray (est)",
        colour="#1c1c1d",
        finish="fine matt grain",
        refs=refs,
        detail=detail,
        build=["Flat wall with one round upper corner.", "Cut the openings.", "Leave a groove of 0.7 mm to the upper shell."],
        unknown=["whether it is moulded on to the bottom tray"],
    )
    P.place(id, "rear." + id, rear(cx), 1.3, 0, parent="body.bottom")


XLRS = (155.0, 129.0)
io_cuts = (
    [
        rh(75.0, 23.75, 13.3),
        rb(46.92, 18.65, 12.98, 7.2, 3.6),
        rh(101.6, 37.6, 14.5),
        rh(101.6, 23.6, 14.5),
        rb(98.5, 30.7, 8, 6, 1),
        rh(94.5, 30.8, 7.4),
    ]
    + [
        q
        for x in XLRS
        for q in (
            rh(x, 29.6, 23.9),
            rb(x, 40.9, 8.6, 3.8, 0.6),
            rh(x + 9.9, 39.4, 7.2),
            rh(x - 9.95, 19.6, 7.2),
            rb(x + 7.6, 37.1, 6, 6, 1),
            rb(x - 7.6, 21.9, 6, 6, 1),
        )
    ]
    + [rh(58.5, 26.6, 8.0), rh(179.0, 26.6, 8.0)]
)
usb_cuts = [
    rb(531.46, 18.65, 12.98, 7.2, 3.6),
    rb(491.46, 18.65, 12.98, 7.2, 3.6),
    rb(596.9, 29.25, 3.0, 6.9, 0.2),
    rh(459.2, 26.6, 8.0),
    rh(511.6, 26.6, 8.0),
]
rear_panel(
    "panel_audio",
    "Rear socket panel with MASTER 1, MASTER 2, MIC and power",
    12.95,
    188.4,
    "x0",
    io_cuts,
    [("REAR", "every opening"), ("R_REARIO", "on a real unit"), ("M21", "names"), ("R_PLAY", "cables in place")],
    [
        "Right half of the rear seen from behind.",
        "Flush with the rear wall of the upper shell.",
        "Each XLR socket stands in a round opening with two ears for its screws and a shallow notch above it.",
    ],
    [
        ("xlr_opening_dia", rear(23.9)),
        ("rca_opening_dia", rear(14.5, "two circles joined to a figure eight")),
        ("screw_hole_dia", rear(8.0)),
    ],
)
rear_panel(
    "panel_usb",
    "Rear socket panel with both USB sockets and the lock slot",
    449.6,
    625.05,
    "x1",
    usb_cuts,
    [("REAR", "every opening"), ("R_REAR", "on a real unit"), ("R_REAR3", "on a real unit"), ("M21", "names")],
    ["Left half of the rear seen from behind.", "A padlock sign is sunk into it below the lock slot."],
    [("lock_slot_w", rear(3.0)), ("lock_slot_h", rear(6.9, "z 25.8 to 32.7")), ("screw_hole_dia", rear(8.0))],
)

# ---- the lower part of the screen housing with the middle of the rear wall
LOWER = [[-59.7, 64.75], [-60.2, 57.4], [-59.2, 55.3], [-2.2, 31.95], [-0.8, 31.7], [1.5, 31.7], [1.5, 54.0], [0.0, 54.35]]
holes_up = [
    (209.0, -42.6, 48.5),
    (282.0, -42.6, 48.5),
    (356.0, -42.6, 48.5),
    (429.0, -42.6, 48.5),
    (223.6, -14.5, 37.0),
    (414.4, -14.5, 37.0),
]
su, cu = math.sin(math.radians(22.3)), math.cos(math.radians(22.3))
base = [
    dict(pts=[[-130.3, 5.96], [130.3, 5.96], [130.3, 55.2], [-130.3, 55.2]], d=3.0, at=[0, 1.5, 0]),
    dict(
        side=LOWER,
        w=280,
        within=[
            dict(
                pts=mir(
                    [[-129.4, 70], [-129.2, 58], [-128.6, 55.4], [-127.5, 53.4], [-117.4, 33.6], [-116.4, 32.3], [-114.5, 31.7]]
                ),
                d=200,
            )
        ],
    ),
    *[
        dict(
            cyl=[8.3, 12],
            at=[round(x - 319, 2), round(y - su * 6, 2), round(z - cu * 6 - 0.2, 2)],
            axis=[0, round(su, 4), round(cu, 4)],
            cut=True,
        )
        for x, y, z in holes_up
    ],
    *[dict(cyl=[12.0, 8.0], at=[x - 319, 10.0, 21.6], axis=BACK) for x in (249.0, 319.0, 389.0)],
    *[dict(cyl=[8.4, 12], at=[x - 319, 8.5, 21.6], axis=BACK, cut=True) for x in (249.0, 319.0, 389.0)],
]
P.part(
    "screen_base",
    "Lower part of the screen housing with the middle of the rear wall",
    "panel",
    dict(w=rear(260.6, "x 188.7 to 449.3"), d=rear(63.2, "overhang and wall", 0.8), h=rear(58.8, "z 5.96 to 64.75")),
    dims=dict(
        wall_x=[rear(188.7), rear(449.3)],
        underside_low_edge_z=rear(31.7),
        underside_low_edge_len=rear(232, "straight part between the two sloping ends", 0.6),
        rear_edge_z=[rear(55.3, "lower end of the small upright rear face", 0.3), rear(64.75, "dark seam to the upper part")],
        end_slope_deg=rear(27, "both ends lean inward toward the bottom", 1.5),
        underside_slope_deg=photo(
            22.3,
            "R_REAR3",
            "edge of the end wall in the solved real photo: 21.2; the ovals of the round screw holes say up to 26; this value follows from the heights of the rear view",
            2,
        ),
        screw_hole_dia=rear(8.3, None, 0.2),
        wall_screw_hole_dia=rear(8.4),
        low_edge_y=photo(
            -1,
            "R_REAR3",
            "the slope runs down to the rear wall itself: the end wall ends at y -2.0 to 0.6 in the solved real photo",
            1.6,
        ),
    ),
    profile=solids(*base, src="REAR+R_REAR3", tol=0.6, what="heights from the desk; y counted from the rear wall"),
    look=dict(type="chassis"),
    material="ABS plastic (est)",
    colour="#19191a",
    finish="fine matt grain",
    refs=[
        ("REAR", "outline and nine screw holes"),
        ("R_REAR3", "its end and underside from low down on a real unit"),
        ("R_REAR2", "on a real unit"),
        ("R_REARIO", "on a real unit"),
    ],
    detail=[
        "The overhang is a wedge: a low upright rear face, then an underside that falls to the rear wall.",
        "Both ends lean inward below z 55.",
        "Six deep round screw holes in the underside, three in the wall below it.",
        "The wall runs flush between the two socket panels, a thin upright seam on each side.",
    ],
    build=[
        "Pull the side outline (LOWER in this script) along the width.",
        "Cut both ends with the front outline.",
        "Add the wall down to the underside of the unit.",
        "Cut nine screw holes.",
    ],
    unknown=["depth of the holes", "whether wall and wedge are one piece"],
)
P.place("screen_base", "screen.base", HX, 0, 0, parent="body", note="y names the outer face of the rear wall, z the desk")

P.part(
    "foot_side",
    "Foot at the left and right",
    "foot",
    dict(
        w=rear(46.8, "upper edge"),
        d=est(26.8, "pad of 20 as on the sister unit XDJ-RR (40 x 20) and the same step round it", 6),
        h=rear(5.96),
    ),
    dims=dict(
        pad_w=rear(40.0, "x 34.6 to 74.6"), pad_h=rear(2.0), base_w_low=rear(44.5, "z 2.2"), base_w_high=rear(46.8, "z 5.7")
    ),
    profile=solids(
        dict(inset=[[3.4, 0], [3.4, 2.05], [1.15, 2.1], [0.5, 5.0], [0, 5.96]], w=46.8, d=26.8, r=5.0), src="REAR+FRONT", tol=0.3
    ),
    look=dict(type="foot"),
    material="rubber pad on a moulded base (est)",
    colour="#0b0b0b",
    finish="matt",
    refs=[("REAR", "side outline"), ("FRONT", "side outline"), ("HERO", "front right corner")],
    detail=["A leaning base with a flat rubber pad 2 mm thick."],
    build=["Tapered base.", "Flat pad 2 mm thick below it."],
    unknown=["shape seen from below", "its place from front to rear"],
)
P.part(
    "foot_middle",
    "Foot in the middle",
    "foot",
    dict(w=rear(46.8, "upper edge"), d=est(26.8, "as the other feet", 6), h=rear(5.2, "it ends 0.75 above the desk")),
    dims=dict(pad_w=rear(40.0, "x 299.0 to 339.0"), gap_to_desk=rear(0.75)),
    profile=solids(
        dict(inset=[[3.4, 0], [3.4, 1.35], [1.15, 1.4], [0.5, 4.25], [0, 5.2]], w=46.8, d=26.8, r=5.0), src="REAR+FRONT", tol=0.3
    ),
    look=dict(type="foot"),
    material="rubber pad on a moulded base (est)",
    colour="#0b0b0b",
    finish="matt",
    refs=[("REAR", "side outline, 0.75 mm above the desk"), ("FRONT", "side outline")],
    detail=["Same shape, its pad is 0.75 mm thinner, so it only touches when the unit bends under load."],
    build=["As the other feet, with a thinner pad."],
    unknown=["its place from front to rear"],
)
for i, x in (("left", 54.6), ("right", 583.4)):
    for j, y in (("rear", 24.0), ("front", 274.0)):
        P.place(
            "foot_side",
            f"foot.{j}_{i}",
            rear(x),
            est(y, "not seen; near the rear and the front edge as on the sister unit XDJ-RR", 10),
            0,
            parent="body.bottom",
        )
P.place("foot_middle", "foot.middle", rear(319.0), est(150, "not seen; middle of the underside", 60), 0.75, parent="body.bottom")

CROSS = lambda h: (dict(box=[3.6, 0.8, 2], at=[0, 0, h - 0.9], cut=True), dict(box=[0.8, 3.6, 2], at=[0, 0, h - 0.9], cut=True))


def screw(id, name, dia, h, refs, **kw):
    P.part(
        id,
        name,
        "screw",
        dict(dia=rear(dia, "head", 0.2), h=est(h, "low round head", 0.5)),
        profile=solids(
            dict(rz=[[0, 0], [dia / 2, 0], [dia / 2 - 0.1, 0.5], [dia / 2 - 0.7, h - 0.5], [dia / 2 - 1.8, h - 0.1], [0, h]]),
            *CROSS(h),
            src="REAR",
            tol=0.4,
            base="under the head",
        ),
        look=dict(type="screw"),
        material="steel, blackened",
        colour="#101011",
        finish="satin black, cross recess shines",
        refs=refs,
        build=["Low round head with a cross."],
        **kw,
    )


screw(
    "screw_wall",
    "Black cross-head screw of the rear walls",
    6.2,
    1.8,
    [("REAR", "seven in the walls"), ("R_REAR3", "close up on a real unit"), ("R_REARIO", "on a real unit")],
    detail=[
        "The four in the socket panels stand in round holes of 8 mm, heads about level with the wall.",
        "The three in the middle wall lie deep in straight holes of 8.4 mm.",
    ],
)
screw(
    "screw_socket",
    "Black cross-head screw of the XLR and RCA sockets",
    5.6,
    1.6,
    [("REAR", "five beside the sockets"), ("R_REARIO", "on a real unit")],
    detail=["Two for each XLR socket, one for the RCA pair."],
)
for n, (x, z) in enumerate(
    ((58.5, 26.6), (179.0, 26.6), (459.2, 26.6), (511.6, 26.6), (249.0, 21.6), (319.0, 21.6), (389.0, 21.6)), 1
):
    P.place(
        "screw_wall",
        f"rear.screw_{n}",
        rear(x),
        (
            est(1.6, "head about level with the wall", 1)
            if n < 5
            else est(
                8.5,
                "deep in its hole: seen 50 degrees off square, a real photo (R_REAR3) shows no head, so it lies more than 6 behind the wall",
                2.5,
            )
        ),
        rear(z),
        face="rear",
        parent="body.bottom",
    )
for n, (x, z) in enumerate(((94.5, 30.8), *[(a + dx, 29.6 + dz) for a in XLRS for dx, dz in ((9.9, 9.8), (-9.95, -10.0))]), 1):
    P.place(
        "screw_socket",
        f"rear.socket_screw_{n}",
        rear(x),
        est(1.6, "head about level with the wall", 1),
        rear(z),
        face="rear",
        parent="body.bottom",
    )

# ==== the leaning screen housing ==========================================================================================
SN, CS = math.sin(math.radians(10)), math.cos(math.radians(10))
GX, GY, GZ, GW = 190.4, -56.55, 80.70, 257.3
GLEN = round(123.7 / CS, 2)
P.plane(
    "screen",
    (
        top_(GX, "left edge of the glass"),
        top_(GY, "rear edge of the glass"),
        front(GZ, "height of the frame line carried along the slope"),
    ),
    photo(10.0, "FRONT", "height against plan of the frame line", 0.1),
    (top_(GW, "x 190.4 to 447.7"), top_(GLEN, "y -56.55 to 67.15, along the slope")),
    "TOP",
    "upper face of the glass of the screen housing: u from its left edge, v down the slope from its rear edge",
    tol=0.15,
)
CU, CV = GW / 2, GLEN / 2
GCX, GCY = GX + CU, GY + CV * CS


def loc(y, z):
    dy, dz = y - GY, z - GZ
    return [
        round(dy * CS - dz * SN - CV, 2),
        round(dy * SN + dz * CS, 2),
    ]  # a point of the side view as a point of the housing, from the middle of the glass


lx, lv = lambda x: round(float(x) - GCX, 2), lambda y: round((float(y) - GCY) / CS, 2)
cut_body = [loc(0.0, 55.9), loc(80, 55.9), loc(80, 20), loc(0.0, 20)]
P.part(
    "screen_housing",
    "Screen housing, upper part",
    "chassis",
    dict(
        w=top_(260.0, "x 189.0 to 449.0"), d=top_(128.2, "along the slope"), h=rear(15.8, "rear wall, square to the glass", 0.2)
    ),
    dims=dict(
        corner_r=top_(5.0, None, 0.4),
        rim_w=top_(1.3, "bright edge round the glass"),
        rear_wall_lean_deg=top_(10, "plan of its lower and upper edge: 2.6 apart", 1),
        front_lip_h=front(2.8, "z 55.9 to 58.7"),
        lower_edge_z_rear=rear(65.6),
        gap_to_top_face_at_the_sides=top_(1.1, "dark gap between the housing and the gloss plates"),
        window_recess=est(1.5, "thickness of the glass", 0.6),
    ),
    profile=solids(
        dict(
            inset=[[0.0, -15.8], [0, -0.45], [0.12, -0.1], [0.45, 0.1]],
            w=260.0,
            d=128.2,
            r=5.0,
            at=[lx(319.0), round((-1.37 + 126.8) / 2 - CV, 2), 0],
        ),
        dict(box=[GW + 0.3, GLEN + 0.3, 3], r=4.0, at=[0, 0, -1.5], cut=True),
        dict(side=cut_body, w=300, cut=True),
        src="TOP+FRONT+REAR",
        base="height 0 = upper face of the glass, square to the slope",
    ),
    look=dict(type="chassis"),
    material="ABS plastic (est)",
    colour="#0d0d0e",
    finish="gloss black walls, a thin polished edge round the glass",
    refs=[
        ("TOP", "plan with the four round corners"),
        ("HERO", "right wall and edge"),
        ("REAR", "rear wall"),
        ("R_REAR2", "gloss walls on a real unit"),
        ("R_TOUCH", "left wall and bright edge on a real unit"),
    ],
    detail=[
        "A flat gloss box that leans 10 degrees and sinks into the top face toward the front: at the front only a lip of 2.8 mm stands above the matt face.",
        "Its walls stand square to the glass, so the rear wall leans with it.",
        "A thin edge catches the light all round the glass.",
    ],
    build=[
        "Rounded box 260.0 x 128.2 x 15.8 with 5 mm corners, small round edge at the top.",
        "Sink the glass flush.",
        "Lean it 10 degrees and cut away what lies below the top face.",
    ],
    unknown=["its shape below the top face"],
)
P.place(
    "screen_housing", "screen.housing", None, None, 0, on="screen", uv=(CU, CV), parent="body", note="uv = middle of the glass"
)
KEYH = dict(mset=(210.1, 40.0, 14.1, 8.45), back=(421.9, -22.2, 13.6, 7.95), tag=(437.0, -22.2, 7.9), dset=(427.95, 39.9, 7.5))
P.part(
    "screen_glass",
    "Glass over the whole screen housing",
    "panel",
    dict(w=top_(GW), d=top_(GLEN, "y -56.55 to 67.15"), h=est(1.5, "usual cover glass or plate", 0.6)),
    dims=dict(
        corner_r=top_(3.9, None, 0.3),
        frame_line_rect=[top_(230.3), top_(-50.0), top_(407.7), top_(60.9)],
        frame_line_w=top_(0.35, "fine line round the display", 0.12),
        knob_hole_dia=est(8.0, "hidden under the knob", 3),
    ),
    profile=dict(
        kind="xy",
        xy=rrect(GW, GLEN, 3.9),
        holes=[
            shift(rrect(KEYH["mset"][2] + 0.5, KEYH["mset"][3] + 0.5, 4.4), lx(210.1), lv(40.0)),
            shift(rrect(KEYH["back"][2] + 0.5, KEYH["back"][3] + 0.5, 4.2), lx(421.9), lv(-22.2)),
            circle(lx(437.0), lv(-22.2), 8.4),
            circle(lx(427.95), lv(39.9), 8.0),
            circle(lx(428.0), lv(4.2), 8.0),
        ],
        c="photo",
        src="TOP",
        tol=0.2,
        base="under side of the glass",
    ),
    look=dict(type="plate"),
    material="glass or acrylic with black print on its back",
    colour="#050506",
    finish="mirror gloss",
    refs=[
        ("TOP", "outline, line and key openings"),
        ("HERO", "reflections and frame line"),
        ("R_TOUCH", "on a real unit"),
        ("R_TEST3", "from above on a real unit"),
        ("M22", "touchscreen"),
    ],
    detail=[
        "One plate from edge to edge.",
        "A fine line frames the touch field round the display; it looks like a thin step or print.",
        "White words stand on the plate beside the keys.",
    ],
    build=["Rounded sheet with four key openings.", "Fine line 177.4 x 112.7 mm along the slope round the display."],
    unknown=["whether the frame line is a groove, a step or a print", "glass or acrylic"],
)
P.place("screen_glass", "screen.glass", None, None, -1.5, on="screen", uv=(CU, CV), parent="screen.housing")
P.part(
    "display",
    "Colour touch display, 7 inch",
    "display",
    dict(
        w=photo(154.1, "R_TEST3", "lit picture against the line frame of 177.4 on a real unit, seen straight", 0.7),
        d=photo(86.0, "R_TEST3", "the same way, along the slope", 0.7),
        h=est(0.05, "lit picture, shown level with the glass", 0.05),
    ),
    look=dict(type="display", style="lcd", accent="#2f7fe0"),
    material="TFT panel behind the glass",
    colour="#08090b",
    finish="black behind the gloss when off",
    light=dict(colour="own picture", where="whole face"),
    refs=[
        ("TOP", "picture"),
        ("SCREEN1", "play screen"),
        ("R_SHOP3", "DECK SETTINGS on a real unit"),
        ("R_TEST3", "play screen on a real unit"),
        ("M22", "what the screen shows"),
    ],
    detail=[
        "Upper bar: five tabs SOURCE, BROWSE, TAG LIST, PLAYLIST, SEARCH in grey, the chosen one blue; level bars, wireless signs and a menu sign at the right.",
        "Middle: two wave forms, one above the other, blue, orange and white on black; small keys at the left, effect names at the right.",
        "Lower 25 %: one field for each deck with cover, title, large time, tempo and BPM, a small wave form with green letters A to H.",
    ],
    build=[
        "Emissive plane just under the surface of the glass.",
        "Draw an own picture in this layout; do not copy the maker's screens.",
    ],
    unknown=[
        "size of the lit picture to 0.5 mm: the maker picture shows it a little smaller, 146.7 x 84.6 (x 245.5 to 392.2), the real one 154.1 x 86.0 like every 7-inch panel"
    ],
)
P.put(
    "display",
    "screen.display",
    at(319.0, 5.9, "middle of the picture; 5.8 on a real unit, 6.1 on the maker picture", 0.5),
    "screen",
    "Touch screen",
    on="screen",
    h_seat=0.0,
    manual_ref="Touchscreen",
)
KD = "Shallow key in the glass, a little domed; it stands 0.5 to 1 mm above the glass."


def skey(id, name, w, d, r, raised, refs, detail, extra=(), kh=0.6, **kw):
    rnd_ = d is None
    prof = solids(
        (
            dict(
                rz=[
                    [0, -3],
                    [w / 2, -3],
                    [w / 2, round(kh - 0.5, 2)],
                    [w / 2 - 0.25, round(kh - 0.25, 2)],
                    [w / 2 - 0.9, round(kh - 0.1, 2)],
                    [0, kh],
                ]
            )
            if rnd_
            else dict(
                inset=[
                    [0, -3],
                    [0, round(kh - 0.5, 2)],
                    [0.25, round(kh - 0.25, 2)],
                    [0.9, round(kh - 0.1, 2)],
                    [2.2, round(kh - 0.02, 2)],
                ],
                w=w,
                d=d,
                r=r,
            )
        ),
        *extra,
        src="TOP+HERO",
        tol=0.3,
        base="height 0 = surface of the glass",
    )
    P.part(
        id,
        name,
        "button",
        (
            dict(
                dia=top_(w),
                h=photo(
                    kh, "HERO+FRONTANGLE+HIGH", "its mark in three solved pictures, against the letters printed on the glass", 0.2
                ),
            )
            if rnd_
            else dict(
                w=top_(w),
                d=top_(d),
                h=photo(
                    kh, "HERO+FRONTANGLE+HIGH", "its mark in three solved pictures, against the letters printed on the glass", 0.2
                ),
                corner_r=top_(r, "round ends", 0.2),
            )
        ),
        dims=(
            dict(opening_dia=top_(w + 0.5))
            if rnd_
            else dict(opening_w=top_(w + 0.5), opening_d=top_(d + 0.5), opening_corner_r=top_(r + 0.2))
        ),
        look=dict(type="button", style="rubber", **(dict(shape="round") if rnd_ else {})),
        profile=prof,
        material="ABS plastic (est)",
        colour="#1b1b1c",
        finish="satin, dark grey against the gloss glass",
        motion=TACT,
        refs=refs,
        detail=[KD] + detail,
        build=["Rounded key with a soft edge."] + (["Add the raised or printed mark."] if extra else []),
        **kw,
    )


gear = [
    [
        round((3.0 if k % 4 in (1, 2) else 2.25) * math.cos(math.radians(11.25 * k * 1.0 + 0)), 2),
        round((3.0 if k % 4 in (1, 2) else 2.25) * math.sin(math.radians(11.25 * k)), 2),
    ]
    for k in range(32)
]
SK = [("TOP", "plan"), ("HERO", "at an angle")]
skey(
    "key_mixer_settings",
    "MIXER SETTINGS key",
    KEYH["mset"][2],
    round(KEYH["mset"][3] / CS, 2),
    4.2,
    None,
    SK + [("R_SHOP4", "on a real unit")],
    ["A white gear is printed on it."],
    extra=[dict(xy=gear, holes=[circle(0, 0, 2.2, 20)], h=0.05, at=[0, 0, 0.97], colour=WHT)],
    kh=1.0,
)
skey(
    "key_back",
    "BACK key",
    KEYH["back"][2],
    round(KEYH["back"][3] / CS, 2),
    4.0,
    None,
    SK + [("R_TEST2", "on a real unit"), ("M40", "name")],
    ["A short raised bar on it can be felt with the finger."],
    extra=[dict(box=[5.0, 0.9, 0.35], r=0.4, at=[0, 0, 0.5])],
    kh=0.6,
)
skey(
    "key_tag_track", "TAG TRACK key", KEYH["tag"][2], None, None, None, SK + [("R_TEST2", "on a real unit"), ("M40", "name")], []
)
skey(
    "key_deck_settings", "DECK SETTINGS key", KEYH["dset"][2], None, None, None, SK + [("R_SHOP3", "on a real unit")], [], kh=0.5
)
for id, k, sp, name, lab, icon in (
    ("key_mixer_settings", "mset", "screen.mixer_settings", "Mixer settings", "MIXER SETTINGS", "gear"),
    ("key_back", "back", "screen.back", "Back", "BACK", None),
    ("key_tag_track", "tag", "screen.tag_track", "Tag a track", "TAG TRACK", None),
    ("key_deck_settings", "dset", "screen.deck_settings", "Deck settings", "DECK SETTINGS", None),
):
    P.put(
        id, sp, at(*KEYH[k][:2]), "screen", name, on="screen", label=lab, manual_ref=lab, **({"cap_icon": icon} if icon else {})
    )


# ---- turning knobs with a fine knurl (loop, browse) ------------------------------------------------------------------------
def knurl(n, r, z0, z1, rho=0.42, deep=0.32):
    return [
        dict(
            cyl=[2 * rho, round(z1 - z0, 2)],
            at=[
                round((r + rho - deep) * math.sin(2 * math.pi * k / n), 3),
                round((r + rho - deep) * math.cos(2 * math.pi * k / n), 3),
                z0,
            ],
            cut=True,
        )
        for k in range(n)
    ]


LOOPZ = [
    [8.6, 1.6],
    [9.35, 1.9],
    [9.46, 2.3],
    [9.38, 4.0],
    [9.25, 6.0],
    [9.17, 8.6],
    [9.10, 11.0],
    [8.98, 13.2],
    [8.78, 15.2],
    [8.72, 15.7],
    [8.45, 16.0],
    [8.45, 16.45],
    [8.5, 16.55],
    [8.32, 16.95],
    [7.9, 17.4],
    [7.35, 17.65],
    [6.89, 17.8],
]


def encoder(id, name, prof, dish_edge, dish_bottom, hole, src, refs, k0, k1, h, detail, **kw):
    rz = (
        [[0, -2.5], [3.2, -2.5], [3.2, prof[0][1]]]
        + prof
        + [[dish_edge + 0.2, h - 0.05], [dish_edge, h - 0.5], [dish_edge - 0.4, dish_bottom], [0, dish_bottom - 0.15]]
    )
    P.part(
        id,
        name,
        "encoder",
        dict(dia=rear(2 * max(p[0] for p in prof), "widest part"), h=kw.pop("hh")),
        dims=dict(
            knurl_dia_mid=rear(2 * prof[5][0]),
            top_rim_dia=top_(2 * prof[-1][0], "bright ring on the top"),
            dish_dia=top_(2 * dish_edge, "sunk middle"),
            dish_depth=est(round(h - dish_bottom, 2), "shade on the hero picture", 0.4),
            knurl_count=rear(60, "pitch of the fine ridges in the rear and front view: 60 to 62 round", 2),
            knurl_from_to=[rear(k0), rear(k1)],
            cap_joint_h=kw.pop("joint"),
            gap_under_it=rear(prof[0][1], None, 0.3),
            shaft_dia=est(6.4, "hidden", 2),
            **({"opening_dia": est(hole, "hidden under the knob", 1.5)} if hole else {}),
        ),
        profile=solids(
            dict(rz=rz),
            *knurl(60, prof[5][0] + 0.05, k0, k1),
            dict(cyl=[round(2 * dish_edge - 0.9, 2), 0.04], at=[0, 0, dish_bottom - 0.02], colour="#2a2a2b"),
            src=src,
            rz=rz,
        ),
        look=dict(type="encoder", style="encoder knurled", cap_color="#101011", cap_top="#2a2a2b"),
        material="ABS plastic (est)",
        colour="#101011",
        finish="satin black with fine upright ridges; gloss ring on top round a sunk matt disc",
        motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
        refs=refs,
        detail=detail,
        build=[
            "Turn the outline.",
            "Cut 60 fine upright grooves between the smooth foot and the joint.",
            "Matt disc in the sunk top.",
        ],
        unknown=["depth of the ridges", "depth of the dish"],
        **kw,
    )


encoder(
    "knob_loop",
    "BEAT LOOP knob, turn and press",
    LOOPZ,
    5.51,
    16.2,
    7.0,
    "FRONT+TOP+HERO",
    [
        ("FRONT", "side outline"),
        ("REAR", "side outline and ridges"),
        ("TOP", "rings"),
        ("HERO", "ridges and sunk top"),
        ("R_SHOP2", "on a real unit"),
        ("M54", "name"),
    ],
    5.6,
    15.4,
    17.85,
    ["Fine ridges from 5.6 to 15.4 mm above the face, smooth below.", "A thin joint under the gloss cap ring.", "No pointer."],
    hh=front(17.85, "z 73.75 above the face"),
    joint=front(16.2),
)
BRZ = [
    [8.3, 1.2],
    [8.9, 1.5],
    [9.0, 2.0],
    [9.0, 4.0],
    [9.02, 6.0],
    [9.06, 8.0],
    [9.07, 13.95],
    [9.06, 15.55],
    [8.95, 16.05],
    [8.68, 16.35],
    [8.68, 16.7],
    [8.6, 16.85],
    [8.2, 17.35],
    [7.55, 17.75],
    [6.9, 17.9],
]
encoder(
    "knob_browse",
    "Browse knob, turn and press",
    BRZ,
    5.55,
    16.3,
    None,
    "REAR+TOP+HERO",
    [
        ("REAR", "upper part of the side outline"),
        ("TOP", "rings"),
        ("HERO", "ridges and sunk top"),
        ("R_SHOP3", "on a real unit"),
        ("R_TEST2", "on a real unit"),
        ("M40", "name"),
    ],
    2.6,
    15.95,
    17.95,
    [
        "The same style as the BEAT LOOP knob, straight instead of tapered.",
        "Leans with the screen; its rim is the highest point of the unit.",
    ],
    hh=rear(17.95, "square to the glass; its rim reaches z 88.69", 0.25),
    joint=rear(16.45, None, 0.3),
)
P.put(
    "knob_browse",
    "screen.browse",
    (top_(428.0), top_(4.9, "the plan of its sunk top (y 8.0) less the lean over its height", 0.3)),
    "screen",
    "Browse knob, turn and press",
    on="screen",
    manual_ref="Rotary selector",
)

# ==== flat keys ============================================================================================================
KP = [[0, -4], [0, -0.2], [0.03, 0.95], [0.3, 1.3], [0.5, 1.45]]  # foot at the panel, straight side, round edge, flat top


def flat_key(
    id,
    name,
    w,
    d,
    hw,
    hd,
    r,
    hr,
    refs,
    detail=(),
    h=1.45,
    colour=KEYB,
    extra=(),
    look=None,
    light=None,
    prof=None,
    finish="satin black, soft edge that catches the light",
    **kw,
):
    P.part(
        id,
        name,
        kw.pop("kind", "button"),
        dict(w=top_(w, "foot"), d=top_(d, "foot"), h=front(h, "top above the face: z 57.35", 0.12), corner_r=top_(r, None, 0.2)),
        dims=dict(
            opening_w=top_(hw),
            opening_d=top_(hd),
            opening_corner_r=top_(hr, None, 0.2),
            gap=top_(round((hw - w) / 2, 2), "dark gap round it"),
            edge_w=front(0.5, "round edge"),
        ),
        look=dict(dict(type="button", style="framed"), **(look or {})),
        profile=solids(dict(inset=prof or KP, w=w, d=d, r=r), *extra, src="TOP+FRONT", base="height 0 = top face"),
        material=kw.pop("material", "ABS plastic, letters see-through (est)"),
        colour=colour,
        finish=finish,
        light=light,
        motion=TACT,
        refs=refs,
        detail=list(detail),
        build=kw.pop("build", ["Rounded box with a soft edge.", "Letters open in the black coat, lit from below."]),
        **kw,
    )


flat_key(
    "key_pad",
    "HOT CUE key",
    19.35,
    10.86,
    20.28,
    11.79,
    1.3,
    1.8,
    [
        ("TOP", "key and opening"),
        ("FRONT", "height"),
        ("HERO", "edge and letter"),
        ("R_PHONES", "close up on a real unit"),
        ("R_SHOP2", "unlit on a real unit"),
        ("M54", "name"),
    ],
    ["Flat hard key, not a rubber pad.", "One small letter A to H at its rear left corner.", "Unlit the letter is grey brown."],
    kind="pad",
    look=dict(type="performance_pad", style="framed", pad_color=KEYB, light=ORANGE, hole=dict(w=20.28, d=11.79)),
    light=dict(colour=ORANGE, where="only the letter glows; on the unit it takes the colour of the stored point", letters=ORANGE),
)
flat_key(
    "key_shift",
    "SHIFT key",
    16.0,
    8.23,
    16.95,
    9.18,
    3.9,
    4.4,
    [("TOP", "key, opening and line"), ("HERO", "at an angle"), ("R_FADERS", "on a real unit"), ("M54", "name")],
    ["Oval key; the word SHIFT and an oval line are printed in light grey; not lit."],
    look=dict(style="rubber"),
    material="ABS plastic (est)",
    build=["Oval key with a soft edge.", "Print the word and the line."],
)
flat_key(
    "key_cue_master",
    "Headphones CUE key MASTER",
    14.6,
    6.65,
    15.39,
    7.36,
    0.8,
    1.1,
    [
        ("TOP", "key and opening"),
        ("HERO", "at an angle"),
        ("R_PHONES", "lit on a real unit"),
        ("R_SHOP1", "unlit on a real unit"),
        ("M98", "name"),
    ],
    ["Unlit the word looks grey brown."],
    look=dict(light=ORANGE),
    light=dict(colour=ORANGE, where="only the letters glow", letters=ORANGE),
)
flat_key(
    "key_cue_ch",
    "Headphones CUE key 1 or 2",
    10.2,
    6.7,
    10.91,
    7.42,
    0.8,
    1.1,
    [
        ("TOP", "key and opening"),
        ("HERO", "at an angle"),
        ("R_PHONES", "lit on a real unit"),
        ("R_SHOP1", "unlit on a real unit"),
        ("M98", "name"),
    ],
    ["Unlit the figure looks grey brown."],
    look=dict(light=ORANGE),
    light=dict(colour=ORANGE, where="only the figure glows", letters=ORANGE),
)
flat_key(
    "key_beat",
    "BEAT key, one of a pair",
    10.2,
    6.7,
    10.91,
    7.42,
    0.8,
    1.1,
    [("TOP", "key and opening"), ("HERO", "at an angle"), ("R_FADERS", "on a real unit"), ("M107", "name")],
    ["White triangle printed on it; not lit."],
    look=dict(style="rubber"),
    material="ABS plastic (est)",
    build=["Rounded box with a soft edge.", "Print the triangle."],
)


# round keys in sloping wells
def ring(
    id,
    name,
    outer,
    hole,
    depth,
    refs,
    slope=None,
    colour=FACE,
    finish="smooth slope that catches the light",
    rz=None,
    detail=(),
    **kw,
):
    a, b = outer / 2, hole / 2
    s = slope or (a - b)
    P.part(
        id,
        name,
        "ring",
        dict(dia=top_(outer, "outer circle"), h=est(max(2.0, depth + 0.6), "thickness of the modelled piece", 1)),
        dims=dict(
            opening_dia=top_(outer, "outer circle"),
            hole_dia=top_(hole, "inner circle"),
            slope_w=top_(round(a - b, 2), "between both circles"),
            slope_depth=est(depth, "light and shade on the hero picture", 0.6),
            **kw.pop("dims", {}),
        ),
        profile=solids(
            dict(rz=rz or [[b, -depth - 0.6], [a - 0.02, -depth - 0.6], [a - 0.02, 0], [b, -depth], [b, -depth - 0.6]]),
            src="TOP+HERO",
            tol=0.3,
            base="height 0 = top face",
        ),
        look=dict(type="label"),
        material="ABS plastic, part of the upper shell",
        colour=colour,
        finish=finish,
        refs=refs,
        detail=["Not a piece of its own: the sloped edge of the hole in the top face."] + list(detail),
        build=kw.pop("build", ["Ring with a sloping upper face, set into the round opening of the face."]),
        **kw,
    )


ring(
    "well_transport",
    "Sloped edge round CUE and PLAY/PAUSE",
    31.21,
    26.6,
    1.4,
    [("TOP", "two circles"), ("HERO", "bright slope"), ("R_FADERS", "on a real unit")],
)
ring(
    "well_fx",
    "Sloped edge round the BEAT FX key",
    15.97,
    13.3,
    1.2,
    [("TOP", "two circles"), ("HERO", "bright slope"), ("R_FADERS", "on a real unit")],
)
TR = [[0, -4], [13.0, -4], [13.0, 0.5], [12.85, 1.0], [12.35, 1.4], [11.72, 1.5]]


def transport(id, name, light, letters, refs, detail):
    P.part(
        id,
        name,
        "button",
        dict(dia=top_(26.0, "widest part"), h=front(1.5, "z 57.4", 0.12)),
        dims=dict(top_dia=top_(23.44, "flat top"), hole_dia=top_(26.6), edge_w=top_(1.3, "round edge")),
        look=dict(type="button", style="transport", light=light, shape="round", cap_color="#1b1b1c"),
        profile=solids(dict(rz=TR + [[0, 1.5]]), src="TOP+FRONT", rz=TR + [[0, 1.5]], base="height 0 = top face"),
        material="ABS plastic, letters see-through (est)",
        colour="#1b1b1c",
        finish="satin dark grey, round edge that catches the light",
        light=dict(colour=light, where=letters, letters=light),
        motion=TACT,
        refs=refs,
        detail=detail,
        build=["Turn the outline.", "Sign open in the coat, lit from below."],
    )


transport(
    "key_cue",
    "CUE key",
    ORANGE,
    "only the word CUE glows; the small oval sign below it is grey print",
    [("TOP", "plan and signs"), ("FRONT", "height"), ("HERO", "round edge"), ("R_FADERS", "lit on a real unit"), ("M54", "name")],
    ["Below the word a grey oval with the sign for back to start."],
)
transport(
    "key_play",
    "PLAY/PAUSE key",
    GREEN,
    "only the sign glows",
    [("TOP", "plan and sign"), ("FRONT", "height"), ("HERO", "round edge"), ("R_FADERS", "lit on a real unit"), ("M54", "name")],
    ["Triangle, slanted stroke and pause bars in one line."],
)


def lit_ring(id, name, dome, body, hole, refs, detail, extra=(), hd=1.5, u=0, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            dia=top_(body, "lit ring"),
            h=photo(hd, "HERO+FRONTANGLE+HIGH", "word and ring in three solved pictures; 57.4 in the front view", 0.2),
        ),
        dims=dict(
            cap_dia=top_(dome, "black middle"),
            ring_w=top_(round((body - dome) / 2, 2), "lit ring"),
            **({"opening_dia": top_(hole)} if hole else {}),
        ),
        look=dict(type="button", style="ring", light=BLUE, shape="round", cap_color="#101012"),
        profile=solids(
            dict(
                rz=[[0, -4], [body / 2, -4], [body / 2, 0.55 + u], [body / 2 - 0.15, 0.9 + u], [dome / 2, 1.1 + u], [0, 1.1 + u]],
                colour=BLUE,
                glow=0.8,
            ),
            dict(
                rz=[
                    [dome / 2, 0.75 + u],
                    [body / 2 - 0.12, 0.75 + u],
                    [body / 2 - 0.15, 0.93 + u],
                    [dome / 2, 1.13 + u],
                    [dome / 2, 0.75 + u],
                ],
                colour=BLUE,
                glow=1.0,
            ),
            dict(
                rz=[
                    [0, 0.9 + u],
                    [dome / 2, 0.9 + u],
                    [dome / 2, 1.12 + u],
                    [dome / 2 - 0.4, 1.32 + u],
                    [dome / 2 - 1.6, hd],
                    [0, hd],
                ],
                colour="#101012",
            ),
            *extra,
            src="TOP+FRONT+HERO",
            tol=0.25,
            base="height 0 = the face it stands in",
        ),
        material="milky see-through body, black cap",
        colour="#101012",
        finish="satin black middle, frosted ring",
        light=dict(colour=BLUE, where="the ring round the black middle and the side of the body below it"),
        motion=TACT,
        refs=refs,
        detail=detail,
        build=["Turn the milky body.", "Black cap on top.", "The ring glows blue."],
        **kw,
    )


lit_ring(
    "key_talk",
    "PUSH TO TALK key of the microphone",
    11.04,
    13.0,
    13.98,
    [("TOP", "circles and lit ring"), ("HERO", "lit"), ("R_SHOP2", "unlit on a real unit"), ("M101", "name")],
    ["Off: ring milky white.", "The word ON glows blue in the middle."],
    hd=1.85,
    u=0.5,
)
lit_ring(
    "key_fx",
    "ON/OFF key of BEAT FX",
    10.85,
    12.59,
    None,
    [
        ("TOP", "circles and lit ring"),
        ("HERO", "lit"),
        ("R_FADERS", "white ring with blue edge on a real unit"),
        ("M107", "name"),
    ],
    ["Off: ring milky white. No word on the middle.", "Stands in a sloping well."],
)

# ==== jog wheel ===========================================================================================================
SIL = [
    (57.5, 65.33),
    (58.6, 64.94),
    (59.7, 64.55),
    (60.7, 64.09),
    (61.8, 63.63),
    (62.85, 63.14),
    (64.1, 62.48),
    (65.2, 61.90),
    (66.25, 61.27),
    (67.3, 60.59),
    (68.4, 59.87),
]
RIM = [[66.13, -0.6], [66.05, 0.2]] + [[r, round(z - 55.9, 2)] for z, r in SIL] + [[59.40, 13.1], [58.93, 13.5], [58.55, 13.6]]
BALL_R, DENT, MIDH = 17.0, 2.0, 6.45
tiltb = math.radians(28)
rb_ = 63.4 + (BALL_R - DENT) * math.cos(tiltb)
zb = MIDH + (BALL_R - DENT) * math.sin(tiltb)
hollows = [
    dict(ball=2 * BALL_R, at=[round(x, 3), round(y, 3), round(zb - BALL_R, 3)], cut=True) for x, y, a in around(18, rb_, 0)
]
JR = [[0, -8], [66.13, -8]] + RIM + [[56.05, 13.6], [56.05, 13.2], [0, 13.2]]
P.part(
    "jog_wheel",
    "Jog wheel rim",
    "jog",
    dict(dia=top_(132.26, "widest circle", 0.1), h=front(13.6, "z 69.5", 0.1)),
    dims=dict(
        opening_dia=top_(142.34, "edge of the well", 0.1),
        top_edge_dia=top_(118.46),
        groove_dia=top_(112.1, "fine groove round the top plate"),
        hollow_count=rear(18, "counted", 0),
        hollow_pitch_deg=rear(
            20,
            "counted; one straight at the rear and one straight at the front when the wheel stands as on the maker pictures",
            0,
        ),
        hollow_w=rear(14.6, "the one that faces the viewer", 0.3),
        hollow_z=[rear(56.2, None, 0.3), rear(68.5, None, 0.3)],
        hollow_depth=est(
            2.0, "from their width of 14.6 and a round bottom like a ball of 34 mm; the shade on the hero picture", 0.7
        ),
        below_top_face=est(8, "the well is dark", 5),
    ),
    profile=solids(dict(rz=JR), *hollows, src="FRONT+REAR+TOP", rz=JR, base="height 0 = top face"),
    look=dict(type="jog_wheel", style="dimpled rim", rim_color="#1a1a1b", top_color="#2c2c2d"),
    material="ABS plastic (est)",
    colour="#1a1a1b",
    finish="satin black, smooth",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the top senses the hand"),
    refs=[
        ("FRONT", "side outline of both wheels"),
        ("REAR", "side outline and hollows"),
        ("TOP", "circles"),
        ("HERO", "hollows in the light"),
        ("R_REAR2", "hollows on a real unit"),
        ("R_END", "on a real unit"),
        ("M54", "name"),
    ],
    detail=[
        "A wide convex slope from radius 66.1 at the face to 59.2 at the top.",
        "Eighteen round finger hollows, 20 degrees apart; the wheel turns freely, the maker pictures show one at the rear middle and one at the front middle.",
        "No display, no light.",
    ],
    build=["Turn the outline.", "Cut eighteen shallow hollows with a ball of 34 mm at 0, 20, 40 ... degrees."],
    unknown=["depth of the hollows", "floor of the well"],
)
P.part(
    "jog_top",
    "Top plate of the jog wheel",
    "plate",
    dict(dia=top_(111.55, None, 0.1), h=est(0.45, "fine groove round it", 0.3)),
    dims=dict(
        ring_groove_inner_dia=top_(45.93),
        ring_groove_outer_dia=top_(50.06),
        ring_groove_depth=est(0.7, "light on one side, shade on the other", 0.4),
    ),
    profile=solids(
        dict(
            rz=[
                [0, 0],
                [55.77, 0],
                [55.77, 0.3],
                [55.62, 0.4],
                [25.03, 0.4],
                [24.55, 0.05],
                [23.45, 0.05],
                [22.97, 0.4],
                [0, 0.4],
            ]
        ),
        dict(rz=[[23.3, 0.02], [24.7, 0.02], [24.7, 0.06], [23.3, 0.06], [23.3, 0.02]], colour="#141415"),
        src="TOP+HERO",
        base="bottom of the groove round the plate",
    ),
    look=dict(type="plate", style="satin"),
    material="ABS plastic (est)",
    colour="#2c2c2d",
    finish="satin dark grey, a little lighter than the panel",
    refs=[("TOP", "circles"), ("HERO", "round groove in the light"), ("R_END", "on a real unit"), ("R_SHOP2", "on a real unit")],
    detail=[
        "One shallow round groove, 2.1 mm wide, marks the middle; inside and outside have the same colour.",
        "No print on it.",
    ],
    build=["Flat disc with a small round edge.", "Turn the ring groove with sloping sides."],
)
ring(
    "jog_well",
    "Wall of the well round the jog wheel",
    142.34,
    133.9,
    7.0,
    [("TOP", "outer edge and bright slope"), ("HERO", "bright wall at the right side"), ("R_END", "on a real unit")],
    colour="#1b1b1c",
    finish="smooth, mirrors the light at the side away from the player",
    rz=[[60.0, -8.6], [71.15, -8.6], [71.15, 0], [70.6, -0.25], [67.4, -7.2], [66.9, -8.0], [60.0, -8.0], [60.0, -8.6]],
    detail=["The wall runs inward and down like a funnel to a narrow dark gap at the wheel."],
    build=["Funnel ring: 142.3 at the face, 134.8 at the bottom."],
    unknown=["depth"],
)

# ==== knobs: the maker uses its own family; the outlines are those of the sister unit XDJ-RR, checked on the views of this unit ================
PTR, KTOP = "#f2f2f2", "#4a4a4b"


def flutes(angles, r_low, z_low, r_high, z_high, rho):
    lean, out = math.atan2(r_low - r_high, z_high - z_low), []
    for a in angles:
        s, c, r = math.sin(math.radians(a)), math.cos(math.radians(a)), r_low + rho
        out.append(
            dict(
                cyl=[2 * rho, round((z_high - z_low) / math.cos(lean) + 3, 3)],
                at=[round(r * s, 3), round(-r * c, 3), z_low],
                axis=[round(-math.sin(lean) * s, 5), round(math.sin(lean) * c, 5), round(math.cos(lean), 5)],
                cut=True,
            )
        )
    return out


def bar(past, foot, z_foot, edge, top, h, w):
    return dict(
        pts=[
            [past, top - 0.6],
            [past, round(h - 0.12, 3)],
            [round(past - 0.15, 3), h],
            [round(-edge - 0.15, 3), h],
            [round(-edge - 0.62, 3), round(h - 0.35, 3)],
            [-foot, z_foot],
            [round(-foot + 1.0, 3), z_foot],
            [round(-edge + 0.4, 3), top - 0.6],
        ],
        d=w,
        turn=90,
        colour=PTR,
    )


K11, K15 = [30 * i for i in range(1, 12)], [15 + 30 * i for i in range(12)]


def knob(id, name, skirt, foot, body, top, h, groove, notch, rho, line, refs, how, neck=2.75, colour="#1b1b1d", detail=(), **kw):
    rz = [[0, -1.0], [neck, -1.0], [neck, skirt[0][1]]] + skirt + foot + body + [top, [0, top[1]]]
    q = (
        [dict(rz=rz)]
        + flutes(K11, *groove, rho)
        + (flutes(K11, notch + 0.12, top[1] - 0.75, notch, top[1], rho) if notch else [])
        + [
            dict(cyl=[round(2 * min(top[0], notch or top[0]) - 0.02, 2), 0.03], at=[0, 0, top[1]], colour=KTOP),
            bar(line[0], line[1], line[2], top[0], top[1], h, line[3]),
        ]
    )
    big = max(p[0] for p in skirt + foot)
    P.part(
        id,
        name,
        "knob",
        dict(dia=top_(round(2 * big, 2), "skirt"), h=how(h, "pointer; the cap itself ends at %.2f" % top[1])),
        dims=dict(
            skirt_h=[how(skirt[0][1], "gap under the skirt"), how(skirt[-1][1], "top of the skirt")],
            body_dia_low=top_(round(2 * foot[-1][0], 2), "foot of the grooves", 0.3),
            top_dia=how(round(2 * top[0], 2), None, 0.3),
            shaft_dia=photo(2 * neck, "R_REAR3", "neck under the skirt of MASTER LEVEL; 5.7 on the rear view", 0.3),
            flute_count=top_(11, "counted; the pointer takes the place of the twelfth", 0),
            flute_foot_h=how(groove[1], "round end of the grooves", 0.4),
            pointer_line_w=top_(line[3], "white rib"),
            pointer_line_past_centre=top_(line[0], None, 0.2),
            hole_dia=est(7.0, "hidden under the skirt", 1),
        ),
        look=dict(type="knob", style="fluted knob_pointer", cap_color=colour),
        profile=solids(*q, src="FRONT+TOP", rz=rz),
        material="ABS plastic (est)",
        colour=colour,
        finish="satin black, flat top a little lighter, pointer white",
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "end marks of the scales", 10)),
        refs=refs,
        detail=list(detail),
        build=[
            "Turn the outline.",
            "Cut the wide round grooves with leaning cylinders; they end round above the skirt and notch the edge of the flat top.",
            "White rib from just past the centre over the edge and down the side to the skirt.",
        ],
        **kw,
    )


KD2 = "Twelve places 30 degrees apart: eleven grooves and the pointer, which stands on a wide land."
knob(
    "knob_eq",
    "Knob with skirt, high (HI, MID, LOW, LEVEL/DEPTH)",
    [[8.02, 1.20], [8.02, 2.45]],
    [[6.80, 3.0], [6.70, 4.14]],
    [[6.62, 5.12], [6.22, 9.93], [5.98, 14.65], [5.78, 19.38]],
    [5.25, 19.89],
    20.4,
    [6.30, 4.14, 5.30, 19.38],
    4.90,
    2.27,
    (0.68, 7.37, 2.7, 1.25),
    [
        ("FRONT", "side outline of LEVEL/DEPTH, tops of the EQ knobs behind the faders"),
        ("TOP", "plan"),
        ("HERO", "at an angle"),
        ("R_PHONES", "close up on a real unit"),
        ("R_TOUCH", "on a real unit"),
        ("RR", "the same knob on the sister unit, part DAA1361"),
    ],
    front,
    detail=[KD2, "The skirt floats 1.2 mm above the panel.", "Seven of them on this unit: six EQ knobs and LEVEL/DEPTH."],
)
knob(
    "knob_low",
    "Knob with skirt, low (MIC LEVEL, MASTER LEVEL, headphones MIX and LEVEL)",
    [[8.02, 1.20], [8.02, 2.45]],
    [[6.95, 2.90], [6.84, 4.10]],
    [[6.75, 4.83], [6.06, 15.67]],
    [5.55, 16.18],
    16.7,
    [6.42, 4.10, 5.60, 15.67],
    5.06,
    2.39,
    (0.67, 7.50, 2.7, 1.25),
    [
        ("REAR", "side outline of MIC LEVEL and MASTER LEVEL"),
        ("FRONT", "side outline of the headphones LEVEL"),
        ("TOP", "plan"),
        ("R_REAR", "MASTER LEVEL on a real unit"),
        ("R_SHOP1", "MIX on a real unit"),
        ("RR", "the same knob on the sister unit, part DAA1360"),
    ],
    rear,
    detail=[KD2, "3.7 mm lower than the EQ knobs.", "Four of them on this unit."],
)
knob(
    "knob_trim",
    "Knob with skirt, slim (TRIM)",
    [[7.13, 1.0], [7.13, 2.1]],
    [[5.55, 2.90], [5.50, 4.20]],
    [[5.49, 4.72], [4.86, 17.27]],
    [4.36, 17.68],
    18.2,
    [5.24, 4.20, 4.49, 17.27],
    None,
    2.01,
    (0.62, 6.28, 2.7, 1.05),
    [
        ("TOP", "plan"),
        ("FRONT", "pointer behind the headphones LEVEL knob"),
        ("HERO", "at an angle"),
        ("R_PHONES", "close up on a real unit"),
        ("RR", "the same knob on the sister unit, part DAA1392, there in grey"),
    ],
    front,
    detail=[
        "Slimmer than the EQ knob, black like all others.",
        "Its shallow grooves run out just below the top edge.",
        "Two of them.",
    ],
)
FZ = [[7.26, 1.2], [6.44, 16.19], [6.42, 16.64], [5.47, 17.59]]
P.part(
    "knob_color",
    "COLOR knob, no skirt, white ring on top",
    "knob",
    dict(dia=top_(14.52, "ridges at the foot", 0.3), h=front(18.1, "pointer: z 74.0", 0.2)),
    dims=dict(
        top_h=front(17.6, "flat top", 0.2),
        white_ring_dia=[top_(9.5, "inner", 0.2), top_(10.6, "outer", 0.15)],
        flute_count=photo(12, "R_PHONES", "counted", 0),
        foot_gap=photo(1.2, "R_PHONES", "dark gap below it", 0.5),
        pointer_line_w=top_(1.45, None, 0.15),
        pointer_line_past_centre=top_(-1.3, "it ends before the middle", 0.2),
        hole_dia=est(7.0, "hidden", 1),
    ),
    profile=solids(
        dict(rz=[[0, -1], [2.7, -1], [2.7, 1.2], FZ[0], FZ[1], FZ[2], FZ[3], [0, 17.59]]),
        *flutes(K15, 6.82, 1.2, 6.0, 16.35, 1.80),
        *flutes(K15, 6.0, 16.2, 5.96, 17.0, 1.70),
        dict(rz=[[4.75, 17.55], [5.3, 17.55], [5.3, 17.63], [4.75, 17.63], [4.75, 17.55]], colour=PTR),
        dict(cyl=[9.5, 0.02], at=[0, 0, 17.59], colour="#1a1a1b"),
        dict(
            pts=[
                [-1.3, 17.18],
                [-1.3, 17.98],
                [-1.45, 18.1],
                [-6.4, 18.1],
                [-7.2, 17.58],
                [-7.9, 6.0],
                [-6.8, 6.0],
                [-5.2, 17.18],
            ],
            d=1.45,
            turn=90,
            colour=PTR,
        ),
        src="FRONT+TOP+R_PHONES",
        rz=[[0, -1], [2.7, -1], [2.7, 1.2]] + FZ + [[0, 17.59]],
        tol=0.3,
    ),
    look=dict(type="knob", style="fluted knob_pointer", cap_color="#0f0f10", cap_top="#1a1a1b"),
    material="ABS plastic (est)",
    colour="#0f0f10",
    finish="gloss black side, satin top with a white printed ring",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "end marks of the scale", 10)),
    refs=[
        ("TOP", "white ring and pointer"),
        ("FRONT", "its top behind the faders"),
        ("HERO", "gloss side"),
        ("R_PHONES", "close up on a real unit"),
        ("R_SHOP1", "gloss side and ring on a real unit"),
        ("RR", "the same body on the sister unit, part DAA1366, there with a metal top"),
    ],
    detail=[
        "The side runs down to a small gap above the panel, no skirt.",
        "A white ring, open at the pointer, lies on the flat top.",
        "The white pointer runs over the edge and down the side.",
    ],
    build=["Turn the body.", "Cut twelve grooves at 15, 45, 75 ... degrees over the whole height.", "White ring and pointer."],
    unknown=["how far the pointer runs down the side"],
)

# ==== faders, switches, meter ==============================================================================================
wideR = lambda k=0.0: [
    [-10.3 + k, 1.2],
    [-10.15 + k, 5.52],
    [-10.0 + k, 9.52],
    [-9.84 + k, 13.52],
    [-9.7 + k, 15.0 - 0.3 * k],
    [-9.5 + k, 15.5 - 0.6 * k],
    [-9.1 + k, 15.9 - 0.8 * k],
    [-8.3 + k, 16.1 - k],
]
NARROW = mir([[-4.2, 1.2], [-3.9, 5.52], [-3.6, 9.52], [-3.3, 13.52], [-3.2, 14.8], [-2.9, 15.8], [-2.55, 16.1]])


def cap(id, name, refs, **kw):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=front(20.6, "foot of the cap"),
                d=front(8.4, "foot of the crossfader cap, the same cap turned"),
                h=front(16.1, "top: z 72.0"),
                color="#121213",
                finish="satin",
                line=True,
                line_color="#f0f0f0",
            )
        ),
        look=dict(type=kw.get("type", "channel_fader")),
        dims=dict(
            base_above_panel=front(1.2, "gap under the cap", 0.25),
            top_w=front(19.3, "just below the round edge"),
            top_d=front(6.4, "just below the round edge"),
            edge_r=front(0.9, "round upper corners", 0.2),
            line_w=front(1.6, "white insert, 1.35 at its lower end", 0.15),
            line_foot_z=front(58.4, "it ends above the foot", 0.3),
            lever_w=est(2.0, "usual fader lever", 0.5),
        ),
        profile=solids(
            dict(pts=rnd(mir(wideR())), d=12, colour="#121213", within=dict(pts=NARROW, d=24, turn=90)),
            dict(box=[24, 1.62, 20], at=[0, 0, 2.5], cut=True),
            dict(box=[20.0, 1.62, 1.4], at=[0, 0, 1.2]),
            dict(pts=rnd(mir([[a, max(b, 2.5)] for a, b in wideR(0.12)])), d=1.6, colour="#f0f0f0"),
            dict(box=[1.6, 1.2, 3.2], at=[0, 0, -1.8], colour="#777779", metal=True),
            src="FRONT+TOP",
            base="height 0 = top face",
        ),
        material="ABS plastic, black with a white insert (est)",
        colour="#121213",
        finish="satin",
        motion=dict(kind="slide", axis=kw.get("axis", "y"), travel_mm=kw["travel"]),
        refs=refs,
        detail=["Sides lean inward; the top edges are round.", "The white line runs over the top and down both ends."],
        build=[
            "Shared body of the wide and the narrow outline.",
            "Groove 1.6 mm wide over the top and down both ends, white insert in it.",
        ],
        **({"same_as": "fader_cap"} if kw.get("type") else {}),
    )


cap(
    "fader_cap",
    "Channel fader cap",
    [
        ("FRONT", "wide outline"),
        ("TOP", "plan"),
        ("HERO", "at an angle"),
        ("R_FADERS", "on a real unit"),
        ("R_SHOP1", "on a real unit"),
        ("M93", "name"),
    ],
    travel=top_(44.0, "first to last line"),
)
cap(
    "crossfader_cap",
    "Crossfader cap",
    [("FRONT", "narrow outline"), ("TOP", "plan"), ("HERO", "at an angle"), ("R_PLAY", "on a real unit"), ("M93", "name")],
    travel=top_(40.0, "first to last line"),
    axis="x",
    type="crossfader",
)
SAD = mir(
    [[-9.45, 1.2], [-9.45, 2.4], [-9.2, 2.75]]
    + [
        [round(-9.2 + 5.7 * math.sin(math.radians(a)), 2), round(8.45 - 5.7 * math.cos(math.radians(a)), 2)]
        for a in (12, 25, 38, 51, 64, 77, 90)
    ]
    + [[-3.5, 11.9], [-3.35, 12.25], [-3.0, 12.4]]
)
WID = mir([[-8.35, 1.2], [-8.3, 2.6], [-8.15, 4.7], [-7.95, 7.8], [-7.75, 10.0], [-7.52, 12.0], [-7.35, 12.4]])
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=front(16.7, "foot"),
            d=top_(18.9, "foot"),
            h=front(12.9, "white line: z 68.8"),
            color="#1d1d1e",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=front(1.2, "gap under the cap", 0.3),
        ridge_d=top_(7.0, "flat top y 244.1 to 251.1"),
        ridge_w_top=front(15.0, "top edge"),
        ridge_top_h=front(12.4, None, 0.2),
        lip_h=front(2.6, "upper edge of the thin front and rear lip", 0.3),
        hollow_r=est(5.7, "round sweep from the lip to the ridge, fitted to the light on the hero and front pictures", 0.6),
        line_d=top_(0.9, "white line"),
        line_len=top_(14.1, "white line"),
        lever_w=est(2.0, "usual lever", 0.6),
    ),
    profile=solids(
        dict(pts=SAD, d=17.4, turn=90, colour="#1d1d1e", within=dict(pts=WID, d=40)),
        dict(box=[14.1, 0.9, 0.5], at=[0, 0, 12.4], colour="#f2f2f2"),
        dict(box=[2.0, 1.4, 5.0], at=[0, 0, -3.5], colour="#777779", metal=True),
        src="FRONT+TOP+HERO",
        tol=0.3,
        base="height 0 = top face",
    ),
    material="ABS plastic (est)",
    colour="#1d1d1e",
    finish="satin dark grey with a metal-like shine in its hollow slopes, white line",
    motion=dict(kind="slide", axis="y", travel_mm=top_(60.0, "first to last long line", 0.2)),
    refs=[
        ("FRONT", "front outline"),
        ("TOP", "plan"),
        ("HERO", "hollow slope"),
        ("FRONTANGLE", "hollow slope"),
        ("R_END", "side outline on a real unit"),
        ("M54", "name"),
    ],
    detail=[
        "A ridge with a white line stands between two hollow slopes; a thin lip at the front and at the rear.",
        "Thin light edges all round.",
    ],
    build=[
        "Side outline: thin lip, hollow sweep up to a ridge.",
        "Intersect it with the front outline.",
        "White line on the ridge.",
    ],
)
SWX = mir([[-4.9, -1.2], [-4.26, 0], [-3.35, 1.5], [-2.44, 2.99], [-2.2, 3.51], [-2.05, 3.86], [-1.8, 4.0]])
SWY = mir([[-3.0, -1.2], [-2.75, 1.5], [-2.45, 3.6], [-2.3, 4.0]])
P.part(
    "switch_well",
    "Recess of a slide switch",
    "ring",
    dict(w=top_(17.80), d=top_(7.58), h=est(3.0, "the hollow looks 2 to 3 mm deep", 1)),
    dims=dict(opening_w=top_(17.80), opening_d=top_(7.58), opening_corner_r=top_(1.4, None, 0.2)),
    look=dict(type="bezel"),
    profile=solids(
        dict(box=[17.76, 7.54, 3.0], r=1.4, at=[0, 0, -3.0]),
        dict(box=[17.2, 7.0, 5], r=1.1, at=[0, 0, -2.4], cut=True),
        src="TOP+HERO",
        tol=0.5,
        base="height 0 = top face",
    ),
    material="ABS plastic, part of the upper shell",
    colour="#141415",
    finish="satin, dark floor",
    refs=[("TOP", "outline"), ("HERO", "hollow"), ("R_FADERS", "on a real unit")],
    detail=["Upright walls, a dark floor; the switch slides along it."],
    build=["Rounded pocket 2.4 mm deep."],
    unknown=["depth"],
)
P.part(
    "slide_switch",
    "Slide switch cap, three places",
    "switch",
    dict(
        w=top_(9.6, "foot in the recess", 0.2),
        d=top_(6.6, "foot in the recess", 0.3),
        h=photo(4.0, "HERO+FRONTANGLE+HIGH", "slot of the top in three solved pictures: 59.9 above the desk", 0.25),
    ),
    dims=dict(
        top_w=top_(4.1, "flat top"),
        top_d=top_(4.65, "flat top"),
        groove_w=top_(1.0, "slot in the top", 0.2),
        step=top_(3.0, "dots of the scale"),
    ),
    look=dict(type="switch", style="slide", positions=3),
    profile=solids(
        dict(pts=SWX, d=12, colour="#1f1f20", within=dict(pts=SWY, d=24, turn=90)),
        dict(box=[1.0, 3.6, 1.0], at=[0, 0, 3.5], cut=True),
        src="TOP+HERO",
        tol=0.3,
        base="height 0 = top face",
    ),
    material="ABS plastic (est)",
    colour="#1f1f20",
    finish="satin black, the slot looks darker",
    motion=dict(kind="slide", axis="x", positions=3, travel_mm=top_(6.0, "first to last dot")),
    refs=[
        ("TOP", "plan"),
        ("HERO", "at an angle"),
        ("R_FADERS", "on a real unit"),
        ("RR", "the same switch on the sister unit, part DAC2753"),
        ("M107", "name"),
    ],
    detail=[
        "Hipped block: long slopes on the left and right, steep front and rear, a small flat top with one slot across the way it slides.",
        "Two of them.",
    ],
    build=["Body that the two outlines share.", "Cut the slot into the top."],
    unknown=["part below the panel"],
)
LEDY, LEDP, LEDX = 90.2, 6.5, (315.05, 323.05)
LEDC = ["#f0402a"] + ["#fb9e1a"] * 4 + ["#c1f21a"] * 4
P.part(
    "level_meter",
    "Level meter: eighteen lit slits",
    "lens",
    dict(w=top_(9.25, "both columns"), d=top_(56.5, "first to last bar"), h=est(0.05, "the bars look level with the face", 0.2)),
    dims=dict(
        bar_w=top_(1.25, None, 0.1),
        bar_d=top_(4.5, None, 0.1),
        pitch=top_(6.5),
        column_x=[top_(x) for x in LEDX],
        leds_below_window_top=est(0.02, "level with the face", 0.2),
    ),
    look=dict(type="led_meter", style="slits"),
    profile=solids(
        *[
            dict(
                box=[1.25, 4.5, 1.0],
                r=0.2,
                at=[round(x - 319.05, 2), round(-26.0 + LEDP * i, 2), -0.96],
                colour=LEDC[i],
                glow=1.0,
            )
            for x in LEDX
            for i in range(9)
        ],
        src="TOP",
        tol=0.15,
        base="height 0 = top face",
    ),
    light=dict(colour="red, orange, yellow-green", count=18),
    material="see-through plastic bars in the face (est)",
    colour="#4a4a48",
    finish="satin; unlit dull grey",
    refs=[
        ("TOP", "every bar"),
        ("HERO", "all bars lit"),
        ("R_FADERS", "lit on a real unit"),
        ("R_SHOP1", "unlit on a real unit: grey in dark slits"),
        ("M93", "name"),
    ],
    detail=[
        "Two columns, left channel 1, right channel 2, nine bars each: 12 red; 9, 6, 3, 0 orange; -3, -6, -15, -24 yellow-green.",
        "No window: each bar sits in a slit of its own in the matt face.",
    ],
    build=["Eighteen small rounded bars, level with the face."],
    unknown=["whether the slits are open or filled"],
)


# ---- small wells with a light: PAIRING and power
def dumb(id, name, body, cuts, dims, refs, colour, **kw):
    P.part(
        id,
        name,
        "ring",
        dims.pop("size"),
        dims=dims,
        look=dict(type="bezel"),
        profile=solids(*body, *cuts, src="TOP+HERO", tol=0.3, base="height 0 = the face round it"),
        material=kw.pop("material"),
        colour=colour,
        finish="smooth slopes that catch the light",
        refs=refs,
        build=["Outline of both fields joined by the channel, sloping sides, flat floor."],
        unknown=["depth"],
        **kw,
    )


# pairing: round field of 10.8 round the key, channel to the left; middle of the piece = middle of the bounding box
PX0, PX1, PY = 240.3, 265.4, 142.98
PCX = (PX0 + PX1) / 2
dumb(
    "pairing_well",
    "Sunk field of PAIRING with a channel to its light",
    [
        dict(cyl=[10.76, 2.0], at=[round(260.0 - PCX, 2), 0, -2.0]),
        dict(box=[19.0, 3.76, 2.0], r=1.88, at=[round(PX0 + 9.5 - PCX, 2), 0, -2.0]),
    ],
    [
        dict(rz=[[0, -1.3], [4.1, -1.3], [5.36, 0], [5.36, 1], [0, 1]], at=[round(260.0 - PCX, 2), 0, 0], cut=True),
        dict(inset=[[0.9, -1.0], [0, 0], [0, 1]], w=18.96, d=3.72, r=1.86, at=[round(PX0 + 9.5 - PCX, 2), 0, 0], cut=True),
    ],
    dict(
        size=dict(w=top_(25.1, None, 0.3), d=top_(10.8, "round field", 0.2), h=est(2.0, "thickness of the modelled piece", 0.8)),
        opening_w=top_(25.1, None, 0.3),
        opening_d=top_(3.8, "channel; the round field is cut by the key", 0.3),
        opening_corner_r=top_(1.9, None, 0.2),
        round_field_dia=top_(10.8, None, 0.2),
        depth=est(1.3, "light and shade on the hero picture and a real photo", 0.6),
    ),
    [("TOP", "outline"), ("HERO", "at an angle"), ("R_PHONES", "close up on a real unit"), ("R_SHOP1", "on a real unit")],
    "#242425",
    material="ABS plastic, part of the upper shell",
    detail=["Not a piece of its own: a sunk field of the top face shaped like a magnifying glass lying down."],
)
P.part(
    "key_pairing",
    "PAIRING key",
    "button",
    dict(
        dia=top_(6.9, None, 0.2),
        h=est(0.0, "counted from its own seat: the summit lies 0.65 below the face, bright spot in three solved pictures", 0.4),
    ),
    dims=dict(opening_dia=top_(10.76, "round field"), gap=top_(0.5, None, 0.2)),
    look=dict(type="button", style="rubber", shape="round"),
    profile=solids(
        dict(rz=[[0, -3], [3.45, -3], [3.45, -0.75], [3.2, -0.4], [2.2, -0.1], [0, 0.1]]),
        src="TOP+HERO",
        tol=0.4,
        base="height 0 = 0.65 below the top face",
    ),
    material="ABS plastic (est)",
    colour="#171718",
    finish="satin black dome",
    motion=TACT,
    refs=[("TOP", "plan"), ("HERO", "dome in its field"), ("R_PHONES", "close up on a real unit"), ("M98", "name")],
    detail=["Small dome that does not stand out, so that it is not pressed by mistake."],
    build=["Turn the outline."],
    unknown=[],
)


def bar_led(id, name, w, d, colour, refs, where, **kw):
    P.part(
        id,
        name,
        "led",
        dict(
            w=top_(w, None, 0.2),
            d=top_(d, None, 0.15),
            h=est(0.4, "thickness of the modelled bar; its lit face lies 0.8 to 0.9 below the face (three solved pictures)", 0.3),
        ),
        look=dict(type="led", style="bar", light=colour),
        profile=solids(
            dict(box=[w, d, 0.4], r=round(d / 2 - 0.05, 2), colour=colour, glow=1.0), src="TOP", base="floor of the channel"
        ),
        material="see-through plastic (est)",
        colour=colour,
        finish="satin",
        light=dict(colour=colour, where=where),
        refs=refs,
        detail=["Off: milky grey."],
        build=["Flat bar with round ends."],
        **kw,
    )


bar_led(
    "led_pairing",
    "Light of PAIRING",
    7.2,
    1.45,
    TEAL,
    [("TOP", "plan"), ("R_PHONES", "lit on a real unit"), ("R_SHOP1", "lit on a real unit")],
    "whole bar, green to turquoise",
)
bar_led(
    "led_power",
    "Light of the power key",
    7.2,
    1.45,
    RED,
    [("TOP", "plan"), ("HERO", "lit"), ("R_REAR", "unlit on a real unit")],
    "whole bar, orange red when standing by, other colours unknown",
)
WX0, WX1, WY = 587.3, 621.3, 36.75
WCX = (WX0 + WX1) / 2
dumb(
    "power_well",
    "Sunk field of the power key with a channel to its light",
    [
        dict(box=[18.9, 19.0, 2.2], r=3.5, at=[round(611.85 - WCX, 2), 0, -2.2]),
        dict(box=[20, 5.5, 2.2], r=2.7, at=[round(WX0 + 10 - WCX, 2), 0, -2.2]),
    ],
    [
        dict(inset=[[1.6, -1.6], [0.25, 0], [0.25, 1]], w=18.9, d=19.0, r=3.5, at=[round(611.85 - WCX, 2), 0, 0], cut=True),
        dict(inset=[[1.3, -1.2], [0.25, 0], [0.25, 1]], w=20, d=5.5, r=2.7, at=[round(WX0 + 10 - WCX, 2), 0, 0], cut=True),
    ],
    dict(
        size=dict(
            w=top_(34.0, None, 0.3), d=top_(19.0, "field of the key", 0.2), h=est(2.2, "thickness of the modelled piece", 0.8)
        ),
        opening_w=top_(34.0),
        opening_d=top_(5.5, "channel; the square field is cut by the key"),
        opening_corner_r=top_(2.7, None, 0.2),
        key_field_w=top_(18.9),
        key_field_d=top_(19.0),
        key_field_corner_r=top_(3.5, None, 0.3),
        bright_rim_w=photo(0.25, "HERO", "thin bright rim round the field", 0.15),
        depth=est(1.6, "light and shade on the hero picture", 0.7),
    ),
    [("TOP", "outline"), ("HERO", "bright rim and slopes"), ("R_REAR", "on a real unit"), ("R_END", "on a real unit")],
    "#131314",
    material="ABS plastic set into the gloss plate (est)",
    detail=["A thin bright rim runs round it."],
)
P.part(
    "key_power",
    "Power key",
    "button",
    dict(
        w=top_(13.7),
        d=top_(13.7),
        h=photo(0.06, "HERO+FRONTANGLE+HIGH", "its sign lies level with the plate in three solved pictures: z 55.85", 0.2),
        corner_r=top_(2.0, None, 0.3),
    ),
    dims=dict(opening_w=top_(18.9), opening_d=top_(19.0), opening_corner_r=top_(3.5, None, 0.3)),
    look=dict(type="button", style="rubber"),
    profile=solids(
        dict(inset=[[0, -4], [0, -0.7], [0.25, -0.25], [0.8, 0]], w=13.7, d=13.7, r=2.0),
        src="TOP+HERO",
        tol=0.4,
        base="height 0 = surface of the gloss plate",
    ),
    material="ABS plastic (est)",
    colour="#121213",
    finish="satin black, white sign",
    motion=TACT,
    refs=[("TOP", "plan and sign"), ("HERO", "at an angle"), ("R_REAR", "on a real unit"), ("M19", "no. 7")],
    detail=["White power sign of 5 mm."],
    build=["Rounded box with a soft edge.", "Print the sign."],
    unknown=[],
)

# ==== sockets =============================================================================================================
DEPTH = lambda v, tol=2.0: est(v, "usual depth of such a socket; straight views show no depth", tol)


def socket(id, name, size, dims, q, refs, style, base="the face of the socket panel; minus = into the panel", **kw):
    P.part(
        id,
        name,
        "socket",
        size,
        dims=dims,
        profile=solids(*q, src=kw.pop("src", "REAR"), tol=0.4, base=base),
        look=dict(type="socket", style=style),
        refs=refs,
        **kw,
    )


RIO = ("R_REARIO", "on a real unit")
socket(
    "xlr_out",
    "XLR plug socket (MASTER 1)",
    dict(dia=rear(23.9, "round flange"), h=est(0.3, "about level with the panel", 0.4)),
    dict(
        opening_dia=rear(18.0, "round hollow", 0.3),
        pin_pitch_r=rear(3.8, "each pin from the middle"),
        pin_dia=rear(2.2, None, 0.3),
        latch_w=rear(8.6, "shallow notch above"),
        ear_screws=[[rear(-9.9), rear(-9.8)], [rear(9.95), rear(10.0)]],
        depth=DEPTH(14.0),
    ),
    [
        dict(rz=[[9.0, -14], [11.9, -14], [11.9, -0.1], [11.6, 0.3], [9.6, 0.3], [9.0, -0.4], [9.0, -14]], colour="#2b2b2c"),
        dict(cyl=[18.2, 1.0], at=[0, 0, -14.5], colour="#050506"),
        *[dict(cyl=[7.0, 1.2], at=[x, y, -1.6], colour="#1e1e1f") for x, y in ((-9.9, -9.8), (9.95, 10.0))],
        *[
            dict(rz=[[0, 0], [1.15, 0], [1.15, 9.0], [0.7, 9.6], [0, 9.8]], at=[x, y, -13.6], colour="#e6bd62", metal=True)
            for x, y in ((-3.75, 0), (3.75, 0), (0, 3.8))
        ],
    ],
    [("REAR", "ring, hollow and pins"), RIO, ("M21", "name")],
    "xlr_male",
    standard="xlr_male_pcb_neutrik_a",
    material="plastic, gold pins",
    colour="#2b2b2c",
    finish="satin black ring, dark inside",
    detail=["Two of them: R at the left, L at the right as seen from behind.", "Two ears for the screws lie behind the panel."],
    build=[
        "Ring about level with the panel, hollow inside.",
        "Three pins: left, right and below.",
        "Two ears with screws, upper left and lower right as seen from behind.",
    ],
    unknown=["depth"],
)


def rca(id, col, word):
    socket(
        id,
        f"RCA socket, {word}",
        dict(
            dia=rear(12.6, "flange at the foot of the barrel", 0.4),
            protrude=top_(4.0, "the barrels show behind the rear wall in the top view", 0.15),
        ),
        dict(barrel_dia=rear(8.2, "metal barrel"), insulator_dia=rear(6.5, "coloured ring"), hole_dia=rear(3.0, None, 0.2)),
        [
            dict(rz=[[1.5, 1.0], [3.27, 1.0], [3.27, 3.9], [2.9, 4.0], [1.7, 3.6], [1.5, 3.2], [1.5, 1.0]], colour=col),
            dict(
                rz=[
                    [0, -5],
                    [6.3, -5],
                    [6.3, -1.5],
                    [5.6, -1.1],
                    [4.3, -0.9],
                    [4.1, 3.7],
                    [3.8, 4.0],
                    [3.3, 4.0],
                    [3.3, 2.6],
                    [0, 2.6],
                ],
                colour="#d9cfa8",
                metal=True,
            ),
            dict(cyl=[3.0, 0.1], at=[0, 0, 2.55], colour="#040404"),
        ],
        [("REAR", "barrel and coloured ring"), ("TOP", "how far it stands out"), RIO, ("M21", "name")],
        "rca_" + word,
        standard="rca_jack_pcb_stacked_pair_rcj22",
        material="metal barrel, coloured plastic",
        colour="#d9cfa8",
        finish="bright metal, pale gold in the render, silver on the real unit",
        detail=["White (L) above, red (R) below, 14.0 apart."],
        build=["Barrel on a flange, coloured ring with a hole."],
        unknown=["depth"],
    )


rca("rca_white", "#f5f4ec", "white")
rca("rca_red", "#e01a1a", "red")
socket(
    "mic_jack",
    "6.35 mm TRS jack (MIC)",
    dict(dia=rear(13.2, "light outer ring"), protrude=top_(2.65, "shows behind the rear wall in the top view", 0.15)),
    dict(nut_dia=rear(12.0, "black ring", 0.2), bush_dia=rear(9.3, "gold ring", 0.2), hole_dia=rear(6.3), depth=DEPTH(12.0)),
    [
        dict(
            rz=[[3.2, -12], [6.6, -12], [6.6, 0.1], [6.1, 0.5], [6.0, 2.3], [5.7, 2.65], [4.7, 2.65], [3.2, 1.6], [3.2, -12]],
            colour="#1c1c1d",
        ),
        dict(
            rz=[[3.2, -8], [4.7, -8], [4.7, 2.55], [4.4, 2.65], [3.5, 1.9], [3.2, 1.0], [3.2, -8]], colour="#c9a550", metal=True
        ),
        dict(cyl=[6.6, 0.5], at=[0, 0, -12.2], colour="#030303"),
    ],
    [("REAR", "rings"), ("TOP", "how far it stands out"), RIO, ("M21", "name")],
    "jack_6_35",
    standard="jack_6_35_thread_rean_nrj6hf",
    material="plastic, metal bush",
    colour="#1c1c1d",
    finish="black ring, bright bush",
    build=["Black collar, bright bush, dark hole."],
    unknown=["depth"],
)
socket(
    "usb_c",
    "USB type C socket with a light frame",
    dict(w=rear(12.86, "light frame"), hgt=rear(7.07, "light frame"), h=est(0.1, "about level with the panel", 0.3)),
    dict(
        shell_w=rear(9.3, "metal shell"),
        shell_h=rear(3.3, "metal shell"),
        frame_r=rear(3.6, "round ends", 0.2),
        tongue_w=rear(6.9, None, 0.3),
        depth=DEPTH(6.5),
    ),
    [
        dict(inset=[[0, -2.5], [0, -0.1], [0.2, 0.1]], w=12.86, d=7.07, r=3.52, colour="#d8d5cf"),
        dict(box=[9.5, 3.5, 12], r=1.74, at=[0, 0, -7], cut=True),
        dict(box=[9.3, 3.3, 6.5], r=1.64, at=[0, 0, -6.6], colour="#a9a9a9", metal=True),
        dict(box=[8.6, 2.6, 8], r=1.29, at=[0, 0, -5.8], cut=True),
        dict(box=[6.9, 0.75, 5.2], at=[0, 0, -5.9], colour="#101010"),
    ],
    [("REAR", "frame, shell and tongue"), ("R_REAR3", "on a real unit"), ("R_REAR2", "on a real unit"), ("M21", "names")],
    "usb_c",
    standard="usb_c_receptacle",
    material="metal shell in a light plastic frame",
    colour="#d8d5cf",
    finish="satin warm white frame, bright shell",
    detail=["Three of them, all alike: stick, computer or phone, power."],
    build=["Oval frame, oval hole, metal shell with a dark tongue."],
    unknown=["depth"],
)
socket(
    "lock_slot",
    "Lock slot",
    dict(w=rear(3.0), hgt=rear(6.9, "z 25.8 to 32.7"), h=est(0.0, "a plain hole in the panel", 0.2)),
    dict(depth=DEPTH(6.0)),
    [dict(box=[3.4, 7.3, 0.3], at=[0, 0, -3.0], colour="#030303")],
    [("REAR", "upright slot"), ("R_REAR2", "on a real unit"), ("M21", "name")],
    "kensington",
    standard="kensington_slot",
    material="hole in the panel",
    colour="#030303",
    finish="dark",
    detail=["A small padlock sign is sunk into the panel below it."],
    build=["Upright rectangular hole, dark inside."],
)
socket(
    "phones_jack",
    "3.5 mm headphone jack",
    dict(dia=front(6.6, "black ring"), protrude=top_(0.23, "stands in front of the front wall in the top view", 0.1)),
    dict(hole_dia=front(3.4), depth=DEPTH(10.0)),
    [
        dict(rz=[[1.75, -10], [3.3, -10], [3.3, 0.1], [3.15, 0.23], [2.6, 0.23], [1.75, -0.5], [1.75, -10]], colour="#0c0c0d"),
        dict(cyl=[3.6, 0.5], at=[0, 0, -10.2], colour="#030303"),
    ],
    [("FRONT", "ring and hole"), ("TOP", "how far it stands out"), ("HERO", "front wall"), ("M20", "name")],
    "jack_3_5",
    base="the front wall",
    src="FRONT",
    standard="jack_3_5_plain_samesky_sj1_353",
    material="plastic",
    colour="#0c0c0d",
    finish="satin black",
    detail=["A headphone sign is raised on the wall above it, in the colour of the case."],
    build=["Black sleeve with a bevel, dark hole."],
    unknown=["depth"],
)
for i, x in (("r", XLRS[0]), ("l", XLRS[1])):
    P.put(
        "xlr_out",
        f"rear.master1_{i}",
        rat(x, 29.6),
        "rear",
        f"MASTER 1 out, {i.upper()}",
        face="rear",
        label="MASTER 1",
        sublabel=i.upper(),
        manual_ref="MASTER 1",
    )
P.put(
    "rca_white",
    "rear.master2_l",
    rat(101.6, 37.6),
    "rear",
    "MASTER 2 out, L",
    face="rear",
    label="MASTER 2",
    sublabel="L",
    manual_ref="MASTER 2",
)
P.put(
    "rca_red",
    "rear.master2_r",
    rat(101.6, 23.6),
    "rear",
    "MASTER 2 out, R",
    face="rear",
    label="MASTER 2",
    sublabel="R",
    manual_ref="MASTER 2",
)
P.put(
    "mic_jack",
    "rear.mic",
    rat(75.0, 23.75),
    "rear",
    "Microphone in",
    face="rear",
    label="MIC",
    sublabel="BALANCED",
    manual_ref="MIC",
)
for i, x, n, l in (
    ("usb_power", 46.92, "Power in, USB type C", None),
    ("usb_storage", 531.46, "USB stick", "5 V⎓1.5 A"),
    ("usb_host", 491.46, "Computer or phone", None),
):
    P.put(
        "usb_c",
        f"rear.{i}",
        rat(x, 18.65),
        "rear",
        n,
        face="rear",
        **({"label": l, "sublabel": "(Output)"} if l else {}),
        manual_ref=n,
    )
P.put("lock_slot", "rear.lock", rat(596.9, 29.25), "rear", "Security slot", face="rear", manual_ref="Kensington security slot")
P.put(
    "phones_jack", "front.phones", (front(253.0), front(35.4)), "front", "Headphones, 3.5 mm", face="front", manual_ref="PHONES"
)

# ==== both decks ==========================================================================================================
DX = round(T["padholeR0"].x - T["padholeL0"].x, 2)
JX, JY = 115.45, 188.08
BLACKP = "#050506"
for s, q, sd in (("deck_left", 0.0, "L"), ("deck_right", float(DX), "R")):
    A = lambda x, y, how="middle, plan", tol=0.12: at(round(x + q, 2), y, how, tol)
    G = lambda x: round(x + q, 2)
    B = lambda x0, y0, x1, y1: [G(x0), y0, G(x1), y1]
    for k in range(8):
        P.put(
            "key_pad",
            f"{s}.pad{k + 1}",
            T[f"padhole{sd}{k}"] if (sd, k) != ("R", 5) else A(153.89, 89.55),
            s,
            f'Hot cue {"ABCDEFGH"[k]}',
            group_label="HOT CUE",
            light=ORANGE,
            photo_color=KEYB,
            manual_ref="HOT CUE",
        )
    P.put(
        "knob_loop",
        f"{s}.beat_loop",
        A(25.67, 129.6),
        s,
        "Beat loop: turn to choose, press to start",
        label="BEAT LOOP",
        sublabel="RELOOP",
        manual_ref="BEAT LOOP",
    )
    P.put("key_shift", f"{s}.shift", A(25.64, 201.29), s, "Shift", cap_text="SHIFT", manual_ref="SHIFT")
    for i, y in (("cue", 232.30), ("play", 272.32)):
        P.place("well_transport", f"{s}.{i}_well", *A(25.63, y), H, parent="body.face")
    P.put("key_cue", f"{s}.cue", A(25.63, 232.30), s, "Cue", cap_text="CUE", light=ORANGE, manual_ref="CUE")
    P.put("key_play", f"{s}.play", A(25.63, 272.32), s, "Play and pause", light=GREEN, manual_ref="PLAY/PAUSE")
    P.place("jog_well", f"{s}.jog_well", *A(JX, JY), H, parent="body.face")
    P.put("jog_wheel", f"{s}.jog", A(JX, JY), s, "Jog wheel", manual_ref="Jog wheel")
    P.place("jog_top", f"{s}.jog_top", *A(JX, JY), H + 13.2, parent=f"{s}.jog")
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        A(207.25, 247.6),
        s,
        "Tempo slider",
        slot=dict(x=G(207.25), y0=214.1, y1=281.1, w=3.38),
        manual_ref="TEMPO slider",
    )
    # prints
    for t, b in (("HOT CUE", (108.1, 77.0, 123.2, 79.3)), ("BEAT LOOP", (16.9, 112.2, 34.6, 114.6))):
        P.text(t, B(*b), "TOP", color=WHT)
    for t, b, o in (
        ("DELETE", (110.4, 101.0, 121.1, 102.8), (108.7, 100.0, 122.8, 103.8)),
        ("RELOOP", (19.7, 144.5, 31.9, 146.4), (18.0, 143.5, 33.6, 147.4)),
    ):
        P.text(t, B(*b), "TOP", color=GREY)
        P.print("printed_frame", B(*o), "TOP", line_mm=0.3, corner_r=1.9, color=GREY)
    P.text("SHIFT", B(20.6, 200.3, 30.7, 202.3), "TOP", color="#c9c9c9", on=f"{s}.shift")
    P.print("printed_frame", B(18.65, 198.17, 32.85, 204.5), "TOP", line_mm=0.35, corner_r=3.1, color="#c9c9c9", on=f"{s}.shift")
    P.text("CUE", B(21.5, 230.9, 30.0, 234.0), "TOP", color=ORANGE, on=f"{s}.cue")
    P.print("printed_frame", B(23.2, 237.2, 28.6, 240.3), "TOP", line_mm=0.25, corner_r=1.5, color=GREY, on=f"{s}.cue")
    P.print(
        "printed_icon",
        B(24.6, 238.0, 27.2, 239.5),
        "TOP",
        icon="back to start: upright stroke and a triangle that points left",
        outlines=[
            [[G(24.6), 238.0], [G(24.95), 238.0], [G(24.95), 239.5], [G(24.6), 239.5]],
            [[G(25.0), 238.75], [G(27.2), 238.0], [G(27.2), 239.5]],
        ],
        color=GREY,
        on=f"{s}.cue",
    )
    P.print(
        "printed_icon",
        B(20.5, 270.7, 31.0, 274.0),
        "TOP",
        icon="play, slanted stroke, pause",
        outlines=[
            [[G(20.5), 270.7], [G(24.6), 272.35], [G(20.5), 274.0]],
            [[G(24.7), 274.0], [G(26.3), 270.7], [G(26.9), 270.7], [G(25.3), 274.0]],
            [[G(27.4), 270.7], [G(28.7), 270.7], [G(28.7), 274.0], [G(27.4), 274.0]],
            [[G(29.6), 270.7], [G(30.9), 270.7], [G(30.9), 274.0], [G(29.6), 274.0]],
        ],
        color=GREEN,
        on=f"{s}.play",
    )
    for k, (u, v) in enumerate(
        ((18.85, 21.2), (18.55, 20.8), (18.75, 21.0), (18.55, 21.0), (18.6, 20.55), (18.5, 20.3), (18.7, 21.15), (18.65, 20.9))
    ):
        P.text("ABCDEFGH"[k], B(u + 25.647 * k, 86.6, v + 25.647 * k, 89.0), "TOP", color=ORANGE, on=f"{s}.pad{k + 1}")
    ty = (217.6, 227.7, 237.6, 247.6, 257.7, 267.6, 277.6)
    P.print(
        "printed_lines",
        B(197.6, 217.3, 217.1, 277.9),
        "TOP",
        points=[[G(a), y, G(b), y] for y in ty[1:3] + ty[4:6] for a, b in ((197.6, 205.5), (209.1, 217.1))],
        line_mm=0.35,
        color=WHT,
        what="scale of the tempo slider",
    )
    P.print(
        "printed_lines",
        B(197.6, 217.3, 217.1, 277.9),
        "TOP",
        points=[[G(a), y, G(b), y] for y in (ty[0], ty[6]) for a, b in ((197.6, 205.5), (209.1, 217.1))]
        + [[G(a), 247.6, G(b), 247.6] for a, b in ((197.6, 199.3), (215.4, 217.1))],
        line_mm=0.6,
        color=WHT,
        what="strong lines of the tempo slider; the short middle marks show beside the cap",
    )
    P.print("printed_line", B(189.9, 217.35, 192.4, 217.85), "TOP", color=WHT, what="minus sign")
    P.text("0", B(190.1, 246.3, 192.0, 248.9), "TOP", color=WHT)
    P.print(
        "printed_lines",
        B(189.8, 276.3, 192.4, 278.9),
        "TOP",
        points=[[G(189.8), 277.6, G(192.4), 277.6], [G(191.1), 276.3, G(191.1), 278.9]],
        line_mm=0.5,
        color=WHT,
        what="plus sign",
    )
    P.print(
        "printed_frame",
        B(207.05 - 12, 205.9, 207.05 + 12, 288.9),
        "TOP",
        line_mm=0.5,
        corner_r=3.0,
        color=BLACKP,
        what="engraved line round the tempo slider, about 0.4 deep",
        note="engraved, not printed",
    )

# ==== mixer ===============================================================================================================
MX = "mixer"
ARC = lambda x, y, r=10.0, w=0.6, a=((-149, 149),), **k: P.print(
    "printed_arc",
    [x - r, y - r, x + r, y + r],
    "TOP",
    centre=[x, y],
    r_outer=r + w / 2,
    arcs=[dict(a0=p, a1=q, w0=w, w1=w) for p, q in a],
    color=WHT,
    **k,
)


def TICK(x, y, marks=((-150, 0.45), (0, 0.45), (150, 0.45)), r0=8.7, r1=10.7):
    P.print(
        "printed_ticks",
        [x - r1, y - r1, x + r1, y + r1],
        "TOP",
        centre=[x, y],
        r0=r0,
        r1=r1,
        marks=[list(m) for m in marks],
        color=WHT,
    )


for c, x in ((1, 296.48), (2, 341.47)):
    for i, y, t in (("hi", 89.56, "HI"), ("mid", 116.26, "MID"), ("low", 142.96, "LOW")):
        P.put(
            "knob_eq",
            f"mixer.{i}_{c}",
            at(x, y),
            MX,
            f"{t}, channel {c}",
            label=t,
            scale=dict(dots=3, r_mm=9.7),
            manual_ref="HI, MID, LOW",
        )
        TICK(x, y)
    P.put(
        "knob_color",
        f"mixer.color_{c}",
        at(x, 171.08),
        MX,
        f"Colour effect amount, channel {c}",
        label="COLOR",
        scale=dict(r_mm=9.4),
        manual_ref="COLOR",
    )
    P.print(
        "printed_arc",
        [x - 10, 161, x + 10, 181],
        "TOP",
        centre=[x, 171.08],
        r_outer=9.8,
        arcs=[dict(a0=-150, a1=-3, w0=1.3, w1=0.6), dict(a0=3, a1=150, w0=0.6, w1=1.3)],
        color=WHT,
        what="two horns that grow from the rear middle to both ends",
    )
    for t, b in (("HI", (75.0, 77.1)), ("MID", (101.8, 104.0)), ("LOW", (128.4, 130.6)), ("COLOR", (156.7, 159.2))):
        hw = {"HI": 1.45, "MID": 3.05, "LOW": 3.6, "COLOR": 5.6}[t]
        P.text(t, [x - hw, b[0], x + hw, b[1]], "TOP", color=WHT)
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        at(x, 224.6),
        MX,
        f"Channel fader {c}",
        label=str(c),
        slot=dict(x=x, y0=199.0, y1=250.2, w=3.0),
        manual_ref="channel fader",
    )
    P.text(str(c), [x - (1.2 if c == 1 else 1.9), 188.0, x + (1.0 if c == 1 else 1.9), 193.3], "TOP", color=WHT)
    ys = [202.6 + 4.4 * k for k in range(11)]
    P.print(
        "printed_lines",
        [x - 13.3, 202, x + 13.3, 247],
        "TOP",
        points=[
            [round(x + a, 2), round(y, 2), round(x + b, 2), round(y, 2)]
            for y in ys[1:-1]
            for a, b in ((-13.2, -9.6), (9.7, 13.3))
        ],
        line_mm=0.35,
        color=WHT,
        what="scale of the channel fader",
    )
    P.print(
        "printed_lines",
        [x - 13.3, 202, x + 13.3, 247],
        "TOP",
        points=[[round(x + a, 2), y, round(x + b, 2), y] for y in (202.6, 246.6) for a, b in ((-13.3, -9.6), (9.7, 13.3))],
        line_mm=0.65,
        color=WHT,
        what="strong end lines of the channel fader",
    )
for c, x in ((1, 252.98), (2, 384.99)):
    P.put(
        "knob_trim",
        f"mixer.trim_{c}",
        at(x, 89.56),
        MX,
        f"Trim, channel {c}",
        label="TRIM",
        scale=dict(r_mm=10.0),
        manual_ref="TRIM",
    )
    ARC(x, 89.56, 10.0)
    P.text("TRIM", [x - 4.1, 74.3, x + 4.2, 76.8], "TOP", color=WHT)
for a, b in ((269.2, 284.2), (353.9, 368.9)):
    P.print("printed_line", [a, 89.4, b, 89.75], "TOP", color=GREY, what="line that ties TRIM to the EQ knobs")
P.put(
    "level_meter",
    "mixer.level_meter",
    at(319.05, 116.2),
    MX,
    "Level of channels 1 and 2",
    leds=dict(y0=LEDY, count=9, pitch=LEDP, w=1.25, d=4.5, shape="rect", colors=LEDC, columns=list(LEDX)),
    manual_ref="channel level indicator",
)
for i, t in enumerate(("12", "9", "6", "3", "0", "-3", "-6", "-15", "-24")):
    hw = 0.72 * len(t.replace("-", "")) + (0.45 if "-" in t else 0)
    P.text(t, [319.05 - hw, LEDY + LEDP * i - 0.85, 319.05 + hw, LEDY + LEDP * i + 0.85], "TOP", color=GREY)
# headphones
P.place("pairing_well", "mixer.pairing_well", top_(PCX), top_(PY), H, parent="body.face")
P.put(
    "key_pairing",
    "mixer.pairing",
    at(260.0, PY),
    MX,
    "Pair wireless headphones: hold",
    h_seat=-0.65,
    label="PAIRING",
    group_label="HEADPHONES",
    manual_ref="PAIRING",
)
P.put(
    "led_pairing",
    "mixer.pairing_light",
    at(246.0, PY),
    MX,
    "Light of the wireless headphones",
    h_seat=-1.3,
    light=TEAL,
    manual_ref="PAIRING indicator",
)
P.put(
    "key_cue_master",
    "mixer.cue_master",
    at(252.96, 163.98),
    MX,
    "Headphones cue, master",
    cap_text="MASTER",
    label="CUE",
    group_label="HEADPHONES",
    light=ORANGE,
    manual_ref="CUE",
)
for i, x in ((1, 245.68), (2, 260.21)):
    P.put(
        "key_cue_ch",
        f"mixer.cue_{i}",
        at(x, 184.68),
        MX,
        f"Headphones cue, channel {i}",
        cap_text=str(i),
        label="CUE",
        group_label="HEADPHONES",
        light=ORANGE,
        manual_ref="CUE",
    )
P.put(
    "knob_low",
    "mixer.phones_mix",
    at(252.94, 212.48),
    MX,
    "Headphones mix: cue to master",
    label="MIX",
    sublabel="CUE MASTER",
    group_label="HEADPHONES",
    scale=dict(dots=3, r_mm=9.7),
    manual_ref="MIX",
)
TICK(252.94, 212.48)
P.put(
    "knob_low",
    "mixer.phones_level",
    at(252.94, 246.5),
    MX,
    "Headphones level",
    label="LEVEL",
    group_label="HEADPHONES",
    scale=dict(r_mm=10.0),
    manual_ref="LEVEL",
)
ARC(252.94, 246.5)
for t, b, c in (
    ("HEADPHONES", (238.7, 117.0, 267.4, 120.0), WHT),
    ("PAIRING", (254.6, 132.0, 268.0, 134.6), WHT),
    ("CUE", (249.4, 173.2, 256.4, 175.7), WHT),
    ("MIX", (249.9, 197.3, 256.0, 199.6), WHT),
    ("CUE", (241.8, 222.7, 247.7, 224.8), WHT),
    ("MASTER", (257.7, 222.7, 269.4, 224.8), WHT),
    ("LEVEL", (247.7, 231.1, 258.1, 233.6), WHT),
):
    P.text(t, list(b), "TOP", color=c)
P.print("printed_line", [251.2, 133.05, 253.7, 133.55], "TOP", color=WHT, what="dash before PAIRING: hold the key")
P.brand([243.0, 130.2, 248.3, 136.3], "TOP", "sign of the maker's wireless headphone link")
P.text("MASTER", [247.0, 162.9, 258.9, 165.1], "TOP", color=ORANGE, on="mixer.cue_master")
for i, x, w in ((1, 245.5, 1.1), (2, 260.21, 1.6)):
    P.text(str(i), [x - w / 2 - 0.2, 183.45, x + w / 2 + 0.2, 185.95], "TOP", color=ORANGE, on=f"mixer.cue_{i}")
# beat fx
for i, x, t, u in (("minus", 377.72, "arrow_left", "AUTO"), ("plus", 392.22, "arrow_right", "TAP")):
    P.put(
        "key_beat",
        f"mixer.beat_{i}",
        at(x, 142.96),
        MX,
        "Beat fraction " + ("down, automatic tempo with shift" if i == "minus" else "up, tap tempo with shift"),
        cap_icon=t,
        label="BEAT",
        sublabel=u,
        group_label="BEAT FX",
        manual_ref="BEAT",
    )
    s_ = -1 if i == "minus" else 1
    P.print(
        "printed_icon",
        [x - 1.4, 141.8, x + 1.4, 144.1],
        "TOP",
        icon="triangle",
        outline=[[round(x + 1.4 * s_, 2), 142.95], [round(x - 1.4 * s_, 2), 141.8], [round(x - 1.4 * s_, 2), 144.1]],
        color=WHT,
        on=f"mixer.beat_{i}",
    )
for i, y, k, n, l, u in (
    ("fx_type", 168.78, 0, "Beat effect: echo, reverb, flanger", "REVERB", "ECHO FLANGER"),
    ("fx_channel", 186.78, 0, "Beat effect channel: 1, 2, master", "MASTER", "1 2"),
):
    P.place("switch_well", f"mixer.{i}_well", *at(385.0, y), H, parent="body.face")
    P.put(
        "slide_switch", f"mixer.{i}", at(385.0, y), MX, n, positions=3, label=l, sublabel=u, group_label="BEAT FX", manual_ref=n
    )
P.put(
    "knob_eq",
    "mixer.fx_depth",
    at(384.94, 212.48),
    MX,
    "Beat effect level and depth",
    label="LEVEL/DEPTH",
    group_label="BEAT FX",
    scale=dict(r_mm=10.0),
    manual_ref="LEVEL/DEPTH",
)
ARC(384.94, 212.48, a=((-149, -4), (4, 149)))
P.place("well_fx", "mixer.fx_well", *at(384.95, 246.55), H, parent="body.face")
P.put(
    "key_fx",
    "mixer.fx_on",
    at(384.95, 246.55),
    MX,
    "Beat effect on or off",
    label="ON/OFF",
    group_label="BEAT FX",
    light=BLUE,
    manual_ref="ON/OFF",
)
for t, b, c in (
    ("BEAT FX", (376.7, 117.0, 393.8, 120.0), WHT),
    ("BEAT", (380.7, 134.0, 389.3, 136.3), WHT),
    ("AUTO", (373.9, 149.1, 381.7, 151.1), GREY),
    ("TAP", (389.4, 149.1, 395.2, 151.1), GREY),
    ("REVERB", (379.4, 157.3, 390.7, 159.3), WHT),
    ("ECHO", (375.0, 160.9, 382.9, 163.0), WHT),
    ("FLANGER", (387.6, 160.9, 400.8, 163.0), WHT),
    ("MASTER", (379.2, 175.3, 390.8, 177.2), WHT),
    ("1", (381.5, 179.0, 382.4, 181.0), WHT),
    ("2", (387.2, 179.0, 388.8, 181.0), WHT),
    ("LEVEL/DEPTH", (373.8, 197.2, 396.9, 199.6), WHT),
    ("ON/OFF", (378.6, 233.3, 391.5, 235.8), WHT),
    ("XDJ-AN", (375.7, 278.2, 394.6, 281.9), "#9a9a9a"),
):
    P.text(t, list(b), "TOP", color=c)
for b in ((372.0, 148.3, 383.5, 152.0), (386.6, 148.3, 398.0, 152.0)):
    P.print("printed_frame", list(b), "TOP", line_mm=0.3, corner_r=1.8, color=GREY)
P.print(
    "printed_dots",
    [381.5, 163.6, 388.5, 182.6],
    "TOP",
    points=[[x, y] for y in (164.1, 182.1) for x in (382.0, 388.0)],
    dot_mm=1.0,
    color=WHT,
    what="outer places of both switches",
)
P.print(
    "printed_lines",
    [384.5, 159.8, 385.5, 182.7],
    "TOP",
    points=[[385.0, 160.0, 385.0, 164.5], [385.0, 178.0, 385.0, 182.5]],
    line_mm=0.35,
    color=WHT,
    what="middle place of both switches",
)
P.print(
    "printed_line",
    [382.9, 142.8, 387.1, 143.1],
    "TOP",
    color=BLACKP,
    what="engraved short line between both BEAT keys",
    note="engraved, not printed",
)
# crossfader
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    at(318.95, 280.1),
    MX,
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=280.1, x0=294.45, x1=343.45, w=3.0),
    manual_ref="crossfader",
)
P.print(
    "printed_lines",
    [298.7, 266.7, 339.3, 293.4],
    "TOP",
    points=[[x, a, x, b] for x in (299.0, 319.0, 339.0) for a, b in ((266.7, 270.2), (290.0, 293.4))],
    line_mm=0.6,
    color=WHT,
    what="marks of the crossfader",
)
# engraved lines
ENG = dict(color=BLACKP, line_mm=0.5, note="engraved, not printed: about 0.5 wide and 0.4 deep")
for x in (230.0, 407.7):
    P.print(
        "printed_line",
        [x - 0.25, 69.0, x + 0.25, 295.7],
        "TOP",
        what="engraved line at the side of the mixer",
        color=BLACKP,
        note=ENG["note"],
    )
bend = lambda x, y, sx: [
    [round(x + sx * 3 * (1 - math.sin(math.radians(a))) - 0, 2), round(y + 3 * (1 - math.cos(math.radians(a))), 2)]
    for a in (0, 22, 45, 67, 90)
]
P.print(
    "printed_path",
    [237.1, 111.8, 274.65, 259.6],
    "TOP",
    points=[[237.1, 111.8]]
    + [
        [round(274.4 - 3 + 3 * math.sin(math.radians(a)), 2), round(111.8 + 3 - 3 * math.cos(math.radians(a)), 2)]
        for a in (0, 22, 45, 67, 90)
    ]
    + [[274.4, 259.6]],
    what="engraved line round HEADPHONES",
    **ENG,
)
P.print(
    "printed_path",
    [362.95, 111.8, 400.8, 259.6],
    "TOP",
    points=[[400.8, 111.8]]
    + [
        [round(363.2 + 3 - 3 * math.sin(math.radians(a)), 2), round(111.8 + 3 - 3 * math.cos(math.radians(a)), 2)]
        for a in (0, 22, 45, 67, 90)
    ]
    + [[363.2, 259.6]],
    what="engraved line round BEAT FX",
    **ENG,
)

# ==== gloss plates: microphone, master, power =============================================================================
P.brand([16.6, 26.7, 40.3, 45.8], "TOP", "maker logo in white")
P.put(
    "key_talk",
    "mic.push_to_talk",
    at(64.16, 36.66),
    "mic",
    "Microphone on or off; hold to talk",
    cap_text="ON",
    label="PUSH TO TALK",
    light=BLUE,
    manual_ref="ON (PUSH TO TALK)",
)
P.text("ON", [61.9, 35.7, 66.5, 37.8], "TOP", color="#58a6ff", on="mic.push_to_talk")
P.text("PUSH TO TALK", [54.1, 25.0, 74.4, 27.0], "TOP", color=WHT)
P.print("printed_line", [51.5, 25.8, 53.0, 26.2], "TOP", color=WHT, what="dash: hold the key")
P.print("printed_line", [75.4, 36.5, 88.4, 36.9], "TOP", color=WHT, what="line from the key to the knob")
P.put(
    "knob_low",
    "mic.level",
    at(102.63, 36.65),
    "mic",
    "Microphone level",
    label="MIC LEVEL",
    scale=dict(r_mm=10.0),
    manual_ref="MIC LEVEL",
)
ARC(102.63, 36.65)
P.text("MIC LEVEL", [93.8, 21.3, 111.7, 23.7], "TOP", color=WHT)
P.put(
    "knob_low",
    "master.level",
    at(561.01, 36.65),
    "master",
    "Master level",
    label="MASTER LEVEL",
    sublabel="-∞ +5dB",
    scale=dict(r_mm=10.0),
    manual_ref="MASTER LEVEL",
)
ARC(561.01, 36.65)
for t, b in (
    ("MASTER LEVEL", (548.6, 21.3, 573.7, 23.7)),
    ("−∞", (551.2, 46.9, 556.3, 49.0)),
    ("+5dB", (564.6, 46.9, 571.2, 49.0)),
):
    P.text(t, list(b), "TOP", color=WHT)
P.place("power_well", "master.power_well", top_(WCX), top_(WY), H, parent="master.plate")
P.put("key_power", "master.power", at(611.85, WY), "master", "Power", cap_icon="power", manual_ref="power button")
P.put(
    "led_power", "master.power_light", at(592.9, WY), "master", "Power light", h_seat=-1.2, light=RED, manual_ref="power button"
)
P.print(
    "printed_arc",
    [609.35, 34.25, 614.35, 39.25],
    "TOP",
    centre=[611.85, 36.95],
    r_outer=2.5,
    arcs=[dict(a0=32, a1=328, w0=0.5, w1=0.5)],
    color=WHT,
    on="master.power",
    what="power sign",
)
P.print("printed_line", [611.6, 33.9, 612.1, 36.6], "TOP", color=WHT, on="master.power", what="stroke of the power sign")
# words on the glass
P.text("BACK", [417.5, -31.9, 426.3, -29.7], "TOP", on="screen", color=WHT)
for t, L in (
    (["MIXER", "SETTINGS"], [[205.0, 26.7, 215.8, 28.9], [202.0, 30.6, 218.8, 32.8]]),
    (["TAG", "TRACK"], [[434.0, -35.1, 439.9, -32.8], [431.8, -31.8, 442.2, -29.6]]),
    (["DECK", "SETTINGS"], [[423.8, 26.7, 432.6, 28.9], [420.0, 30.6, 436.6, 32.8]]),
):
    P.text(
        t,
        [min(q[0] for q in L), L[0][1], max(q[2] for q in L), L[1][3]],
        "TOP",
        on="screen",
        color=WHT,
        line_rects=L,
        size_mm=2.25,
        text_size=3.14,
    )
P.print(
    "printed_frame",
    [230.3, -50.0, 407.7, 60.9],
    "TOP",
    on="screen",
    line_mm=0.35,
    corner_r=0.6,
    color="#4a4a4c",
    what="fine line round the touch field",
)

# ==== rear and front words ================================================================================================
RT = lambda t, b, **k: P.text(t, list(b), "REAR", face="rear", color=k.pop("color", "#d6d6d6"), **k)
for t, b in (
    ("MASTER 1", (132.7, 46.8, 151.2, 49.4)),
    ("MASTER 2", (91.7, 46.8, 110.2, 49.4)),
    ("MIC", (71.5, 46.8, 78.3, 49.4)),
    ("BALANCED", (67.3, 33.9, 82.7, 35.9)),
    ("R", (146.2, 40.8, 147.8, 42.7)),
    ("L", (120.4, 40.8, 121.7, 42.7)),
    ("L", (91.9, 40.8, 93.1, 42.7)),
    ("R", (91.7, 18.0, 93.3, 19.9)),
    ("1 GND", (142.6, 11.6, 148.5, 13.3)),
    ("2 HOT", (130.4, 11.6, 136.3, 13.3)),
    ("3 COLD", (129.1, 9.1, 136.3, 10.8)),
    ("5 V⎓1.5 A", (525.8, 11.9, 537.2, 13.6)),
    ("(Output)", (527.3, 9.1, 536.0, 11.0)),
):
    RT(t, b)
RI = lambda b, icon, out, **k: P.print(
    "printed_icon", list(b), "REAR", face="rear", icon=icon, outlines=out, color=k.pop("color", "#d6d6d6"), **k
)
P.print(
    "printed_icon",
    [137.0, 10.0, 141.6, 14.9],
    "REAR",
    face="rear",
    icon="plug seen from the front: ring with three dots and lines to the words",
    outlines=[circle(139.3, 12.5, 4.4, 24)],
    line_mm=0.35,
    color="#d6d6d6",
)
P.print(
    "printed_dots",
    [138.0, 11.0, 140.6, 13.0],
    "REAR",
    face="rear",
    points=[[140.4, 12.6], [138.2, 12.6], [139.3, 11.3]],
    dot_mm=0.6,
    color="#d6d6d6",
)
P.print(
    "printed_lines",
    [136.5, 9.9, 142.4, 12.6],
    "REAR",
    face="rear",
    points=[[142.4, 12.5, 141.5, 12.5], [136.5, 12.5, 137.1, 12.5], [139.3, 11.0, 139.3, 9.95], [139.3, 9.95, 136.6, 9.95]],
    line_mm=0.3,
    color="#d6d6d6",
)
RI(
    (45.1, 29.7, 48.9, 37.7),
    "mains plug",
    [
        [
            [45.1, 35.6],
            [48.9, 35.6],
            [48.9, 33.9],
            [48.1, 32.7],
            [47.35, 32.2],
            [47.35, 29.7],
            [46.65, 29.7],
            [46.65, 32.2],
            [45.9, 32.7],
            [45.1, 33.9],
        ],
        [[45.7, 35.7], [46.3, 35.7], [46.3, 37.7], [45.7, 37.7]],
        [[47.7, 35.7], [48.3, 35.7], [48.3, 37.7], [47.7, 37.7]],
    ],
)
P.print("printed_fill", [530.15, 30.0, 532.75, 34.1], "REAR", face="rear", color="#d6d6d6", corner_r=0.2)
RI(
    (530.15, 30.0, 532.75, 35.55),
    "USB stick: filled body, open plug on top",
    [
        [[530.15, 30.2], [530.35, 30.0], [532.55, 30.0], [532.75, 30.2], [532.75, 34.1], [530.15, 34.1]],
        [[530.55, 34.1], [532.4, 34.1], [532.4, 35.55], [530.55, 35.55]],
    ],
    line_mm=0.4,
)
RI(
    (491.25, 30.0, 497.3, 33.85),
    "laptop: filled foot, open screen",
    [
        [[491.25, 30.0], [497.3, 30.0], [496.5, 30.95], [492.0, 30.95]],
        [[491.85, 31.3], [496.75, 31.3], [496.75, 33.85], [491.85, 33.85]],
    ],
    line_mm=0.4,
)
RI(
    (485.4, 30.0, 488.9, 34.85),
    "tablet or phone, upright",
    [[[485.4, 30.0], [488.9, 30.0], [488.9, 34.85], [485.4, 34.85]]],
    line_mm=0.4,
)
RI(
    (595.2, 17.0, 598.6, 21.5),
    "padlock with a key hole, sunk into the panel, not printed",
    [
        [[595.2, 17.0], [598.6, 17.0], [598.6, 19.7], [595.2, 19.7]],
        [[595.9, 19.7], [595.9, 21.0], [596.4, 21.5], [597.4, 21.5], [597.9, 21.0], [597.9, 19.7]],
    ],
    line_mm=0.3,
    color="#101011",
    note="sunk sign in the colour of the panel",
)
P.print(
    "printed_icon",
    [251.0, 41.3, 255.0, 46.9],
    "FRONT",
    face="front",
    icon="headphones, raised on the wall in its own colour, not printed",
    outlines=[
        [
            [251.4, 41.5],
            [252.0, 41.5],
            [252.0, 43.8],
            [251.6, 43.8],
            [251.6, 45.4],
            [252.2, 46.4],
            [253.0, 46.7],
            [253.8, 46.4],
            [254.4, 45.4],
            [254.4, 43.8],
            [254.0, 43.8],
            [254.0, 41.5],
            [254.6, 41.5],
        ]
    ],
    line_mm=0.45,
    color="#0c0c0d",
    note="raised sign in the colour of the wall",
)

# ==== proof and words =====================================================================================================
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="layout laid over the straight-on maker picture")
for k, f in (("HERO", "cam-hero"), ("FRONTANGLE", "cam-frontangle"), ("HIGH", "cam-high"), ("R_REAR3", "cam-rear3")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Looked for a picture of the underside (bottom view): the maker, 20 shops, reviews, second-hand sites (the unit is new, July 2026): none was found: screws, vents, label, grips and the shape of the feet are not known. Width, height and x of the feet are measured; their depth, y and the count of five follow the sister unit XDJ-RR.",
    "No straight view of the left or the right end was found; both ends are plain: the hero picture and a real photo (R_END) show the right one without any socket or print, two real rear corner photos show the other. Their outline is the one of the front and rear view.",
    "No inside picture, exploded view or spare part list exists yet for this unit (2026): wall thickness, boards and posts are unknown.",
    "Height: the straight rear picture gives 88.7 to the rim of the browse knob, the manual says 89.9. Width and depth of the same pictures agree within 0.1 %. A real unit would settle whether the feet are 1.2 thicker or the browse knob stands higher.",
    "Depth of the finger hollows, of the jog well and of the small wells is an estimate from light and shade.",
    "The touch screen housing hangs over the rear wall, so the display, BACK, TAG TRACK and the browse knob rightly lie behind the edge of the top face (negative y): that is no mistake.",
    "Guitar Center (open box unit), zZounds, Thomann, Scan, Kirstein, Full Compass, DJ Mag, Musicstore and Digitec turned the tool away: they may show more sides.",
    "The skirt of MASTER LEVEL stands 1.6 to 1.8 above the face on a real photo (R_REAR3), 1.2 on the maker pictures; the maker pictures are used.",
    "Camera R_REAR3 was solved with marks over the whole depth, 69 marks from the rear wall to the jog wheel. Mean error of marks left out of the solve: rear wall 0.35, hot cue keys and power key 0.25, MASTER LEVEL knob 0.5, jog wheel 0.4, BEAT LOOP knob 0.35, browse knob 0.7, screen housing 0.25; worst single mark 1.7 (middle screw hole of the rear wall). The real unit agrees with the places of the packet within that. Things far from the rear wall are out of focus there: read no size finer than 1 from it.",
    "On that real photo the low edge of the wedge, the lower end of its upright rear face and its two visible screw holes lie 0.6 to 1.5 lower than on the straight rear picture of the maker. That is about the error of the camera there, so the straight picture is used.",
    "The hardware diagram PDF of the maker shows the top squeezed by 7 % in depth; it was corrected with the other top picture before use.",
]
P.brief = dict(
    summary="Two-deck all-in-one DJ system, 638 mm wide: a plain flat matt black box, two gloss black strips at the rear, and in the middle a gloss black touch screen housing that leans 10 degrees and hangs 60.6 mm over the rear wall.",
    start_from="The sister unit pioneer-dj-xdj-rr: same knobs, fader caps, slide switch and the same 10 degree screen; the case is simpler.",
    new_shapes=[
        "Flat hard HOT CUE keys with a small lit letter.",
        "Wedge under the screen housing with sloping ends.",
        "Finely ridged BEAT LOOP and browse knobs with a sunk top.",
        "Jog wheel with 18 finger hollows on a convex slope in a funnel-shaped well.",
        "Two sunk key fields with a channel to a small bar light (PAIRING, power).",
    ],
)
P.play = [
    "PLAY/PAUSE starts and stops, CUE goes to the cue point.",
    "Jog wheel: scratch on the top, bend on the side; the screen shows the wave form.",
    "HOT CUE A to H: store and jump; with SHIFT they delete.",
    "BEAT LOOP knob: turn for the length, press to start or leave the loop; with SHIFT reloop.",
    "TEMPO slider: speed.",
    "TRIM, HI, MID, LOW, COLOR and the faders: the mixer. COLOR takes the effect chosen on the screen.",
    "BEAT FX: BEAT keys choose the fraction, two switches the effect and the channel, LEVEL/DEPTH the amount, ON/OFF starts it.",
    "HEADPHONES: CUE keys choose what is heard, MIX and LEVEL; PAIRING joins wireless headphones.",
    "BROWSE knob: scroll and load; BACK, TAG TRACK; MIXER SETTINGS and DECK SETTINGS open their pages on the touch screen.",
    "PUSH TO TALK: microphone on; MASTER LEVEL: volume.",
]
if __name__ == "__main__":
    sys.exit(0 if P.write(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1)
