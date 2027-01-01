"""XDJ-R1 packet. Run:  python3 tools/packet.py   (needs the measuring kit and the private raw folder; see sources.json)

Places: x from the left end, y from the rear edge of the silver band toward the player, z above the desk. The panel is level (z 87.5).
Deck 2 is deck 1 moved by 385.139 mm; the mixer lies between them. The rear drawing is mirrored: x here is always as seen from above.
Printed words: drawn place moved to the place in the maker's straight render (they differ by up to 2 mm); controls: drawn place.
Case pieces are given as solids in coordinates of the whole unit: x and y from its middle, heights from the desk."""

import json, math, os, re, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-xdj-r1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/XDJ-R1_DRI1083_manual.pdf"
P.source("M13", MAN, page=13, title="Operating instructions p.13: top view drawing", tag="drw", tol=0.15)
P.source("M10", MAN, page=10, title="Operating instructions p.10: rear view drawing", tag="drw", tol=0.2)
for n, t in ((4, "mounting of the tablet stand"), (14, "deck controls"), (17, "browse section"), (18, "mixer section and front")):
    P.source(f"M{n}", MAN, page=n, title=f"Operating instructions p.{n}: {t}")
for n, t in (
    (3, "exploded view, top, keys and boards"),
    (4, "exploded view, base, front panel, rear board"),
    (5, "part numbers of the outside pieces"),
):
    P.source(f"SV{n}", "service/xdjr1.pdf", page=n, title=f"Service manual p.{41 + n}: {t}")
P.source(
    "MD",
    url="https://www.manualsdir.com/manuals/486148/pioneer-xdj-r1.html?page=11",
    title="Specifications page of the operating instructions: size, weight, power",
)
P.source("SALES", "manual/xdj_r1_salessheet.pdf", page=1, title="Maker sales sheet: size and weight in inches and pounds")
for k, f, t in (
    ("TOP", "pioneerdj_xdj-r1_1.png", "Maker render, straight from above"),
    ("HERO", "pioneerdj_xdj-r1_2.png", "Maker render, front right angle"),
    ("REAR", "pioneerdj_xdj-r1_3.png", "Maker render, straight rear view, 4.815 px per mm"),
    ("FRONT", "pioneerdj_xdj-r1_6.png", "Maker render, front from above, with the tablet stand"),
    ("SET4", "pioneerdj_xdj-r1_4.png", "Maker render, with accessories"),
    ("SET5", "pioneerdj_xdj-r1_5.png", "Maker render, angle"),
    ("DIAG", "diagram_XDJ-R1_p1.jpg", "Maker hardware diagram"),
    ("U_TOP", "imageflux_1796804427467.jpg", "Used unit from above at an angle"),
    ("U_2", "imageflux_1796804439833.jpg", "Used unit, left deck"),
    ("U_3", "imageflux_1796804452871.jpg", "Used unit, mixer"),
    ("U_4", "imageflux_1796804463426.jpg", "Used unit, right deck"),
    ("U_FL", "imageflux_1796804476678.jpg", "Used unit, front wall, left half"),
    ("U_FR", "imageflux_1796804495109.jpg", "Used unit, front wall, right half"),
    ("U_END", "imageflux_1796804511031.jpg", "Used unit, straight end"),
    ("U_RR", "imageflux_1796804522855.jpg", "Used unit, rear wall, right half"),
    ("U_RL", "imageflux_IMG_20261209_171719.jpg", "Used unit, rear wall, left half"),
    ("U_5", "imageflux_IMG_20261209_171739.jpg", "Used unit, underside"),
    ("M_1", "marktplaats_16dbe3f3-3564-4eab-99ad-9faee70fad61.jpg", "Second used unit"),
):
    P.source(k, "photo/" + f, title=t)

# ---- frame and helpers ---------------------------------------------------------------------------------------------------
W, D, H, FOOT = (
    pub(623, "MD"),
    drw(307.5, "M13", "rear to front edge of the silver band", 0.4),
    drw(87.5, "M10", "desk to the level panel", 0.3),
    drw(4.0, "M10", None, 0.4),
)
HZ, HX, HY, DX = 87.5, 311.5, 307.5 / 2, 385.139
T, R = P.drawing("work/top.json", "M13"), P.drawing("work/rear.json", "M10")
m = lambda v, how=None, tol=0.15: drw(v, "M13", how, tol)
r = lambda v, how=None, tol=0.2: drw(v, "M10", how, tol)
hs = lambda v, how="read in the two solved renders", tol=0.4: photo(v, "HERO+FRONT", how, tol)
fr = lambda v, how="solved front render", tol=0.8: photo(v, "FRONT", how, tol)


def at(x, y, tol=0.12):
    return (m(round(x, 2), "middle", tol), m(round(y, 2), "middle", tol))


X, Y = lambda x: round(float(x) - HX, 2), lambda y: round(float(y) - HY, 2)
XY = lambda L: [[X(a), Y(b)] for a, b in L]


def solids(*q, src, tol=0.3, c="drw", **kw):
    return dict(kind="solids", solids=[s for s in q if s], c=c, src=src, tol=tol, **kw)


def block(x0, x1, y0, y1, z0, z1, rr=0, **k):
    return dict(
        dict(box=[round(x1 - x0, 2), round(y1 - y0, 2), round(z1 - z0, 2)], r=rr, at=[X((x0 + x1) / 2), Y((y0 + y1) / 2), z0]),
        **k,
    )


def wallbox(x0, x1, z0, z1, y0, y1, rr=0, **k):
    return dict(
        dict(
            box=[round(x1 - x0, 2), round(z1 - z0, 2), round(y1 - y0, 2)],
            r=rr,
            at=[X((x0 + x1) / 2), Y(y0), (z0 + z1) / 2],
            axis=[0, 1, 0],
        ),
        **k,
    )  # outline in x and z with round corners, pulled along y


def around(n, q, first=0):
    return [(q * math.sin(math.radians(first + 360 * k / n)), -q * math.cos(math.radians(first + 360 * k / n))) for k in range(n)]


_part = P.part
MAKER = dict(
    band="XDJ-R1 Base Assy",
    lower_case="XDJ-R1 Base Assy",
    rear_wall="703-COMBO-1377",
    front_wall="701-COMBO-5204",
    cd_slot="701-COMBO-5204",
    top_cover="701-XDJR1-5329",
    mixer_cover="703-XDJR1-1394",
    knob_mix="100-DJM250-2826-HA",
    knob_color="100-DJM100-2826-HA",
    knob_beat="100-COMBO-2962",
    knob_select="100-COMBO-2962",
    knob_loop="100-COMBO-2962",
    key_fx="100-SQUARE-2967",
    key_call="100-CALL-2967A",
    key_mode="100-MODE-2967A",
    key_pad="100-HOTCUE-2971S",
    key_source="100-SOURCE-2966",
    key_master="100-MASTER-2967A",
    key_sync="100-SYNC-2967A",
    key_disc="100-EJECT-2970",
    key_small="100-TINY-2965S",
    key_standby="100-TINY-2965S",
    key_tap="100-TAP-2969",
    key_search="100-TRACK-2964",
    key_shift="100-TRACK-2964",
    key_vinyl="100-ROUND-2968",
    key_mt="100-ROUND-2968",
    key_range="100-BLACK-2968S",
    key_cue="701-XDJR1-5325",
    key_play="701-XDJR1-5325",
    key_scfx="100-COLOR-2973S",
    key_onoff="100-AUX-2975, 100-MIC-2975",
    key_cuehp="100-CUE-2974",
    usb_stop="701-XDJR1-5326",
    lamp_wlan="100-WIFI-2979",
    switch_input="100-MX200-2706-HA",
    switch_curve="100-SW-2980S",
    fader_cap="100-22-2824-HA",
    cross_cap="100-22-2824-HA",
    tempo_cap="100-CMX4-2906-HA",
    jog_ring="701-COMBO-5294",
    jog_plate="701-COMBO-5294",
    gnd_screw="200-100U-527",
    iec_inlet="704-COMBO-A483",
)
LOWER = {"band", "lower_case", "rear_wall", "front_wall", "cd_slot", "gnd_screw", "iec_inlet", "jack_63", "jack_35"}


def part(id, *a, **k):
    if id in MAKER:
        if "Assy" not in MAKER[id]:
            k["maker_part"] = MAKER[id]
        k["refs"] = list(k.get("refs") or []) + [
            (
                "SV4" if id in LOWER else "SV3",
                "exploded view"
                + (
                    ": band, tub and socket openings are one moulding (Base Assy, number depends on the country)"
                    if "Assy" in MAKER[id]
                    else ""
                ),
            )
        ]
    if not k.get("build"):
        k["build"] = ["Build it from the outlines in the profile; sizes stand beside them."]
    return _part(id, *a, **k)


P.part = part
TOPB, WALL = "height 0 = panel", "height 0 = wall"
DECK, GLOSS, SILVER, BLK, LEG = "#2a2a2b", "#0a0a0b", "#a9aaae", "#161617", "#ededed"
BLUE, AMB, GRN, RED = "#2f8bff", "#ff9a2b", "#b4f01e", "#ff2a22"
TACT = dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact switch", 0.3))
DK = (("deck1", 0.0, "Deck 1"), ("deck2", DX, "Deck 2"))

# ---- unit ----------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Pioneer DJ",
    model="XDJ-R1",
    maker="Pioneer Corporation, later AlphaTheta",
    category="all-in-one system",
    decks=2,
    mixer_channels=2,
    year_released=photo(2013, "U_5", "year of make on the label of a used unit; reviews of the launch are from the same year", 1),
    status="discontinued",
    naming='Show as "in the style of an all-in-one CD and USB DJ system"; never as the maker\'s product.',
    colours=["dark grey with silver band"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=hs(15, "black top plate; the silver band round it has 20", 1.5),
    published=dict(
        width_mm=pub(623, "MD"), depth_mm=pub(308.4, "MD"), height_mm=pub(107.7, "MD", "with the knobs"), weight_kg=pub(6.8, "MD")
    ),
    measured=dict(
        height_with_knobs_mm=r(107.74, "top of the white-skirted knobs"),
        band_z=[r(42.5), r(82.5)],
        band_corner_r=hs(20, None, 2),
        panel_inset=m(5.0, "black plate inside the band"),
    ),
    feet=dict(
        count=6,
        dia_mm=16,
        centres_mm=[[61.5, 51.5], [311.5, 51.5], [561.5, 51.5], [61.5, 255.9], [311.5, 255.9], [561.5, 255.9]],
        note="x from the rear drawing, y from the photo of the underside",
    ),
    engine=dict(body_color=BLK, face_color=SILVER, top_color=DECK, legend_color=LEG, top_roughness=0.6, top_metalness=0.1),
    modules=[
        dict(id="deck1", x=[5, 228.8], finish="matt leather-like grain", color=DECK),
        dict(id="mixer", x=[228.8, 393.05], finish="mirror-like gloss", color=GLOSS),
        dict(id="deck2", x=[393.05, 618], finish="matt leather-like grain", color=DECK),
    ],
)
P.materials = [
    dict(
        part="deck fields and rim of the top",
        material="ABS plastic (est)",
        finish="matt, leather-like grain",
        color=DECK,
        src="TOP+U_TOP",
    ),
    dict(
        part="mixer sheet",
        material="clear plastic sheet, black behind (est)",
        finish="high gloss black, white print",
        color=GLOSS,
        src="TOP+U_TOP",
    ),
    dict(
        part="band round the case", material="ABS plastic, painted (est)", finish="satin silver", color=SILVER, src="HERO+U_TOP"
    ),
    dict(part="lower case", material="ABS plastic (est)", finish="fine matt grain", color=BLK, src="REAR+U_5"),
    dict(part="jog plate", material="aluminium (est)", finish="spun, light and dark rays", color="#b9babd", src="TOP+HERO"),
    dict(
        part="jog ring", material="ABS plastic, silver paint (est)", finish="satin silver grey", color="#8e8f92", src="TOP+U_TOP"
    ),
]
P.specs = dict(
    power="AC 220 to 240 V, 30 W; 0.5 W in standby",
    weight_kg=6.8,
    drives="2 slot-in CD drives in the front wall",
    usb="1 x USB A on the panel, 1 x USB B at the rear",
    network="WLAN for a tablet or phone",
    outputs="MASTER OUT 1 XLR, MASTER OUT 2 RCA, BOOTH OUT RCA, PHONES 6.3 and 3.5 mm",
    inputs="PHONO/LINE 1 and 2, AUX IN (RCA), MIC 6.3 mm",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("MASTER OUT 1, XLR male", 2),
        ("MASTER OUT 2, RCA", 2),
        ("BOOTH OUT, RCA", 2),
        ("AUX IN, RCA", 2),
        ("PHONO 2 / LINE 2, RCA", 2),
        ("PHONO 1 / LINE 1, RCA", 2),
        ("MIC, 6.3 mm jack", 1),
        ("SIGNAL GND screw", 1),
        ("USB B", 1),
        ("AC IN, IEC C14", 1),
        ("security slot", 1),
        ("slide switches", 3),
    )
] + [
    dict(panel="front", what="CD slot", count=2),
    dict(panel="front", what="PHONES 6.3 mm and 3.5 mm", count=2),
    dict(panel="top", what="USB A under a flap", count=1),
]
P.check("height with knobs, from the rear drawing", 107.74, 107.7, "MD", 0.4)
P.check("depth of the band in the top drawing; the maker counts the sockets behind it", 307.5, 308.4, "MD", 1.5)
P.check("width of the band in the rear drawing", 623.0, 623, "MD", 0.5)
P.check("MIC jack and RCA sockets: x in the rear drawing against the rear render", 450.5, 450.9, "REAR", 0.8)

