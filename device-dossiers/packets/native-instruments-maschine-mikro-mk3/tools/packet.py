"""Native Instruments Maschine Mikro MK3 packet (compact pad controller, 2018).
Run:  MEASURE_KIT=<kit folder> python3 packet.py [out folder]      (needs the private raw folder; see sources.json)

How the numbers were read. Everything on the top was read in the frame of the leaning top face (x right, v from its rear edge toward the player, h square
to it): places from the maker's straight drawing (DRAW, 22 px per mm), sizes, heights and the case from seven solved photos of one unit fitted together
with one shared shape, lettering from two photos taken from the left and from the right (T01 + T91, they agree within 0.1 mm). Y() turns a place on the
face into plan. x runs right from the upper left edge, y from the rearmost line (lower rear edge) toward the player, z up from the desk.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "native-instruments-maschine-mikro-mk3"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources --------------------------------------------------------------------------------------------------------------
P.source(
    "DRAW",
    "uuid-4268313f-c9c3-412f-4fee-8d0bf84adff7.png",
    title="Maker drawing of the whole top, straight onto the face, 7,184 px (22.4 px per mm), with the MIDI number of every key",
    kind="drawing",
    tag="drw",
    tol=0.1,
)
P.source(
    "OVER",
    "180830_Rollover_Overview.jpg",
    title="The same maker drawing with the lettering of the keys, 1,860 px",
    kind="drawing",
    tag="drw",
    tol=0.15,
)
P.source(
    "REARD",
    "uuid-515ff8a8-2be1-af01-ae0b-cfae0950dc0d.png",
    title="Maker drawing of the rear wall, 3,629 px, numbered",
    kind="drawing",
    tag="drw",
    tol=0.2,
)
P.source("SPEC", "MASCHINE_MIKRO_MK3_specification.png", title="Maker line drawing of the whole unit at an angle", kind="drawing")
P.source(
    "CHEAT",
    "MASCHINE__MIKRO_MK3_Cheat_Sheet_2_7_10.pdf",
    page=1,
    title="Maker cheat sheet with the keys as vector drawings: true shape of the lettering",
    kind="manual",
    tag="drw",
    tol=0.05,
)
MAN = "Maschine_Mikro_MK3_Manual_English.pdf"
for k, p, t in (
    ("M17", 17, "overview of the top with its five sections"),
    ("M18", 18, "browser section"),
    ("M19", 19, "edit section"),
    ("M20", 20, "performance section"),
    ("M21", 21, "transport section"),
    ("M22", 22, "pad section and mode keys"),
    ("M24", 24, "rear panel"),
):
    P.source(k, MAN, page=p, title=f"Manual (English, 11/2025), {t}")
P.source(
    "MAKER",
    "page/native-instruments_specifications.html",
    title="Maker specification page: 320 x 177 x 45 mm, 1.12 kg, USB 2.0 bus power",
    kind="page",
)
S = lambda k, f, t, **kw: P.source(k, f, title=t, **kw)
T = "thomann_"
S("T06", T + "13569206.jpg", "Thomann photo from the rear left above, lit, 3,000 px", tag="photo", tol=0.15)
S("T11", T + "13569211.jpg", "Thomann photo of the left end from above, 3,000 px", tag="photo", tol=0.15)
S("T91", T + "13569191.jpg", "Thomann photo from the front right, lit, 3,000 px", tag="photo", tol=0.1)
S("T01", T + "13569201.jpg", "Thomann photo from the front left, lit, 3,000 px", tag="photo", tol=0.1)
S("T96", T + "13569196.jpg", "Thomann photo from the front right, switched off, with its cable, 3,000 px", tag="photo", tol=0.1)
S("T86", T + "13569186.jpg", "Thomann photo from behind above, lit, 3,000 px", tag="photo", tol=0.15)
S(
    "T16",
    T + "13569216.jpg",
    "Thomann close-up of encoder, touch strip and transport keys, 3,000 px, 16 px per mm",
    tag="photo",
    tol=0.1,
)
S("T21", T + "13569221.jpg", "Thomann close-up of the pads, lit, 3,000 px, 15 px per mm", tag="photo", tol=0.15)
S("T36", T + "13569236.jpg", "Thomann photo straight from behind, 3,000 px, 9 px per mm", tag="photo", tol=0.15)
S("T31", T + "13569231.jpg", "Thomann photo straight from below, 3,000 px, 9 px per mm", tag="photo", tol=0.15)
S("T26", T + "13569226.jpg", "Thomann photo of the upper part, from above, 3,000 px")
S("T81", T + "13569181.jpg", "Thomann photo of the front, from above, 3,000 px")
S("C06", T + "13625906.jpg", "Left end at table height under a clear dust cover, 3,000 px")
S("C11", T + "13625911.jpg", "Front at table height under a clear dust cover, 3,000 px")
S("C16", T + "13625916.jpg", "Rear at table height under a clear dust cover, 3,000 px")
B = "Native_Instruments_Maschine_Mikro_MK3_"
S(
    "B01",
    B + "Bild_01_Aufmacher.jpg",
    "Review photo of another unit from the front left, close, 5,415 px (bonedo)",
    tag="photo",
    tol=0.3,
)
S("B03", B + "Bild_03_Display-1024x614.jpg", "Close-up of the lit screen, encoder and sign keys (bonedo)")
S("B04", B + "Bild_04_Pads-1024x614.jpg", "Close-up of the pads, lit pale (bonedo)")
S("B05", B + "Bild_05_Smart-Strip-1024x614.jpg", "Close-up of the touch strip in raking light (bonedo)")
S("B06", B + "Bild_06_Back-1024x611.jpg", "Close-up of the rear left corner with USB plug and lock slot (bonedo)")
O_ = "native-instruments_MASCHINE-MIKRO-MK3_overview_"
S("G06", O_ + "04_gallery-06.jpg", "Maker close photo: encoder, edge of the screen, keys, 3,200 px")
S("G07", O_ + "04_gallery-07.jpg", "Maker close photo: pads from the front right corner, 3,200 px")
S("G05", O_ + "04_gallery-05.png", "Maker photo of the rear wall at an angle, 3,200 px")
S("G04", O_ + "04_gallery-04.jpg", "Maker photo of the whole unit from the front right, 3,200 px")
S("PSTR", O_ + "POI-04_smart-strip.png", "Maker picture: touch strip with its slanted ends and the row of lights")
S("PSCR", O_ + "POI-06_screen.jpg", "Maker picture straight from above: screen window and encoder top")
S("PMOD", O_ + "POI-02_modes.jpg", "Maker picture: pad mode keys and the upper pads")
S("PCTL", O_ + "POI-03_control.jpg", "Maker picture: transport keys")
S("PTOO", O_ + "POI-07_tools.jpg", "Maker picture: VOLUME to FIXED VEL and the arrow keys")
S("PPER", O_ + "POI-08_perform.jpg", "Maker picture: LOCK, NOTE REPEAT, SELECT, SOLO")
S("PBRO", O_ + "POI-05_browser.jpg", "Maker picture: sign keys and corner of the screen")
S("PPAD", O_ + "POI-01_pads.jpg", "Maker picture: four pads close, lit")
S(
    "MTOP",
    "f03d3ad346c0-maschine-mikro-image-01.png",
    "Maker picture of the whole unit straight from above, 1,920 px",
    tag="photo",
    tol=0.3,
)
S("EREAR", "ebayimg_s-l1600_c898a4.jpg", "Maker picture of the rear wall, straight on, 1,500 px")
U = "imageflux_20261202_"
S("UTOP", U + "194104.jpg", "Used unit A, whole top, switched off")
S("UBOT", U + "194131.jpg", "Used unit A, straight from below")
S("UREAR", U + "194201.jpg", "Used unit A, straight from behind")
S("URIGHT", U + "194217.jpg", "Used unit A, right end at table height")
S("ULEFT", U + "194258.jpg", "Used unit A, left end at table height")
S("UFRONT", U + "194320.jpg", "Used unit A, front at table height")
S("NOCAP", "imageflux_IMG_20260718_161906.jpg", "Used unit B: encoder without its cap")
S("VBOT", "imageflux_8f36d5170a0b51256428eeb7fc470695.jpg", "Used unit C, whole underside")
S("VREAR", "imageflux_9b8dbe0420378f136ebc188b4257f073.jpg", "Used unit C, close-up of USB socket and lock slot")
S("WREAR", "imageflux_IMG_1752985115812.jpg", "Used unit D, rear close and straight: encoder in profile")
S("WLAB", "imageflux_IMG_1752985145457.jpg", "Used unit D, underside with the older label")
S("WSEAL", "imageflux_IMG_1752985171079.jpg", "Used unit D, underside with the round seal")
S(
    "AF",
    "audiofanzine_native-instruments-maschine-mikro-mk3-6977681.jpg",
    "Owner's photo of the whole top, switched off, 4,032 px",
)
S("NEWL", "marktplaats_8f85ecaa-8374-484d-ac0f-03a9d15f8a6f.jpg", "New unit: later label, foot and screws, close")
S("NPAD", "marktplaats_a82df6a9-3364-4ff9-a300-543bf49d40e8.jpg", "New unit: pads close, switched off")
S("NKEY", "marktplaats_8eaf5d50-507a-4437-bb26-a4252378ae5b.jpg", "New unit: keys, strip and encoder close, switched off")
S("GKEY", "marktplaats_5dd11817-1668-4ca1-8e95-555d472c0685.jpg", "Used unit E: transport keys close, gloss of the keys")
S("IN97", "DSC03097.JPG.6a626778242ebaf6f941de73b6e0e41e.jpg", "Teardown: label of the unit")
S("IN98", "DSC03098.JPG.b586ac876d91e261b3e84f97f15129c7.jpg", "Teardown: bottom with its screws")
S("IN99", "DSC03099.JPG.6c38069ac127849fb02d1fd730b197c8.jpg", "Teardown: opened, ribbon cable")
S("IN00", "DSC03100.JPG.3c1fc5b7844715e12f5941ac0094acee.jpg", "Teardown: unit face down, boards")
S("IN02", "DSC03102.JPG.157ff0ce2a90c31d47777fc376854718.jpg", "Teardown: pad sensor sheet")
S("INA", "v-cdn_image.jpg", "Owner's photo of the opened unit")

LEAN = 3.673
CL, SL = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
Y = lambda v, h=0.0: round(CL * v + 2.0765 + SL * h, 3)  # a place on the leaning top face -> plan
FIT = "T06+T11+T91+T96+T01+T86"
D_ = lambda v, how=None, tol=0.1: drw(v, "DRAW", how, tol)
F_ = lambda v, how=None, tol=0.1: photo(v, FIT, how or "photos of one unit fitted together", tol)
X_ = lambda v, src, how=None, tol=0.2: photo(v, src, how, tol)

W, D = F_(320.2, "upper edges, x 0.0 to 320.2", 0.25), F_(177.43, "lower rear edge to upper front edge", 0.3)
FOOT = X_(2.85, "T36+UREAR+UFRONT", "gap under the case in the straight rear photo: two layers of foam rubber", 0.2)
H = F_(FOOT + 31.385, "top face carried on to y 0; the upper rear edge itself lies at y 1.99, 31.26 above the lower edge", 0.25)
HF = float(FOOT) + 19.994
P.slope([(0, H), (D, F_(HF, "upper front edge", 0.2))], FIT)
topz = lambda y: float(H) - (float(H) - HF) * y / 177.43

# ---- crops of the pictures, worked out from the solved cameras ---------------------------------------------------------------
CAMS = {
    k: json.load(open(f"{RAW}/work/cam-{k.lower()}.json"))
    for k in ("T06", "T11", "T91", "T96", "T01", "T86", "T16", "T21")
    if os.path.exists(f"{RAW}/work/cam-{k.lower()}.json")
}


def crop(key, x, y, r=14, r2=None, z=None):
    c = CAMS.get(key)
    if not c:
        return None
    r2 = r if r2 is None else r2
    Q = []
    z0 = topz(y) if z is None else z
    for a in (-r, r):
        for b in (-r2, r2):
            for h in (-1, 3):
                d = [p - q for p, q in zip((x + a - 160.1, 88.715 - y - b, z0 + h), c["camera_position_mm"])]
                q = [sum(m * n for m, n in zip(row, d)) for row in c["rotation"]]
                Q.append([c["focal_px"] * q[i] / q[2] + c["centre_px"][i] for i in (0, 1)])
    bx = [
        max(0, min(q[0] for q in Q)),
        max(0, min(q[1] for q in Q)),
        min(c["frame"][0], max(q[0] for q in Q)),
        min(c["frame"][1], max(q[1] for q in Q)),
    ]
    return [round(v) for v in bx] if bx[2] - bx[0] > 25 and bx[3] - bx[1] > 25 else None


def R_(key, shows, *at, **kw):
    c = crop(key, *at, **kw) if at else None
    return (key, shows, c) if c else (key, shows)


# ---- body -----------------------------------------------------------------------------------------------------------------
CASE, KEYC, CAPC, PADC = "#2e2d30", "#212124", "#19191a", "#dfe5e6"
P.identity = dict(
    brand="Native Instruments",
    model="Maschine Mikro MK3",
    maker="Native Instruments GmbH, Berlin",
    category="pad controller",
    decks=0,
    mixer_channels=0,
    year_released=drw(2018, "CHEAT", "cheat sheet dated 10/2018, drawings dated 08/2018", 0),
    status="current",
    made_in="China (label)",
    naming='Show as "in the style of a compact pad controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=F_(0.5, "upright corners of the case in plan", 0.25),
    published=dict(
        width_mm=pub(320, "MAKER"),
        depth_mm=pub(177, "MAKER"),
        height_mm=pub(45, "MAKER", "with feet and encoder"),
        weight_g=pub(1120, "MAKER"),
    ),
    measured=dict(
        lean_deg=F_(LEAN, "top face toward the player", 0.03),
        lower_edge_width_mm=F_(321.12, "the walls lean out a little toward the bottom", 0.3),
        rear_top_edge_above_desk_mm=F_(float(FOOT) + 31.26, None, 0.25),
        front_top_edge_above_desk_mm=F_(HF, None, 0.25),
        overall_height_mm=F_(float(FOOT) + 41.5, "desk to the rim of the encoder", 0.3),
    ),
    feet=dict(
        count=4,
        size_mm=[30.0, 23.0],
        centres_mm=[[25.6, 22.7], [294.1, 22.6], [25.8, 153.6], [294.1, 153.55]],
        note="flat blocks of black foam rubber, two layers, one groove across the middle",
    ),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=CASE,
        legend_color="#dbe6cf",
        legend_dim_color="#55575e",
        top_roughness=0.55,
        pad_color=PADC,
    ),
)
P.materials = [
    dict(
        part="case: top face and four walls",
        material="plastic moulded in one piece (no source names it)",
        finish="fine even grain, satin; no gloss line at the edges",
        color=CASE,
        color_in_studio_light="#3e3d42",
        src="T96+T01+T91+UTOP",
    ),
    dict(
        part="keys",
        material="rubber-like key mat, lettering cut out of a dark coat so that light comes through",
        finish="smooth, silky; darker than the case",
        color=KEYC,
        color_in_studio_light="#2f2f32",
        src="T96+T16+GKEY",
    ),
    dict(
        part="pads",
        material="milky silicone, lets light through",
        finish="matt, very soft reflections; black print on top",
        color=PADC,
        color_in_studio_light="#d3e0e5",
        src="T96+NPAD+G07",
    ),
    dict(
        part="encoder cap",
        material="hard plastic",
        finish="satin, flutes and chamfer catch thin bright lines",
        color=CAPC,
        src="T16+G06+WREAR",
    ),
    dict(
        part="screen pane",
        material="clear plastic, black print behind it",
        finish="high gloss",
        color="#070709",
        src="T96+G06+PSCR",
    ),
    dict(part="bottom plate", material="plastic", finish="fine grain, matt", color="#212127", src="T31+VBOT"),
    dict(part="feet", material="foam rubber", finish="matt, holds dust", color="#363637", src="T31+NEWL"),
]
P.specs = dict(
    power="USB bus, USB 2.0 (MAKER)",
    display='small LCD: the manual calls it "the LCD display" (M19); white pixels on dark blue-black, two lines of text',
    pads="16, sensitive to velocity and pressure, lit from below in many colours",
    strip="touch strip for two fingers with 25 lights (MAKER, DRAW)",
    encoder="turns without end and can be pressed (M19)",
    midi=dict(
        note="MIDI mode: numbers printed on the maker drawing (DRAW)",
        keys_cc="34 to 59 and 80 to 92",
        strip_cc=1,
        encoder_turn_cc=7,
        encoder_push_cc=8,
        pads="notes C1 to D#2",
    ),
    weight_g=1120,
)
P.io = [
    dict(panel="rear", what="USB type B, to the computer, also power", count=1),
    dict(panel="rear", what="lock slot (Kensington)", count=1),
]


# ---- shapes ---------------------------------------------------------------------------------------------------------------
def rr(w, d, r, x=0, y=0, n=6):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def circle(r, x=0, y=0, n=48):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


ring = lambda *P_: [list(q) for q in P_] + [list(P_[0])]
CX, CY, WALL, TW = 159.95, 88.715, 1.85, 2.0
wx = lambda x: round(x - CX, 3)
WZ = lambda w: round(31.2569 - 0.997945 * w, 3)  # height above the lower edge of a place w mm down the rear wall
WY = lambda w: round(1.987 - SL * w, 3)  # its y in plan

SIDE_ = [[-88.735, 0], [88.125, 0.0], [88.715, 19.994], [-86.725, 31.257]]
P.part(
    "top_case",
    "Case: the four walls",
    "chassis",
    dict(w=F_(321.12, "lower edge, x -0.61 to 320.51", 0.3), d=D, h=F_(31.26, "lower edge to upper rear edge", 0.15)),
    dims=dict(
        top_w=F_(320.18, "upper edges, x 0.04 to 320.22", 0.2),
        rear_wall=F_(31.32, "square to the top face", 0.12),
        front_wall=F_(19.99, "square to the top face", 0.12),
        side_draft_mm=F_(
            [0.65, 0.29][0],
            "left wall leans out by this much from top to bottom; right wall 0.3. A straight photo from behind gives about 1.2 for both together",
            0.3,
        ),
        front_overhang=F_(
            0.59, "the front wall is square to the leaning face: its upper edge stands out over the lower one", 0.1
        ),
        rear_overhang=F_(2.0, "the lower rear edge stands out behind the upper one", 0.1),
        wall_thickness=X_(1.83, "T31", "wall ends seen from below: 1.82 left, 1.83 right and front, 1.63 rear", 0.15),
        corner_r=F_(0.5, "upright corners", 0.25),
        edge_r=X_(0.35, "T16+B06+GKEY", "upper edges look crisp", 0.15),
        usb_opening=[X_(12.75, "T36+REARD", "x 26.6 to 39.35"), X_(11.3, "T36+REARD", "10.1 to 21.4 mm below the upper edge")],
        lock_opening=[X_(7.55, "T36+REARD", "x 64.25 to 71.8"), X_(3.5, "T36+REARD", "14.0 to 17.5 mm below the upper edge")],
    ),
    profile=dict(
        what="wedge seen from the end; front and rear wall stand square to the leaning top face",
        c="photo",
        src=FIT,
        tol=0.15,
        base="lower edge, 2.85 mm above the desk",
        solids=[
            dict(
                side=SIDE_, w=330, round=0.35, within=dict(pts=[[-160.6, -2], [160.58, -2], [160.25, 34], [-159.85, 34]], d=400)
            ),
            dict(side=[[-86.95, -1], [86.24, -1], [87.25, 34], [-84.7, 34]], w=316.7, cut=True),
            dict(box=[12.75, 11.28, 6.0], r=0.6, at=[wx(32.975), -85.4, WZ(15.75)], axis=[0, -1, 0], cut=True),
            dict(box=[7.55, 3.5, 6.0], r=0.8, at=[wx(68.025), -85.4, WZ(15.75)], axis=[0, -1, 0], cut=True),
        ],
    ),
    material="plastic",
    colour=CASE,
    finish="fine even grain, satin",
    mount="the bottom plate is screwed into it from below with 14 screws",
    detail=[
        "one moulding with the top face (top_cover): the split is only for the build, no seam is visible",
        "left, right and front walls are plain: no sockets, no screws, no print",
        "the case has no bevel: top face and walls meet in one crisp edge",
    ],
    refs=[
        R_("T11", "left end and rear wall from above", 5, 88, r=8, r2=90, z=20),
        ("T36", "rear wall straight on"),
        ("ULEFT", "left end of a used unit"),
        ("URIGHT", "right end of a used unit"),
        ("UFRONT", "front wall of a used unit"),
        ("REARD", "rear wall, maker drawing"),
    ],
    build=[
        "Pull the side outline over the width, lean the end walls out by 0.65 (left) and 0.3 mm (right) toward the bottom, round every outer edge by about 0.35 mm.",
        "Hollow it with walls of 1.85 mm; join it with top_cover to one mesh so that no line shows round the top.",
        "Cut the USB opening 12.75 x 11.3 (corner radius 0.6) and the lock slot 7.55 x 3.5 (corner radius 0.8) into the rear wall.",
    ],
    unknown=["side draft: two readings differ by 0.3 mm"],
)
P.part(
    "top_cover",
    "Case: top face",
    "plate",
    dict(
        w=F_(316.5, "case width less the two walls", 0.4),
        d=F_(171.7, "in plan, case depth less the two walls", 0.4),
        h=est(2.0, "hidden; the wall ends measure 1.83 and the strip is 0.85 deep in it", 0.4),
    ),
    material="plastic",
    colour=CASE,
    finish="fine even grain, satin; the grain runs on through the floor of the touch strip",
    mount="one moulding with the walls (top_case)",
    detail=[
        "openings: 39 keys, 16 pads, one round hole for the encoder, one slot for the screen pane, 25 small round light holes",
        "no screws and no print except the white brand zone at the left",
    ],
    refs=[
        ("DRAW", "whole top"),
        ("MTOP", "straight from above, lit"),
        R_("T96", "switched off", 160, 90, r=150, r2=80),
        ("AF", "owner's unit, switched off"),
    ],
    build=[
        "Plate that follows the slope, flush with the upper edge of top_case; join both.",
        "Cut the openings from assembly.json, round their edges by 0.15 mm.",
        f"Material: {CASE}, roughness 0.55, fine noise bump (grain about 0.15 mm).",
    ],
    unknown=["thickness"],
)

# ---- underside ------------------------------------------------------------------------------------------------------------
fx = lambda x: round(x - 0.61, 2)  # underside picture -> x of the packet
WELL = [
    (6.64, 6.53, 6.12, 7),
    (92.73, 6.20, 6.13, 7),
    (166.50, 6.74, 6.16, 7),
    (240.53, 6.25, 6.13, 7),
    (314.37, 6.59, 6.09, 7),
    (6.73, 96.08, 5.85, 7),
    (119.10, 96.14, 5.93, 7),
    (242.0, 96.1, 5.9, 7),
    (314.24, 96.06, 5.96, 7),
    (6.75, 169.89, 5.83, 2.2),
    (92.78, 169.92, 5.82, 2.2),
    (166.73, 169.86, 5.77, 2.2),
    (240.82, 169.79, 5.78, 2.2),
    (314.43, 169.81, 5.82, 2.2),
]
BX, BY = 159.975, 88.325
hol = [circle(q[2] / 2, fx(q[0]) - BX, q[1] - BY, 32) for q in WELL]
cups = [
    s
    for q in WELL
    for s in (
        dict(
            rz=ring([q[2] / 2, 1.9], [q[2] / 2 + 1.2, 1.9], [q[2] / 2 + 1.2, q[3] + 1.2], [q[2] / 2, q[3] + 1.2]),
            at=[round(fx(q[0]) - BX, 3), round(q[1] - BY, 3), 0],
        ),
        dict(
            rz=[[0, q[3]], [q[2] / 2 + 0.1, q[3]], [q[2] / 2 + 0.1, q[3] + 1.2], [0, q[3] + 1.2]],
            at=[round(fx(q[0]) - BX, 3), round(q[1] - BY, 3), 0],
        ),
    )
]
BOT = "straight photo from below, 9 px per mm, laid flat on the four lower corners (0.06 mm)"
P.part(
    "bottom_plate",
    "Bottom plate with 14 screw wells",
    "plate",
    dict(w=X_(317.0, "T31", BOT, 0.2), d=X_(172.9, "T31", BOT, 0.2), h=est(2.0, "thickness hidden; usual wall", 0.5)),
    dims=dict(
        edge_gap=X_(0.25, "T31", "dark line all round", 0.08),
        edge_step=X_(0.5, "T31", "narrow lower step round the plate", 0.15),
        well_dia=X_(6.1, "T31", "rear row 6.1, middle 5.9, front 5.8 (perspective of deep wells)", 0.2),
        well_depth_rear=X_(7.0, "T31", "rear and middle row: from the shift between rim and floor of the wells", 1.5),
        well_depth_front=est(2.2, "the heads stand almost level with the plate: height of the head", 0.7),
    ),
    profile=dict(
        what="flat plate with a fine step round its edge and 14 wells",
        c="photo",
        src="T31",
        tol=0.3,
        base="outer side, level with the ends of the walls",
        solids=[
            dict(xy=rr(316.0, 171.9, 0.6), holes=hol, h=0.35),
            dict(xy=rr(317.0, 172.9, 0.8), holes=hol, h=1.65, at=[0, 0, 0.35]),
        ]
        + cups,
    ),
    material="plastic",
    colour="#212127",
    finish="fine grain, matt",
    mount="14 screws up into the case: five along the rear edge, four across the middle, five along the front edge",
    detail=[
        "the left and right wells of each row stand 6.0 mm from the side edges",
        "one middle screw lies hidden under the round seal",
    ],
    refs=[
        ("T31", "whole underside, straight on"),
        ("UBOT", "used unit A"),
        ("VBOT", "used unit C, sharp"),
        ("IN98", "teardown: which screws hold it"),
        ("NEWL", "new unit, close"),
    ],
    build=[
        "Plate 317.0 x 172.9 with a 0.25 mm gap to the walls and a lower step 0.5 mm wide round its edge.",
        "Fourteen round wells; the rear and middle ones deep, the front ones shallow.",
    ],
    unknown=["exact depth of the wells"],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=X_(5.25, "T31", "head", 0.15), h=est(2.0, "usual pan head of this width", 0.4)),
    dims=dict(cross_w=X_(4.0, "T31", "span of the cross", 0.3), cross_slot=X_(1.1, "T31", None, 0.2)),
    profile=dict(
        what="pan head with a cross recess",
        c="photo",
        src="T31",
        tol=0.3,
        base="floor of its well, pointing down",
        solids=[
            dict(rz=[[0, 0], [2.625, 0], [2.625, 1.1], [2.4, 1.6], [1.8, 1.9], [0, 2.0]]),
            dict(box=[4.0, 1.1, 1.6], r=0.2, at=[0, 0, 0.9], cut=True),
            dict(box=[1.1, 4.0, 1.6], r=0.2, at=[0, 0, 0.9], cut=True),
        ],
    ),
    material="steel, black",
    colour="#141415",
    finish="satin black",
    detail=["fourteen, all the same as far as the photos show"],
    refs=[
        ("T31", "all fourteen wells"),
        ("NEWL", "close-up of a front screw"),
        ("IN98", 'teardown: "all black screws should be removed"'),
        ("WSEAL", "used unit D"),
    ],
    build=["Pan head with a cross recess at the floor of each well."],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(w=X_(30.0, "T31", BOT, 0.2), d=X_(23.0, "T31", BOT, 0.2), h=FOOT),
    dims=dict(
        groove_w=X_(0.45, "T31", "across the middle, along the short side", 0.1),
        groove_depth=est(1.4, "one of the two layers", 0.6),
        layer_h=X_(1.42, "T36", "seam at half height", 0.2),
    ),
    profile=dict(
        what="flat block of two layers with one groove across",
        c="photo",
        src="T31+T36",
        tol=0.2,
        base="desk",
        solids=[
            dict(box=[30.0, 23.0, 1.38], r=0.3),
            dict(box=[29.8, 22.8, 0.1], r=0.3, at=[0, 0, 1.36], colour="#1d1d1e"),
            dict(box=[30.0, 23.0, 1.41], r=0.3, at=[0, 0, 1.44]),
            dict(box=[0.45, 24, 1.4], at=[0, 0, -0.02], cut=True),
        ],
    ),
    material="foam rubber",
    colour="#363637",
    finish="matt, fine pores, holds dust",
    mount="glued on",
    detail=["looks like two halves side by side because of the groove"],
    refs=[
        ("T31", "all four from below"),
        ("NEWL", "close-up of a new one"),
        ("T36", "two of them from behind: two layers"),
        ("VBOT", "used unit C"),
    ],
    build=["Two flat blocks on each other, sharp edges, roughness 0.95, fine pore bump."],
)

# label: read on the flat underside picture; u, v = its own picture in px (17 px per mm, turned by 0.7 degrees on this unit)
LX, LY, LT = 64.17, 89.96, 0.7
lab = lambda u, v: (round(117.39 - u / 17.0, 2), round(63.0 + v / 17.0, 2))


def loc(u, v):
    x, y = lab(u, v)
    a = math.radians(LT)
    dx, dy = x - LX, y - LY
    return round(dx * math.cos(a) - dy * math.sin(a), 2), round(dx * math.sin(a) + dy * math.cos(a), 2)


s1, s2 = loc(1312, 231), loc(1302.75, 521.5)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=X_(98.0, "T31", BOT, 0.2), d=X_(46.65, "T31", BOT, 0.2), h=est(0.1, "printed film", 0.05)),
    dims=dict(
        corner_r=X_(0.7, "T31", None, 0.2),
        sticker_1=[X_(45.0, "T31"), X_(15.9, "T31")],
        sticker_2=[X_(45.0, "T31"), X_(11.85, "T31")],
    ),
    profile=dict(
        what="black film with two white stickers on it",
        c="photo",
        src="T31",
        tol=0.2,
        base="outer side, below",
        solids=[
            dict(xy=rr(98.0, 46.65, 0.7), h=0.07, at=[0, 0, 0.03], colour="#0f0e14"),
            dict(xy=rr(45.0, 15.9, 0.9), h=0.03, at=[s1[0], s1[1], 0], colour="#f2f2f2"),
            dict(xy=rr(45.0, 11.85, 0.9), h=0.03, at=[s2[0], s2[1], 0], colour="#f2f2f2"),
        ],
    ),
    material="printed plastic film",
    colour="#0f0e14",
    finish="half gloss",
    printed="white words and marks on black, two white stickers with bar codes; every place in bottom_panel.prints",
    detail=[
        "seen from below the words run from high x to low x, their tops toward the rear",
        "put on by hand: turned by 0.7 degrees on this unit",
        'later units carry another label with the postal address, "Manufactured in China" and a white strip "DO NOT OPEN THIS DEVICE" and have no round seal (NEWL)',
    ],
    refs=[
        ("T31", "label of this unit, readable"),
        ("WLAB", "the same label on used unit D"),
        ("NEWL", "the later label"),
        ("IN97", "label of an early unit"),
    ],
    build=["Sheet 98.0 x 46.65; print from bottom_panel.prints; no serial numbers: plain bars."],
)
P.part(
    "seal",
    "Round seal DO NOT OPEN",
    "label",
    dict(dia=X_(17.9, "T31", BOT, 0.2), h=est(0.08, "printed paper or film", 0.04)),
    dims=dict(edge_line=X_(0.15, "T31", "thin white line round the edge", 0.05)),
    profile=dict(
        what="black disc with a white hairline round its edge",
        c="photo",
        src="T31",
        tol=0.2,
        base="outer side, below",
        solids=[dict(cyl=[17.9, 0.08], colour="#f0f0f0"), dict(cyl=[17.6, 0.05], at=[0, 0, -0.01], colour="#1a1719")],
    ),
    material="paper or film sticker",
    colour="#1a1719",
    finish="half gloss",
    printed="DO NOT / OPEN in white",
    mount="glued over the third screw of the middle row",
    refs=[("T31", "seal of this unit"), ("WSEAL", "the same seal on used unit D"), ("UBOT", "used unit A")],
    build=["Disc 17.9 over the screw well; white hairline and two words."],
)

# ---- keys -----------------------------------------------------------------------------------------------------------------
KH = X_(
    1.84,
    "T96+T01+T91+T86",
    "flat top above the top face; the printed words lie at 1.84 +- 0.06 by the shift between three photos",
    0.06,
)
WHITE, DIM, OFF, SIGN_OFF, GREEN, RED = "#fdfcf6", "#dbe6cf", "#55575e", "#5f6a78", "#52efb6", "#f4606f"
KEYL = dict(
    colour=DIM,
    where="through the cut-out lettering: off dark grey, unit on = dim pale green-white, key active = full white with a yellow halo; PLAY green, REC and its bracket red",
)
KEYM = dict(
    material="rubber-like key mat with a dark coat; the lettering is cut out of the coat",
    colour=KEYC,
    finish="smooth and silky, clearly darker than the case; edges softly rounded",
    light=KEYL,
    motion=dict(kind="push", axis="z", travel_mm=est(0.8, "short rubber key, not measured", 0.4)),
    mount="stands up from below through its opening, no visible rim",
)


def key(id, name, gw, gd, w, d, refs, n):
    P.part(
        id,
        name,
        "button",
        dict(
            w=X_(w, FIT, "body seen in six photos; the maker drawing has %.2f" % gw, 0.1),
            d=X_(d, FIT, "the maker drawing has %.2f" % gd, 0.1),
            h=KH,
        ),
        look=dict(type="button", shape="rect", corner_r=0.6, cap_color=KEYC),
        dims=dict(
            drawn_w=D_(gw, None, 0.05),
            drawn_d=D_(gd, None, 0.05),
            opening_w=D_(gw + 0.55, "second line of the drawing, 0.27 to 0.28 outside the key", 0.06),
            opening_d=D_(gd + 0.55, None, 0.06),
            opening_corner_r=D_(0.75, None, 0.15),
            corner_r=X_(0.6, "T16+DRAW", "upright corners", 0.15),
            edge_r=X_(0.4, "T16+GKEY", "round of the upper edge, 0.3 to 0.5", 0.12),
        ),
        profile=dict(
            what="low flat key with soft upper edges",
            c="photo",
            src=FIT + "+T16",
            tol=0.08,
            base="top face",
            solids=[dict(inset=[[0, -1.6], [0, 1.44], [0.05, 1.62], [0.17, 1.76], [0.4, 1.84]], w=w, d=d, r=0.6)],
        ),
        refs=refs,
        build=[
            f"Box {w} x {d}, corner radius 0.6, upper edge radius 0.4, 1.84 high, about 0.1 mm dark gap to its opening.",
            "Lettering flush in the top: emissive window, colour by light state (extra.light_states).",
        ],
        detail=[n],
        **KEYM,
    )


key(
    "key_wide",
    "Pad mode key, wide and low",
    32.05,
    7.94,
    32.41,
    8.30,
    [
        R_("T01", "PAD MODE to STEP, lit", 240, 16, r=74, r2=7),
        R_("T96", "the same, off", 240, 16, r=74, r2=7),
        ("PMOD", "close, lit"),
        ("DRAW", "outline"),
        ("M22", "what they do"),
    ],
    "four of them stand over the pads, each as wide as a pad",
)
key(
    "key_low",
    "Function key, low",
    23.96,
    7.94,
    24.36,
    8.34,
    [
        R_("T16", "PITCH to NOTES, lit", 64, 74, r=56, r2=6),
        R_("T01", "VOLUME, SWING, TEMPO", 78, 28, r=14, r2=18),
        ("PTOO", "edit keys, lit"),
        ("B05", "key height in raking light"),
        ("DRAW", "outline"),
    ],
    "fourteen, in the edit, performance and transport sections",
)
key(
    "key_square",
    "Small key",
    9.84,
    7.94,
    10.36,
    8.46,
    [
        R_("T01", "the three sign keys", 15, 28, r=8, r2=18),
        ("PBRO", "close, lit"),
        ("B03", "close"),
        R_("T96", "arrow keys, off", 106, 40, r=14, r2=6),
        ("DRAW", "outline"),
    ],
    "five: three sign keys at the left edge and the two arrow keys",
)
key(
    "key_tall",
    "Function key, tall",
    23.97,
    14.30,
    24.25,
    14.58,
    [
        R_("T16", "GROUP to NOTE REPEAT", 64, 120, r=56, r2=9),
        R_("T91", "column SCENE to MUTE", 150, 98, r=14, r2=74),
        ("PCTL", "transport keys, lit"),
        ("PPER", "LOCK, NOTE REPEAT, SELECT, SOLO"),
        ("GKEY", "used unit, gloss"),
        ("DRAW", "outline"),
    ],
    "sixteen: eight mode keys beside the pads, four under the strip, four in the front row",
)

# ---- pads -----------------------------------------------------------------------------------------------------------------
P.part(
    "pad",
    "Pad",
    "pad",
    dict(
        w=X_(32.08, FIT, "body; the maker drawing has 31.92", 0.12),
        d=X_(32.11, FIT, "body; the maker drawing has 32.29", 0.15),
        h=X_(
            2.5,
            FIT + "+SPEC",
            "maker line drawing 2.50, edges in close-ups 2.46 to 2.71; the black print lies at 2.2 +- 0.15 by the shift between three photos",
            0.2,
        ),
    ),
    look=dict(type="performance_pad", shape="rect", corner_r=0.9, cap_color=PADC, rgb=True),
    dims=dict(
        pitch_x=D_(35.99, None, 0.03),
        pitch_y=D_(36.05, "measured down the top face", 0.03),
        opening_w=D_(32.74, "second line of the drawing, 0.41 outside the pad", 0.1),
        opening_d=D_(33.11, None, 0.1),
        opening_corner_r=D_(1.0, None, 0.3),
        corner_r=X_(0.9, "T21+NPAD", "upright corners", 0.2),
        edge_r=X_(0.9, "T21+G07", "round of the upper edge", 0.15),
    ),
    profile=dict(
        what="flat square cushion, upright sides, soft upper edges, very small corner radius",
        c="photo",
        src=FIT + "+T21",
        tol=0.15,
        base="top face",
        solids=[
            dict(inset=[[0, -1.8], [0, 1.6], [0.07, 1.94], [0.26, 2.24], [0.55, 2.43], [0.9, 2.5]], w=32.08, d=32.11, r=0.95)
        ],
    ),
    material="milky silicone",
    colour=PADC,
    finish="matt with a very soft sheen",
    printed="black: number in bold, second function in regular, letters A to H on the upper eight at the right end",
    light=dict(
        colour="#7fd8ff",
        where="whole pad glows from below: almost white in the middle, full colour toward the rim, side walls in full colour; a coloured glow lies on the case round it. Any colour",
    ),
    motion=dict(
        kind="push",
        axis="z",
        travel_mm=est(0.5, "cushion on a pressure sheet (teardown), not measured", 0.3),
        senses="velocity and pressure",
    ),
    mount="one mat from below through square openings, over a sensor sheet with printed carbon contacts",
    detail=[
        "the sides are upright and the corners plain: the cut-off corners in photos taken at an angle are only the upright corner edges in perspective (checked on all sixteen pads)",
        "gap between two pads 3.9 mm, filled by the case",
        "switched off they are milky white with a faint cool tint, not see-through",
    ],
    refs=[
        R_("T21", "close-up, lit"),
        R_("T96", "all sixteen, off", 240, 98, r=74, r2=76),
        R_("T01", "all sixteen, lit", 240, 98, r=74, r2=76),
        ("NPAD", "new unit, off, close"),
        ("G07", "maker close-up from the corner"),
        ("B04", "close-up, lit pale"),
        ("IN02", "sensor sheet under the pads"),
        ("DRAW", "outline"),
    ],
    build=[
        "Box 32.08 x 32.11, corner radius 0.95, upper edge radius 0.9, 2.5 high.",
        "Material: subsurface or translucent white, roughness 0.6; lit: a light 6 mm under the middle of each pad so that the middle is nearly white and the rim keeps the colour.",
        "Black print 0.02 mm over the top.",
    ],
    unknown=["the photos put the print 0.3 mm lower than the maker drawing puts the pad top: 2.5 is kept"],
)

# ---- encoder --------------------------------------------------------------------------------------------------------------
NF, RF, RO = 34, 8.37, 8.0


def fluted():
    out = []
    half = math.degrees(math.acos((RO**2 + RF**2 - 0.77**2) / (2 * RO * RF)))
    for k in range(NF):
        m = 360 * k / NF
        for i in range(-4, 5):
            a = half * i / 4
            r = RF * math.cos(math.radians(a)) - math.sqrt(max(0, 0.77**2 - (RF * math.sin(math.radians(a))) ** 2))
            t = math.radians(m + a)
            out.append([round(r * math.sin(t), 3), round(-r * math.cos(t), 3)])
    return out


KN = "T16+T06+T11+T91+T01+T86+T36"
P.part(
    "encoder",
    "Encoder cap",
    "encoder",
    dict(
        dia=X_(19.8, KN, "flange at the foot; the grip is 16.0", 0.15),
        h=X_(11.92, KN, "rim above the top face: rings laid on seven photos", 0.12),
    ),
    look=dict(type="encoder", shape="round", cap_color=CAPC),
    dims=dict(
        grip_dia=X_(16.0, KN, "over the ridges", 0.12),
        rim_dia=X_(14.1, KN, "upper end of the chamfer", 0.12),
        chamfer=X_(0.95, KN, "45 degrees, from 10.98 to 11.92", 0.1),
        flute_count=X_(34, "T16+G06", "counted over the visible half", 1),
        flute_depth=X_(0.4, "T16+G06", None, 0.1),
        flute_r=X_(0.77, "T16+G06", None, 0.15),
        flutes_from=X_(6.0, KN, "ledge at the lower end of the flutes", 0.15),
        skirt_dia_top=X_(16.0, KN, None, 0.12),
        skirt_dia_foot=X_(16.4, KN, None, 0.15),
        flange_from=X_(1.41, KN, "height where the flange starts", 0.15),
        dish_floor_dia=X_(9.1, KN, None, 0.3),
        dish_depth=X_(0.32, "T16+T96", "flat floor, cone up to the rim", 0.15),
        opening_dia=X_(21.98, KN, "hole in the top face", 0.15),
        gap=X_(1.05, KN, "dark ring between flange and case", 0.1),
    ),
    profile=dict(
        what="fluted grip with a chamfer and a shallow dish on top, smooth skirt, wide conical flange at the foot",
        c="photo",
        src=KN,
        tol=0.12,
        base="top face",
        solids=[
            dict(
                xy=fluted(),
                h=5.96,
                at=[0, 0, 5.98],
                within=dict(
                    rz=[
                        [0, 5.5],
                        [8.1, 5.5],
                        [8.1, 10.88],
                        [7.22, 11.76],
                        [7.05, 11.88],
                        [6.9, 11.92],
                        [6.75, 11.9],
                        [4.55, 11.6],
                        [0, 11.6],
                    ]
                ),
            ),
            dict(rz=[[0, 0.1], [9.9, 0.1], [9.9, 0.22], [8.32, 1.41], [8.2, 1.41], [8.0, 6.0], [0, 6.0]]),
        ],
    ),
    material="hard plastic",
    colour=CAPC,
    finish="satin; ridges and chamfer catch thin bright lines, the dish is smooth",
    motion=dict(
        kind="turn",
        axis="z",
        range_deg="without end",
        push=True,
        push_travel_mm=est(0.6, "usual push encoder, not measured", 0.3),
        detent=est(24, "usual count of clicks a turn; no source names it", 12),
    ),
    mount="pushed on a D-shaped metal shaft",
    detail=["no pointer and no print", "it lights nothing: the black ring round it is a gap in the case"],
    refs=[
        R_("T16", "close-up", 43.1, 34.7, r=13),
        ("G06", "maker close-up"),
        ("WREAR", "profile, used unit D"),
        ("B03", "close, lit screen beside it"),
        ("PSCR", "from straight above"),
        ("ULEFT", "profile, used unit A"),
    ],
    build=[
        "Turn the outline; cut 34 round flutes into the grip between 6.0 and the chamfer; keep the ridges sharp.",
        "Set it in the 21.98 mm hole: a dark gap of 1.05 mm all round the flange.",
    ],
)
P.part(
    "encoder_base",
    "Pocket, bushing and shaft under the encoder cap",
    "ring",
    dict(
        dia=est(24.4, "the wall of the pocket behind the opening is not visible", 1.0),
        h=X_(12.0, "NOCAP", "pocket floor to the end of the shaft", 1.5),
    ),
    dims=dict(
        pocket_depth=X_(3.5, "NOCAP", "flat floor below the top face, from the shift in two photos", 1.0),
        bushing_dia=X_(7.8, "NOCAP", None, 0.4),
        shaft_dia=X_(6.0, "NOCAP", "D shape, flat to the right", 0.3),
        dimple_dia=X_(5.1, "NOCAP", "small round dimple with a pin, 7.95 left and 2.0 behind the axis", 0.4),
    ),
    profile=dict(
        what="flat round pocket with a metal bushing and a D shaft in the middle",
        c="photo",
        src="NOCAP",
        tol=0.8,
        base="1 mm under the floor of the pocket",
        solids=[
            dict(rz=[[0, 0], [12.2, 0], [12.2, 1.0], [0, 1.0]]),
            dict(rz=ring([10.99, 0.9], [12.2, 0.9], [12.2, 2.5], [10.99, 2.5])),
            dict(cyl=[7.8, 4.0], at=[0, 0, 1.0], colour="#8f8f92", metal=True),
            dict(
                xy=[[round(3 * math.cos(a * math.pi / 24), 3), round(3 * math.sin(a * math.pi / 24), 3)] for a in range(8, 41)],
                h=11.0,
                at=[0, 0, 1.0],
                colour="#a5a6a8",
                metal=True,
            ),
            dict(cyl=[5.1, 0.05], at=[-7.95, -2.0, 1.0], colour="#0c0c0d"),
            dict(cyl=[1.2, 0.8], at=[-7.95, -2.0, 1.0], colour="#8f8f92", metal=True),
        ],
    ),
    material="black plastic pocket, grey metal bushing and shaft",
    colour="#151516",
    finish="matt",
    mount="under the case",
    detail=["only a dark ring of it shows round the cap; the rest matters when the cap is off"],
    refs=[
        ("NOCAP", "the unit without the cap"),
        ("G06", "dark gap round the flange"),
        ("IN99", "opened unit"),
        R_("T16", "gap", 43.1, 34.7, r=13),
    ],
    build=["Pocket 21.98 wide and 3.5 deep in near black; bushing and shaft in brushed metal."],
    unknown=["length of the shaft inside the cap"],
)

# ---- screen, strip, lights ------------------------------------------------------------------------------------------------
P.part(
    "screen_pane",
    "Screen pane",
    "lens",
    dict(
        w=D_(27.84, "opening 27.94 less a hairline", 0.1),
        d=D_(8.48, "opening 8.58 less a hairline", 0.1),
        h=est(0.8, "only its face shows", 0.3),
    ),
    dims=dict(
        opening_w=D_(27.94, "x 29.26 to 57.20", 0.06),
        opening_d=D_(8.58, "down the face 9.42 to 18.0", 0.06),
        opening_corner_r=D_(0.4, None, 0.2),
        below_top_face=est(0.15, "a fine edge of the case shows round it", 0.1),
        window=[X_(23.6, "T96+B03", "clear field: the screen and a dark hairline", 0.3), X_(6.8, "T96+B03", None, 0.3)],
    ),
    profile=dict(
        what="clear pane with a black print behind it, window for the screen",
        c="photo",
        src="DRAW+T96+B03",
        tol=0.2,
        base="0.95 mm below the top face",
        solids=[
            dict(xy=rr(27.84, 8.48, 0.4), holes=[rr(23.6, 6.8, 0.2, -0.015, 0.185)], h=0.4, colour="#050506"),
            dict(xy=rr(27.84, 8.48, 0.4), h=0.4, at=[0, 0, 0.4], colour="#0a0a0c", alpha=0.15),
        ],
    ),
    material="clear plastic",
    colour="#070709",
    finish="high gloss",
    mount="let into the case",
    detail=[
        "black border 2.5 mm left and right, 1.4 behind, 1.0 in front of the lit field",
        "switched off, the screen itself shines light brown-grey in bright light, the look of a small LCD behind a polariser",
    ],
    refs=[
        R_("T96", "off: the LCD mirrors the light", 43.2, 15.7, r=17, r2=7),
        ("B03", "lit, close"),
        ("G06", "corner of the pane"),
        ("PSCR", "straight from above"),
        ("DRAW", "outline"),
    ],
    build=["Clear sheet with roughness 0.02 over a black layer; window only in the black layer."],
)
P.part(
    "lcd",
    "Screen",
    "display",
    dict(
        w=X_(23.02, "T96+B03+T01", "lit field, x 31.70 to 54.73", 0.15),
        d=X_(6.2, "T96+B03+T01", "down the face 10.79 to 17.0", 0.15),
        h=est(0.3, "only its face shows", 0.1),
    ),
    look=dict(type="display", on="#eef3ff", off="#0c1020"),
    dims=dict(depth_below_top_face=X_(0.97, "T96+T01+T06", "shift of the lit field against the edge of the window", 0.15)),
    profile=dict(what="flat panel", c="photo", src="T96+B03", tol=0.15, solids=[dict(box=[23.02, 6.2, 0.3], colour="#0c1020")]),
    material='LCD module ("LCD display", M19)',
    colour="#0c1020",
    finish="dark blue-black field with white pixels",
    light=dict(colour="#eef3ff", where="pixels; the field keeps a dark blue glow"),
    refs=[
        ("B03", "two lines of text"),
        R_("T01", "title line of a sound", 43.2, 15.7, r=17, r2=7),
        ("PSCR", "straight from above"),
        ("M19", "what it shows"),
    ],
    build=["Emissive picture behind the pane: white pixel letters on near black, two lines (extra.screens)."],
)
SG = "T16+T96+T06+DRAW"
P.part(
    "strip_groove",
    "Groove of the touch strip",
    "panel",
    dict(
        w=D_(108.15, "x 10.21 to 118.36", 0.1),
        d=X_(13.4, SG, "down the face 84.15 to 97.55", 0.2),
        h=est(2.0, "wall of the case in which the groove lies", 0.4),
    ),
    dims=dict(
        opening_w=D_(108.15, None, 0.1),
        opening_d=X_(13.4, SG, None, 0.2),
        opening_corner_r=est(0.05, "sharp ends in the maker pictures", 0.3),
        floor_w=D_(100.35, "x 14.10 to 114.45", 0.15),
        floor_d=X_(12.05, SG, "down the face 84.85 to 96.9", 0.25),
        depth=X_(0.85, "T06+T86+T16", "shift of the floor edges between photos", 0.15),
        end_slope=D_(3.9, "length of the slope at each end", 0.15),
        side_slope=X_(0.7, SG, "width of the steep long sides", 0.2),
    ),
    profile=dict(
        what="shallow trough: flat floor, long gentle slopes at both ends, short steep long sides",
        c="photo",
        src=SG,
        tol=0.15,
        base="2 mm below the top face",
        solids=[
            dict(box=[108.15, 13.4, 2.0], r=0.03),
            dict(
                pts=[[-54.6, 2.01], [54.6, 2.01], [50.17, 1.15], [-50.17, 1.15]],
                d=14,
                within=dict(side=[[-6.8, 2.01], [6.8, 2.01], [6.02, 1.15], [-6.02, 1.15]], w=110),
                cut=True,
            ),
        ],
    ),
    material="plastic, one moulding with the case",
    colour=CASE,
    finish="the same grain as the case",
    mount="part of the case moulding",
    detail=[
        "in light from the side the rear edge throws a thin shadow and the front edge a thin bright line; the ends fade out softly"
    ],
    refs=[
        ("B05", "raking light"),
        ("PSTR", "slanted end close"),
        R_("T16", "whole strip, lit", 64, 92, r=58, r2=10),
        R_("T96", "off", 64, 92, r=58, r2=10),
        ("DRAW", "outline"),
    ],
    build=[
        "Sink the groove into top_cover: floor 100.35 x 12.05 at 0.85 mm, end slopes 3.9 mm, long sides 0.7 mm; soften the upper edges by 0.2 mm; no seam."
    ],
)
P.part(
    "touch_strip",
    "Touch strip: the floor of the groove",
    "strip",
    dict(w=D_(100.35, None, 0.15), d=X_(12.05, SG, None, 0.25), h=est(0.02, "the plastic itself is the touch surface", 0.02)),
    look=dict(type="touch_strip", cap_color=CASE),
    dims=dict(below_top_face=X_(0.85, "T06+T86+T16", None, 0.15)),
    profile=dict(what="flat skin", c="photo", src=SG, tol=0.15, solids=[dict(box=[100.35, 12.05, 0.02], r=0.05)]),
    material="plastic, one moulding with the case",
    colour=CASE,
    finish="the same grain as the case",
    motion=dict(kind="touch", axis="x", fingers=2, src="M20"),
    refs=[("B05", "raking light"), R_("T16", "lit", 64, 92, r=58, r2=10), ("M20", "what it does"), ("DRAW", "outline")],
    build=["Nothing to add: the floor of strip_groove; kept as a piece so that the studio knows the control."],
)
P.part(
    "strip_light",
    "Light of the touch strip",
    "led",
    dict(dia=X_(0.95, "T16+T96", "the maker drawing has 0.76", 0.12), h=est(0.5, "only its face shows", 0.3)),
    look=dict(type="led", on="#fdfcf6", off="#55555a"),
    dims=dict(
        pitch=D_(4.003, "25 lights in line", 0.01),
        opening_dia=X_(1.05, "T16+T96", "small round hole in the case", 0.15),
        below_top_face=est(0.1, "small shadow at the rim", 0.08),
    ),
    profile=dict(
        what="small round window",
        c="photo",
        src="T16+T96",
        tol=0.12,
        base="0.6 mm below the top face",
        solids=[dict(cyl=[0.95, 0.5], bevel=0.08, colour="#8b8b90")],
    ),
    material="clear or milky plastic light guide (est, from its look)",
    colour="#8b8b90",
    finish="smooth",
    light=dict(
        colour="#fdfcf6",
        where="white with a trace of yellow; the place of the finger is blue-white. As a bar they show the value or note",
    ),
    refs=[
        R_("T16", "all lit", 64, 84, r=52, r2=3),
        R_("T96", "off", 64, 84, r=52, r2=3),
        ("PSTR", "close"),
        ("DRAW", "places"),
        ("M20", '"a LED bar indicates the current value"'),
    ],
    build=["Disc 0.95 in a hole of 1.05, 0.1 mm deep; emissive when lit, grey when off."],
)

# ---- rear pieces ----------------------------------------------------------------------------------------------------------
NI_ = "#b9bbbd"
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=X_(10.85, "T36", "nickel frame, x 28.5 to 39.35", 0.2),
        hgt=X_(9.8, "T36", "10.9 to 20.7 mm below the upper edge", 0.2),
        protrude=est(0.0, "sits behind the opening", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        hole=[X_(9.1, "T36", "x 29.6 to 38.7"), X_(8.3, "T36", "11.7 to 20.0 below the upper edge")],
        tongue=[X_(5.6, "T36"), X_(3.0, "T36")],
        recess_depth=est(1.8, "the metal frame lies about as deep as the wall is thick", 0.7),
    ),
    profile=dict(
        what="metal shell with a square hole, its two lower corners cut, tongue inside",
        c="photo",
        src="T36+VREAR",
        tol=0.25,
        base="outside of the rear wall",
        solids=[
            dict(xy=rr(15, 13, 0.4, 0.9, 0), holes=[rr(10.9, 9.85, 0.3)], h=0.5, at=[0, 0, -2.6], colour="#0a0a0b"),
            dict(
                xy=rr(10.85, 9.8, 0.4),
                holes=[[[-4.78, -4.1], [4.33, -4.1], [4.33, 2.6], [2.8, 4.2], [-3.25, 4.2], [-4.78, 2.6]]],
                h=12.0,
                at=[0, 0, -13.8],
                colour=NI_,
                metal=True,
            ),
            dict(box=[9.4, 8.6, 1.0], at=[-0.22, 0.05, -11.0], colour="#7a1218"),
            dict(box=[5.6, 3.0, 8.0], r=0.2, at=[-0.27, 0.4, -10.4], colour="#b3202a"),
        ],
    ),
    material="nickel-plated steel, red plastic inside",
    colour=NI_,
    finish="bright metal",
    standard="USB 2.0 type B receptacle",
    mount="on the circuit board, behind the opening of the case",
    detail=[
        "it does not fill its opening: seen from behind a dark gap of 1.9 mm stays at its right",
        "the cut corners point down",
    ],
    refs=[
        ("T36", "straight from behind"),
        ("VREAR", "close, used unit C"),
        ("B06", "with a plug in it"),
        ("REARD", "maker drawing, number 1"),
        ("M24", "what it is"),
    ],
    build=["Shell 1.8 mm behind the outside of the wall; red inside with a tongue 5.6 x 3.0."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(
        w=X_(7.55, "T36+REARD", "x 64.25 to 71.8", 0.15),
        hgt=X_(3.5, "T36+REARD", "14.0 to 17.5 below the upper edge", 0.15),
        protrude=est(0.0, "an opening in the wall", 0.1),
    ),
    look=dict(type="socket", style="kensington_lock"),
    dims=dict(corner_r=X_(0.8, "T36", None, 0.2), plate_depth=est(1.8, "thickness of the wall", 0.4)),
    profile=dict(
        what="dark chamber behind the slot",
        c="photo",
        src="T36+VREAR",
        tol=0.3,
        base="outside of the rear wall",
        solids=[
            dict(xy=rr(10.5, 6.5, 0.8), holes=[rr(7.7, 3.65, 0.8)], h=1.2, at=[0, 0, -3.2], colour="#0b0b0c"),
            dict(box=[10.5, 6.5, 0.4], r=0.6, at=[0, 0, -8.0], colour="#060607"),
        ],
    ),
    material="plastic, one with the case",
    colour="#0b0b0c",
    finish="dark hole",
    standard="Kensington security slot",
    refs=[
        ("T36", "straight from behind"),
        ("VREAR", "close, used unit C"),
        ("REARD", "maker drawing, number 2"),
        ("M24", "what it is"),
    ],
    build=["Slot 7.55 x 3.5 with round corners; black behind it."],
)

# ---- places: case ---------------------------------------------------------------------------------------------------------
P.place("top_case", "case", F_(CX, None, 0.15), F_(CY, None, 0.15), FOOT)
P.place(
    "top_cover",
    "case.cover",
    F_(160.12, None, 0.2),
    F_(89.71, None, 0.2),
    float(H) - TW,
    parent="case",
    note="same moulding as the case: no seam in reality",
)
P.place("bottom_plate", "case.bottom", X_(BX, "T31", None, 0.15), X_(BY, "T31", None, 0.15), FOOT, parent="case")
for i, q in enumerate(WELL):
    P.place(
        "case_screw",
        f"screw.{i + 1}",
        X_(fx(q[0]), "T31", "middle of its well", 0.15),
        X_(q[1], "T31", None, 0.15),
        est(float(FOOT) + q[3], "floor of the well", 1.5 if q[3] > 5 else 0.7),
        face="bottom",
        parent="case.bottom",
        rot=(12, 40, 71, 25, 5, 33, 80, 52, 18, 64, 9, 47, 29, 76)[i],
    )
for i, (x, y) in enumerate(((26.2, 22.7), (294.7, 22.6), (26.4, 153.6), (294.7, 153.55))):
    P.place("foot", f"foot.{i + 1}", X_(fx(x), "T31", None, 0.15), X_(y, "T31", None, 0.15), 0.0, parent="case.bottom")
P.place(
    "rating_label",
    "case.label",
    X_(LX, "T31", None, 0.2),
    X_(LY, "T31", None, 0.2),
    float(FOOT) - 0.1,
    parent="case.bottom",
    rot=-LT,
)
P.place(
    "seal", "case.seal", X_(fx(242.05), "T31", None, 0.15), X_(93.55, "T31", None, 0.15), float(FOOT) - 0.08, parent="case.bottom"
)
at = lambda x, v, tol=0.05: (D_(round(x, 3), "top drawing", tol), D_(Y(v), "top drawing, turned into plan", tol))
P.place("encoder_base", "encoder.base", X_(43.14, KN, None, 0.1), X_(Y(32.68), KN, None, 0.1), -4.5, on_top=True, parent="case")
P.place("screen_pane", "screen.pane", D_(43.23), D_(Y(13.71)), -0.95, on_top=True, parent="case")
P.place("strip_groove", "strip.groove", D_(64.283), D_(Y(90.85)), -2.0, on_top=True, parent="case")

# ---- places: controls -----------------------------------------------------------------------------------------------------
SZ = dict(key_wide=(32.05, 7.94), key_low=(23.96, 7.94), key_square=(9.84, 7.94), key_tall=(23.97, 14.30))


def put(part, id, x0, v0, section, name, ref, **kw):
    w, d = SZ[part]
    P.put(part, id, at(x0 + w / 2, v0 + d / 2), section, name, manual_ref=ref, **kw)


put("key_square", "project", 10.22, 9.9, "browser", "Project key (maker sign)", "browser 1", cap_icon="brand")
put("key_square", "favorites", 10.22, 21.98, "browser", "Favorites key", "browser 2", cap_icon="star")
put("key_square", "browser", 10.22, 34.06, "browser", "Browser key", "browser 3", cap_icon="search")
for id, x, v, t, s, n, r in (
    ("volume", 66.29, 9.9, "VOLUME", "[Velocity]", "Volume, with SHIFT or in Step mode: velocity", "edit 3"),
    ("swing", 66.29, 21.98, "SWING", "[Position]", "Swing; in Step mode: position", "edit 3"),
    ("tempo", 66.29, 34.06, "TEMPO", "[Tune]", "Tempo; in Step mode: tune", "edit 3"),
    ("plug_in", 94.32, 9.9, "PLUG-IN", "Macro", "Plug-in; with SHIFT: macro", "edit 4"),
    ("sampling", 94.32, 21.98, "SAMPLING", None, "Sampling", "edit 5"),
):
    put("key_low", id, x, v, "edit", n, r, cap_text=t, **({"sublabel": s} if s else {}))
put("key_square", "arrow_left", 94.32, 34.06, "edit", "Arrow left", "edit 6", cap_icon="arrow_left")
put("key_square", "arrow_right", 108.43, 34.06, "edit", "Arrow right", "edit 6", cap_icon="arrow_right")
P.put(
    "encoder",
    "encoder",
    (X_(43.14, KN, None, 0.08), X_(Y(32.68), KN, None, 0.08)),
    "edit",
    "Encoder: turn and push",
    manual_ref="edit 2",
)
yl = Y(13.895)
P.put(
    "lcd",
    "screen",
    (X_(43.215, "T96+B03+T01", None, 0.1), X_(yl, "T96+B03+T01", None, 0.1)),
    "edit",
    "Display",
    manual_ref="edit 1",
    z_base=round(topz(yl) - 1.27, 3),
)
for id, x, v, t, s, n in (
    ("pitch", 10.22, 67.84, "PITCH", None, "Strip mode: pitch bend"),
    ("mod", 38.26, 67.88, "MOD", None, "Strip mode: modulation"),
    ("perform", 66.29, 67.88, "PERFORM", "FX Select", "Strip mode: Perform FX; with SHIFT: choose the effect"),
    ("notes", 94.32, 67.88, "NOTES", None, "Strip mode: notes"),
):
    put("key_low", id, x, v, "performance", n, "performance 1", cap_text=t, **({"sublabel": s} if s else {}))
ys = Y(90.875)
P.put(
    "touch_strip",
    "smart_strip",
    (D_(64.275), D_(ys)),
    "performance",
    "Touch strip",
    manual_ref="performance 2",
    z_base=round(topz(ys) - 0.85, 3),
)
for k in range(25):
    P.put(
        "strip_light",
        f"strip_light.{k + 1}",
        at(16.149 + 4.003 * k, 81.95),
        "performance",
        f"Strip light {k + 1}",
        z_base=round(topz(Y(81.95)) - 0.6, 3),
    )
for id, x, v, t, s, n, r in (
    ("group", 10.22, 111.5, "GROUP", None, "Group; with SHIFT: Step mode", 3),
    ("auto", 38.26, 111.6, "AUTO", None, "Auto: record modulation", 4),
    ("lock", 66.29, 111.6, "LOCK", None, "Lock: snapshot of all settings", 5),
    ("note_repeat", 94.32, 111.6, "NOTE REPEAT", "Arp", "Note Repeat; with SHIFT: arpeggiator", 6),
):
    put("key_tall", id, x, v, "performance", n, f"performance {r}", cap_text=t, **({"sublabel": s} if s else {}))
for part, id, x, v, t, s, n, r in (
    ("key_low", "restart", 10.22, 140.31, "RESTART", "Loop", "Restart; with SHIFT: loop", 4),
    ("key_low", "erase", 38.26, 140.35, "ERASE", "Replace", "Erase; with SHIFT: replace", 5),
    ("key_low", "tap", 66.29, 140.35, "TAP", "Metro", "Tap tempo; with SHIFT: metronome", 6),
    ("key_low", "follow", 94.32, 140.35, "FOLLOW", "Grid", "Follow; with SHIFT: grid", 7),
    ("key_tall", "play", 10.22, 152.11, "PLAY", None, "Play", 1),
    ("key_tall", "rec", 38.26, 152.11, "REC", "Count-In", "Record; with SHIFT: count-in", 2),
    ("key_tall", "stop", 66.29, 152.11, "STOP", None, "Stop", 3),
    ("key_tall", "shift", 94.32, 152.11, "SHIFT", None, "Shift", 8),
):
    put(
        part,
        id,
        x,
        v,
        "transport",
        n,
        f"transport {r}",
        cap_text=t,
        light={"play": GREEN, "rec": RED}.get(id, WHITE),
        **({"sublabel": s} if s else {}),
    )
for id, part, x, v, t, s, n, r in (
    ("fixed_vel", "key_low", 138.36, 9.9, "FIXED VEL", "16 Vel", "Fixed velocity; with SHIFT: 16 velocities", 14),
    ("scene", "key_tall", 138.54, 25.92, "SCENE", "Section", "Scene; with SHIFT: section", 8),
    ("pattern", "key_tall", 138.54, 43.95, "PATTERN", None, "Pattern", 7),
    ("events", "key_tall", 138.54, 61.98, "EVENTS", None, "Events", 6),
    ("variation", "key_tall", 138.54, 80.0, "VARIATION", "Navigate", "Variation; with SHIFT: navigate", 5),
    ("duplicate", "key_tall", 138.54, 98.03, "DUPLICATE", "Double", "Duplicate; with SHIFT: double", 4),
    ("select", "key_tall", 138.54, 116.06, "SELECT", None, "Select", 3),
    ("solo", "key_tall", 138.54, 134.08, "SOLO", None, "Solo", 2),
    ("mute", "key_tall", 138.54, 152.11, "MUTE", "Choke", "Mute; with SHIFT: choke", 1),
    ("pad_mode", "key_wide", 170.23, 10.03, "PAD MODE", None, "Pad mode", 10),
    ("keyboard", "key_wide", 206.27, 10.03, "KEYBOARD", None, "Keyboard mode", 11),
    ("chords", "key_wide", 242.33, 10.03, "CHORDS", None, "Chords mode", 12),
    ("step", "key_wide", 278.19, 10.03, "STEP", None, "Step mode", 13),
):
    put(part, id, x, v, "pad modes", n, f"pads {r}", cap_text=t, **({"sublabel": s} if s else {}))
PADX, PADV = [186.48, 222.475, 258.455, 294.45], [150.245, 114.195, 78.14, 42.09]
PF = [
    "Undo",
    "Redo",
    "Step Undo",
    "Step Redo",
    "Quantize",
    "Quantize 50%",
    "Nudge <",
    "Nudge >",
    "Clear",
    "Clear Auto",
    "Copy",
    "Paste",
    "Semitone -",
    "Semitone +",
    "Octave -",
    "Octave +",
]
LIT = [
    "#f87a90",
    "#fdf0b0",
    "#7fe4ff",
    "#7fe4ff",
    "#f887a4",
    "#fdf6c0",
    "#fb8f94",
    "#fb8f94",
    "#fb8f8c",
    "#fb9a90",
    "#fb9a90",
    "#f98aa8",
    "#8fb4ff",
    "#86dcff",
    "#86dcff",
    "#86dcff",
]
for n in range(16):
    P.put(
        "pad",
        f"pad.{n + 1}",
        at(PADX[n % 4], PADV[n // 4]),
        "pads",
        f"Pad {n + 1}; with SHIFT: {PF[n]}",
        manual_ref="pads 9",
        cap_text=str(n + 1),
        light=LIT[n],
        sublabel=PF[n],
        **({"group_label": "ABCDEFGH"[(n - 8 + 4) % 8]} if n > 7 else {}),
    )
rear = lambda part, id, x, w, name, ref: P.put(
    part,
    id,
    (X_(x, "T36", "straight rear photo", 0.15), X_(round(float(FOOT) + WZ(w), 3), "T36", f"{w} mm below the upper edge", 0.15)),
    "rear",
    name,
    face="rear",
    face_y=WY(w),
    manual_ref=ref,
)
rear("usb_b", "rear.usb", 33.925, 15.8, "USB to the computer", "rear 1")
rear("lock_slot", "rear.lock", 68.025, 15.75, "Lock slot", "rear 2")

# ---- printing: words and signs in the keys --------------------------------------------------------------------------------------
LG = "T01+T91+CHEAT"
CAP = 2.03  # height of a capital in both weights


def word(id, text, x0, v0, x1, v1, thin=False, lit=DIM, off=OFF):
    P.text(
        text,
        [x0, Y(v0), x1, Y(v1)],
        LG,
        on=id,
        color=lit,
        color_off=off,
        color_active=WHITE if lit == DIM else lit,
        size_mm=CAP,
        text_size=2.84,
        font="Roboto Thin" if thin else "Roboto Medium",
        stroke_mm=0.2 if thin else 0.37,
    )


W_ = {
    "volume": [("VOLUME", 67.47, 10.92, 78.96, 13.0), ("[Velocity]", 67.46, 13.73, 79.04, 16.8)],
    "plug_in": [("PLUG-IN", 95.44, 10.95, 106.35, 13.0), ("Macro", 95.37, 14.08, 103.25, 16.25)],
    "fixed_vel": [("FIXED VEL", 139.51, 11.18, 153.51, 13.27), ("16 Vel", 139.71, 14.27, 147.28, 16.53)],
    "pad_mode": [("PAD MODE", 171.40, 11.01, 185.81, 13.15)],
    "keyboard": [("KEYBOARD", 207.52, 10.91, 222.12, 12.98)],
    "chords": [("CHORDS", 243.66, 10.78, 255.03, 12.81)],
    "step": [("STEP", 279.39, 10.90, 286.41, 12.86)],
    "swing": [("SWING", 67.64, 22.95, 76.59, 25.01), ("[Position]", 67.56, 25.71, 79.44, 28.61)],
    "sampling": [("SAMPLING", 95.55, 22.96, 109.90, 25.03)],
    "tempo": [("TEMPO", 67.61, 35.03, 77.27, 37.06), ("[Tune]", 67.57, 37.84, 75.36, 40.69)],
    "scene": [("SCENE", 139.77, 27.27, 148.47, 29.32), ("Section", 139.71, 30.44, 149.01, 32.52)],
    "pattern": [("PATTERN", 139.76, 45.25, 151.79, 47.22)],
    "events": [("EVENTS", 139.82, 63.23, 149.64, 65.23)],
    "variation": [("VARIATION", 139.92, 81.25, 154.49, 83.25), ("Navigate", 140.01, 84.42, 151.02, 87.0)],
    "duplicate": [("DUPLICATE", 139.79, 99.33, 154.71, 101.40), ("Double", 139.79, 102.43, 148.39, 104.60)],
    "select": [("SELECT", 139.87, 117.46, 149.89, 119.48)],
    "solo": [("SOLO", 139.81, 135.42, 146.92, 137.48)],
    "mute": [("MUTE", 139.96, 153.63, 147.39, 155.59), ("Choke", 139.87, 156.69, 147.66, 158.89)],
    "pitch": [("PITCH", 11.64, 69.40, 19.62, 71.38)],
    "mod": [("MOD", 39.64, 69.45, 45.69, 71.44)],
    "perform": [("PERFORM", 67.66, 69.48, 80.51, 71.48), ("FX Select", 67.61, 72.42, 79.31, 74.56)],
    "notes": [("NOTES", 95.65, 69.48, 104.55, 71.48)],
    "group": [("GROUP", 11.65, 112.88, 21.07, 114.88)],
    "auto": [("AUTO", 39.81, 112.78, 46.83, 114.82)],
    "lock": [("LOCK", 67.60, 112.92, 74.45, 115.0)],
    "note_repeat": [("NOTE REPEAT", 95.52, 113.20, 114.47, 115.23), ("Arp", 95.54, 116.05, 100.17, 118.88)],
    "restart": [("RESTART", 11.67, 141.45, 23.74, 143.46), ("Loop", 11.64, 144.63, 17.65, 147.16)],
    "erase": [("ERASE", 39.51, 141.45, 47.99, 143.45), ("Replace", 39.49, 144.50, 49.43, 147.10)],
    "tap": [("TAP", 67.59, 141.44, 72.71, 143.43), ("Metro", 67.52, 144.55, 74.74, 146.64)],
    "follow": [("FOLLOW", 95.45, 141.45, 106.62, 143.52), ("Grid", 95.42, 144.50, 100.45, 146.76)],
    "play": [("PLAY", 13.98, 153.36, 20.77, 155.42)],
    "rec": [("REC", 42.07, 153.40, 47.10, 155.45), ("Count-In", 39.46, 156.44, 50.29, 158.69)],
    "stop": [("STOP", 70.07, 153.47, 77.23, 155.53)],
}
for id, L in W_.items():
    for i, q in enumerate(L):
        word(id, *q, thin=i > 0, lit={"play": GREEN, "rec": RED, "stop": WHITE}.get(id, DIM))
P.print(
    "printed_fill",
    [95.50, Y(153.44), 104.89, Y(156.83)],
    LG,
    on="shift",
    color="#ebf9ec",
    color_off="#8495a8",
    corner_r=0.45,
    what="light box round SHIFT, always lit; the letters stay dark",
)
P.text(
    "SHIFT",
    [96.21, Y(154.15), 104.27, Y(156.12)],
    LG,
    on="shift",
    color="#1c1c1f",
    size_mm=CAP,
    text_size=2.84,
    font="Roboto Medium",
    stroke_mm=0.37,
)


def icon(id, name, outlines, lit=DIM, off=SIGN_OFF, **kw):
    pts = [[[round(x, 3), Y(v)] for x, v in q] for q in outlines]
    xs = [p[0] for q in pts for p in q]
    vs = [p[1] for q in pts for p in q]
    e = (kw.get("line_mm") or 0) / 2
    P.print(
        "printed_icon",
        [min(xs) - e, min(vs) - e, max(xs) + e, max(vs) + e],
        LG,
        on=id,
        icon=name,
        outlines=pts,
        color=lit,
        color_off=off,
        color_active=WHITE if lit == DIM else lit,
        **kw,
    )


star = [
    (
        15.23 + (2.04 if k % 2 == 0 else 0.78) * math.sin(math.pi * k / 5),
        25.85 - (2.04 if k % 2 == 0 else 0.78) * math.cos(math.pi * k / 5),
    )
    for k in range(10)
]
icon("favorites", "star with five points", [star])


def bar(x0, v0, x1, v1, w):  # a straight stroke with flat ends as an outline
    n = math.hypot(x1 - x0, v1 - v0)
    a, b = -(v1 - v0) / n * w / 2, (x1 - x0) / n * w / 2
    return [(x0 + a, v0 + b), (x1 + a, v1 + b), (x1 - a, v1 - b), (x0 - a, v0 - b)]


lens_ = [
    bar(
        15.22 + 1.41 * math.sin(math.radians(a)),
        37.97 - 1.41 * math.cos(math.radians(a)),
        15.22 + 1.41 * math.sin(math.radians(a + 16)),
        37.97 - 1.41 * math.cos(math.radians(a + 16)),
        0.40,
    )
    for a in range(0, 360, 15)
]
icon(
    "browser",
    "list of three bars and a magnifier",
    lens_
    + [
        bar(16.22, 38.97, 17.20, 39.86, 0.42),
        bar(12.62, 36.57, 13.95, 36.57, 0.40),
        bar(12.62, 37.97, 13.25, 37.97, 0.40),
        bar(12.62, 39.40, 13.90, 39.40, 0.40),
    ],
)
icon("arrow_left", "triangle, points left", [[(100.25, 36.96), (100.25, 39.54), (98.39, 38.25)]])
icon("arrow_right", "triangle, points right", [[(112.51, 36.88), (112.51, 39.44), (114.40, 38.16)]])
icon("play", "triangle, points right", [[(11.53, 153.45), (11.53, 155.31), (12.98, 154.38)]], lit=GREEN)
icon("stop", "square", [[(67.47, 153.62), (69.17, 153.62), (69.17, 155.36), (67.47, 155.36)]], lit=WHITE)
P.print(
    "printed_dots",
    [39.47, Y(153.55), 41.17, Y(155.25)],
    LG,
    on="rec",
    points=[[40.32, Y(154.40)]],
    dot_mm=1.70,
    color=RED,
    color_off=SIGN_OFF,
    what="record dot",
)
arc = lambda cx, cv, r, a0, a1: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 5)), 3),
        Y(cv + r * math.sin(math.radians(a0 + (a1 - a0) * i / 5))),
    ]
    for i in range(6)
]
P.print(
    "printed_path",
    [51.51, Y(145.77), 56.09, Y(147.37)],
    LG,
    on="erase",
    points=[[51.55, Y(145.87)]] + arc(55.42, 146.44, 0.57, -90, 0) + [[55.99, Y(147.33)]],
    line_mm=0.18,
    color=DIM,
    color_off=OFF,
    what="hook that leads down to the REC key: ERASE and REC belong together for Replace",
)
P.print(
    "printed_path",
    [51.59, Y(152.91), 56.28, Y(154.54)],
    LG,
    on="rec",
    points=[[51.62, Y(154.43)]] + arc(55.60, 153.86, 0.57, 90, 0) + [[56.17, Y(152.95)]],
    line_mm=0.20,
    color=RED,
    color_off=OFF,
    what="hook that comes from the ERASE key",
)
P.brand(
    [13.02, Y(11.83), 17.09, Y(15.82)],
    LG,
    "maker sign on the Project key: a disc in a ring, 4.0 mm wide, lit like the lettering",
    on="project",
    color=DIM,
)
P.brand(
    [9.75, Y(51.5), 59.65, Y(58.1)],
    "T01+T91+T96",
    "maker sign and product word in white, one line, letters 5.4 mm high, printed on the case",
    colour="#f3f8f8",
)

PW = {
    13: [(171.94, 27.84, 174.89, 29.94), (175.99, 27.84, 189.75, 29.96), (198.94, 27.94, 200.65, 29.96)],
    14: [(208.04, 27.86, 211.04, 29.87), (212.09, 27.82, 226.57, 29.91), (235.32, 27.87, 236.75, 29.87)],
    15: [(244.06, 27.77, 247.02, 29.81), (248.14, 27.76, 258.54, 29.86), (271.29, 27.82, 272.86, 29.87)],
    16: [(280.09, 27.82, 283.06, 29.86), (284.17, 27.79, 295.29, 29.86), (307.32, 27.87, 308.81, 29.87)],
    9: [(171.85, 64.18, 173.20, 66.23), (174.37, 64.05, 180.92, 66.23), (199.42, 64.05, 200.75, 66.10)],
    10: [(208.07, 64.05, 211.02, 66.08), (212.17, 63.95, 225.52, 66.08), (235.54, 63.95, 236.79, 65.97)],
    11: [(244.21, 63.87, 246.79, 65.85), (248.31, 63.78, 254.57, 66.47), (271.37, 63.83, 272.97, 65.88)],
    12: [(280.29, 63.95, 283.26, 66.0), (284.42, 63.95, 291.49, 66.02), (307.32, 63.95, 308.92, 66.0)],
    5: [(171.85, 100.32, 173.19, 102.38), (174.34, 100.28, 185.62, 102.63)],
    6: [(208.15, 100.23, 209.49, 102.25), (210.64, 100.13, 228.04, 102.50)],
    7: [(244.17, 100.07, 245.59, 102.08), (246.77, 99.93, 257.09, 102.65)],
    8: [(280.27, 100.03, 281.61, 102.08), (282.84, 99.93, 293.22, 102.67)],
    1: [(172.0, 136.67, 172.85, 138.62), (174.42, 136.50, 180.87, 138.65)],
    2: [(208.17, 136.60, 209.55, 138.63), (210.75, 136.47, 217.0, 138.63)],
    3: [(244.22, 136.40, 245.59, 138.43), (246.72, 136.23, 259.87, 138.97)],
    4: [(280.19, 136.32, 281.66, 138.32), (282.69, 136.17, 295.67, 138.85)],
}
for n, L in PW.items():
    for i, (q, t) in enumerate(zip(L, (str(n), PF[n - 1], "EFGHABCD"[n - 9] if n > 8 else ""))):
        P.text(
            t,
            [q[0], Y(q[1]), q[2], Y(q[3])],
            "T01+T91",
            on=f"pad.{n}",
            color="#17181a",
            size_mm=CAP,
            text_size=2.84,
            font="Roboto Bold" if i == 0 else "Roboto Regular",
            stroke_mm=0.40 if i == 0 else 0.27,
        )

# rear wall
rz_ = lambda x0, w0, x1, w1: [x0, round(float(FOOT) + WZ(w1), 2), x1, round(float(FOOT) + WZ(w0), 2)]
P.text("USB", rz_(30.3, 5.1, 35.7, 7.3), "T36", face="rear", color="#e9ecec", size_mm=2.03, text_size=2.84, font="Roboto Medium")
P.print(
    "printed_icon",
    rz_(66.7, 7.9, 69.25, 11.4),
    "T36",
    face="rear",
    color="#e9ecec",
    icon="padlock with a K in it",
    what="lock sign over the lock slot",
)
P.brand(rz_(286.0, 7.6, 310.5, 25.1), "T36+REARD", "maker sign in white, 24.5 x 17.5 mm", face="rear", colour="#f3f8f8")

# ---- the words on the screen, lights, lettering --------------------------------------------------------------------------------
P.extra["screens"] = dict(
    shows="name of the group, sound, project or parameter in the upper line, its value or number in the lower one; an underlined or boxed mark at the end of a line",
    colours=dict(
        pixels="#eef3ff", ground="#0c1020", off="#0c1020 in the dark, brown-grey #a98f86 where it mirrors a bright room (T96)"
    ),
    src="B03+T01+PSCR+M19",
)
P.extra["lettering"] = dict(
    typeface="Roboto (the vector shapes of the cheat sheet match it): Medium for the first word of a key, Thin for the second, Bold for pad numbers, Regular for pad words",
    capital_mm=2.03,
    stroke_mm=dict(medium=0.37, thin="0.08 in the drawing, looks about 0.2 when lit", bold=0.40),
    first_word="starts 1.2 to 1.4 mm from the left edge of the key and 0.9 to 1.3 mm from its rear edge",
    second_word="1.1 mm under the first",
    spread="the review unit (B01, early 2018) has the same words set 7 to 12 % narrower: another print run",
    src="CHEAT+T01+T91+B01",
)
P.extra["light_states"] = dict(
    keys_off=f"lettering {OFF}, signs {SIGN_OFF}, SHIFT box #8495a8",
    keys_dim=f"{DIM}: unit on, key not active",
    keys_active=f"{WHITE} with a narrow yellow halo (#e8dc6a)",
    play=f"{GREEN}, core almost white",
    rec=f"{RED}, also Count-In and the hook",
    shift_box="#ebf9ec, always lit while the unit is on",
    strip="white with a trace of yellow; the light at the finger blue-white",
    pads=dict(
        off=PADC,
        lit="middle nearly white, rim in the colour, walls fully coloured",
        as_photographed={str(n + 1): LIT[n] for n in range(16)},
        rim_as_photographed=dict(red="#f45b72", yellow="#f3cf9a", blue="#5fc0f5", violet="#8f9af5"),
    ),
    src="T01+T91+T16+T21+T96",
)
P.extra["regular_layout"] = dict(
    pad_columns_x=PADX,
    pad_rows_down_the_face=PADV,
    pad_pitch=[35.99, 36.05],
    strip_lights=dict(first_x=16.149, pitch=4.003, down_the_face=81.95),
    plan="y = 0.997945 v + 2.0765, v = place down the leaning top face from its rear edge",
    left_columns_x0=[10.22, 38.26, 66.29, 94.32],
    mode_column_x0=138.54,
)
P.extra["top_panel"] = dict(
    note='prints with "on" lie on the top of that key or pad; color = unit on, color_active = key active, color_off = unit off. Every word box was measured on two photos of one unit (0.1 mm); the words of the unit are not perfectly in line with each other (up to 0.25 mm), keep that'
)
lb = lambda u0, v0, u1, v1: [lab(u1, v0)[0], lab(u0, v0)[1], lab(u0, v1)[0], lab(u1, v1)[1]]
bp = lambda kind, rect, what, **k: dict(kind=kind, rect=[round(q, 2) for q in rect], what=what, src="T31", **k)
P.extra["bottom_panel"] = dict(
    note="x from the player's left, y from the rear, as on the top: seen from below the words run from high x to low x, their tops toward the rear. Places +- 0.15 mm; the label is turned by 0.7 degrees",
    prints=[
        bp("brand_mark", lb(165, 97, 812, 182), "maker sign and large product name in white"),
        bp("printed_text", lb(183, 218, 793, 262), "capitals 2.1 mm high", text="Model: Maschine Mikro MK3", color="#f0f0f0"),
        bp("printed_text", lb(374, 300, 600, 343), "one line", text="Designed by", color="#f0f0f0"),
        bp("printed_text", lb(160, 350, 815, 388), "one line", text="NATIVE INSTRUMENTS in Germany.", color="#f0f0f0"),
        bp("printed_text", lb(297, 401, 676, 440), "one line", text="Assembled in China.", color="#f0f0f0"),
        bp("brand_mark", lb(163, 503, 270, 579), "maker sign: leave blank"),
        bp("printed_fill", lb(335, 483, 340, 600), "thin upright line", color="#f0f0f0"),
        bp("approval_mark", lb(404, 502, 518, 585), "CE"),
        bp("approval_mark", lb(567, 505, 685, 585), "FCC"),
        bp("approval_mark", lb(724, 488, 812, 577), "crossed-out bin"),
        bp("printed_fill", lb(732, 597, 803, 613), "bar under the bin", color="#f0f0f0"),
        bp(
            "printed_text",
            lb(147, 650, 1019, 688),
            "small line",
            text="This device complies with CAN ICES-003(B) / NMB-3(B).",
            color="#f0f0f0",
        ),
        bp(
            "printed_text",
            lb(147, 693, 1579, 818),
            "three small lines, spelled as on the unit",
            text=[
                "This device complies with Part15 of the FCC rules. Operation is subject to the following two",
                "conditions: (1) This device may not cause harmful interference, and (2) this device must",
                "accept any interference recieved, including interference that may cause undesired operation.",
            ],
            color="#f0f0f0",
        ),
        bp("printed_fill", lb(929, 96, 1695, 366), "white sticker, corner radius 0.9", color="#f2f2f2"),
        bp("printed_text", lb(958, 115, 1440, 152), "black", text="MASCHINE MIKRO MK3 HW", color="#141414"),
        bp(
            "printed_text",
            lb(958, 163, 1318, 198),
            "black; a number follows below: leave it out",
            text="Hardware Serial:",
            color="#141414",
        ),
        bp("barcode", lb(957, 247, 1623, 348), "bar code: use plain bars, no real number"),
        bp("approval_mark", lb(1540, 120, 1618, 192), "round inspection sign, black"),
        bp("printed_fill", lb(920, 421, 1685, 622), "white sticker, corner radius 0.9", color="#f2f2f2"),
        bp("printed_text", lb(1452, 437, 1613, 466), "black", text="Device ID", color="#141414"),
        bp("barcode", lb(970, 500, 1578, 598), "bar code: use plain bars, no real number"),
        bp("printed_text", [fx(235.9), 90.75, fx(248.0), 93.4], "on the round seal", text="DO NOT", color="#f0f0f0"),
        bp("printed_text", [fx(237.75), 94.9, fx(246.55), 97.5], "on the round seal", text="OPEN", color="#f0f0f0"),
    ],
)

# ---- checks, cameras, texts --------------------------------------------------------------------------------------------------
P.check("width over the upper edges", W, 320, "MAKER")
P.check("depth, lower rear edge to upper front edge", D, 177, "MAKER")
P.check("height, desk to the rim of the encoder", float(FOOT) + 41.5, 45, "MAKER", 2)
CN = dict(
    T01="photo from the front left",
    T91="photo from the front right",
    T96="photo from the front right, switched off",
    T86="photo from behind above",
    T06="photo from the rear left",
    T11="photo of the left end from above",
    T16="close-up photo of encoder, strip and transport keys",
    T21="close-up photo of the pads",
)
for k in CAMS:
    P.camera_file(k, f"work/cam-{k.lower()}.json", CN[k])
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        json.load(open(f"{RAW}/work/flat.json")).get("key", "MTOP"), "work/flat.json", "layout laid over a straight picture"
    )
P.gaps = [
    "Height of the pads: 2.50 in the maker line drawing and 2.46 to 2.71 at the pad edges in close-ups, but the print on them lies at 2.2 mm by the shift between three photos. 2.5 is kept, +- 0.2.",
    "Published height 45 mm; measured from the desk to the rim of the encoder 44.35 mm. The maker rounds or measures with thicker feet; the feet are soft.",
    "Lean of the end walls: 0.65 mm left and 0.3 mm right in the joint fit, about 1.2 mm for both together in the straight rear photo.",
    "Hidden sizes, only estimated: thickness of the top (2.0), depth of the screw wells, thickness of the screen pane, shaft inside the encoder cap, travel of keys, pads and encoder.",
    "Material names: no source names the plastics. The look is measured, the names are the usual ones.",
    "Clicks of the encoder in one turn: no source names them.",
    "Serial numbers and bar codes were left out on purpose.",
    "Later units have another label and no round seal (NEWL); the review unit B01 has slightly narrower lettering. The packet follows the unit of the Thomann photos.",
]
P.brief = dict(
    summary="A flat black wedge, 320 mm wide and 177 mm deep, 34 mm high at the rear and 23 mm at the front, made of one plain satin moulding with crisp edges and no visible screw. The right half is a field of sixteen large milky pads that glow from within; round them and at the left lie low, soft, slightly darker rubber keys whose words are the only light. At the upper left one tall fluted encoder stands beside a narrow mirror-black screen; under it runs a shallow touch groove with twenty-five tiny white lights.",
    start_from="Maschine MK3 packet when it exists: same family (pads, keys, strip), but its own top plate, two large screens and eight knobs. Do not reuse sizes without checking.",
    new_shapes=[
        "Wedge case with front and rear walls square to the leaning top, so the top front edge overhangs by 0.6 mm and the rear foot line stands out by 2 mm.",
        "Encoder cap: 34 round flutes, 45 degree chamfer, shallow dish, smooth skirt and a wide conical flange in a dark ring gap.",
        "Touch groove with 3.9 mm long slopes at the ends and short steep sides, same moulding as the top.",
        "Pads as upright soft-edged cushions lit from the middle.",
        "Low rubber keys with cut-out lettering.",
    ],
    order=[
        "case walls and top as one mesh, openings",
        "bottom plate, wells, screws, feet, label, seal",
        "keys, then their lettering as light windows",
        "pads with a light under each",
        "encoder and its pocket",
        "screen pane and screen",
        "groove and lights",
        "rear socket, slot and print",
    ],
)
P.play = [
    "Pads 1 to 16: play sounds; with SHIFT the printed second function. Lit in the colour of the sound, dim when it is not chosen.",
    "PAD MODE, KEYBOARD, CHORDS, STEP: what the pads play; the active one is fully lit.",
    "FIXED VEL: all hits equally loud; with SHIFT 16 velocities of one sound.",
    "SCENE to MUTE: hold or press to give the pads another job; the active key is fully lit.",
    "Encoder: turn to scroll or change a value, push to load or confirm; the screen shows name and value.",
    "VOLUME, SWING, TEMPO: the encoder changes that value; one of them is lit while active.",
    "PITCH, MOD, PERFORM, NOTES: job of the touch strip; the lights above it show value or note.",
    "NOTE REPEAT: hold for repeats; with SHIFT arpeggiator. LOCK: stores a snapshot, second press brings it back.",
    "Transport: PLAY lights green, REC red, STOP white; SHIFT adds the second word of every key.",
    "Star: favourites; list and magnifier: browser; maker sign: projects.",
]
if __name__ == "__main__":
    OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(0 if P.write(OUT) else 1)