# ==== case ================================================================================================================
BND = [("HERO", "front and right end"), ("REAR", "rear"), ("FRONT", "front"), ("U_TOP", "on a used unit")]
P.part(
    "band",
    "Silver band round the case",
    "chassis",
    dict(w=W, d=D, h=r(40.0, "z 42.5 to 82.5")),
    material="ABS plastic, painted (est)",
    colour=SILVER,
    finish="satin silver paint",
    dims=dict(
        corner_r=hs(20, None, 2),
        lower_inset=r(1.2, "the band is a little narrower at its lower edge", 0.4),
        rear_opening_w=r(540, "x 41.5 to 581.5", 0.6),
        rear_opening_top_z=r(61.5),
        front_opening_w=fr(537, "x 43 to 580", 1.5),
        front_opening_top_z=fr(60, None, 1),
        wall=est(3, "hidden", 1.5),
    ),
    profile=solids(
        dict(inset=[[1.2, 42.5], [0.1, 80.5], [0, 81.5], [0.5, 82.5]], w=623, d=307.5, r=20),
        dict(inset=[[0, 40], [0, 90]], w=605, d=289.5, r=12, cut=True),
        wallbox(41.5, 581.5, 30, 61.5, -5, 14, 5, cut=True),
        wallbox(43, 580, 30, 60, 292, 312, 5, cut=True),
        src="M10+M13+HERO",
        tol=0.8,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=BND,
    detail=[
        "One hoop all round with soft upper edge; its lower edge steps up round the socket field at the rear and round the CD slots at the front.",
        "Large maker name in the middle of the front and on both ends.",
    ],
    build=["Rounded box 623 x 307.5 mm, hollow, two long openings from below."],
)
P.place("band", "body", HX, HY, 0)
P.part(
    "lower_case",
    "Lower case, a black tub",
    "chassis",
    dict(w=r(613, "lip"), d=m(297.5, "lip", 1), h=r(38.5, "z 4 to 42.5")),
    material="ABS plastic (est)",
    colour=BLK,
    finish="fine matt grain",
    dims=dict(
        lip_z=[r(37.5), r(42.5)],
        lip_inset=r(5),
        flat_floor_inset=r(46, "the sides run in with a soft curve", 2),
        grip_y=[photo(93, "U_5", None, 4), photo(217, "U_5", None, 4)],
        screw_hole_dia=photo(9, "U_5", None, 1),
    ),
    profile=solids(
        dict(inset=[[46, 4], [35, 8], [30, 14], [20, 26], [10.5, 37.5], [5, 37.5], [5, 42.5]], w=623, d=307.5, r=24),
        block(50, 573, 50, 257, 8, 60, 8, cut=True),
        wallbox(41.5, 581.5, 6, 70, -5, 42, 0, cut=True),
        wallbox(43, 580, 28.8, 70, 270, 320, 0, cut=True),
        *[
            dict(cyl=[9, 6], at=[X(a), Y(b), 1], cut=True)
            for a, b in (
                (579.2, 48),
                (577.9, 148),
                (442.1, 147.7),
                (390.1, 269.2),
                (224.4, 246.9),
                (181.2, 147.4),
                (52.2, 147.2),
                (44.8, 248.7),
                (45.2, 47.8),
            )
        ],
        src="M10+U_5",
        tol=1.5,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=[("REAR", "end outline"), ("U_5", "end and underside of a used unit"), ("HERO", "dark edge below the band")],
    detail=["Nine round sinks hold the case screws.", "The lip has a hollow on both ends as a grip."],
    build=["Stack of rounded outlines that move in toward the floor."],
)
P.place("lower_case", "body.lower", HX, HY, 0, parent="body")
RW = 5.4
RB = [
    (551.5, 34.7, 21),
    (523.5, 34.7, 21),
    (450.5, 29.9, 11.6),
    (495.2, 43.65, 9),
    (495.2, 29.9, 9),
    (480.0, 43.65, 9),
    (480.0, 29.9, 9),
    (407.5, 43.65, 9),
    (407.5, 29.9, 9),
    (366.7, 43.65, 9),
    (366.7, 29.9, 9),
    (212.4, 43.65, 9),
    (212.4, 29.9, 9),
]
SLOTS = [(324.3, 49.2, 2.8, 9.7), (298.7, 49.2, 2.8, 9.7), (328.1, 24.6, 2.8, 9.7), (295.2, 24.6, 2.8, 9.7)]
P.part(
    "rear_wall",
    "Socket field at the rear",
    "panel",
    dict(w=r(540, "x 41.5 to 581.5"), d=photo(36, "U_5", "rear face to the floor of the tub", 3), h=r(55.0, "z 6.5 to 61.5")),
    material="ABS plastic (est)",
    colour=BLK,
    finish="fine matt grain",
    dims=dict(
        inner_field_w=r(536.6),
        inner_field_z=[r(11.7), r(59.3)],
        face_y=photo(RW, "U_5", "behind the rear edge of the band", 1.5),
        rim=r(1.7),
        stand_slot_w=photo(2.8, "REAR", None, 0.3),
        stand_slot_h=photo(9.7, "REAR", None, 0.4),
        stand_hole_dia=photo(3.7, "REAR", None, 0.4),
    ),
    profile=solids(
        wallbox(41.5, 581.5, 6.5, 61.5, RW - 0.8, 42, 5),
        wallbox(43.2, 579.8, 11.7, 59.3, RW - 3, RW, 4, cut=True),
        block(60, 563, 30, 50, 8, 70, cut=True),
        *[dict(cyl=[d, 14], at=[X(x), Y(RW - 1), z], axis=[0, 1, 0], cut=True) for x, z, d in RB],
        *[
            wallbox(x - w / 2, x + w / 2, z - h / 2, z + h / 2, RW - 1, RW + 9, 0, cut=True)
            for x, z, w, h in SLOTS + [(164.5, 28.8, 13, 12), (122.5, 38.8, 28, 20), (67.5, 35.5, 4.5, 8.5)]
        ],
        *[dict(cyl=[3.7, 9], at=[X(x), Y(RW - 1), 42.8], axis=[0, 1, 0], cut=True) for x in (338.8, 284.4)],
        src="M10+REAR+U_5",
        tol=0.8,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=[("REAR", "straight"), ("M10", "outline"), ("M4", "slots for the stand")],
    detail=[
        "A raised rim 1.7 mm wide runs round the field.",
        "Four upright slots and two holes in the middle carry the tablet stand.",
    ],
    build=["Block with a shallow field; cut the socket openings and the four slots."],
)
P.place("rear_wall", "body.rear", HX, HY, 0, parent="body")
FU, FS = 303.5, 296.0
P.part(
    "front_wall",
    "Black front field with the headphones recess",
    "panel",
    dict(w=fr(537, "x 43 to 580", 1.5), d=est(28, "only the face is seen", 8), h=fr(31, "z 29 to 60", 1.5)),
    material="ABS plastic (est)",
    colour=BLK,
    finish="satin black",
    dims=dict(
        face_y=fr(FU, None, 1),
        recess_y=fr(FS, "lies further in", 2),
        recess_w=fr(225, "x 199 to 424", 2),
        module_w=fr(152, "x 47 to 199", 2),
        module_lower_z=fr(29, None, 1.5),
    ),
    profile=solids(
        wallbox(43, 580, 43.3, 60, 276, FU, 4),
        wallbox(198.4, 424.6, 29.05, 46, 276.1, FS, 0),
        dict(xy=XY([[43, 276], [43, 300], [47, 302.5], [194, 302.5], [199, 296], [199, 276]]), h=15.5, at=[0, 0, 29]),
        dict(
            xy=XY([[623 - a, b] for a, b in reversed([[43, 276], [43, 300], [47, 302.5], [194, 302.5], [199, 296], [199, 276]])]),
            h=15.5,
            at=[0, 0, 29],
        ),
        *[wallbox(a, b, 37.6, 52.6, 280, 310, 3, cut=True) for a, b in ((53.6, 187.8), (435.2, 569.4))],
        dict(cyl=[11.6, 24], at=[X(234.7), Y(280), 34.8], axis=[0, 1, 0], cut=True),
        dict(cyl=[7.6, 24], at=[X(259.8), Y(280), 33.8], axis=[0, 1, 0], cut=True),
        src="FRONT+HERO",
        c="photo",
        tol=1.5,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=[("FRONT", "whole front"), ("U_FL", "left half, straight"), ("HERO", "left half"), ("M18", "names of the parts")],
    detail=[
        "A flat strip runs under the band; below it two blocks carry the CD slots, between them a recess with two headphones jacks."
    ],
    build=["Strip, two blocks, set-back wall between them."],
)
P.place("front_wall", "body.front", HX, HY, 0, parent="body")
arc_ = lambda hw, base, rise, n=16: [
    [round(-hw + 2 * hw * k / n, 2), round(base + rise * (1 - (2 * k / n - 1) ** 2), 2)] for k in range(n + 1)
]
P.part(
    "cd_slot",
    "CD slot with its frame",
    "panel",
    dict(
        w=fr(135.4, "x 53 to 188.4", 1.5),
        hgt=fr(16.1, "z 37 to 53.1; about 2 mm more in the middle", 1),
        protrude=est(0.6, "thin raised rim", 0.5),
    ),
    material="ABS plastic (est)",
    colour="#101011",
    finish="satin black; lower lip shines silver grey",
    dims=dict(
        opening_w=fr(126, "x 57 to 183", 1.5),
        opening_h=fr(8.5, "z 41.4 to about 50", 1),
        thumb_hollow_w=fr(26, "round notch in the sloping lip", 3),
        slit_h=fr(4.7, "z 43.7 to 48.4 at the ends, 1.6 more in the middle", 0.8),
        slit_below_face=est(9, "the lip slopes in", 3),
    ),
    profile=solids(
        dict(box=[134.1, 14.9, 14.6], r=2.5, at=[0, 0, -14]),
        dict(
            pts=[[-5.4, 0.8], [-3.3, -9], [-3.3, -12.5], [1.4, -12.5], [1.4, -9], [6.6, 0], [6.6, 0.8]], d=126, turn=90, cut=True
        ),
        dict(xy=[[-62, -3.0]] + [[u, -v] for u, v in arc_(62, 3.2, 1.7)] + [[62, -3.0]], h=12, at=[0, 0, -12.5], cut=True),
        dict(xy=[[-13.5, 1.0]] + arc_(13.0, 1.4, 4.4) + [[13.5, 1.0]], h=14, at=[0, 0, -12.5], cut=True),
        dict(box=[126, 12, 0.4], at=[0, 0.5, -12.6], colour="#050505"),
        src="FRONT",
        c="photo",
        tol=1.2,
        base=WALL,
    ),
    look=dict(type="bezel"),
    refs=[("FRONT", "both slots"), ("U_FL", "left one on a used unit, straight"), ("U_FR", "right one"), ("HERO", "left one")],
    detail=[
        "A long slit, a little higher in the middle; its lower lip slopes out to the frame and has a round notch for the thumb in the middle."
    ],
    build=["Rounded frame; funnel through it; one round notch in the lip."],
    unknown=["dust brush or flap behind the slot"],
)
for k, x in (("deck1", 120.7), ("deck2", 502.3)):
    P.place("cd_slot", f"front.cd_{k}", fr(x), fr(FU), fr(45.1), face="front", parent="body.front")
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=photo(16, "U_5", "the drawing shows 15 wide", 1), h=r(4.0)),
    profile=solids(dict(rz=[[0, 0], [7.4, 0], [8, 0.7], [8, 4], [0, 4]]), src="M10+U_5", tol=0.5, base="desk"),
    look=dict(type="rubber"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[("U_5", "six of them"), ("REAR", "three seen")],
)
for k, (x, y) in enumerate(((61.5, 51.5), (311.5, 51.5), (561.5, 51.5), (61.5, 255.9), (311.5, 255.9), (561.5, 255.9))):
    P.place("foot", f"foot.{k + 1}", r(x), photo(y, "U_5", None, 1.5), 0, parent="body.lower")
P.part(
    "type_label",
    "Type label under the unit",
    "label",
    dict(w=photo(154.4, "U_5", None, 2), d=photo(71, "U_5", None, 2), h=est(0.3, "sticker or thin plate", 0.3)),
    profile=solids(
        dict(box=[154.4, 71, 0.3], r=1),
        *[dict(box=[w, 20.6, 0.05], at=[x, -19.3, 0.3], colour="#e6e6e6") for x, w in ((-5.1 + 10, 50.4), (-49, 50.9))],
        src="U_5",
        c="photo",
        tol=2,
        base="floor of the case",
    ),
    look=dict(type="label"),
    material="film (est)",
    colour="#0f0f10",
    finish="black with two white fields",
    refs=[("U_5", "underside of a used unit"), ("M10", "the rear drawing shows no label there: it lies under the unit")],
    detail=["Holds words of law and power figures; not copied here."],
)
P.place(
    "type_label",
    "body.label",
    photo(311.1, "U_5", None, 2),
    photo(153.8, "U_5", None, 2),
    4.0,
    face="bottom",
    parent="body.lower",
)

# ==== top =================================================================================================================
P.part(
    "top_cover",
    "Top cover, grained",
    "plate",
    dict(w=m(613, "x 5 to 618"), d=m(297.5, "y 5 to 302.5"), h=r(5.0, "z 82.5 to 87.5"), corner_r=hs(15, None, 1.5)),
    look=dict(type="plate"),
    material="ABS plastic (est)",
    colour=DECK,
    finish="matt, leather-like grain",
    refs=[("TOP", "straight"), ("HERO", "at an angle"), ("U_TOP", "on a used unit")],
    detail=["Upper edge has a soft round of about 1.5 mm.", "A pocket for the gloss mixer sheet lies in the middle."],
    build=["Rounded plate; cut every opening at the place of its key, knob or slot."],
)
P.place("top_cover", "panel", HX, m(153.75), HZ - 5.0, parent="body")
P.part(
    "mixer_cover",
    "Gloss mixer sheet",
    "plate",
    dict(
        w=m(164.2, "x 228.8 to 393.05"),
        d=m(291.7, "y 7.5 to 299.2"),
        h=est(1.0, "flush, thickness hidden", 0.5),
        corner_r=hs(1.5, None, 0.7),
    ),
    look=dict(type="plate"),
    material="clear plastic, printed behind (est)",
    colour=GLOSS,
    finish="high gloss black",
    refs=[("TOP", "straight"), ("HERO", "at an angle"), ("U_TOP", "on a used unit"), ("M13", "outline")],
    detail=["Held by seven black screws."],
    build=["Sheet laid in the pocket of the top; cut the openings."],
)
P.place(
    "mixer_cover",
    "panel.mixer",
    m(310.93),
    m(153.35),
    HZ - 0.97,
    parent="panel",
    note="stands .03 mm above the grained cover so that the two do not flicker",
)
cross = [dict(box=[2.8, 0.7, 2], at=[0, 0, -0.35], cut=True), dict(box=[0.7, 2.8, 2], at=[0, 0, -0.35], cut=True)]
P.part(
    "screw_panel",
    "Cross-head screw of the mixer sheet",
    "screw",
    dict(dia=photo(5.8, "TOP", None, 0.4), h=est(0.4, "nearly flush", 0.3)),
    profile=solids(
        dict(rz=[[0, -2], [2.9, -2], [2.9, 0], [2.6, 0.25], [1.5, 0.4], [0, 0.45]]),
        *cross,
        src="TOP",
        c="photo",
        tol=0.4,
        base=TOPB,
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#1d1d1f",
    finish="black zinc, a little shiny",
    refs=[("TOP", "seven of them"), ("U_TOP", "on a used unit")],
)
for k, (x, y) in enumerate(
    ((235.5, 14.5), (387.5, 14.5), (234.5, 131.2), (388.5, 131.2), (311.7, 198.4), (235.8, 292.7), (388.3, 292.7))
):
    P.place(
        "screw_panel",
        f"panel.screw_{k + 1}",
        photo(x, "TOP", None, 0.4),
        photo(y, "TOP", None, 0.4),
        HZ + 0.03,
        face="top",
        parent="panel.mixer",
    )


# ==== knobs ===============================================================================================================
def flutes(n, q, dia, z0, h):
    return [dict(cyl=[dia, h], at=[round(a, 2), round(b, 2), z0], cut=True) for a, b in around(n, q, 180 / n)]


def knob(id, name, skirt, body, tp, h, colour, refs, skirt_col=None, skirt_h=2.7, line=True, base=0.4, top_col=None, **kw):
    B = [[0, base], [body / 2, base], [body / 2, skirt_h], [tp / 2 + 0.15, h - 0.8], [tp / 2 - 0.6, h], [0, h]]
    S = (
        [[0, 0.3], [skirt / 2 - 0.3, 0.3], [skirt / 2, 0.7], [skirt / 2, 1.4], [body / 2 + 0.2, skirt_h], [0, skirt_h]]
        if skirt
        else None
    )
    P.part(
        id,
        name,
        "knob",
        dict(dia=m(skirt or body), h=r(h, "panel to the top on the rear drawing", 0.3), top_dia=m(tp)),
        dims=(
            dict(body_dia=m(body), ribs=m(12, "wide ribs in the drawing", 0), opening_dia=est(7, "hidden under the knob", 1.5))
            if skirt or not kw.get("well")
            else dict(body_dia=m(body), opening_dia=m(kw["well"]), ribs=m(12, None, 0))
        ),
        profile=solids(
            dict(rz=B),
            *flutes(12, (body + tp) / 4 + 0.95, 2.4, skirt_h + 0.4, h),
            dict(rz=S, colour=skirt_col or colour) if S else None,
            dict(cyl=[tp - 2.2, 0.1], at=[0, 0, h - 0.04], colour=top_col) if top_col else None,
            *(
                [
                    dict(box=[1.0, round(tp / 2 - 0.3, 2), 0.2], at=[0, round(-tp / 4 - 0.1, 2), h - 0.08], colour="#f6f6f6"),
                    dict(
                        box=[1.0, 0.5, round(h * 0.55, 2)],
                        at=[0, round(-(body + tp) / 4 - 0.05, 2), round(h * 0.4, 2)],
                        colour="#f6f6f6",
                    ),
                ]
                if line
                else []
            ),
            src="M13+M10+HERO",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="knob", style="ribbed", **(dict(indicator="line", indicator_color="#f6f6f6") if line else {})),
        material="ABS plastic, soft touch (est)",
        colour=colour,
        finish=kw.pop("finish", "matt black, white line" if line else "matt black, no line"),
        motion=dict(
            kind="rotate",
            axis="z",
            **(dict(range_deg=est(300, "print runs from about 7 to 5 o'clock", 15)) if line else dict(range_deg=None)),
        ),
        refs=[("M13", "plan with ribs"), ("M10", "height")] + refs,
        detail=kw.get("detail") or ["Twelve wide ribs, narrower toward the top."],
        build=["Turn the body, cut twelve shallow flutes."],
    )


knob(
    "knob_mix",
    "Mixer knob with a white skirt",
    15.9,
    13.7,
    10.9,
    20.24,
    "#1b1b1d",
    [("HERO", "sixteen of them"), ("U_TOP", "on a used unit")],
    skirt_col="#f1f1f1",
    finish="matt black on a glossy white skirt, white line",
)
knob(
    "knob_color",
    "COLOR and LEVEL/DEPTH knob, grey",
    15.9,
    13.7,
    10.9,
    20.24,
    "#8f9094",
    [("HERO", "four of them")],
    skirt_col="#f1f1f1",
    finish="satin grey on a glossy white skirt, white line",
    top_col="#a5a6aa",
)
knob("knob_beat", "BEAT turning knob", None, 13.9, 12.0, 18.7, "#1b1b1d", [("HERO", "near the display")], line=False, well=14.6)
knob(
    "knob_select",
    "SELECT PUSH turning knob in a sunk well",
    None,
    13.57,
    10.97,
    12.0,
    "#1b1b1d",
    [("HERO", "right end of the display panel")],
    line=False,
    well=16.25,
    base=-4,
)
knob(
    "knob_loop",
    "AUTO BEAT LOOP turning knob",
    None,
    13.57,
    10.97,
    12.0,
    "#1b1b1d",
    [("HERO", "left end of the deck")],
    line=False,
    well=16.25,
    base=-4,
)


def P_well(id, name, od, idd, depth=3.0):
    P.part(
        id,
        name,
        "ring",
        dict(dia=m(od), h=est(depth, "dark gap", 1.5)),
        dims=dict(opening_dia=m(od)),
        profile=solids(
            dict(
                rz=[
                    [idd / 2, -depth - 1],
                    [od / 2, -depth - 1],
                    [od / 2, 0],
                    [od / 2 - 0.5, 0],
                    [idd / 2 + 0.4, -depth],
                    [idd / 2, -depth],
                    [idd / 2, -depth - 1],
                ]
            ),
            src="M13+TOP",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="bezel"),
        material="ABS plastic (est)",
        colour="#0c0c0d",
        finish="satin black",
        refs=[("TOP", "dark ring round the knob"), ("M13", "circle")],
    )


P_well("well_knob", "Sunk ring round a turning knob", 16.25, 13.9)
for k, dx, N in DK:
    P.put(
        "knob_beat",
        f"{k}.beat",
        at(55.96 + dx, 95.5),
        k,
        f"{N} beat of the effect",
        type="encoder",
        label="BEAT",
        manual_ref="BEAT control",
    )
    P.put(
        "knob_color",
        f"{k}.level_depth",
        at(182.04 + dx, 95.5),
        k,
        f"{N} effect level",
        label="LEVEL/DEPTH",
        manual_ref="LEVEL/DEPTH control",
    )
    P.put(
        "knob_select",
        f"{k}.select",
        at(182.0 + dx, 60.4),
        k,
        f"{N} browse, turn and press",
        type="encoder",
        label="SELECT PUSH",
        manual_ref="Rotary selector",
    )
    P.put(
        "knob_loop",
        f"{k}.auto_beat_loop",
        at(28.99 + dx, 123.5),
        k,
        f"{N} automatic beat loop, turn and press",
        type="encoder",
        label="BEAT LOOP",
        group_label="AUTO",
        manual_ref="AUTO BEAT LOOP control",
    )
    P.place("well_knob", f"{k}.select_well", *at(182.0 + dx, 60.4), HZ + 0.05, parent="panel")
    P.place("well_knob", f"{k}.loop_well", *at(28.99 + dx, 123.5), HZ, parent="panel")
for n, x in ((1, 279.54), (2, 343.57)):
    for b, y in (("trim", 53.5), ("hi", 81.5), ("mid", 109.5), ("low", 137.5)):
        P.put(
            "knob_mix",
            f"ch{n}.{b}",
            at(x, y),
            "mixer",
            f"Channel {n} {b}",
            label=b.upper(),
            manual_ref="TRIM control" if b == "trim" else "EQ (HI, MID, LOW) controls",
        )
    P.put("knob_color", f"ch{n}.color", at(x, 165.5), "mixer", f"Channel {n} color", label="COLOR", manual_ref="COLOR control")
for i, x, y, t, g in (
    ("master.level", 311.5, 67.5, "LEVEL", "MASTER"),
    ("master.booth", 311.5, 96.5, "BOOTH MONITOR", None),
    ("headphones.mixing", 246.0, 95.5, "MIXING", "HEADPHONES"),
    ("headphones.level", 246.0, 123.5, "LEVEL", "HEADPHONES"),
    ("aux.level", 376.9, 39.5, "LEVEL", "AUX"),
    ("mic.level", 377.0, 95.5, "LEVEL", "MIC"),
    ("mic.eq", 377.0, 123.5, "EQ", None),
):
    P.put(
        "knob_mix",
        i,
        at(x, y),
        "mixer",
        i.replace(".", " ").capitalize(),
        label=t,
        manual_ref=f'{g or ""} {t} control'.strip(),
        **(dict(group_label=g) if g else {}),
    )


# ==== keys ================================================================================================================
def key(id, name, w, d, h, col, refs, cap=None, rr=0.6, inset=0.5, lit=True, op=0.3, tol=0.5, extra=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=m(w), d=m(d), h=hs(h, None, tol)),
        dims=dict(
            opening_w=m(round(w + op, 2)),
            opening_d=m(round(d + op, 2)),
            **({} if not cap else dict(cap_w=m(cap[0]), cap_d=m(cap[1]))),
        ),
        profile=solids(
            dict(
                inset=[[0, -3], [0, round(h - 0.5, 2)], [inset, h]], w=w, d=d, r=rr, **(dict(glow=0.8, colour=col) if lit else {})
            ),
            dict(box=[cap[0], cap[1], 0.08], r=0.3, at=[0, 0, h], colour=cap[2]) if cap else None,
            *extra,
            src="M13+HERO",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="button", style="lit block" if lit else "plain", **(dict(light=col) if lit else {})),
        material=kw.pop("material", "milky clear plastic"),
        colour=col,
        finish=kw.pop("finish", "lit from inside"),
        motion=TACT,
        refs=[("M13", "plan"), ("HERO", "at an angle")] + refs,
        detail=kw.pop("detail", ["Rounded block with a lit edge."]),
        build=[f"Rounded box {w} x {d} mm."],
        **({"light": dict(colour=col, where=kw.pop("where", "whole key"))} if lit else {}),
        **kw,
    )


KC = "#0b0c12"
bar = lambda h, c: [dict(box=[5.6, 1.66, 0.06], r=0.3, at=[0, 0, h + 0.08], colour=c, glow=0.9)]
key(
    "key_fx",
    "BEAT FX key",
    12.9,
    7.9,
    1.4,
    BLUE,
    [("TOP", "eight of them")],
    cap=(10.36, 5.56, KC),
    extra=bar(1.4, BLUE),
    where="edge and bar in the middle",
    detail=["Clear block with a dark field on top; its edge and a short bar light up blue."],
)
key(
    "key_call",
    "CALL key",
    12.9,
    7.9,
    1.4,
    BLUE,
    [("TOP", "two of them")],
    cap=(10.36, 5.56, KC),
    where="edge and word",
    detail=["As the BEAT FX key, with a word instead of the bar."],
)
key(
    "key_mode",
    "MODE key",
    12.9,
    7.9,
    1.5,
    "#1a1a1c",
    [("TOP", "two of them")],
    cap=(10.36, 5.56, "#2b2b2f"),
    lit=False,
    material="ABS plastic (est)",
    finish="gloss black, white word",
    detail=["Black block with the word MODE."],
)
key(
    "key_pad",
    "HOT CUE key A, B, C",
    12.8,
    12.8,
    2.3,
    BLUE,
    [("TOP", "six of them"), ("U_TOP", "on a used unit")],
    rr=0.9,
    inset=0.9,
    tol=0.6,
    detail=["Square milky key with sloping sides, lit all over."],
)
key(
    "key_source",
    "USB, CD, MIDI key",
    14.7,
    13.9,
    0.3,
    "#8fd018",
    [("TOP", "six of them")],
    cap=(12.5, 11.7, "#101409"),
    rr=2.0,
    inset=0.2,
    tol=0.3,
    where="edge, sign and word",
    detail=["Nearly flush square key; edge, sign and word light up green."],
)


def framed(id, name, col, word):
    P.part(
        id,
        name,
        "button",
        dict(w=m(15.9), d=m(10.9), h=hs(1.8, "top of the key", 0.4)),
        dims=dict(opening_w=m(15.9), opening_d=m(10.9), key_w=m(12.9), key_d=m(7.9), frame_h=est(0.2, "nearly flush", 0.3)),
        profile=solids(
            dict(inset=[[0, -3.5], [0, 0.1], [0.3, 0.25]], w=15.85, d=10.85, r=2.4, colour="#0c0c0d"),
            dict(box=[13.4, 8.4, 6], r=1.2, at=[0, 0, -2.2], cut=True),
            dict(inset=[[0, -2.2], [0, 1.4], [0.4, 1.8]], w=12.9, d=7.9, r=1, colour=col, glow=0.8),
            dict(box=[10.4, 5.6, 0.08], r=0.3, at=[0, 0, 1.8], colour=KC),
            *([] if word else bar(1.8, col)),
            src="M13+HERO",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="button", style="lit block", light=col),
        material="milky clear plastic in a black frame",
        colour=col,
        finish="lit edge, dark field on top",
        motion=TACT,
        refs=[("M13", "plan"), ("HERO", "at an angle"), ("TOP", "straight")],
        light=dict(colour=col, where="edge and " + ("word" if word else "bar")),
        build=["Frame with a hole, block in it."],
    )


framed("key_master", "MASTER key", AMB, False)
framed("key_sync", "SYNC key", BLUE, True)
P.part(
    "key_disc",
    "DISC eject key in a sloping frame",
    "button",
    dict(w=m(18.85), d=m(13.86), h=hs(0.9, "top of the key", 0.4)),
    dims=dict(opening_w=m(18.85), opening_d=m(13.86), key_w=m(13.85), key_d=m(8.86)),
    profile=solids(
        dict(inset=[[0, -3.5], [0, 0], [1.2, 0.8], [2.0, 0.8]], w=18.8, d=13.8, r=4.4, colour="#19191b"),
        dict(box=[14.4, 9.4, 6], r=1.0, at=[0, 0, -2.4], cut=True),
        dict(inset=[[0, -2.4], [0, 0.6], [0.3, 0.9]], w=13.85, d=8.86, r=0.9, colour="#9be01c", glow=0.7),
        dict(box=[12.4, 7.4, 0.08], r=0.5, at=[0, 0, 0.9], colour="#0c1006"),
        src="M13+HERO",
        tol=0.4,
        base=TOPB,
    ),
    look=dict(type="button", style="lit block", light=GRN),
    material="clear plastic in a black frame",
    colour="#19191b",
    finish="satin frame, green lit edge and sign",
    motion=TACT,
    refs=[("M13", "plan"), ("TOP", "straight"), ("HERO", "at an angle")],
    light=dict(colour=GRN, where="edge, sign and word"),
    build=["Frame with sloping sides, key in it."],
)
P.part(
    "key_small",
    "Small oval key of the display panel",
    "button",
    dict(w=m(10.2), d=m(4.0), h=hs(0.6, None, 0.4)),
    dims=dict(opening_w=m(10.3), opening_d=m(4.1)),
    profile=solids(
        dict(inset=[[0, -2.5], [0, 0], [0.5, 0.1]], w=10.2, d=4.0, r=1.95, colour="#0a0a0b"),
        dict(inset=[[0, -1], [0, 0.3], [0.5, 0.6]], w=9.1, d=2.9, r=1.4, colour="#38383b"),
        src="M13+TOP",
        tol=0.4,
        base=TOPB,
    ),
    look=dict(type="button", style="plain"),
    material="ABS plastic (est)",
    colour="#38383b",
    finish="satin, dark grey with a bright upper edge",
    motion=TACT,
    refs=[("M13", "plan"), ("TOP", "straight")],
)
P.part(
    "key_standby",
    "STANDBY/ON key",
    "button",
    dict(w=m(12.6), d=m(6.1), h=hs(0.6, None, 0.4)),
    dims=dict(opening_w=m(11.4), opening_d=m(5.1), key_w=m(10.4), key_d=m(4.0)),
    profile=solids(
        dict(inset=[[0, -2.5], [0, 0.3], [0.5, 0.6]], w=10.4, d=4.0, r=1.95, colour="#2d2d30"),
        dict(inset=[[0, -2.6], [0, -1.6]], w=11.3, d=5.0, r=2.4, colour="#070707"),
        src="M13+TOP",
        tol=0.4,
        base=TOPB,
    ),
    look=dict(type="button", style="plain"),
    material="ABS plastic (est)",
    colour="#2d2d30",
    finish="gloss black in a printed white ring",
    motion=TACT,
    refs=[("M13", "plan"), ("TOP", "straight")],
)


def rkey(id, name, od, d, h, refs, col="#1c1c1e", light=None, rim=False, dot=None, extra=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=m(d), h=hs(h, None, 0.4)),
        dims=dict(opening_dia=m(od)),
        profile=solids(
            dict(
                rz=[
                    [d / 2 + 0.1, -3],
                    [od / 2, -3],
                    [od / 2, 0],
                    [od / 2 - 0.35, 0],
                    [d / 2 + 0.25, -1.2],
                    [d / 2 + 0.1, -1.6],
                    [d / 2 + 0.1, -3],
                ],
                colour="#0b0b0c",
            ),
            dict(
                rz=[[0, -3], [d / 2, -3], [d / 2, h - 0.6], [d / 2 - 0.5, h - 0.1], [d / 2 - 1.2, h], [0, h]],
                **(dict(colour=light, glow=0.9) if rim else dict(colour=col)),
            ),
            dict(cyl=[round(d - 2.0, 2), 0.08], at=[0, 0, h], colour=col) if rim else None,
            dict(cyl=[dot[0], 0.1], at=[0, 0, h + 0.06], colour=dot[1], glow=0.9) if dot else None,
            *extra,
            src="M13+HERO",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="button", style="round", **(dict(light=light) if light else {})),
        material=kw.pop("material", "ABS plastic (est)"),
        colour=col,
        finish=kw.pop("finish", "satin black"),
        motion=TACT,
        refs=[("M13", "circles"), ("HERO", "at an angle"), ("TOP", "straight")] + refs,
        build=["Turn the key and its well."],
        **({"light": dict(colour=light, where=kw.pop("where", "rim"))} if light else {}),
        **kw,
    )


rkey(
    "key_tap",
    "TAP key",
    13.23,
    11.63,
    0.8,
    [],
    col="#0c0b09",
    light=AMB,
    rim=True,
    material="clear plastic with a dark top (est)",
    finish="amber lit rim, amber word",
    where="rim and word",
)
rkey(
    "key_search",
    "TRACK SEARCH key",
    13.1,
    12.0,
    1.4,
    [("U_TOP", "on a used unit")],
    col="#2a2a2c",
    finish="satin dark grey, white sign",
)
rkey(
    "key_shift",
    "SHIFT key",
    18.87,
    15.6,
    0.9,
    [],
    col="#232325",
    finish="satin black, white field with dark word",
    extra=[dict(cyl=[12.97, 0.06], at=[0, 0, 0.88], colour="#1b1b1d")],
)
rkey(
    "key_vinyl",
    "VINYL MODE key",
    9.12,
    7.1,
    0.9,
    [],
    col="#0b0d14",
    light=BLUE,
    rim=True,
    dot=(2.94, BLUE),
    material="clear plastic with a dark top (est)",
    finish="blue lit rim and dot",
    where="rim and dot in the middle",
)
rkey(
    "key_mt",
    "MASTER TEMPO key",
    9.12,
    7.1,
    0.9,
    [],
    col="#140b0c",
    light=RED,
    rim=True,
    dot=(2.94, RED),
    material="clear plastic with a dark top (est)",
    finish="red lit rim and dot",
    where="rim and dot in the middle",
)
rkey("key_range", "TEMPO range key", 9.3, 7.1, 0.9, [], col="#3a3a3d", finish="satin dark grey")


def big(id, name, col, sign):
    P.part(
        id,
        name,
        "button",
        dict(dia=m(29.8), h=hs(0.9, "rim", 0.3)),
        dims=dict(opening_dia=m(29.8), key_dia=m(25.8), printed_ring_dia=m(32.8)),
        profile=solids(
            dict(rz=[[13.2, -4], [14.9, -4], [14.9, 0], [14.3, 0.1], [13.2, -1.2], [13.2, -4]], colour="#0a0a0b"),
            dict(
                rz=[[0, -4], [12.9, -4], [12.9, 0.5], [12.5, 0.9], [11.9, 0.9], [11.5, 0.55], [6, 0.35], [0, 0.3]],
                colour="#3a3f49",
                metal=True,
            ),
            dict(cyl=[2.09, 0.3], at=[0, -8.3, 0.35], colour=col, glow=0.9),
            src="M13+HERO+TOP",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="button", style="spun metal", light=col),
        material="metal or metal-coated plastic (est)",
        colour="#3a3f49",
        finish="dark blue-black spun metal look with a bright rim",
        motion=TACT,
        refs=[("M13", "circles"), ("HERO", "at an angle"), ("TOP", "straight"), ("U_TOP", "on a used unit")],
        light=dict(colour=col, where="one round lamp of 2.1 mm near the rear edge"),
        detail=["Shallow dish with a raised bright rim; fine circular grooves.", f"White print: {sign}."],
        build=["Turn the dish, put the lamp in, print the word."],
    )


big("key_cue", "CUE key", "#ff9a4a", "CUE")
big("key_play", "PLAY/PAUSE key", "#9be01c", "play sign, stroke, pause sign")
for k, dx, N in DK:
    if not dx:
        P.put(
            "key_standby",
            "unit.standby",
            at(35.16, 13.76),
            "unit",
            "Standby or on",
            label="STANDBY/ON",
            manual_ref="STANDBY/ON button",
        )
    for i, y, t in (("usb", 32.0, "USB"), ("cd", 49.3, "CD"), ("midi", 66.6, "MIDI")):
        P.put(
            "key_source",
            f"{k}.source_{i}",
            at(28.8 + dx, y),
            k,
            f"{N} source {t}",
            cap_text=t,
            light=GRN,
            manual_ref=f"{t} button",
        )
    P.put(
        "key_small",
        f"{k}.time",
        at(56.0 + dx, 37.55),
        k,
        f"{N} time display",
        label="TIME",
        sublabel="AUTO CUE",
        h_seat=0.05,
        manual_ref="TIME (AUTO CUE) button",
    )
    P.put(
        "key_small",
        f"{k}.info",
        at(56.0 + dx, 61.95),
        k,
        f"{N} information, utility",
        label="INFO",
        sublabel="UTILITY",
        h_seat=0.05,
        manual_ref="INFO (UTILITY) button",
    )
    P.put(
        "key_small",
        f"{k}.back",
        at(182.0 + dx, 37.55),
        k,
        f"{N} back",
        label="BACK",
        sublabel="TOP",
        h_seat=0.05,
        manual_ref="BACK (TOP) button",
    )
    P.put(
        "key_disc",
        f"{k}.eject",
        at(212.29 + dx, 31.58),
        k,
        f"{N} disc eject",
        cap_text="DISC",
        light=GRN,
        manual_ref="DISC EJECT button",
    )
    for x, t in ((83.74, "TRANS"), (107.24, "FLANGER"), (130.74, "ECHO"), (154.24, "ROLL")):
        P.put(
            "key_fx",
            f"{k}.fx_{t.lower()}",
            at(x + dx, 95.5),
            k,
            f"{N} beat effect {t.lower()}",
            label=t,
            group_label="BEAT FX",
            light=BLUE,
            manual_ref="BEAT FX buttons",
        )
    P.put(
        "key_tap",
        f"{k}.tap",
        at(181.69 + dx, 123.5),
        k,
        f"{N} tap the beat",
        cap_text="TAP",
        sublabel="−AUTO",
        light=AMB,
        manual_ref="TAP (AUTO) button",
    )
    P.put(
        "key_search",
        f"{k}.search_back",
        at(20.31 + dx, 151.5),
        k,
        f"{N} track search back",
        label="TRACK SEARCH",
        manual_ref="TRACK SEARCH buttons",
    )
    P.put(
        "key_search",
        f"{k}.search_fwd",
        at(37.72 + dx, 151.5),
        k,
        f"{N} track search forward",
        label="TRACK SEARCH",
        manual_ref="TRACK SEARCH buttons",
    )
    P.put("key_shift", f"{k}.shift", at(28.99 + dx, 190.48), k, f"{N} shift", cap_text="SHIFT", manual_ref="SHIFT button")
    P.put("key_cue", f"{k}.cue", at(28.99 + dx, 229.0), k, f"{N} cue", cap_text="CUE", light="#ff9a4a", manual_ref="CUE button")
    P.put(
        "key_play",
        f"{k}.play",
        at(28.99 + dx, 271.0),
        k,
        f"{N} play and pause",
        label="PLAY/PAUSE",
        light="#9be01c",
        manual_ref="PLAY/PAUSE button",
    )
    P.put(
        "key_mode",
        f"{k}.mode",
        at(71.99 + dx, 283.5),
        k,
        f"{N} hot cue or sampler",
        cap_text="MODE",
        manual_ref="HOT CUE/SAMPLER MODE button",
    )
    P.put(
        "key_call",
        f"{k}.call",
        at(95.49 + dx, 283.5),
        k,
        f"{N} call hot cues",
        cap_text="CALL",
        light=BLUE,
        manual_ref="CALL button",
    )
    for x, t in ((119.99, "A"), (144.49, "B"), (168.99, "C")):
        P.put(
            "key_pad",
            f"{k}.hotcue_{t.lower()}",
            at(x + dx, 283.5),
            k,
            f"{N} hot cue {t}",
            label=t,
            sublabel="DELETE",
            light=BLUE,
            manual_ref="HOT CUE/SAMPLER buttons (A, B, C)",
        )
    P.put(
        "key_master",
        f"{k}.master",
        at(212.0 + dx, 262.5),
        k,
        f"{N} tempo master",
        label="MASTER",
        light=AMB,
        manual_ref="MASTER button",
    )
    P.put("key_sync", f"{k}.sync", at(212.0 + dx, 283.5), k, f"{N} sync", cap_text="SYNC", light=BLUE, manual_ref="SYNC button")
    P.put(
        "key_vinyl",
        f"{k}.vinyl",
        at(212.0 + dx, 95.5),
        k,
        f"{N} vinyl mode",
        label="VINYL MODE",
        light=BLUE,
        manual_ref="VINYL MODE button",
    )
    P.put(
        "key_mt",
        f"{k}.master_tempo",
        at(212.0 + dx, 151.63),
        k,
        f"{N} master tempo",
        label="TEMPO",
        group_label="MASTER",
        light=RED,
        manual_ref="MASTER TEMPO button",
    )
    P.put(
        "key_range",
        f"{k}.tempo_range",
        at(212.0 + dx, 127.39),
        k,
        f"{N} range of the tempo slider",
        label="TEMPO",
        sublabel="±6/±10/±16 WIDE",
        manual_ref="TEMPO ±6/±10/±16/WIDE button",
    )
# mixer keys
P.part(
    "key_scfx",
    "SOUND COLOR FX key",
    "button",
    dict(w=m(9.0), d=m(7.9), h=hs(0.9, None, 0.4)),
    dims=dict(opening_w=m(9.0), opening_d=m(7.9), key_w=m(7.28), key_d=m(6.29)),
    profile=solids(
        dict(inset=[[0, -3], [0, 0.05]], w=8.96, d=7.86, r=0.8, colour="#0c0d12"),
        dict(box=[7.6, 6.6, 5], r=0.6, at=[0, 0, -2], cut=True),
        dict(inset=[[0, -2], [0, 0.4], [0.5, 0.9]], w=7.28, d=6.29, r=0.5, colour=BLUE, glow=0.8),
        src="M13+HERO",
        tol=0.4,
        base=TOPB,
    ),
    look=dict(type="button", style="lit block", light=BLUE),
    material="milky clear plastic",
    colour=BLUE,
    finish="lit all over",
    motion=TACT,
    refs=[("M13", "plan"), ("TOP", "four of them")],
    light=dict(colour=BLUE, where="whole key"),
)
key(
    "key_onoff",
    "AUX and MIC ON/OFF key",
    12.9,
    7.9,
    0.9,
    BLUE,
    [("TOP", "both")],
    cap=(11.6, 6.5, "#0a1226"),
    where="edge and word; the whole key when on",
    detail=["The render shows AUX with a dark field (off) and MIC lit all over (on)."],
)
key(
    "key_cuehp",
    "Headphones cue key of a channel",
    7.9,
    7.9,
    0.9,
    AMB,
    [("TOP", "both")],
    cap=(6.4, 6.4, "#120d06"),
    where="edge and sign",
    detail=["Small square key, amber edge and headphones sign."],
)
for t, x, y in (("NOISE", 238.95, 155.5), ("PITCH", 253.0, 155.5), ("CRUSH", 238.95, 175.0), ("FILTER", 253.0, 175.0)):
    P.put(
        "key_scfx",
        f"colorfx.{t.lower()}",
        at(x, y),
        "mixer",
        f"Sound color effect {t.lower()}",
        label=t,
        group_label="SOUND COLOR FX",
        light=BLUE,
        manual_ref="SOUND COLOR FX buttons",
    )
P.put(
    "key_onoff",
    "aux.on_off",
    at(377.06, 67.5),
    "mixer",
    "Aux on or off",
    cap_text="AUX",
    label="ON/OFF",
    light=BLUE,
    manual_ref="AUX ON/OFF button",
)
P.put(
    "key_onoff",
    "mic.on_off",
    at(377.06, 151.5),
    "mixer",
    "Microphone on or off",
    cap_text="MIC",
    label="ON/OFF",
    light=BLUE,
    manual_ref="MIC ON/OFF button",
)
for n, x in ((1, 301.97), (2, 320.97)):
    P.put(
        "key_cuehp",
        f"ch{n}.cue",
        at(x, 183.33),
        "mixer",
        f"Channel {n} to the headphones",
        label=f"CH{n}",
        light=AMB,
        manual_ref="Headphones CUE button",
    )
P.part(
    "usb_stop",
    "USB STOP key",
    "button",
    dict(w=m(20.0), d=m(15.3), h=hs(0.5, None, 0.4)),
    dims=dict(opening_w=m(20.0), opening_d=m(15.3), key_w=m(18.3), key_d=m(14.0)),
    profile=solids(
        dict(inset=[[0, -3], [0, 0.05]], w=19.95, d=15.25, r=3.0, colour="#050506"),
        dict(inset=[[0, -1], [0, 0.1], [0.5, 0.5]], w=18.3, d=14.0, r=2.4, colour="#1a1a1c"),
        dict(cyl=[2.0, 0.1], at=[0, -4.5, 0.5], colour=RED, glow=0.9),
        src="M13+TOP",
        tol=0.4,
        base=TOPB,
    ),
    look=dict(type="button", style="plain", light=RED),
    material="ABS plastic (est)",
    colour="#1a1a1c",
    finish="satin black, red lamp",
    motion=TACT,
    refs=[("M13", "plan"), ("TOP", "straight")],
    light=dict(colour=RED, where="one round lamp of 2 mm"),
)
P.put(
    "usb_stop",
    "usb.stop",
    at(245.99, 56.2),
    "usb",
    "Stop the USB device",
    cap_text="USB STOP",
    light=RED,
    manual_ref="USB STOP button",
)
P.part(
    "usb_flap",
    "Flap over the USB socket",
    "socket",
    dict(w=m(22.0), d=m(20.8), h=est(0.4, "frame nearly flush", 0.3)),
    dims=dict(opening_w=m(22.0), opening_d=m(20.8), flap_w=m(20.3), flap_d=m(14.8), finger_hollow_w=m(14.3)),
    profile=solids(
        dict(inset=[[0, -6], [0, 0.1], [0.4, 0.4]], w=21.95, d=20.75, r=4.0),
        dict(box=[20.3, 19.2, 8], r=3.4, at=[0, 0, -3], cut=True),
        dict(box=[20.2, 14.7, 1.4], r=2.4, at=[0, -2.2, -1.4], colour="#222225"),
        dict(ball=17, at=[0, 5.4, 6.0], cut=True),
        src="M13+TOP",
        tol=0.6,
        base=TOPB,
    ),
    look=dict(type="socket", style="usb door"),
    standard="usb-a",
    material="ABS plastic (est)",
    colour="#19191b",
    finish="satin black flap with the USB sign raised",
    refs=[("M13", "outline, flap, finger hollow"), ("TOP", "closed"), ("HERO", "closed")],
    detail=["Flap with a round hollow at its front edge for the finger."],
    unknown=["socket under the flap"],
)
P.put(
    "usb_flap",
    "usb.port",
    at(245.99, 33.46),
    "usb",
    "USB socket for a storage device",
    label="500mA",
    manual_ref="USB device insertion slot",
)


# ==== lamps, displays, meter ==============================================================================================
def lens(id, name, w, d, col, rr, refs, h=0.15, **kw):
    P.part(
        id,
        name,
        "lens" if w != d else "led",
        dict(**(dict(dia=m(w)) if w == d else dict(w=m(w), d=m(d))), h=est(h, "looks flush", 0.2)),
        dims=dict(**(dict(opening_dia=m(w)) if w == d else dict(opening_w=m(w), opening_d=m(d)))),
        profile=solids(
            (
                dict(cyl=[w - 0.05, 1.5], at=[0, 0, h - 1.5], glow=0.8)
                if w == d
                else dict(box=[w - 0.05, d - 0.05, 1.5], r=rr, at=[0, 0, h - 1.5], glow=0.8)
            ),
            src="M13+TOP",
            tol=0.2,
            base=TOPB,
        ),
        look=dict(type="led", color=col),
        material="clear plastic",
        colour=col,
        finish="lit",
        refs=[("M13", "outline"), ("TOP", "lit")] + refs,
        light=dict(colour=col, where="whole lamp"),
        **kw,
    )


lens("lamp_power", "Standby lamp", 2.4, 2.4, "#7dff6a", 0, [])
lens("lamp_loop", "AUTO BEAT LOOP lamp", 5.6, 2.2, "#ffb070", 0.3, [])
lens("lamp_mode", "HOT CUE and SAMPLER lamp", 2.15, 2.15, "#ff5a30", 0, [])
lens("lamp_tempo", "Tempo guide lamp", 2.09, 5.5, GRN, 0.3, [])
lens("lamp_wlan", "WLAN lamp field", 11.3, 7.0, BLUE, 0.6, [("HERO", "at an angle")])
P.put("lamp_power", "unit.power_lamp", at(24.06, 13.46), "unit", "Standby lamp", light="#7dff6a", manual_ref="STANDBY indicator")
P.put(
    "lamp_wlan",
    "unit.wlan",
    at(311.49, 27.59),
    "unit",
    "Wireless network lamp",
    label="WLAN",
    light=BLUE,
    manual_ref="WLAN indicator",
)
for k, dx, N in DK:
    P.put(
        "lamp_loop",
        f"{k}.loop_lamp",
        at(28.98 + dx, 109.7),
        k,
        f"{N} loop is on",
        light="#ffb070",
        manual_ref="AUTO BEAT LOOP indicator",
    )
    for i, y, t in (("hotcue_lamp", 276.77, "HOT CUE"), ("sampler_lamp", 290.32, "SAMPLER")):
        P.put(
            "lamp_mode",
            f"{k}.{i}",
            at(58.49 + dx, y),
            k,
            f"{N} {t.lower()} lamp",
            label=t,
            light="#ff5a30",
            manual_ref="HOT CUE/SAMPLER indicators",
        )
    for i, y in (("tempo_up", 197.97), ("tempo_down", 211.03)):
        P.put("lamp_tempo", f"{k}.{i}", at(195.54 + dx, y), k, f"{N} tempo guide lamp", light=GRN, manual_ref="Tempo indicators")
P.part(
    "display_panel",
    "Gloss panel of the display",
    "panel",
    dict(w=m(147.07), d=m(48.8), h=est(0.05, "flush", 0.2)),
    dims=dict(corner_r=m(3.6), opening_w=m(146), opening_d=m(47.8), window_w=m(81), window_d=m(37.5)),
    profile=solids(
        dict(box=[147.0, 48.75, 2.5], r=3.6, at=[0, 0, -2.45]),
        dict(box=[81, 37.5, 6], r=0.8, at=[-0.15, 0.35, -3], cut=True),
        *[dict(cyl=[16.25, 6], at=[62.84, 11.05, -3], cut=True)],
        *[dict(box=[10.3, 4.1, 6], r=1.9, at=[a, b, -3], cut=True) for a, b in ((-63.16, -11.8), (-63.16, 12.6), (62.84, -11.8))],
        src="M13+TOP",
        tol=0.3,
        base=TOPB,
    ),
    look=dict(type="bezel"),
    material="clear plastic, black behind (est)",
    colour="#060607",
    finish="mirror-like gloss black",
    refs=[("M13", "outline"), ("TOP", "straight"), ("U_TOP", "on a used unit"), ("HERO", "at an angle")],
    detail=["One gloss sheet carries the display, three small oval keys and the turning knob."],
    build=["Rounded sheet with five openings."],
)
D7 = {
    "0": "abcdef",
    "1": "bc",
    "2": "abged",
    "3": "abgcd",
    "4": "fgbc",
    "5": "afgcd",
    "6": "afgedc",
    "7": "abc",
    "8": "abcdefg",
    "9": "abcdfg",
}


def seven(s, x, y, w, h, t=0.35):
    out = []
    for ch in s:
        for q in D7.get(ch, ""):
            bx, by, bw, bd = dict(
                a=(0, -h / 2, w, t),
                g=(0, 0, w, t),
                d=(0, h / 2, w, t),
                f=(-w / 2, -h / 4, t, h / 2 - 0.4),
                b=(w / 2, -h / 4, t, h / 2 - 0.4),
                e=(-w / 2, h / 4, t, h / 2 - 0.4),
                c=(w / 2, h / 4, t, h / 2 - 0.4),
            )[q]
            out.append(
                dict(
                    box=[round(bw, 2), round(bd, 2), 0.06], at=[round(x + bx, 2), round(y + by, 2), 0.3], colour="#eef4ff", glow=1
                )
            )
        x += w * 1.75
    return out


P.part(
    "vfd",
    "Display, white and red signs on black",
    "display",
    dict(w=m(80.8), d=m(37.3), h=est(0.4, "only its surface is seen", 0.3)),
    dims=dict(display_below_panel=est(1.2, "behind the clear sheet", 0.8)),
    profile=solids(
        dict(box=[80.8, 37.3, 0.3], colour="#040405"),
        *seven("01", -35.5, -6.6, 3.2, 6.4),
        *seven("03", -20.9, -6.6, 3.2, 6.4),
        *seven("11", -8.6, -6.6, 3.2, 6.4),
        *seven("38", 2.5, -6.6, 3.2, 6.4),
        *seven("600", 19.8, -7.1, 2.0, 3.9, 0.28),
        *seven("1280", 18.4, -1.8, 1.7, 2.9, 0.25),
        *[dict(box=[0.55, 1.6, 0.06], at=[round(-9.5 + 0.92 * i, 2), -0.8, 0.3], colour="#e02020", glow=1) for i in range(24)],
        *[
            dict(box=[2.6, 0.35, 0.06], at=[round(-15.6 + 4.3 * i, 2), y, 0.3], colour="#dfe6f2", glow=1)
            for i in range(7)
            for y in (7.0, 10.4)
        ],
        dict(box=[11.2, 0.25, 0.06], at=[-34.3, 3.8, 0.3], colour="#eef4ff", glow=1),
        dict(box=[11.2, 0.25, 0.06], at=[-34.3, 7.2, 0.3], colour="#eef4ff", glow=1),
        src="M17+TOP",
        c="photo",
        tol=1.0,
        base="1.2 below the panel",
    ),
    look=dict(type="display", style="segment and dot display", color="#eef4ff"),
    material="vacuum fluorescent or LCD display (est)",
    colour="#040405",
    finish="white signs, red play bar and range sign",
    refs=[("TOP", "both switched on"), ("M17", "names of the fields"), ("HERO", "at an angle")],
    light=dict(colour="#eef4ff", where="signs; play bar in red"),
    detail=[
        "Track number, time (M, S, F), tempo with range sign, BPM in a frame, a red play bar, two lines of 16 dot-matrix letters."
    ],
    build=["Black plane 1.2 mm below the panel with own emissive signs."],
)
for k, dx, N in DK:
    P.place("display_panel", f"{k}.display_panel", *at(119.16 + dx, 49.35), HZ, parent="panel")
    P.put("vfd", f"{k}.display", at(119.01 + dx, 49.7), k, f"{N} display", h_seat=-1.6, manual_ref="Main unit display")
LED = [RED] + ["#ffa726"] * 2 + ["#c6ff1f"] * 4


def lamps():
    return [
        dict(box=[1.35, 5.4, 0.4], at=[x, round(122 + 7.5 * k - 143, 2), -0.14], colour=c, glow=0.9)
        for x in (-0.9, 0.91)
        for k, c in enumerate(LED)
    ] + [
        dict(box=[1.1, 1.1, 0.4], at=[x, round(122 + 7.5 * k - 143 - 2.1 + 1.4 * j, 2), -0.14], colour=c, glow=0.9)
        for x in (-8.0, 8.0)
        for k, c in enumerate(LED)
        for j in range(4)
    ]


P.part(
    "meter",
    "Level meter field: CH1, MASTER, CH2",
    "lens",
    dict(w=m(32.24), d=m(61.8), h=est(0.2, "nearly flush", 0.2)),
    dims=dict(
        opening_w=m(31.6),
        opening_d=m(61.2),
        corner_r=m(3.2),
        rows=m(7, "counted", 0),
        row_pitch=m(7.5),
        first_row_y=m(122.0),
        master_bar_w=m(1.35),
        master_bar_d=m(5.4),
        channel_dash=m(1.0),
    ),
    profile=solids(dict(box=[32.2, 61.75, 1.5], r=3.2, at=[0, 0, -1.3]), *lamps(), src="M13+TOP", tol=0.3, base=TOPB),
    look=dict(type="led_meter"),
    material="clear plastic, black behind (est)",
    colour="#0c0c0d",
    finish="gloss black; 1 red, 2 amber, 4 green rows",
    refs=[("M13", "rows"), ("TOP", "lit"), ("HERO", "at an angle")],
    light=dict(colour="#c6ff1f", where="each row"),
    detail=["In the middle two long bars in each row, at both sides four small dashes in each row."],
    build=["Rounded black field with emissive bars."],
)
P.put(
    "meter",
    "mixer.meter",
    at(311.5, 143.0),
    "mixer",
    "Level of channel 1, master and channel 2",
    type="led_meter",
    leds=dict(count=7, pitch=7.5, y0=122.0, columns=[303.5, 310.6, 312.41, 319.5], w=1.35, d=5.4, colors=LED, shape="rect"),
    manual_ref="Level indicators",
)


# ==== slide switches ======================================================================================================
def slider(id, name, w, d, ox, oy, bw, bd, h, rim, pos, steps, refs):
    P.part(
        id,
        name,
        "switch",
        dict(w=m(ox), d=m(oy), h=hs(h, "top of the slider", 0.6)),
        dims=dict(opening_w=m(ox), opening_d=m(oy), slot_w=m(w), slot_d=m(d), slider_w=m(bw), slider_d=m(bd)),
        profile=solids(
            dict(
                inset=[[0, -4.5], [0, 0.1 if rim else 0], [0.2, 0.25 if rim else 0.02]],
                w=round(ox - 0.05, 2),
                d=round(oy - 0.05, 2),
                r=2.0 if rim else 0.5,
                colour="#121214",
            ),
            dict(box=[w - 0.6, d - 0.6, 8], r=0.5, at=[0, 0, -3.5], cut=True),
            dict(inset=[[0, -3.5], [0, round(h - 0.4, 2)], [0.4, h]], w=bw, d=bd, r=0.4, at=[pos, 0, 0], colour="#2c2c2f"),
            dict(box=[0.8, round(bd - 1.6, 2), 0.1], at=[pos, 0, h - 0.04], colour="#f0f0f0" if not rim else "#55555a"),
            src="M13+TOP+HERO",
            tol=0.5,
            base=TOPB,
        ),
        look=dict(type="switch", style="slide"),
        material="ABS plastic (est)",
        colour="#121214",
        finish="satin black",
        motion=dict(kind="slide", axis="x", steps=steps),
        refs=[("M13", "plan"), ("TOP", "straight")] + refs,
        build=["Well with a small block in it."],
    )


slider(
    "switch_input",
    "Input selector slide switch",
    11.3,
    7.0,
    11.3,
    7.0,
    5.53,
    6.0,
    2.4,
    False,
    -1.9,
    2,
    [("HERO", "stands out of the panel")],
)
slider(
    "switch_curve",
    "CROSS F.CURVE slide switch in a frame",
    11.0,
    7.0,
    17.6,
    10.6,
    5.25,
    6.38,
    -0.2,
    True,
    0,
    3,
    [("HERO", "sunk")],
)
P.put(
    "switch_input",
    "ch1.input",
    at(279.52, 27.49),
    "mixer",
    "Channel 1 input: deck or socket",
    label="DECK1",
    sublabel="PHONO1/LINE1",
    manual_ref="DECK1, PHONO1/LINE1 selector switch",
)
P.put(
    "switch_input",
    "ch2.input",
    at(343.57, 27.49),
    "mixer",
    "Channel 2 input: deck or socket",
    label="DECK2",
    sublabel="PHONO2/LINE2",
    manual_ref="DECK2, PHONO2/LINE2 selector switch",
)
P.put(
    "switch_curve",
    "mixer.curve",
    at(311.5, 253.0),
    "mixer",
    "Crossfader curve",
    label="F.CURVE",
    group_label="CROSS",
    manual_ref="CROSS F. CURVE selector switch",
)


# ==== faders ==============================================================================================================
def cap(id, name, w, d, h, turn, refs, lineL):  # a wedge with a hollow top; long side w, travel along d (turn: long side along x)
    prof = lambda t: [
        [-t, 0.6],
        [-t, 1.4],
        [-t + 1.7, h - 0.6],
        [-t + 2.2, h],
        [t - 2.2, h],
        [t - 1.7, h - 0.6],
        [t, 1.4],
        [t, 0.6],
    ]
    e = w / 2 - 0.02
    L = dict(box=[w - 0.6, 0.95, 0.12] if turn else [0.95, w - 0.6, 0.12], at=[0, 0, h - 0.06], colour="#f4f4f4")
    ends = [
        dict(
            box=[0.16, 0.95, h - 2.0] if turn else [0.95, 0.16, h - 2.0],
            at=[q * e, 0, 1.3] if turn else [0, q * e, 1.3],
            colour="#f4f4f4",
        )
        for q in (1, -1)
    ]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=m(w if turn else d),
                d=m(d if turn else w),
                h=r(h, "rear drawing", 0.5),
                color="#1b1b1d",
                finish="satin black",
                line=True,
                line_color="#f4f4f4",
            )
        ),
        dims=dict(line_len=m(lineL), line_w=m(1.0)),
        profile=solids(
            dict(pts=prof(d / 2), d=w, **(dict(turn=90) if turn else {})), L, *ends, src="M13+M10+HERO", tol=0.5, base=TOPB
        ),
        detail=[
            "Flat wedge with a level top; the white line runs over the top and down both narrow ends, as the spare part picture shows."
        ],
        look=dict(type="fader_cap", style="wedge", line_color="#f4f4f4"),
        material="ABS plastic (est)",
        colour="#1b1b1d",
        finish="satin black, white line over the top and down both ends",
        motion=dict(kind="slide", axis="y" if turn else "x"),
        refs=[("M13", "plan"), ("HERO", "large and clear"), ("M10", "height")] + refs,
        build=["Pull the end outline across, lay the line in."],
    )


cap("fader_cap", "Channel fader cap", 20.0, 9.06, 16.1, True, [], 18.8)
cap("cross_cap", "Crossfader cap", 20.0, 9.06, 15.9, False, [], 18.8)
TP_ = [
    [-6.05, 0.6],
    [-6.05, 3.0],
    [-5.2, 10.4],
    [-4.4, 11.9],
    [-1.6, 11.0],
    [1.6, 11.0],
    [4.4, 11.9],
    [5.2, 10.4],
    [6.05, 3.0],
    [6.05, 0.6],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=m(15.76),
            d=m(12.15),
            h=r(11.9, "rear drawing", 0.4),
            color="#1d1d1f",
            finish="satin black",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(line_len=m(11.2), line_w=m(0.8)),
    profile=solids(
        dict(pts=TP_, d=15.76, turn=90),
        dict(box=[11.2, 0.8, 0.12], at=[0, 0, 11.0], colour="#f4f4f4"),
        src="M13+M10+HERO",
        tol=0.5,
        base=TOPB,
    ),
    look=dict(type="pitch_fader"),
    material="ABS plastic (est)",
    colour="#1d1d1f",
    finish="satin black, white line in a shallow hollow",
    motion=dict(kind="slide", axis="y", travel_mm=m(60.1, "first to last long line", 0.3)),
    refs=[("M13", "plan"), ("HERO", "both"), ("M10", "height"), ("U_TOP", "on a used unit")],
    build=["Pull the end outline across, lay the line in."],
)
for n, x in ((1, 279.5), (2, 343.57)):
    P.put(
        "fader_cap",
        f"ch{n}.fader",
        at(x, 220.0),
        "mixer",
        f"Channel {n} fader",
        type="channel_fader",
        orientation="vertical",
        slot=dict(x=x, y0=194.4, y1=245.6, w=2.87),
        scale_lines="eleven lines 4.4 mm apart, figures 10 to 0",
        manual_ref="Channel fader",
    )
P.put(
    "cross_cap",
    "mixer.crossfader",
    at(311.5, 279.97),
    "mixer",
    "Crossfader",
    type="crossfader",
    slot=dict(y=279.97, x0=285.9, x1=337.1, w=2.87),
    scale_lines="eleven upright lines 4.4 mm apart",
    manual_ref="Crossfader",
)
for k, dx, N in DK:
    P.put(
        "tempo_cap",
        f"{k}.tempo",
        at(212.0 + dx, 204.5),
        k,
        f"{N} tempo slider",
        label="TEMPO",
        slot=dict(x=round(212.0 + dx, 2), y0=167.8, y1=241.2, w=2.72),
        scale_lines="31 lines 2.0 mm apart on both sides of the slot, every fifth one longer",
        manual_ref="TEMPO slider",
    )
P.part(
    "slot_floor",
    "Dark slot under a slider",
    "other",
    dict(w=m(2.8), d=m(51.2), h=est(3, "depth hidden", 2)),
    profile=solids(dict(box=[2.8, 51.1, 0.4], at=[0, 0, -3.0]), src="M13", tol=0.5, base=TOPB),
    look=dict(type="rubber"),
    material="dust brush or dark plastic (est)",
    colour="#040405",
    finish="matt",
    refs=[("TOP", "slots look black"), ("M13", "slots")],
)
for n, x in ((1, 279.5), (2, 343.57)):
    P.place("slot_floor", f"panel.slot_ch{n}", *at(x, 220.0), HZ, parent="panel")

# ==== jog wheels ==========================================================================================================
JR = [("M13", "circles"), ("HERO", "at an angle"), ("FRONT", "from the front"), ("TOP", "straight"), ("U_TOP", "on a used unit")]
P.part(
    "jog_bowl",
    "Sunk ring round the jog wheel",
    "ring",
    dict(dia=m(144.0), h=est(4, "depth hidden", 2)),
    dims=dict(opening_dia=m(144.0)),
    profile=solids(
        dict(rz=[[60, -4.5], [72, -4.5], [72, 0], [71.5, 0], [70.6, -3.2], [60, -3.2], [60, -4.5]]),
        src="M13+TOP",
        tol=0.5,
        base=TOPB,
    ),
    look=dict(type="bezel"),
    material="ABS plastic (est)",
    colour="#121213",
    finish="satin black",
    refs=JR,
)
R0, Z0, R1, Z1 = 69.6, 0.9, 59.65, 10.5
NH = 22
slope = math.atan2(Z1 - Z0, R0 - R1)
BR = 14.0
DEP = 2.3
RM, ZM = 66.72 + 0.35, 3.68 + 0.35
rb, zb = RM + (BR - DEP) * math.sin(slope), ZM + (BR - DEP) * math.cos(slope)
dents = [dict(ball=2 * BR, at=[round(a, 3), round(b, 3), round(zb - BR, 3)], cut=True) for a, b in around(NH, rb, 180 / NH)]
RZ = [
    [0, -2.6],
    [69.0, -2.6],
    [69.89, -0.2],
    [69.89, 0.4],
    [R0, Z0],
    [67.6, 3.6],
    [65.0, 6.3],
    [62.2, 8.8],
    [R1, Z1],
    [59.0, 10.7],
    [58.8, 11.9],
    [58.5, 12.4],
    [57.7, 12.5],
    [57.5, 11.2],
    [0, 11.2],
]
P.part(
    "jog_ring",
    "Jog wheel: ring with finger hollows",
    "jog",
    dict(dia=m(139.78), h=hs(12.5, "panel to the upper edge", 0.4)),
    dims=dict(
        opening_dia=m(144.0),
        upper_edge_dia=m(119.3),
        upper_edge_h=hs(10.5),
        inner_ring_dia=m(117.0),
        inner_ring_h=hs(12.5),
        hollow_count=m(NH, "counted", 0),
        hollow_pitch_deg=m(round(360 / NH, 2), "the axis toward the player lies between two hollows", 0.1),
        hollow_w=m(13.6, None, 0.4),
        hollow_from_r=m(61.2, "inner end of the drawn hollow", 0.3),
        hollow_to_r=m(68.9, "open toward the outer edge", 0.5),
        hollow_depth=est(2.3, "ball of 28 mm that gives the drawn outline", 0.7),
    ),
    profile=solids(
        dict(rz=RZ),
        *dents,
        dict(rz=[[57.55, 11.25], [58.35, 11.25], [58.35, 12.55], [57.55, 12.55], [57.55, 11.25]], colour=BLUE, glow=0.9),
        src="M13+HERO",
        tol=0.5,
        base=TOPB,
    ),
    look=dict(type="jog_wheel", style="dimpled rim", rim_color="#8e8f92", top_color="#b9babd"),
    material="ABS plastic, silver paint (est)",
    colour="#8e8f92",
    finish="satin silver grey",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the top plate senses the hand"),
    refs=JR,
    light=dict(colour=BLUE, where="thin ring round the plate; the renders show it lit in four arcs"),
    detail=[
        "Slanting rim with 22 round hollows that run out over the lower edge.",
        "A thin clear ring between rim and plate lights up blue.",
    ],
    build=["Turn the ring, cut 22 balls of 28 mm out of the slope."],
    unknown=["whether the light ring is one piece"],
)
P.part(
    "jog_plate",
    "Top plate of the jog wheel",
    "plate",
    dict(dia=m(114.7), h=hs(0.6, "rises to z 99.3", 0.4)),
    profile=solids(
        dict(rz=[[0, 0], [57.35, 0], [57.35, 0.3], [56.9, 0.6], [0, 0.6]], metal=True),
        src="M13+HERO",
        tol=0.4,
        base="11.2 above the panel",
    ),
    look=dict(type="plate", style="spun metal"),
    material="aluminium (est)",
    colour="#b9babd",
    finish="spun: light and dark rays run from the middle",
    refs=JR,
    build=["Flat disc with a small edge radius; circular brush pattern."],
)
for k, dx, N in DK:
    P.place("jog_bowl", f"{k}.jog_bowl", *at(119.0 + dx, 191.0), HZ, parent="panel")
    P.put("jog_ring", f"{k}.jog", at(119.0 + dx, 191.0), k, f"{N} jog wheel", manual_ref="Jog dial")
    P.place("jog_plate", f"{k}.jog_plate", *at(119.0 + dx, 191.0), HZ + 11.2, parent=f"{k}.jog")


# ==== front jacks =========================================================================================================
def JACK(o, i, ring, z):
    return solids(
        dict(
            rz=[[i, -9], [o, -9], [o, z - 0.25], [o - 0.3, z], [i + 1.1, z], [i + 1.0, -0.5], [i, -0.5], [i, -9]],
            colour="#19191b",
        ),
        dict(rz=[[i, -1.2], [i + 1.0, -1.2], [i + 1.0, 0.1], [i, 0.1], [i, -1.2]], colour=ring, metal=True),
        dict(cyl=[2 * i, 0.3], at=[0, 0, -8.8], colour="#040404"),
        src="FRONT",
        c="photo",
        tol=0.5,
        base=WALL,
    )


P.part(
    "jack_63",
    "6.3 mm headphones jack",
    "socket",
    dict(dia=fr(11.4, "collar", 0.8), protrude=est(0.5, "collar", 0.4)),
    dims=dict(hole_dia=est(6.4, "6.3 mm jack", 0.2)),
    profile=JACK(5.7, 3.2, "#d6d6d8", 0.5),
    look=dict(type="socket", style="jack 6.3"),
    standard="jack-6.3",
    material="plastic with a metal ring",
    colour="#19191b",
    finish="black, bright ring",
    refs=[("FRONT", "left of the middle"), ("HERO", "front"), ("M18", "PHONES jacks")],
)
P.part(
    "jack_35",
    "3.5 mm headphones jack",
    "socket",
    dict(dia=fr(7.4, "collar", 0.8), protrude=est(0.3, "collar", 0.3)),
    dims=dict(hole_dia=est(3.6, "3.5 mm jack", 0.2)),
    profile=JACK(3.7, 1.8, "#4a4a4d", 0.3),
    look=dict(type="socket", style="mini jack"),
    standard="mini-jack-3.5",
    material="plastic",
    colour="#19191b",
    finish="satin black",
    refs=[("FRONT", "left of the middle"), ("HERO", "front"), ("M18", "PHONES jacks")],
)
P.put(
    "jack_63",
    "front.phones_63",
    (fr(234.7), fr(34.8)),
    "front",
    "Headphones, 6.3 mm",
    face="front",
    face_y=FS,
    label="PHONES",
    manual_ref="PHONES jacks",
)
P.put(
    "jack_35",
    "front.phones_35",
    (fr(259.8), fr(33.8)),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    face_y=FS,
    label="PHONES",
    manual_ref="PHONES jacks",
)


# ==== rear ================================================================================================================
def rpart(id, name, size, prof, refs, dims=None, look=None, kind="socket", **kw):
    P.part(id, name, kind, size, dims=dims or {}, look=look or dict(type="socket"), profile=prof, refs=refs, **kw)


def rput(id, cid, x, z, title, **kw):
    P.put(id, cid, (r(x, "middle"), r(z, "middle")), "rear", title, face="rear", face_y=RW, **kw)


RR_ = [("M10", "outline"), ("REAR", "straight")]


def rca(col):
    return solids(
        dict(rz=[[0, -4], [4.4, -4], [4.4, 0], [5.6, 0], [5.6, 0.9], [4.9, 1.4], [0, 1.4]], colour="#131315"),
        dict(rz=[[0, 0], [4.15, 0], [4.15, 9], [3.5, 9], [3.5, 1.5], [0, 1.5]], colour="#cfcfd2", metal=True),
        dict(cyl=[3.2, 0.2], at=[0, 0, 1.5], colour="#030303"),
        dict(rz=[[1.6, 1], [3.5, 1], [3.5, 8.6], [1.6, 8.6], [1.6, 1]], colour=col),
        src="M10+REAR",
        tol=0.6,
        base=WALL,
    )


for id, n, c in (("rca_white", "RCA socket, white", "#efefea"), ("rca_red", "RCA socket, red", "#c81f2a")):
    rpart(
        id,
        n,
        dict(dia=r(11.23), protrude=m(9.0, "pieces behind the edge in the top drawing reach y -3.8", 1.5)),
        rca(c),
        RR_,
        dims=dict(shell_dia=est(8.3, "usual RCA shell", 0.2)),
        look=dict(type="socket", style="rca", color=c),
        standard="rca",
        material="nickel-plated shell, coloured plastic",
        colour="#cfcfd2",
        finish="bright",
    )
for i, x, t in (
    ("master2", 495.2, "MASTER OUT 2"),
    ("booth", 480.0, "BOOTH OUT"),
    ("aux", 407.5, "AUX IN"),
    ("line2", 366.7, "PHONO 2 / LINE 2"),
    ("line1", 212.4, "PHONO 1 / LINE 1"),
):
    rput("rca_white", f"rear.{i}_l", x, 43.65, f"{t}, left", label="L", group_label=t, manual_ref=f"{t} jacks")
    rput("rca_red", f"rear.{i}_r", x, 29.9, f"{t}, right", label="R", group_label=t, manual_ref=f"{t} jacks")
rpart(
    "xlr_out",
    "XLR output socket, three pins",
    dict(dia=r(24.68), protrude=est(1.0, "flange", 0.5)),
    solids(
        dict(
            rz=[[8.53, -11], [10.3, -11], [10.3, 0], [12.34, 0], [12.34, 0.7], [12.0, 1.0], [9.0, 1.0], [8.53, 0.5], [8.53, -11]],
            colour="#141416",
        ),
        dict(cyl=[17.06, 0.5], at=[0, 0, -11], colour="#0b0b0c"),
        dict(box=[10.6, 3.4, 1.1], r=0.8, at=[0, -12.7, 0], colour="#6a6a6d", metal=True),
        *[
            dict(rz=[[0, -10.6], [1.15, -10.6], [1.15, -1.6], [0.7, -1.2], [0, -1.2]], at=[a, b, 0], colour="#d8d8da", metal=True)
            for a, b in ((-4.05, 0), (4.05, 0), (0, 4.0))
        ],
        src="M10+REAR",
        tol=0.5,
        base=WALL,
    ),
    RR_,
    dims=dict(inner_dia=r(17.06)),
    look=dict(type="socket", style="xlr male"),
    standard="xlr-3-male",
    material="black plastic shell, metal pins",
    colour="#141416",
    finish="satin black, bright pins",
)
rput(
    "xlr_out",
    "rear.master1_r",
    551.5,
    34.7,
    "Master out 1, right",
    label="R",
    group_label="MASTER OUT 1",
    manual_ref="MASTER OUT 1 jacks",
)
rput(
    "xlr_out",
    "rear.master1_l",
    523.5,
    34.7,
    "Master out 1, left",
    label="L",
    group_label="MASTER OUT 1",
    manual_ref="MASTER OUT 1 jacks",
)
rpart(
    "jack_mic",
    "MIC 6.3 mm jack",
    dict(dia=r(12.25), protrude=est(0.8, "collar", 0.5)),
    solids(
        dict(
            rz=[
                [3.2, -9],
                [5.6, -9],
                [5.6, 0],
                [6.12, 0],
                [6.12, 0.5],
                [5.8, 0.8],
                [4.9, 0.8],
                [4.9, 0.2],
                [3.2, 0.2],
                [3.2, -9],
            ],
            colour="#17171a",
        ),
        dict(rz=[[3.2, -0.5], [4.9, -0.5], [4.9, 0.4], [3.2, 0.4], [3.2, -0.5]], colour="#d9d9db", metal=True),
        dict(cyl=[6.4, 0.3], at=[0, 0, -8.8], colour="#030303"),
        src="M10+REAR",
        tol=0.5,
        base=WALL,
    ),
    RR_,
    dims=dict(inner_dia=r(9.8), hole_dia=est(6.4, "6.3 mm jack", 0.2)),
    look=dict(type="socket", style="jack 6.3"),
    standard="jack-6.3",
    material="plastic collar, bright ring",
    colour="#17171a",
    finish="black, bright ring",
)
rput("jack_mic", "rear.mic", 450.5, 29.9, "Microphone", label="MIC", manual_ref="MIC jack")
rpart(
    "switch_rear",
    "Small slide switch at the rear",
    dict(w=r(6.44), hgt=r(4.09), protrude=est(0.2, "nearly flush", 0.3)),
    solids(
        dict(box=[6.44, 4.09, 0.4], r=0.3, at=[0, 0, -0.2], colour="#070708"),
        dict(box=[3.0, 3.3, 0.7], at=[1.4, 0, 0], colour="#2c2c2f"),
        src="M10+REAR",
        tol=0.4,
        base=WALL,
    ),
    RR_,
    kind="switch",
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#070708",
    finish="satin black",
)
for i, x, t, l in (
    ("aux_level", 425.5, "Aux input level, 12 dB or 0 dB", "LINE"),
    ("line2_type", 384.4, "Input 2 phono or line", "PHONO"),
    ("line1_type", 230.5, "Input 1 phono or line", "PHONO"),
):
    rput(
        "switch_rear",
        f"rear.{i}",
        x,
        28.7,
        t,
        label=l,
        manual_ref="LINE/PHONO selector switch" if "line" in i else "LINE/PORTABLE PLAYER selector switch",
    )
rpart(
    "gnd_screw",
    "SIGNAL GND screw",
    dict(dia=r(8.0), protrude=est(5, "head and washer", 2)),
    solids(
        dict(rz=[[0, 0], [4.0, 0], [4.0, 0.8], [3.4, 0.8], [3.4, 3.6], [2.6, 4.8], [0, 5.0]], colour="#d8d8da", metal=True),
        dict(box=[7, 0.9, 1.4], at=[0, 0, 4.0], cut=True),
        dict(box=[0.9, 5, 1.4], at=[0, 0, 4.0], cut=True),
        src="M10+REAR",
        tol=0.5,
        base=WALL,
    ),
    RR_,
    look=dict(type="terminal"),
    standard="ground-terminal",
    material="nickel-plated steel (est)",
    colour="#d8d8da",
    finish="bright, slot and cross",
    kind="terminal",
)
rput("gnd_screw", "rear.gnd", 253.44, 50.1, "Signal ground", label="SIGNAL GND", manual_ref="SIGNAL GND terminal")
rpart(
    "usb_b",
    "USB type B socket",
    dict(w=r(14.5), hgt=r(13.6), protrude=est(0.3, "edge", 0.3)),
    solids(
        dict(box=[14.5, 13.6, 0.3], r=0.6, colour="#1b1b1d"),
        dict(xy=[[-5.7, 5.3], [5.7, 5.3], [5.7, -2.6], [3.2, -5.3], [-3.2, -5.3], [-5.7, -2.6]], h=12, at=[0, 0, -8], cut=True),
        dict(
            xy=[[-5.7, 5.3], [5.7, 5.3], [5.7, -2.6], [3.2, -5.3], [-3.2, -5.3], [-5.7, -2.6]],
            h=0.3,
            at=[0, 0, -8],
            colour="#050505",
        ),
        dict(box=[5.6, 3.2, 7.2], at=[0, 0, -7.8], colour="#e9e9ea"),
        src="M10+REAR",
        tol=0.4,
        base=WALL,
    ),
    RR_,
    dims=dict(shell_w=r(11.45), shell_h=r(10.6)),
    look=dict(type="socket", style="usb b"),
    standard="usb-b",
    material="metal shell, white tongue",
    colour="#1b1b1d",
    finish="black edge",
)
rput("usb_b", "rear.usb", 164.5, 28.8, "USB for a computer", label="USB", manual_ref="USB connector")
IEC = [[-11.6, 6.4], [11.6, 6.4], [11.6, -2.0], [7.0, -6.6], [-7.0, -6.6], [-11.6, -2.0]]
rpart(
    "iec_inlet",
    "Mains inlet, IEC C14",
    dict(w=r(32.0), hgt=r(23.9), protrude=est(1.2, "collar", 0.7)),
    solids(
        dict(inset=[[0, 0], [0, 0.8], [0.5, 1.2]], w=32.0, d=23.9, r=3.5, colour="#141416"),
        dict(box=[27.5, 19.5, 14], r=1, at=[0, 0, -13.9], colour="#101012"),
        dict(xy=[[round(a * 1.08, 2), -b] for a, b in IEC][::-1], h=16, at=[0, 0, -12], cut=True),
        *[
            dict(box=[2.0, 4.0, 8], at=[a, b, -12.2], colour="#e0e0e2", metal=True)
            for a, b in ((-7.0, 1.6), (7.0, 1.6), (0, -2.4))
        ],
        src="M10+REAR",
        tol=0.8,
        base=WALL,
    ),
    RR_,
    dims=dict(collar_w=r(29.9), collar_h=r(21.8), opening_w=r(25.2), opening_h=r(14.6)),
    look=dict(type="socket", style="iec c14"),
    standard="iec-c14",
    material="plastic, metal pins",
    colour="#141416",
    finish="satin black",
)
rput("iec_inlet", "rear.ac_in", 122.5, 38.8, "Mains inlet", label="AC IN", manual_ref="AC IN")
rpart(
    "lock_slot",
    "Security slot",
    dict(w=r(4.5), hgt=r(8.5), protrude=est(0, "an opening", 0.3)),
    solids(dict(box=[4.4, 8.4, 0.3], at=[0, 0, -4], colour="#020202"), src="M10", tol=0.3, base=WALL),
    RR_,
    kind="other",
    look=dict(type="socket", style="security slot"),
    standard="kensington-slot",
    material="opening in the case",
    colour="#020202",
    finish="dark hole",
)
rput("lock_slot", "rear.lock", 67.5, 35.5, "Security slot", manual_ref="Kensington security slot")
P.part(
    "screw_rear",
    "Cross-head screw of the rear wall",
    "screw",
    dict(dia=photo(7.2, "REAR", None, 0.5), protrude=est(1.6, "round head", 0.5)),
    profile=solids(
        dict(rz=[[0, -2], [1.6, -2], [1.6, 0], [3.6, 0], [3.5, 0.5], [2.4, 1.3], [0, 1.6]], metal=True),
        dict(box=[3.6, 0.9, 3], at=[0, 0, 0.7], cut=True),
        dict(box=[0.9, 3.6, 3], at=[0, 0, 0.7], cut=True),
        src="REAR",
        c="photo",
        tol=0.4,
        base=WALL,
    ),
    look=dict(type="screw", style="cross"),
    material="steel, bright zinc",
    colour="#c4c4c7",
    finish="bright",
    refs=[("REAR", "seven of them"), ("M10", "circles")],
)
P.print(
    "printed_path",
    [
        photo(530.4, "REAR", None, 0.5),
        photo(47.3, "REAR", None, 0.5),
        photo(536.2, "REAR", None, 0.5),
        photo(53.1, "REAR", None, 0.5),
    ],
    "REAR",
    points=[
        [round(533.3 + 2.9 * math.cos(math.radians(a)), 2), round(50.2 + 2.9 * math.sin(math.radians(a)), 2)]
        for a in range(0, 361, 15)
    ],
    line_mm=0.25,
    face="rear",
    color="#e4e4e4",
)
P.print(
    "printed_dots",
    [
        photo(530.8, "REAR", None, 0.5),
        photo(47.6, "REAR", None, 0.5),
        photo(535.8, "REAR", None, 0.5),
        photo(50.8, "REAR", None, 0.5),
    ],
    "REAR",
    points=[[535.1, 50.2], [531.5, 50.2], [533.3, 48.3]],
    dot_mm=0.9,
    face="rear",
    color="#e4e4e4",
)
RS = [(570.4, 52.0), (506.0, 52.0), (384.2, 50.6), (334.7, 50.6), (288.3, 50.6), (239.5, 50.6), (487.6, 36.8)]
for k, (x, z) in enumerate(RS):
    P.place(
        "screw_rear",
        f"rear.screw_{k + 1}",
        photo(x, "REAR", None, 0.5),
        RW,
        photo(z, "REAR", None, 0.6),
        face="rear",
        parent="body.rear",
    )


# ==== printing ============================================================================================================
def load(p, d):
    if not os.path.exists(p):
        return d
    with open(p) as f:
        return json.load(f)


RAWT = load(f"{P.raw}/work/top.json", dict(features=[], text=[]))
F, TX = RAWT["features"], RAWT["text"]
MOVE = {q["i"]: q for q in load(f"{P.raw}/work/words.json", dict(words=[]))["words"]}
P.print("printed_fill", [m(228.85), m(7.5), m(393.0), m(299.2)], "M13+TOP", color=GLOSS)


def word(s, x, y, w, size, src="M13+TOP", **k):
    h = size * 0.716
    P.text(
        s,
        [m(round(x - w / 2, 2)), m(round(y - h / 2, 2)), m(round(x + w / 2, 2)), m(round(y + h / 2, 2))],
        src=src,
        **dict(dict(color=LEG), **k),
    )


LEVEL = {
    "USB": (0.42, "#b4f01e"),
    "CD": (0.42, "#b4f01e"),
    "MIDI": (0.42, "#b4f01e"),
    "DISC": (1.0, "#b4f01e"),
    "TAP": (0.92, "#ffb52b"),
    "SYNC": (1.92, "#3f95ff"),
    "CALL": (1.52, "#3f95ff"),
    "MODE": (1.62, "#f4f4f4"),
    "AUX": (1.02, "#3f95ff"),
    "STOP": (0.55, "#ffffff"),
}
DISP = {"TIME", "AUTO CUE", "UTILITY", "INFO", "BACK", "TOP", "SELECT PUSH"}
DARK = {"QUANTIZE": 0.1, "DELETE": 0, "SHIFT": 0.96}
for i, t in enumerate(TX):
    s, x, y = t["text"].strip(), t["x"], t["y"]
    if (
        "Square" in t.get("font", "")
        or not 8 < y < 300
        or t["font"].startswith("Helvetica") is False
        or i in (145, 144)
        or s in ("−", "?")
        or (len(s) == 1 and s in "SEARCH" and "ABC".find(s) < 0)
        or "/  10" in s
        or (s == "WIDE")
        or (s in "AC" and 130 < y < 142)
    ):
        continue
    q = MOVE.get(i, {})
    x, y, k = x + q.get("ax", 0), y + q.get("ay", 0), {}
    if i == 63:
        x = 264.2
    if s in ("SYNC", "CALL", "MODE", "TAP", "DISC"):
        x = t["x"]
    if s == "DISC":
        y = 33.95
    if s == "MASTER" and y > 250:
        x = t["x"] + 0.6
    if s == "MODE":
        y = 283.5
    if s in ("5V 500m", "5V  500m"):
        s, x, t = "500mA", x + 4.2, dict(t, w=9.2)
    if s == "A" and 15 < y < 24:
        continue
    if s == "LEV":
        s, x, t = "LEVEL", 377.1, dict(t, w=10.9)
    if s == "EL":
        continue
    if s in LEVEL and not (s == "AUX" and y < 60):
        k = dict(level=LEVEL[s][0], color=LEVEL[s][1])
    if s == "USB" and 230 < x < 260:
        k = dict(level=0.55, color="#ffffff")
    if s == "CUE" and 225 < y < 232:
        k = dict(level=0.95, color="#f4f4f4")
    if s == "MIC" and y > 150:
        k = dict(level=1.02, color="#3f95ff")
    if s in DISP or "QUANTIZE" == s:
        k = dict(level=0.06)
    if s in DARK:
        k = dict(level=DARK[s], color="#19191a") if DARK[s] else dict(color="#19191a")
    if s in ("CH1", "CH2", "MASTER") and 113 < y < 118:
        k = dict(level=0.3)
    if s == "QUANTIZE":
        k = dict(level=0.09, color="#121213")
    MARK = dict(P=0)
    if s in ("QUANTIZE", "SHIFT", "DELETE"):
        hw, hh = t["w"] / 2 + 0.55, t["size_mm"] * 0.36 + 0.5
        P.print(
            "printed_fill",
            [m(round(x - hw, 2)), m(round(y - hh, 2)), m(round(x + hw, 2)), m(round(y + hh, 2))],
            "TOP",
            corner_r=0.3,
            color=LEG,
            **({} if s == "DELETE" else dict(level=k["level"] - 0.03 if s == "QUANTIZE" else 0.94)),
        )
    word(s, x, y, t["w"], t["size_mm"], **k)
for k_, dx, N in DK:
    for s, x, y, w, z in (
        ((("STANDBY/ON", 36.5, 20.95, 22.8, 3.3),) if not dx else ())
        + ((("MP3/AAC/WAV/AIFF", 152.2, 18.3, 39.5, 4.2),) if not dx else ())
        + (
            ("4-BEAT", 70.3, 290.3, 12.6, 3.3),
            ("SAMPLER", 70.3, 294.2, 16.9, 3.3),
            ("REV", 63.7, 251.9, 7.0, 3.5),
            ("FWD", 174.4, 251.9, 8.1, 3.5),
            ("±6/±10/±16", 207.2, 119.75, 15.3, 2.8),
        )
    ):
        word(s, x + dx, y, w, z, "TOP")
    P.print("printed_frame", [m(215.6 + dx), m(118.1), m(224.5 + dx), m(121.4)], "TOP", line_mm=0.2, corner_r=0.2, color=LEG)
    word("WIDE", 220.05 + dx, 119.75, 7.2, 2.8, "TOP")
    for x, y, t_ in ((63.7, 247.9, "−"), (174.4, 247.9, "+")):
        word(t_, x + dx, y, 2.4, 3.5, "TOP")
    a0 = 45.5  # SEARCH on a white tab that bends round the wheel
    tab = [[a + dx, b] for f_ in F if f_["id"] == "F1310" for a, b in f_["pts"]]
    if not tab:
        continue
    P.print(
        "printed_icon",
        [
            round(min(p[0] for p in tab), 2),
            round(min(p[1] for p in tab), 2),
            round(max(p[0] for p in tab), 2),
            round(max(p[1] for p in tab), 2),
        ],
        "M13+TOP",
        icon="bent white tab with an arrow at both ends",
        outlines=[[[round(a, 2), round(b, 2)] for a, b in tab]],
        color=LEG,
    )
    for ch, a in zip("−SEARCH+", [37.3, 39.7, 41.6, 43.6, 45.7, 47.8, 50.0, 52.8]):
        word(
            ch,
            119.0 + dx + 76.2 * math.sin(math.radians(a)),
            191.0 - 76.2 * math.cos(math.radians(a)),
            1.7,
            2.6,
            "M13+TOP",
            color="#19191a",
            rotate_deg=round(a, 1),
        )
word("WIRELESS DJ SYSTEM", 526.5, 18.8, 43, 3.6, "TOP")
word("XDJ-R1", 563.5, 17.7, 26, 6.4, "TOP")
# shapes of the drawing: white lines, scales, arrows, signs
KN = (
    [(279.54, y, 8.2) for y in (53.5, 81.5, 109.5, 137.5, 165.5)]
    + [(343.57, y, 8.2) for y in (53.5, 81.5, 109.5, 137.5, 165.5)]
    + [
        (311.5, 67.5, 8.2),
        (311.5, 96.5, 8.2),
        (246, 95.5, 8.2),
        (246, 123.5, 8.2),
        (376.9, 39.5, 8.2),
        (377, 95.5, 8.2),
        (377, 123.5, 8.2),
        (182.04, 95.5, 8.2),
        (55.96, 95.5, 7.6),
        (182, 60.4, 8.3),
        (28.99, 123.5, 8.4),
        (28.99, 190.5, 9.6),
        (212, 95.5, 4.7),
        (212, 151.6, 4.7),
        (212, 127.4, 4.8),
        (181.7, 123.5, 6.8),
        (119, 191, 73.0),
    ]
)
OFF = set(
    "F2515 F0 F3 F4 F5 F299 F300 F1152 F1493 F1494 F1511 F1518x F1556 F1559 F1562 F1563 F1566 F1569 F1571 F1572 F1573 F1576 F1579 F1580 F1279 F2303 F2304 F2305 F2514 F2515 F2516 F2517 F2646 F2647 F2648 F2649 F2655 F2660 F1245 F951".split()
)
BOX = [
    (286, 8, 337, 20.5),
    (60, 13, 99, 22.5),
    (128, 9, 190, 22.5),
    (25.2, 18, 50, 23.5),
    (198, 286.5, 226, 296),
    (440, 10, 600, 24),
    (60, 287.5, 82, 297.5),
    (20, 25, 38, 74),
    (290, 112, 330, 176),
    (201, 26, 224, 37.5),
    (197, 117.6, 226, 122),
    (235, 22, 257, 46),
    (303, 22, 320, 32),
    (58, 247, 69, 255),
    (170, 247, 180, 255),
    (20.0, 146, 46, 157),
    (14, 145, 26, 157),
    (202.5, 170, 221.5, 238),
    (288.5, 266, 334.5, 294),
    (265, 194, 293.5, 246),
    (329, 194, 358, 246),
    (274, 23, 285, 31.4),
    (338, 23, 349, 31.4),
    (304, 248, 319, 258),
    (297, 179, 326, 188),
    (77, 91, 161, 100),
    (205, 257, 219, 289.5),
    (113, 276.5, 176, 290),
    (64, 279, 103, 288),
    (235, 48.5, 257, 64),
    (45.5, 25, 192.7, 73.7),
    (369, 63, 384, 72),
    (369, 147, 384, 156),
    (168, 130, 186, 146),
]
CALLN = [(t["x"], t["y"]) for t in TX if "Square" in t.get("font", "")]
bb = lambda q, e=0: [
    round(min(a for a, _ in q) - e, 2),
    round(min(b for _, b in q) - e, 2),
    round(max(a for a, _ in q) + e, 2),
    round(max(b for _, b in q) + e, 2),
]
groups, dots, seenF = {}, {}, set()
FORCE = {"F644", "F645", "F801", "F802", "F1218", "F1219", "F1386", "F1387", "F1388", "F1393"}
for f in F:
    x, y = f["x"], f["y"]
    dot = f["kind"] == "circle" and f["w"] < 1.25
    if x > 396 or not 9 < y < 300 or f["id"] in OFF or (max(f["w"], f["h"]) > 60 and f["w"] > 0.8):
        continue
    if not dot and (f.get("fill") != "#231f20" or f.get("stroke")):
        continue
    if abs(f["w"] - 3.4) < 0.15 and abs(f["h"] - 2.0) < 0.15 and 230 < x < 393 and len(f.get("pts") or []) > 150:
        word("∞", x, y, 4.0, 3.4)
        continue
    if f["id"] in FORCE:
        pass
    elif abs(f["w"] - 1.1) < 0.1 and abs(f["h"] - 1.4) < 0.1 and 230 < x < 393:
        continue
    elif (
        any(math.hypot(x - a, y - b) < c for a, b, c in KN)
        or any(a < x < c and b < y < d for a, b, c, d in BOX)
        or any(abs(x - a) < 4 and abs(y - b) < 4 for a, b in CALLN)
    ):
        continue
    if max(f["w"], f["h"]) > 12.9 and 30 < f["w"] < 32:
        pass
    key_ = (round(x, 1), round(y, 1), round(f["w"], 1))
    if key_ in seenF:
        continue
    seenF.add(key_)
    g = (int(x // 34), int(y // 34))
    if dot:
        dots.setdefault((g, round(f["w"], 1)), []).append([round(x, 2), round(y, 2)])
    elif f.get("pts") and len(f["pts"]) > 2:
        groups.setdefault(g, []).append([[round(a, 2), round(b, 2)] for a, b in f["pts"]])
    else:
        groups.setdefault(g, []).append(
            [
                [round(a, 2), round(b, 2)]
                for a, b in ((f["x0"], f["y0"]), (f["x1"], f["y0"]), (f["x1"], f["y1"]), (f["x0"], f["y1"]))
            ]
        )


def both(q, dx):
    return [[round(a + dx, 2), b] for a, b in q]


for (g, d), q in dots.items():
    for dx in ((0, DX) if max(a for a, _ in q) < 227 else (0,)):
        P.print("printed_dots", bb(both(q, dx), d / 2), "M13", points=both(q, dx), dot_mm=d, color=LEG)
for g, O in groups.items():
    for dx in (0, DX):
        o = [both(q, dx) for q in O if not dx or (max(a for a, _ in q) < 227 and max(b for _, b in q) > 24)]
        if o:
            P.print(
                "printed_icon", bb([p for q in o for p in q]), "M13", icon="lines, scale marks and signs", outlines=o, color=LEG
            )
for k_, dx, N in DK:
    ring = lambda cx, cy, q: [
        [round(cx + dx + q * math.cos(math.radians(a)), 2), round(cy + q * math.sin(math.radians(a)), 2)]
        for a in range(0, 361, 5)
    ]
    for cx, cy, q in ((28.99, 229.0, 16.1), (28.99, 271.0, 16.1), (55.96, 95.5, 8.75)):
        P.print("printed_path", bb(ring(cx, cy, q), 0.3), "M13+TOP", points=ring(cx, cy, q), line_mm=0.6, color=LEG)
    TL = [
        [round(a + dx, 2), round(174.4 + 2.003 * n, 2), round(b + dx, 2), round(174.4 + 2.003 * n, 2)]
        for n in range(31)
        for h_ in ((10.1,) if n % 5 == 0 else (9.15,))
        for a, b in ((212 - h_, 210.3), (213.7, 212 + h_))
    ]
    P.print("printed_lines", [m(201.9 + dx), m(174.1), m(222.1 + dx), m(234.8)], "M13", points=TL, line_mm=0.6, color=LEG)
    P.print(
        "printed_icon",
        [m(174.5 + dx), m(31.0), m(179.3 + dx), m(33.6)],
        "M13",
        icon="arrow back",
        outlines=[both(f_["pts"], dx) for f_ in F if f_["id"] == "F1156"],
        level=0.06,
        color=LEG,
    )
    # signs on keys
    P.print(
        "printed_icon",
        [m(23.5 + dx), m(268.4), m(34.5 + dx), m(273.4)],
        "TOP",
        icon="play, stroke, pause",
        outlines=[
            both(q, dx)
            for q in (
                [[23.3, 269.2], [23.3, 272.8], [27.2, 271.0]],
                [[27.6, 273.2], [28.1, 273.2], [30.0, 268.8], [29.5, 268.8]],
                [[31.0, 269.2], [32.2, 269.2], [32.2, 272.8], [31.0, 272.8]],
                [[33.2, 269.2], [34.4, 269.2], [34.4, 272.8], [33.2, 272.8]],
            )
        ],
        level=0.95,
        color="#f4f4f4",
    )
    P.print(
        "printed_icon",
        [m(17.0 + dx), m(149.9), m(41.1 + dx), m(153.1)],
        "TOP",
        icon="track search signs",
        outlines=[
            both(q, dx)
            for q in (
                [[17.0, 150.0], [17.6, 150.0], [17.6, 153.0], [17.0, 153.0]],
                [[20.5, 150.0], [20.5, 153.0], [17.6, 151.5]],
                [[23.5, 150.0], [23.5, 153.0], [20.6, 151.5]],
                [[41.1, 150.0], [40.5, 150.0], [40.5, 153.0], [41.1, 153.0]],
                [[37.6, 150.0], [37.6, 153.0], [40.5, 151.5]],
                [[34.5, 150.0], [34.5, 153.0], [37.4, 151.5]],
            )
        ],
        level=1.5,
        color="#f4f4f4",
    )
    P.print(
        "printed_icon",
        [m(210.6 + dx), m(28.6), m(214.0 + dx), m(32.4)],
        "TOP",
        icon="eject",
        outlines=[
            both(q, dx)
            for q in (
                [[210.6, 30.8], [213.9, 30.8], [212.25, 28.2]],
                [[210.6, 31.2], [213.9, 31.2], [213.9, 31.7], [210.6, 31.7]],
            )
        ],
        level=1.0,
        color="#b4f01e",
    )
    P.print(
        "printed_icon",
        [m(24.5 + dx), m(28.6), m(33.6 + dx), m(32.4)],
        "TOP",
        icon="USB sign",
        outlines=[
            both(q, dx)
            for q in (
                [[24.6, 30.3], [32.4, 30.3], [32.4, 30.7], [24.6, 30.7]],
                [[24.4, 29.8], [25.9, 29.8], [25.9, 31.2], [24.4, 31.2]],
                [[32.3, 29.9], [33.6, 30.5], [32.3, 31.1]],
                [[27.2, 30.3], [28.6, 28.9], [30.6, 28.9], [30.6, 29.3], [28.8, 29.3], [27.7, 30.4]],
                [[28.0, 30.6], [29.3, 32.0], [31.0, 32.0], [31.0, 31.6], [29.5, 31.6], [28.5, 30.6]],
            )
        ],
        level=0.42,
        color="#b4f01e",
    )
    cd = lambda q: [
        [round(28.9 + dx + q * 1.35 * math.cos(math.radians(a)), 2), round(47.9 + q * math.sin(math.radians(a)), 2)]
        for a in range(0, 361, 15)
    ]
    P.print("printed_path", bb(cd(2.7)), "TOP", points=cd(2.6), line_mm=0.35, level=0.42, color="#b4f01e")
    P.print("printed_path", bb(cd(0.8)), "TOP", points=cd(0.7), line_mm=0.35, level=0.42, color="#b4f01e")
    P.print(
        "printed_path",
        [m(26 + dx), m(62.9), m(31.8 + dx), m(66.2)],
        "TOP",
        points=both([[26.2, 66.0], [26.2, 63.1], [31.6, 63.1], [31.6, 66.0], [26.2, 66.0]], dx),
        line_mm=0.4,
        level=0.42,
        color="#b4f01e",
    )
    P.print(
        "printed_path",
        [m(24.8 + dx), m(66.6), m(33 + dx), m(67.4)],
        "TOP",
        points=both([[25.0, 67.1], [32.8, 67.1]], dx),
        line_mm=0.6,
        level=0.42,
        color="#b4f01e",
    )
    for x, y in ((51.7, 32.4), (51.7, 56.6)):
        P.print(
            "printed_dots",
            [m(x + dx - 0.4), m(y - 0.4), m(x + dx + 0.4), m(y + 0.4)],
            "TOP",
            points=[[round(x + dx, 2), y]],
            dot_mm=0.8,
            level=0.06,
            color=LEG,
        )
    for x, y, w in ((48.6, 43.0, 2.9), (50.5, 67.3, 2.9), (178.5, 42.8, 2.9)):
        P.print("printed_fill", [m(x + dx - w / 2), m(y - 0.4), m(x + dx + w / 2), m(y + 0.4)], "TOP", level=0.06, color=LEG)
P.print(
    "printed_frame",
    [m(35.16 - 6.3), m(13.76 - 3.05), m(35.16 + 6.3), m(13.76 + 3.05)],
    "M13+TOP",
    line_mm=0.6,
    corner_r=3,
    color=LEG,
)
word("5V", 241.0, 21.0, 3.6, 2.82)
P.print(
    "printed_lines",
    [m(243.3), m(20.3), m(245.3), m(21.6)],
    "TOP",
    points=[[243.3, 20.5, 245.3, 20.5], [243.3, 21.4, 243.8, 21.4], [244.05, 21.4, 244.55, 21.4], [244.8, 21.4, 245.3, 21.4]],
    line_mm=0.25,
    color=LEG,
)
P.print("printed_fill", [m(244.4), m(54.7), m(247.6), m(55.4)], "TOP", level=0.55, color="#ffffff")
for x in (279.5, 343.57):
    P.print(
        "printed_lines",
        [m(x - 12.9), m(197.5), m(x + 12.9), m(242.5)],
        "M13",
        points=[
            [round(x + a, 2), round(198 + 4.4 * n, 2), round(x + b, 2), round(198 + 4.4 * n, 2)]
            for n in range(11)
            for a, b in ((-12.9, -1.8), (1.8, 12.9))
        ],
        line_mm=0.5,
        color=LEG,
    )
    P.print(
        "printed_lines",
        [m(x - 12.9), m(197.5), m(x + 12.9), m(242.5)],
        "M13",
        points=[[round(x + a, 2), y, round(x + b, 2), y] for y in (198.0, 242.0) for a, b in ((-12.9, -1.8), (1.8, 12.9))],
        line_mm=1.0,
        color=LEG,
    )
for n_, w_ in ((range(11), 0.5), ((0, 10), 1.0)):
    P.print(
        "printed_lines",
        [m(289), m(267.1), m(334), m(292.9)],
        "M13",
        points=[
            [round(289.5 + 4.4 * n, 2), a, round(289.5 + 4.4 * n, 2), b] for n in n_ for a, b in ((267.1, 278.2), (281.8, 292.9))
        ],
        line_mm=w_,
        color=LEG,
    )


def hatch(x0, y0, x1, y1, st=1.0):
    P.print(
        "printed_dots",
        [m(x0), m(y0), m(x1), m(y1)],
        "TOP",
        points=[
            [round(x0 + 0.3 + i * st + (j % 2) * st / 2, 2), round(y0 + 0.3 + j * st / 2, 2)]
            for j in range(int((y1 - y0) / st * 2))
            for i in range(int((x1 - x0 - 0.5) / st))
        ],
        dot_mm=0.5,
        color="#8b8c8f",
    )


for a, b in ((230.5, 263.2), (264.7, 270.2), (289.0, 295.2), (327.8, 334.2), (353.0, 358.6)):
    hatch(a, 160.7, b, 170.2)
P.print("printed_fill", [m(231.6), m(163.4), m(261.6), m(167.6)], "TOP", color="#2c2c2e")
word("SOUND COLOR FX", 246.5, 165.4, 28.6, 3.4, "TOP")
for y in (181.0,):
    for x in (301.97, 320.97):
        P.print(
            "printed_path",
            [m(x - 1.8), m(181.2), m(x + 1.8), m(185.4)],
            "TOP",
            points=[
                [round(x + 1.6 * math.sin(math.radians(a)), 2), round(183.2 - 1.7 * math.cos(math.radians(a)), 2)]
                for a in range(-125, 126, 25)
            ],
            line_mm=0.6,
            level=1.02,
            color="#ffae2b",
        )
w0 = lambda q: [
    [round(311.5 + q * math.sin(math.radians(a)), 2), round(30.4 - q * math.cos(math.radians(a)), 2)] for a in range(-48, 49, 12)
]
for q in (1.6, 3.2, 4.8):
    P.print("printed_path", bb(w0(q)), "TOP", points=w0(q), line_mm=0.8, level=0.2, color="#0b1a38")
for b, w_, on in (
    ([62, 14.5, 98, 21.5], "software name with its sign, deck 1", 0),
    ([200.5, 288.6, 223.5, 293.2], "software name with its sign, below SYNC", 0),
    ([200.5 + DX, 288.6, 223.5 + DX, 293.2], "software name with its sign, below SYNC of deck 2", 0),
    ([460, 14.8, 501.5, 21.2], "name of the remote control software", 0),
    ([286.5, 10.8, 335.5, 19.4], "maker name at the rear of the mixer", 0),
    ([176.2, 11.2, 187.3, 20.2], "compact disc sign", 0),
):
    P.brand([m(round(q, 2)) for q in b], "TOP", w_)
P.brand([fr(263.5), fr(64), fr(361), fr(78)], "FRONT", "large maker name on the band", face="front")
P.brand(
    [hs(118, None, 3), hs(55, None, 2), hs(190, None, 3), hs(70, None, 2)],
    "HERO",
    "large maker name on the right end",
    face="right",
)
P.text("PHONES", [fr(240.3), fr(45.8), fr(255.0), fr(48.4)], src="FRONT", face="front", color="#8d8e91")
RP = dict(face="rear", color="#e4e4e4")
rx = lambda p: round(623 - p / 2.889, 2)
rz = lambda q: round(51.7 + (156 - q) / 2.889, 2)  # straight rear render at 1800 px -> mm, checked on the sockets


def rt(t, x, z, size=2.6, w=None):
    w = w or len(t) * size * 0.68
    h = size * 0.72
    P.text(
        t,
        [
            photo(round(x - w / 2, 1), "REAR", None, 0.5),
            photo(round(z - h / 2, 1), "REAR", None, 0.5),
            photo(round(x + w / 2, 1), "REAR", None, 0.5),
            photo(round(z + h / 2, 1), "REAR", None, 0.5),
        ],
        src="REAR",
        **RP,
    )


def rl(*L, w=0.35):
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in L),
            min(min(q[1], q[3]) for q in L),
            max(max(q[0], q[2]) for q in L),
            max(max(q[1], q[3]) for q in L),
        ],
        "M10+REAR",
        points=[list(q) for q in L],
        line_mm=w,
        **RP,
    )


for t, p, q, s, w in (
    ("MASTER OUT 1", 245, 259, 3.5, 26.3),
    ("1.GND", 243, 148, 2.5, 7.2),
    ("2.HOT", 276, 148, 2.5, 7.2),
    ("3.COLD", 242, 171, 2.5, 9.0),
    ("R", 173, 244, 3.5, 2.5),
    ("L", 317, 244, 3.5, 2.2),
    ("MASTER", 362, 257, 3.5, 15.9),
    ("OUT 2", 362, 268, 3.5, 12.0),
    ("BOOTH", 415, 257, 3.5, 13.0),
    ("OUT", 416, 268, 3.5, 9.0),
    ("L", 347, 201, 3.5, 2.2),
    ("L", 434, 201, 3.5, 2.2),
    ("R", 347, 244, 3.5, 2.5),
    ("R", 434, 244, 3.5, 2.5),
    ("MIC", 497, 259, 3.5, 6.5),
    ("PORTABLE", 551, 178, 2.7, 15.4),
    ("PLAYER 12 dB", 559, 188, 2.7, 20.6),
    ("LINE", 539, 212, 2.7, 6.4),
    ("0 dB", 563, 212, 2.7, 6.3),
    ("AUX IN", 621, 258, 3.5, 12.0),
    ("L", 599, 201, 3.5, 2.2),
    ("R", 599, 244, 3.5, 2.5),
    ("PHONO", 670, 212, 2.7, 9.8),
    ("LINE", 700, 212, 2.7, 6.4),
    ("L", 718, 201, 3.5, 2.2),
    ("R", 718, 244, 3.5, 2.5),
    ("PHONO 2 / LINE 2", 741, 259, 3.5, 29.8),
    ("SIGNAL", 1031, 160, 3.5, 13.3),
    ("GND", 1023, 173, 3.5, 7.8),
    ("PHONO", 1116, 212, 2.7, 9.8),
    ("LINE", 1146, 212, 2.7, 6.4),
    ("L", 1164, 201, 3.5, 2.2),
    ("R", 1164, 244, 3.5, 2.5),
    ("PHONO 1 / LINE 1", 1186, 259, 3.5, 29.8),
    ("USB", 1325, 266, 3.5, 7.5),
    ("AC IN", 1447, 243, 3.5, 9.6),
):
    rt(t, rx(p), rz(q), s, w)
rl(
    *[
        (rx(a), rz(b), rx(c), rz(d))
        for a, b, c, d in (
            (569, 236, 569, 258),
            (569, 258, 603, 258),
            (562, 217, 562, 222),
            (575, 195, 575, 222),
            (690, 236, 690, 258),
            (690, 258, 697, 258),
            (683, 217, 683, 222),
            (695, 217, 695, 222),
            (1135, 236, 1135, 258),
            (1135, 258, 1143, 258),
            (1128, 217, 1128, 222),
            (1140, 217, 1140, 222),
            (1231, 144, 1306, 144),
            (1306, 144, 1306, 200),
            (1306, 200, 1231, 200),
            (1231, 200, 1231, 144),
            (1067, 180, 1067, 187),
            (1062, 187, 1072, 187),
        )
    ]
)
for p, q, s in ((173, 156, -1), (316, 156, 1), (669, 163, 1), (1130, 163, -1)):
    P.print(
        "printed_icon",
        [min(rx(p + 5 * s), rx(p - 6 * s)), rz(q + 4), max(rx(p + 5 * s), rx(p - 6 * s)), rz(q - 4)],
        "REAR",
        icon="arrow toward a screw",
        outlines=[[[rx(p + 6 * s), rz(q)], [rx(p - 5 * s), rz(q - 4)], [rx(p - 5 * s), rz(q + 4)]]],
        **RP,
    )
for p, q, s in ((845, 183, 1), (955, 183, -1)):
    P.print(
        "printed_icon",
        [rx(p + 6), rz(q + 6), rx(p - 6), rz(q - 6)],
        "REAR",
        icon="arrow toward a screw of the stand",
        outlines=[[[rx(p - 5 * s), rz(q - 6)], [rx(p + 5 * s), rz(q - 1)], [rx(p - 1 * s), rz(q + 5)]]],
        **RP,
    )
P.brand([rx(1302), rz(163), rx(1235), rz(149)], "REAR", "maker name on the type field", face="rear")
for t, q, w in (("DJ SYSTEM", 167, 11.4), ("MODEL XDJ-R1", 175, 19.4), ("SYSTÈME DJ", 183, 13.0), ("MODÈLE XDJ-R1", 191, 21.0)):
    rt(t, rx(1268), rz(q), 2.4, w)
P.print(
    "printed_icon",
    [rx(1629), rz(214), rx(1620), rz(200)],
    "REAR",
    icon="padlock with a K",
    outlines=[
        [[rx(1620), rz(214)], [rx(1629), rz(214)], [rx(1629), rz(206)], [rx(1620), rz(206)]],
        [
            [rx(1622), rz(206)],
            [rx(1627), rz(206)],
            [rx(1627), rz(202)],
            [rx(1625.5), rz(200)],
            [rx(1623.5), rz(200)],
            [rx(1622), rz(202)],
        ],
    ],
    **RP,
)

# ==== spare parts =========================================================================================================
SP, SH = (
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/",
    "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-xdj-r1-spare-parts-xdj-r1/",
)
for part_, no, u, t in (
    (
        ["fader_cap", "cross_cap"],
        "100-22-2824-HA",
        "370401/116825/100-22-2824__86745__69325.1677773426.jpg",
        "flat wedge cap with a white line",
    ),
    (
        ["key_cue", "key_play"],
        "701-XDJR1-5325",
        "370840/113787/button-play-cue-2__34114.1556868433.jpg",
        "both keys on their frame, black spun look",
    ),
    (
        "mixer_cover",
        "703-XDJR1-1394",
        "370856/113793/mixer-panel-1__96916.1556868436.jpg",
        "bare mixer panel with all openings and prints",
    ),
):
    P.spare(part_, no, SP + u, SH, t)

# ==== proof, words ========================================================================================================
FL = "work/flat.json"
if os.path.exists(f"{P.raw}/{FL}"):
    P.flat_file("TOP", FL, note=load(f"{P.raw}/work/flat-note.json", {}).get("note", ""))
for k, s in (("hero", "HERO"), ("front", "FRONT"), ("used", "U_TOP")):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(s, f"work/cam-{k}.json", note=load(f"{P.raw}/work/{k}-note.json", {}).get("note", ""))
P.gaps = [
    "Right end picture: looked for and not found as a straight view; the angle render HERO shows the right end, the used unit shows one straight end.",
    "Inside: no photo of an open unit was found; the exploded view shows the inner pieces, one spare part picture shows the CD mechanism.",
    "Printed words stand up to 2 mm away from their place in the manual drawing. The packet uses the place in the maker's straight render; two used units agree with it by eye.",
    "Depth of the CD slots, dust brush or flap behind them: only seen dark.",
    "USB socket under the flap on the panel: not seen open.",
    "Socket field at the rear: 5.4 mm behind the edge of the band, read from a photo of the underside, +-1.5 mm.",
    "How far RCA, XLR and jack sockets stand out: from the short pieces behind the edge in the top drawing, or usual size (est).",
    "Jog wheel: weight, and whether the blue ring is one light ring or four arcs, not known; the renders show four lit arcs.",
    "Display kind (fluorescent or LCD) is not named in the pages read.",
    "The tablet stand that comes with the unit is not part of this packet; its four slots and two holes are.",
    "Colours are read from renders; a used unit shows the band a little darker and more lilac.",
    "The specification page of the maker's own site opened without readable figures; size and weight come from a copy of the manual page, and the sales sheet agrees.",
]
P.gaps += [
    "Which rotary knob is 100-DJM250-2826-HA and which 100-DJM100-2826-HA: read from the leader lines of the exploded view; black and grey may be the other way round.",
    "STANDBY key: taken as one of the 100-TINY-2965S keys from the leader lines.",
]
P.brief = dict(
    summary="A wide, flat all-in-one system, 623 x 308 mm: two decks with spun metal jog wheels in silver rims with 22 finger hollows, a gloss black two-channel mixer in the middle, a dark grained top, a silver band all round, a black socket field at the rear and two CD slots in the front wall.",
    start_from="No other packet shares its case. RCA, XLR, jack, USB B and mains sockets are standard pieces; knobs with a white skirt are close to those of the DJM mixers of the same years, but shorter.",
    new_shapes=[
        "Silver band as a hoop with two long openings from below.",
        "Black tub that runs in toward the floor with a soft curve.",
        "Jog wheel with a slanting rim, 22 hollows and a thin blue light ring.",
        "CD slot with an arched frame and a hollow for the thumb.",
        "Gloss display panel with three oval keys and a turning knob.",
    ],
)
P.play = [
    "USB, CD or MIDI key chooses the source of each deck; the lit one is on.",
    "BEAT turns the length of the effect, LEVEL/DEPTH its strength; TRANS, FLANGER, ECHO and ROLL switch it on.",
    "AUTO BEAT LOOP: turn for the length, press to start and stop the loop.",
    "MODE changes the three blue keys between hot cues and samples.",
    "NOISE, PITCH, CRUSH and FILTER work with the grey COLOR knobs of both channels.",
    "DECK/PHONO switches at the rear edge of the mixer choose between the built-in deck and the sockets at the rear.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
