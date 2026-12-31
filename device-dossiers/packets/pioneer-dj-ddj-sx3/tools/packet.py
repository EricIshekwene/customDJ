"""DDJ-SX3 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Places on the top come from the maker's straight-from-above render (it is more regular than the manual drawing: the drawing is up to
0.9 mm off on the pad columns); sizes, front, rear and side outlines come from the manual's vector drawings and the straight renders.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-ddj-sx3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, Q, S = "manual/DDJ-SX3_DRI1542A_manual.pdf", "manual/DDJ-SX3_DRH1502A_quickstart_manual.pdf", "service/DDJ-SX3.pdf"
for key, f, page, title, tag, tol in (
    ("M6", M, 6, "Operating instructions p.6: whole unit from above", "drw", 0.3),
    ("M7", M, 7, "Operating instructions p.7: left deck from above", "drw", 0.3),
    ("M9", M, 9, "Operating instructions p.9: mixer from above", "drw", 0.2),
    ("M11", M, 11, "Operating instructions p.11: rear view drawing", "drw", 0.15),
    ("M12", M, 12, "Operating instructions p.12: front view drawing", "drw", 0.15),
    ("M8", M, 8, "Operating instructions p.8: what the deck controls do", None, None),
    ("M10", M, 10, "Operating instructions p.10: mixer and effect section, what the controls do", None, None),
    ("Q15", Q, 15, "Quick start guide p.15: specifications", "pub", None),
    ("SV1", S, 1, "Service manual 9.2: bottom section, exploded view", "drw", 1.5),
    ("SV2", S, 2, "Service manual 9.2: bottom section, parts list with part numbers", None, None),
    ("SV3", S, 3, "Service manual 9.3: control panel section, exploded view", "drw", 1.5),
    ("SV4", S, 4, "Service manual 9.3: control panel section, parts list with part numbers", None, None),
):
    P.source(key, f, page=page, title=title, tag=tag, tol=tol)
for key, f, title in (
    ("TOP", "pioneerdj_ddj-sx3_1.png", "Maker render from straight above, 3120 px"),
    ("HERO", "pioneerdj_ddj-sx3_2.png", "Maker render, three-quarter view from the front right, 3000 px"),
    ("FRONT", "pioneerdj_ddj-sx3_3.png", "Maker render of the front, straight on, 3000 px"),
    ("REAR", "pioneerdj_ddj-sx3_4.png", "Maker render of the rear, straight on, 3000 px"),
    ("LEFT", "pioneerdj_ddj-sx3_5.png", "Maker render of the left end, straight on, 3000 px"),
    ("SFLAT", "sera_pioneer-ddj-sx3-top-down-flat-v2-xl.jpg", "Serato hardware page, from straight above"),
    ("SANGLE", "sera_pioneer-ddj-sx3-top-down-angle-xl.jpg", "Serato hardware page, three-quarter view"),
    ("SREAR", "sera_pioneer-ddj-sx3-reverse-xl.jpg", "Serato hardware page, rear"),
    ("SFRONT", "sera_pioneer-ddj-sx3-front-xl.jpg", "Serato hardware page, front"),
    ("SLEFT", "sera_pioneer-ddj-sx3-side-xl.jpg", "Serato hardware page, left end"),
    ("CDECK", "microcms-assets_8DBB0E9C-4557-45AF-94C3-DEC97649284C.jpg", "Maker close-up, right deck and mixer at an angle"),
    ("CPADS", "microcms-assets_A06CA14B-5A5E-4F19-AE6B-1050745B1A21.jpg", "Maker close-up from above, pads and mode keys"),
    ("CJOG", "microcms-assets_94301D49-36E8-48A4-B9E3-590C4AE93DA4.jpg", "Maker close-up from above, jog centre display"),
    ("CFLIP", "microcms-assets_36FA0573-34BE-4F9F-BD2C-F31ABB5F364B.jpg", "Maker close-up from above, FLIP keys"),
    ("CCFX", "microcms-assets_A34F7A94-20EB-46F1-8C39-D8EE7CD84773.jpg", "Maker close-up from above, SOUND COLOR FX keys"),
    (
        "CSLIP",
        "microcms-assets_2FA15FF9-77CA-422E-A636-3180C32056FB.jpg",
        "Maker close-up from above, jog rim, SLIP key, needle strip",
    ),
    (
        "CMIC3",
        "microcms-assets_3DF6BDB4-CD15-4944-A2FE-1F21D497FBAC.jpg",
        "Maker close-up of the front, MIC3 jack, LEVEL knob, OFF/ON switch",
    ),
    ("CFX", "microcms-assets_6606EDC4-3D7E-4B96-9828-E45C6C759657.jpg", "Maker close-up from above, FX knobs and keys"),
    ("CUSB", "microcms-assets_95643922-08FE-410C-A3AE-7D26E64EA610.jpg", "Maker close-up of the two USB sockets at the rear"),
    ("LAUNCH", "microcms-assets_EE764E51-2CDC-444F-9A66-62E3896CF7E3.jpg", "Maker launch picture, three-quarter view"),
    ("PJOG", "bigcommerce_703-S1-1383-HA__39148.1567697254.jpg", "Real photo of the spare jog wheel 703-S1-1383-HA from above"),
    (
        "PJOGB",
        "bigcommerce_703-S1-1383-HA_2__29504.1567697250.webp",
        "Real photo of the spare jog wheel 703-S1-1383-HA, underside",
    ),
    ("PKNOB", "bigcommerce_fx-rotate-knob-3__24113.1556868400.jpg", "Real photo of the spare knob 100-S1-3006"),
    ("PGAIN", "bigcommerce_100-S1-3008-HA__59633.1579288427.jpg", "Real photo of the spare knob 100-S1-3008"),
    ("PBEAT", "bigcommerce_100-S1-3007__42364.1569502571.jpg", "Real photo of the spare knob 100-S1-3007"),
    ("PBROWSE", "bigcommerce_browser-rotate-knob-2__24347.1556868400.jpg", "Real photo of the spare knob 100-S1-3010"),
    ("PTEMPO", "bigcommerce_speed-push-button-3__92333.1556868399.jpg", "Real photo of the spare tempo cap 100-S1-3005"),
    ("PFADER", "bigcommerce_100-SXMK2-3157__30891.1567173932.jpg", "Real photo of the spare fader cap 100-SXMK2-3157"),
    ("PON", "bigcommerce_100-S1-2993-HA__93947.1567173884.jpg", "Real photo of the spare ON keys 100-S1-2993"),
    ("PCENSOR", "bigcommerce_censor-button-3__85838.1556868401.jpg", "Real photo of the spare key 100-S1B-2989"),
    ("PBACK", "bigcommerce_100-S1-2992S-HA__05993.1590457174.jpg", "Real photo of the spare double key 100-S1-2992S"),
    ("PSCREW", "bigcommerce_screw-55__78915.1556868426.jpg", "Real photo of the spare top screw 602-HP1010K-182"),
    ("PSCREWB", "bigcommerce_602-PTP3012-571-HA__91380.1567174268.jpg", "Real photo of the spare bottom screw 602-PTP3012-571"),
    ("UNDER", "gumtree_86_1bdba5.jpg", "Used unit: the whole underside at an angle"),
    ("UNDER2", "kleinanzeigen_cc76e39f-2c66-4fdc-b9c3-cecb55d4735a.jpg", "Another used unit: underside and front wall"),
    ("ENDL", "gumtree_86_edd1f2.jpg", "Used unit: left end and front wall"),
    ("ENDR", "gumtree_86_585456.jpg", "Used unit: right end and front wall"),
    ("RTOP", "bonedo_10_Pioneer_DDJ-SX.jpg", "Review photo: whole top of a real unit without power, 2032 px"),
    ("RFRONT", "bonedo_07_Pioneer_DDJ-SX3.jpg", "Review photo: front wall of a real unit, straight on, 2032 px"),
    ("RREAR", "bonedo_21_Pioneer_DDJ-SX.jpg", "Review photo: rear wall of a real unit, straight on, 2032 px"),
    ("RDECK", "bonedo_13_Pioneer_DDJ-SX.jpg", "Review photo: left deck, lower half, no light"),
    ("RMIX", "bonedo_12_Pioneer_DDJ-SX.jpg", "Review photo: upper mixer, no light"),
    ("RFADE", "bonedo_11_Pioneer_DDJ-SX.jpg", "Review photo: channel faders, no light"),
    ("RKEY", "bonedo_15_Pioneer_DDJ-SX.jpg", "Review close-up: CENSOR, KEY LOCK and KEY keys, no light"),
    ("RFLIP", "bonedo_16_Pioneer_DDJ-SX.jpg", "Review close-up: FLIP keys, no light"),
    ("RLOOP", "bonedo_17_Pioneer_DDJ-SX.jpg", "Review close-up: LOOP and PARAMETER keys, no light"),
    ("RCUE", "bonedo_24_Pioneer_DDJ-SX.jpg", "Review close-up: COLOR knob, CUE keys lit and unlit"),
    ("RLIB", "googleapis_25_Pioneer_DDJ-SX.jpg", "Review close-up: LIBRARY keys lit and unlit, BACK, LOAD PREPARE"),
    ("ULIT", "sbito_9fddf223-db10-4bfd-ade2-9e882d5c90ef.jpg", "Used unit with power on: pads and keys lit"),
    ("ULIT2", "sbito_d52f37db-3a53-4b13-84dc-3ce995f78b68.jpg", "Used unit with power on: every lit key, pads without light"),
    ("UMIX", "mercatinomusicale_8543547_1794605731.jpg", "Used unit at work: mixer and right deck from the front, 3052 px"),
):
    P.source(key, f, title=title)
T7, T9, F, R = (
    P.drawing("work/p7.json", "M7"),
    P.drawing("work/p9.json", "M9"),
    P.drawing("work/front.json", "M12"),
    P.drawing("work/rear.json", "M11"),
)

FLAT_NOTE, CAMERAS = "", (("HERO", "hero"), ("SANGLE", "sangle"), ("CDECK", "cdeck"), ("LAUNCH", "launch"))
BLACK, KEYTOP, WHITE, RED, ORANGE, BLUE, GREEN, TAG = (
    "#1b1b1c",
    "#1f1f20",
    "#ececec",
    "#f0150c",
    "#f5871f",
    "#3d6cff",
    "#43c90e",
    "#b6b6b6",
)


def r2(v):
    return round(float(v), 2)


def t(v, how, tol=0.12):
    return photo(v, "TOP", how, tol)  # read on the straight top render laid flat


def ring(cx, cy, r):
    return [r2(cx - r), r2(cy - r), r2(cx + r), r2(cy + r)]


def Z(h):
    return r2(50.15 + h)  # height above the top face -> height above the desk


def polar(r, a):
    return r * math.sin(math.radians(a)), -r * math.cos(math.radians(a))  # degrees from the rear edge, clockwise seen from above


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H, FOOT = (
    pub(664.0, "Q15"),
    drw(340.09, "M9", "outline F0; six drawings of the manual agree within 0.01 mm", 0.15),
    F["F0"].z1,
    drw(2.0, "M12", "F145"),
)
MID, DX = (
    332.0,
    431.54,
)  # middle of the unit; the right deck repeats the left one at + DX (48 pairs measured on the top render, +-0.05)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-SX3",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2018, "Q15", "(c) 2018"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
    sister_units=["DDJ-SX", "DDJ-SX2", "DDJ-RX"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(0.8, "M9", "plate opening F3.r"),
    published=dict(
        width_mm=pub(664.0, "Q15"),
        depth_mm=pub(354.4, "Q15", "the case plus the cord hook (6.9 mm behind it) and the front knobs (7.4 mm in front of it)"),
        height_mm=pub(70.4, "Q15", "desk to knob pointer"),
        weight_kg=pub(6.1, "Q15"),
    ),
    measured=dict(
        case_depth_mm=D,
        cord_hook_behind_case_mm=t(6.94, "hook seen from above", 0.15),
        front_knobs_before_case_mm=t(7.37, "knobs seen from above", 0.2),
        overall_height_mm=drw(70.31, "M12", "knob pointers"),
        case_underside_above_desk_mm=FOOT,
        body_bottom_above_desk_mm=FOOT,
        ends=dict(
            note="both ends are cut away below: from x 22.6 at z 3.6 up to x 0 at z 20.7, then the end wall leans in by 3.4 mm up to the top face"
        ),
    ),
    feet=dict(count=6, w_mm=25.0, d_mm=8.1, centres_mm=[[x, y] for y in (27.3, 312.6) for x in (54.0, 332.0, 610.0)]),
    engine=dict(
        body_color="#202021",
        face_color="#1c1c1d",
        top_color="#18181a",
        legend_color="#ececec",
        legend_dim_color="#b6b6b6",
        top_roughness=0.38,
        top_metalness=0.25,
    ),
    modules=[
        dict(id="deck_left", x=[5.08, 227.88], finish="black brushed metal, hairlines from left to right", color="#141415"),
        dict(id="mixer", x=[229.16, 434.70], finish="warm dark grey, fine grain, matt", color="#2b2827"),
        dict(id="deck_right", x=[435.98, 658.92], finish="black brushed metal, hairlines from left to right", color="#141415"),
    ],
    seams=[
        dict(x0=227.88, x1=229.16, what="rib of the case between two plates"),
        dict(x0=434.70, x1=435.98, what="rib of the case between two plates"),
    ],
)
P.specs = dict(
    power="AC adapter, DC 5 V 3 A",
    audio="24 bit, 44.1 kHz",
    weight_kg=6.1,
    usb="two USB type B sockets, two computers at once",
    jog="touch top, centre display",
    pads="16, velocity sensitive",
    software="Serato DJ Pro",
)
P.io = [
    dict(panel="rear", what="MASTER OUT 1, XLR pair", count=1),
    dict(panel="rear", what="MASTER OUT 2, RCA pair", count=1),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS pair", count=1),
    dict(panel="rear", what="LINE in, RCA pair (CH3, CH4)", count=2),
    dict(panel="rear", what="LINE/PHONO in, RCA pair (CH1, CH2)", count=2),
    dict(panel="rear", what="MIC1, combined XLR and 6.35 mm", count=1),
    dict(panel="rear", what="MIC2, XLR", count=1),
    dict(panel="rear", what="USB type B", count=2),
    dict(panel="rear", what="DC IN 5 V", count=1),
    dict(panel="rear", what="SIGNAL GND terminal", count=1),
    dict(panel="front", what="HEADPHONES 6.35 mm", count=1),
    dict(panel="front", what="HEADPHONES 3.5 mm", count=1),
    dict(panel="front", what="MIC3, 6.35 mm", count=1),
]
P.check("case depth + cord hook + front knobs", float(D) + 6.94 + 7.37, 354.4, "Q15", 0.5)
P.check("overall height: knob pointers above the desk", 70.31, 70.4, "Q15", 0.5)
P.check("case depth on the straight top render at the scale of the published width", 340.4, 340.09, "TOP", 0.5)
P.check("jog wheel in the drawing: width against depth (it must be round)", 158.0, 158.0, "M7", 0.3)
P.check("spacing of the two decks: top render against the drawing", DX, 431.51, "TOP", 0.1)
P.check("case height on the straight front render", 48.2, 48.15, "FRONT", 0.5)


# ---- case pieces ----------------------------------------------------------------------------------------------------------
def both_ends(
    left,
):  # half of an outline [(x, z above the desk)] from the bottom up -> closed outline round the middle, z from the case underside
    a = [[r2(x - MID), r2(z - 2.0)] for x, z in left]
    return a + [[-x, z] for x, z in reversed(a)]


SIDE = [
    (27.95, 2.0),
    (26.04, 2.14),
    (24.2, 2.54),
    (22.58, 3.57),
    (2.31, 16.48),
    (1.43, 17.2),
    (0.57, 18.37),
    (0.15, 19.5),
    (0, 20.7),
    (1.44, 48.25),
    (1.6, 48.93),
    (2.03, 49.56),
    (2.67, 50.0),
    (3.44, 50.15),
]
STEP = [(27.95, 7.07), (25.28, 7.8), (5.08, 20.73), (6.27, 43.57), (6.75, 44.52), (7.7, 44.93)]
PANEL = [(27.95, 8.43), (26.04, 8.99), (6.48, 21.45), (7.61, 43.03), (8.18, 43.52)]
WALL_SINK = photo(1.0, "HERO", "how far the wall panel lies behind the case edge", 0.4)
HALF = float(D) / 2


# holes in the walls, as drawn: every one goes right through the 2.15 mm wall
def through(s, y, w=None):
    """one shape of the front or rear drawing as a hole in the front (y = HALF) or rear wall (y = -HALF), in the frame's own axes"""
    if s.d["kind"] == "circle":
        return dict(cyl=[r2(w or s.w), 9.0], at=[r2(s.x - MID), y - 4.5, r2(s.y - 2.0)], axis=[0, 1, 0], cut=True)
    if s.d["kind"] == "rrect":
        x, z, q = r2(s.x - MID), r2(s.y - 2.0), [(r2(a), r2(b)) for a, b in round_box(s.w, s.h, s.d.get("corner_r", 0.4))]
        return dict(pts=[[r2(x + a), r2(z + b)] for a, b in q], d=9.0, at=[0, y, 0], cut=True)
    q = [[r2(x - MID), r2(z - 2.0)] for x, z in simplify(s.pts, 0.06)]
    if math.dist(q[0], q[-1]) < 0.3:
        q.pop()  # the drawing closes the outline by coming back to its first point
    return dict(pts=q, d=9.0, at=[0, y, 0], cut=True)


def round_box(w, h, r, n=4):
    w, h, r = float(w), float(h), min(float(r), float(w) / 2 - 0.01, float(h) / 2 - 0.01)
    return [
        (cx + r * math.cos(math.radians(a + 90 * i / n)), cz + r * math.sin(math.radians(a + 90 * i / n)))
        for cx, cz, a in (
            (w / 2 - r, h / 2 - r, 0),
            (r - w / 2, h / 2 - r, 90),
            (r - w / 2, r - h / 2, 180),
            (w / 2 - r, r - h / 2, 270),
        )
        for i in range(n + 1)
    ]


REAR_HOLES = (
    "F503",
    "F507",
    "F498",
    "F493",
    "F492",
    "F406",
    "F420",
    "F413",
    "F478",
    "F456",
    "F383",
    "F374",
    "F418",
    "F382",
    "F378",
    "F352",
    "F368",
    "F363",
)
FRONT_HOLES = ("F573", "F576", "F392", "F453", "F305", "F405", "F515", "F309")
CUTS = (
    [through(R[i], -HALF) for i in REAR_HOLES]
    + [through(F[i], HALF) for i in FRONT_HOLES]
    + [
        dict(cyl=[7.2, 9.0], at=[r2(x - MID), HALF - 4.5, r2(z - 2.0)], axis=[0, 1, 0], cut=True)
        for x, z in ((134.5, 21.1), (497.1, 21.0))
    ]
)
FRAME = [
    dict(pts=both_ends(SIDE), d=float(D)),
    dict(box=[653.84, 335.78, 60], at=[0, 0, 14.8], cut=True),
    dict(box=[700, 335.8, 14.8], at=[0, 0, -0.01], cut=True),
]
FRAME += [
    dict(pts=both_ends(o), d=r2(2 * s), at=[0, y, 0], cut=True)
    for y in (-HALF, HALF)
    for o, s in ((STEP, float(WALL_SINK) / 2), (PANEL, float(WALL_SINK)))
]
P.part(
    "chassis_frame",
    "Case: front wall, rear wall, both ends and the deck under the top plates, one moulding",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        plate_opening_w=drw(653.84, "M9", "F3"),
        plate_opening_d=drw(335.78, "M9", "F3"),
        plate_opening_x0=drw(5.08, "M9", "F3"),
        plate_opening_y0=drw(2.15, "M9", "F3"),
        plate_opening_corner_r=drw(0.83, "M9", "F3.r"),
        end_wall_lean_mm=drw(3.44, "M12", "F0: x 0 at z 20.7, x 3.44 at the top face"),
        top_edge_r=drw(2.0, "M12", "F0"),
        end_chamfer_run=drw(20.3, "M12", "F0: x 2.3 to 22.6"),
        end_chamfer_rise=drw(12.9, "M12", "F0: z 3.6 to 16.5"),
        wall_step_w=drw(1.38, "M12", "F149 to F148"),
        wall_panel_sink=WALL_SINK,
        wall_panel_x0=drw(6.48, "M12", "F148"),
        wall_panel_z0=drw(8.43, "M12", "F148"),
        wall_panel_z1=drw(43.52, "M12", "F148"),
        wall_thickness=drw(2.15, "M9", "front and rear rim beside the plates, seen from above"),
        bottom_case_seam_z=photo(16.8, "LEFT", "line between the two mouldings", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="front outline pulled along the depth, opening for the plates, hollow below, step and sunk panel in the front and rear wall, holes for the sockets",
        solids=FRAME + CUTS,
        front_outline=both_ends(SIDE),
        c="drw",
        src="M12",
        tol=0.15,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#202021",
    finish="fine grained matt black; the sunk front panel is smooth and dark grey (#414141 in the picture), the sunk rear panel smooth and black",
    maker_part="705-DDJSX3-1753",
    detail=[
        "The front and rear wall carry a sunk panel that follows the outline of the body; a black step 1.4 mm wide runs all round it, with a fine light line at its inner edge.",
        "The moulding has its own deck just below the thin top plates (exploded view): the wells round SHIFT, CENSOR, KEY LOCK, SLOT, the round keys and the needle strip belong to it and show through larger openings of the plates.",
        "Two ribs of it stand between the three plates, 1.28 mm wide.",
        "The lower ends are cut away at 32.5 degrees; the bottom case carries on in the same line.",
    ],
    refs=[
        ("M12", "front outline, step and wall panel"),
        ("M11", "rear outline"),
        ("SV1", "the moulding from above and from below with its screw posts, no. 56"),
        ("HERO", "front wall and right end"),
        ("LEFT", "left end and the seam to the bottom case"),
    ],
    build=[
        "Pull the front outline along the full depth.",
        "Open the top for the plates and leave a deck about 1.2 mm below the top face with the wells in it.",
        "Hollow it from below down to the seam at z 16.8.",
        "Cut the step and the sunk panel into the front and rear wall, then the holes for sockets, knobs and switches.",
        "Round the upper edges 2 mm.",
    ],
    unknown=["wall thickness of the ends", "screw posts inside"],
)
# underside: two photos of real units solved together (one lens term each) on the 22 screw holes; mirror pairs share one distance from the middle. Left over: 0.33 and 0.31 mm; the exploded view differs by 0.7 mm at most
under = lambda v, how, tol=0.6: photo(v, "UNDER+UNDER2", how, tol)
BOTTOM_SCREWS = [
    (r2(332 + s * dx), y)
    for dx, y in (
        (298.6, 24.6),
        (185.25, 26.6),
        (60.85, 28.5),
        (293.3, 112.6),
        (138.2, 112.6),
        (0, 158.45),
        (289.7, 221.0),
        (142.6, 220.9),
        (0, 301.7),
        (147.1, 310.2),
        (75.4, 313.4),
        (289.6, 326.2),
    )
    for s in ((-1, 1) if dx else (1,))
]
WELL = est(
    18.5,
    "the posts of the sister unit DDJ-SX are 22.8 mm high less a floor; on both photos the holes are black, no head can be seen",
    5,
)
GRIP_E = (
    (-1, 115.0),
    (2, 115.0),
    (4, 116.0),
    (13, 117.2),
    (21.8, 119.2),
    (24.2, 121.4),
    (24.6, 123.8),
    (24.6, 216.5),
    (24.2, 219.2),
    (22.6, 221.2),
    (18.8, 223.2),
    (12.3, 224.1),
    (3.7, 224.9),
    (2, 225.3),
    (-1, 225.3),
)  # mm in from the end, y
GRIP = [[-MID + e, y] for e, y in GRIP_E]
low = [p for p in SIDE if p[1] <= 16.5] + [(2.2, 16.8)]
P.part(
    "bottom_case",
    "Bottom case",
    "chassis",
    dict(
        w=drw(659.6, "M12", "F0 at z 16.8"),
        d=photo(335.8, "LEFT", "seam from y 2.2 to 338.0", 0.3),
        h=drw(14.8, "M12", "from the underside to the seam at z 16.8"),
    ),
    dims=dict(
        flat_x0=drw(27.95, "M12", "F0"),
        flat_x1=drw(636.05, "M12", "F0"),
        grip_y0=photo(115.0, "LEFT", "hand grip, upper edge", 0.4),
        grip_y1=photo(225.3, "LEFT", "hand grip, upper edge", 0.4),
        grip_z=photo(16.3, "LEFT", "roof of the hand grip at the outside", 0.4),
        grip_reach=under(28.0, "inner edge of the grip in the flat underside, x 636.0", 0.5),
        grip_reach_at_roof=under(24.6, "inner wall leans: foot of the wall at the roof, x 639.4", 0.8),
        grip_inner_y0=under(128.9, "straight inner edge, rear end", 0.8),
        grip_inner_y1=under(215.1, "straight inner edge, front end", 0.8),
        grip_rib_count=photo(3, "UNDER", "counted", 0),
        grip_rib_w=photo(1.4, "UNDER", "dark line to dark line", 0.4),
        grip_rib_d=photo(69.9, "UNDER", "y 135.0 to 204.9", 1),
        grip_rib_from_end=[under(v, "middle of the rib, mm in from the end", 0.5) for v in (8.5, 13.3, 18.35)],
        grip_rib_h=est(0.5, "low ribs, no picture from the side", 0.3),
        wall=est(2.5, "usual wall of a large ABS moulding", 0.7),
        screw_hole_dia=under(7.5, "area of 21 black holes", 0.4),
        screw_well_depth=WELL,
    ),
    profile=dict(
        kind="solids",
        what="lower part of the front outline, hollow, with a hand grip cut into each end, three ribs on its roof and 22 screw wells",
        solids=[dict(pts=both_ends(low), d=335.8), dict(box=[604, 330.8, 20], at=[0, 0, 2.5], cut=True)]
        + [dict(xy=[[s * x, r2(y - 170.1)] for x, y in GRIP], h=14.3, at=[0, 0, -0.01], cut=True) for s in (1, -1)]
        + [
            dict(
                pts=[
                    [s * r2(MID - 28.0), -0.01],
                    [s * r2(MID - 23.0), -0.01],
                    [s * r2(MID - 23.0), 14.29],
                    [s * r2(MID - 24.6), 14.29],
                ],
                d=86.2,
                at=[0, r2(172.0 - 170.1), 0],
                cut=True,
            )
            for s in (1, -1)
        ]
        + [dict(cyl=[7.5, 2.6], at=[r2(x - MID), r2(y - 170.1), -0.01], cut=True) for x, y in BOTTOM_SCREWS]
        + [
            dict(box=[1.4, 69.9, 0.5], r=0.3, at=[s * r2(MID - e), r2(169.95 - 170.1), 13.8])
            for s in (1, -1)
            for e in (8.5, 13.3, 18.35)
        ]
        + [
            dict(
                rz=[[3.75, 0.3], [5.4, 0.3], [5.4, 20.8], [1.7, 20.8], [1.7, 18.5], [3.75, 18.5], [3.75, 0.3]],
                at=[r2(x - MID), r2(y - 170.1), 0],
            )
            for x, y in BOTTOM_SCREWS
        ],
        c="photo",
        src="UNDER",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1b1b1c",
    finish="fine grained matt black, turns grey with a soft shine where light falls on it; worn units show pale scratches",
    maker_part="100-SX3-3408",
    detail=[
        "Six rubber feet, 22 black screw wells 7.5 mm wide, two printed blocks and a white serial number sticker; no vents.",
        "A hand grip is cut into both ends: 110 mm long at the outside, 28 mm deep; its roof carries three low ribs along the depth, 70 mm long.",
        "The rear corners of the grip are rounder than the front ones.",
        "The flat underside goes over into the sloping ends with a soft bend at x 28 and 636.",
    ],
    refs=[
        ("UNDER", "whole underside of a real unit"),
        ("UNDER2", "underside of a second real unit, front edge at the top"),
        ("SV1", "the bottom case from below with 22 screws, six feet and the ribbed hand grip, no. 36"),
        ("LEFT", "hand grip and seam at the left end"),
        ("M12", "lower outline"),
        ("SV2", "part number"),
    ],
    build=[
        "Pull the lower outline along 335.8 mm.",
        "Hollow it to a 2.5 mm wall.",
        "Cut the hand grip into both ends, lean its inner wall outward by 3.4 mm on its way up, add three ribs to its roof.",
        "Cut the 22 screw holes and give each a round post inside.",
        "Print the two blocks and stick on the serial number sticker (print_type, print_model, serial_sticker).",
    ],
    unknown=["depth of the screw wells: the holes are black on every photo", "height of the grip ribs"],
)
PLATE_H = est(1.0, "thin sheet in the exploded view; the edge of the plate shows about 1 mm on the three-quarter render", 0.5)
BRUSHED, GRAIN = (
    "black brushed metal: fine hairlines from left to right, satin; catches light as a soft band",
    "warm dark grey lacquer with a fine sandy grain and tiny glittering flakes, matt from afar",
)
for id, name, x0, x1, colour, finish, no, n, shows in (
    (
        "top_cover_left",
        "Top cover, left deck plate",
        drw(5.08, "M9", "F3"),
        drw(227.88, "M9", "rib edge"),
        "#141415",
        BRUSHED,
        "703-DDJSX3-1517",
        16,
        "left deck",
    ),
    (
        "top_cover_mixer",
        "Top cover, mixer plate",
        drw(229.16, "M9", "rib edge"),
        drw(434.70, "M9", "rib edge"),
        "#2b2827",
        GRAIN,
        "703-DDJSX3-1519",
        15,
        "mixer",
    ),
    (
        "top_cover_right",
        "Top cover, right deck plate",
        drw(435.98, "M9", "rib edge"),
        drw(658.92, "M9", "F3"),
        "#141415",
        BRUSHED,
        "703-DDJSX3-1518",
        16,
        "right deck",
    ),
):
    P.part(
        id,
        name,
        "plate",
        dict(w=drw(r2(x1 - x0), "M9", "case opening F3 and the lines of the ribs"), d=drw(335.78, "M9", "F3"), h=PLATE_H),
        dims=dict(
            x0=x0,
            x1=x1,
            y0=drw(2.15, "M9", "F3"),
            y1=drw(337.93, "M9", "F3"),
            corner_r=drw(0.83, "M9", "F3.r"),
            screws=photo(n, "TOP", "counted", 0),
        ),
        look=dict(type="plate"),
        material="thin metal sheet, printed (est)",
        colour=colour,
        finish=finish,
        maker_part=no,
        detail=[
            f"Held by {n} black countersunk screws in round dimples 5.4 mm wide.",
            "It lies level with the rim of the case and with the ribs beside it.",
        ],
        refs=[
            ("M9" if "mixer" in id else "M7", "outline and openings"),
            ("SV1", "the three plates off the unit, no. 55 (left), 56 (right) and 57 (mixer)"),
            ("SV2", "part numbers: Top Panel L, Top Panel R, Mixer Panel"),
            ("TOP", f"finish and every opening, {shows}"),
            ("RTOP", "the plates of a real unit without light"),
            *(
                [("RMIX", "grain with fine glitter, close up")]
                if "mixer" in id
                else (
                    [("RFLIP", "brushed hairlines close up")]
                    if "left" in id
                    else [("HERO", "plate and case rim at the right end")]
                )
            ),
        ],
        build=[
            "Flat sheet with 0.83 mm corners.",
            "Cut one opening for every control from assembly.json.",
            "Brushed texture along x." if "mixer" not in id else "Fine grain without a direction, a few bright specks.",
        ],
        unknown=["true thickness"],
    )
P.part(
    "case_rib",
    "Rib of the case between two top plates",
    "strip",
    dict(w=drw(1.28, "M9", "227.88 to 229.16"), d=drw(335.78, "M9", "F3"), h=est(6.0, "stands on the deck of the case", 3)),
    look=dict(type="strip"),
    material="ABS (est)",
    colour="#202021",
    finish="as the case",
    refs=[
        ("M9", "two lines on both sides of the mixer"),
        ("TOP", "dark line between mixer and decks"),
        ("HERO", "rib between mixer and right deck"),
    ],
    build=["Straight strip, top level with the plates."],
    unknown=["height"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=F["F145"].w,
        d=photo(8.1, "UNDER+SV1", "drawn outline of 25 x 8.1 fits the five feet on the photo", 0.6),
        h=FOOT,
        corner_r=drw(4.0, "SV1", "round ends", 0.6),
    ),
    look=dict(type="foot"),
    material="rubber sheet, self-adhesive",
    colour="#2a2a2b",
    finish="matt, a little lighter than the case",
    maker_part="612-S1-445",
    detail=["A flat strip with round ends, 25 x 8 mm, the long side across the unit."],
    refs=[
        ("M12", "three feet across, 25.0 wide and 2.0 high"),
        ("UNDER", "five of the six feet, dark grey rubber"),
        ("UNDER2", "front middle foot beside its screw"),
        ("SV1", "six feet on the bottom case, no. 46"),
        ("FRONT", "feet from the front"),
    ],
    build=["Rounded strip, 0.3 mm edge radius."],
)
P.part(
    "end_badge",
    "Maker lettering on each end",
    "label",
    dict(
        w=photo(100.0, "LEFT", "y 120.5 to 220.5", 0.4),
        hgt=photo(14.9, "LEFT", "z 27.3 to 42.2", 0.3),
        protrude=est(0.03, "looks printed on all pictures", 0.05),
    ),
    look=dict(type="label"),
    material="silver grey print on the case",
    colour="#202021 (the case between the letters); letters #b4b6b8",
    finish="letters satin silver, light against the black case",
    refs=[
        ("LEFT", "left end straight on"),
        ("ENDL", "left end of a real unit"),
        ("ENDR", "right end of a real unit: same lettering"),
        ("HERO", "right end at an angle"),
    ],
    build=["Leave as a blank zone: it is maker lettering."],
)


# printing on the underside: every line laid flat out of UNDER (lens bend taken out, 0.33 mm) and checked on UNDER2; x0, y0, x1, y1 as on the unit seen from above
def below(cx, cy, rows):
    return [
        dict(text=q, rect=[r2(cx - b[2]), r2(b[1] - cy), r2(cx - b[0]), r2(b[3] - cy)], **k)
        for q, b, k in ((r + ({},))[:3] for r in rows)
    ]


def rim(cx, cy, b, w):
    x0, y0, x1, y1 = cx - b[2], b[1] - cy, cx - b[0], b[3] - cy
    return [dict(box=[r2(x1 - x0), w, 0.03], at=[r2((x0 + x1) / 2), r2(y), 0]) for y in (y0 + w / 2, y1 - w / 2)] + [
        dict(box=[w, r2(y1 - y0), 0.03], at=[r2(x), r2((y0 + y1) / 2), 0]) for x in (x0 + w / 2, x1 - w / 2)
    ]


AXES = "mm from the middle of the piece, x right and y down as you read it (the rear edge of the unit is up)"
INK = "#d2d2d0"
T1, T2, T3 = (560.65, 169.1), (103.6, 168.0), (72.1, 152.55)
FR1, FR2 = (495.1, 157.4, 533.6, 166.7), (495.1, 168.9, 626.2, 187.7)
TYPE = [
    ("DJ CONTROLLER", (594.0, 148.4, 626.1, 151.6)),
    ("MODEL", (574.9, 148.4, 588.6, 151.6)),
    ("DDJ-SX3", (556.9, 148.4, 573.0, 151.6)),
    ("CONTR\u00d4LEUR POUR DJ", (580.2, 155.4, 626.0, 158.6)),
    ("MOD\u00c8LE", (559.9, 155.4, 576.0, 158.6)),
    ("DDJ-SX3", (541.4, 155.4, 557.3, 158.6)),
    ("5 V", (621.0, 162.7, 625.8, 165.8)),
    ("3.0 A", (599.6, 162.7, 609.2, 165.8)),
    ("CAN ICES-3 (B)/NMB-3(B)", (498.0, 161.1, 530.5, 163.3)),
    ("This device complies with Part 15 of the FCC Rules.", (548.4, 171.1, 621.3, 173.4)),
    ("Operation is subject to the following two conditions:", (546.8, 175.1, 621.5, 177.4)),
    ("(1) This device may not cause harmful interference, and (2) this device must accept", (503.3, 179.0, 621.6, 181.3)),
    ("any interference received, including interference that may cause undesired operation.", (500.3, 182.9, 621.6, 185.2)),
    ("DESIGNED BY PIONEER DJ IN JAPAN", (495.4, 192.3, 550.2, 194.7)),
    ("CON\u00c7U PAR PIONEER DJ AU JAPON", (495.4, 197.7, 550.3, 200.1)),
]
SIGNS = [
    ("direct current sign: a line over three dashes", (611.6, 163.2, 617.9, 165.4)),
    ("FCC mark", (613.8, 192.8, 623.8, 200.0)),
    ("CE mark", (599.4, 192.9, 609.3, 199.9)),
    ("crossed-out waste bin", (585.3, 190.4, 593.4, 198.6)),
    ("bar under the bin", (585.6, 200.9, 593.1, 202.8)),
    ("triangle with a tick (RCM mark)", (570.8, 192.6, 579.9, 199.6)),
    ("EAC mark", (557.4, 191.9, 566.1, 200.5)),
]
SIS = dict(note="too small to read on our photos; words as on the label of the sister unit DDJ-SB3 of the same year")
MODEL = [
    ("PERFORMANCE", (127.1, 142.8, 168.4, 146.5)),
    ("DJ CONTROLLER", (124.4, 148.5, 168.6, 152.2)),
    ("DDJ-SX3", (110.1, 157.1, 168.5, 167.1)),
    ("Pioneer DJ Corporation", (113.6, 174.8, 168.7, 177.3)),
    ("6F, Yokohama i-Mark Place,", (128.4, 180.2, 168.3, 182.5), SIS),
    ("4-4-5 Minatomirai, Nishi-ku, Yokohama,", (110.9, 185.0, 168.3, 187.3), SIS),
    ("Kanagawa 220-0012 Japan", (116.4, 189.7, 168.3, 192.0), SIS),
    ("MADE IN CHINA", (77.1, 167.2, 102.6, 169.7)),
    ("FABRIQU\u00c9 EN CHINE", (38.7, 167.2, 72.7, 169.7)),
    ("Pioneer DJ Europe Limited", (42.4, 174.8, 102.9, 177.3)),
    ("Anteros Building, Odyssey Business Park,", (39.2, 180.5, 102.4, 182.8), SIS),
    ("West End Road, South Ruislip, Middlesex,", (39.8, 185.1, 102.1, 187.4), SIS),
    ("HA4 6QQ, U.K.", (56.5, 189.7, 102.4, 192.0), SIS),
]
P.part(
    "print_type",
    "Printing on the underside, right: maker name, type, approval marks",
    "label",
    dict(w=under(131.1, "x 495.1 to 626.2"), d=under(67.4, "y 135.4 to 202.8"), h=est(0.03, "screen print", 0.03)),
    dims=dict(
        name_cap_h=under(3.2, "DJ CONTROLLER", 0.4),
        small_cap_h=under(2.0, "lines in the large frame", 0.4),
        small_line_pitch=under(3.97, "four lines in the large frame", 0.1),
        frame_line_w=under(0.6, "both frames, blur taken off", 0.3),
        frame_corner_r=est(0.8, "slightly round on the photo", 0.4),
    ),
    look=dict(type="label"),
    material="white screen print straight on the case",
    colour=INK,
    finish="matt, light grey white; no film round it",
    printed=dict(
        color=INK,
        axes=AXES,
        lines=below(*T1, TYPE),
        marks=[dict(what=q["text"], rect=q["rect"]) for q in below(*T1, SIGNS)],
        frames=[
            dict(rect=q["rect"], line_mm=0.6, corner_r=0.8, what=q["text"])
            for q in below(*T1, [("round CAN ICES-3", FR1), ("round the four FCC lines", FR2)])
        ],
        brand_zone=below(*T1, [("maker lettering: leave blank", (571.1, 135.4, 625.5, 143.6))])[0]["rect"],
        typeface="plain upright sans serif, the type lines bold",
    ),
    profile=dict(
        kind="solids",
        base="flat underside of the case",
        c="photo",
        src="UNDER",
        tol=0.6,
        what="only the two frames and the bar are given as shapes; the words are listed in printed",
        solids=rim(*T1, FR1, 0.6)
        + rim(*T1, FR2, 0.6)
        + [dict(box=[7.5, 1.6, 0.03], at=[r2(T1[0] - 589.35), r2(201.85 - T1[1]), 0])],
    ),
    refs=[("UNDER", "right block, readable"), ("UNDER2", "the same block on another unit")],
    build=[
        "Print the words, marks and frames at their places, light grey white, straight on the plastic.",
        "Leave the maker lettering as a blank zone.",
    ],
)
P.part(
    "print_model",
    "Printing on the underside, left: model name and addresses",
    "label",
    dict(w=under(130.2, "x 38.5 to 168.7", 0.9), d=under(50.8, "y 142.6 to 193.4"), h=est(0.03, "screen print", 0.03)),
    dims=dict(
        name_cap_h=under(10.0, "DDJ-SX3", 0.4),
        small_cap_h=under(2.3, "address lines", 0.4),
        small_line_pitch=under(4.85, "address lines", 0.15),
        divider_w=under(1.2, "upright line", 0.4),
        divider_x=under(105.8, "middle of the upright line", 0.8),
    ),
    look=dict(type="label"),
    material="white screen print straight on the case",
    colour=INK,
    finish="matt, light grey white",
    printed=dict(
        color=INK,
        axes=AXES,
        lines=below(*T2, MODEL),
        bars=[
            dict(rect=below(*T2, [("", (105.2, 142.7, 106.4, 193.2))])[0]["rect"], what="upright line between the two columns")
        ],
        typeface="plain upright sans serif, the model name about 1.5 mm stroke",
    ),
    profile=dict(
        kind="solids",
        base="flat underside of the case",
        c="photo",
        src="UNDER",
        tol=0.8,
        what="only the upright line is given as a shape; the words are listed in printed",
        solids=[dict(box=[1.2, 50.5, 0.03], at=[r2(T2[0] - 105.8), 0, 0])],
    ),
    refs=[("UNDER", "left block"), ("UNDER2", "the same block on another unit, sharper sticker")],
    build=["Print the words and the upright line at their places, straight on the plastic."],
    unknown=["exact words of the six address lines"],
)
P.part(
    "serial_sticker",
    "White serial number sticker on the underside",
    "label",
    dict(w=under(51.2, "x 46.5 to 97.7", 0.6), d=under(20.9, "y 142.1 to 163.0", 0.4), h=est(0.1, "paper sticker", 0.05)),
    dims=dict(
        corner_r=under(1.0, "corners", 0.5),
        bar_code_w=under(40.0, "x 51.7 to 91.7", 1),
        bar_code_h=under(6.3, "y 151.0 to 157.3", 0.5),
    ),
    look=dict(type="label"),
    material="paper or film sticker",
    colour="#efefec",
    finish="matt white, black print",
    printed=dict(
        color="#1a1a1a",
        axes=AXES,
        bar_code=below(*T3, [("", (51.7, 151.0, 91.7, 157.3))])[0]["rect"],
        lines=below(
            *T3,
            [
                ("two small lines above the bar code", (52.5, 144.6, 92.5, 149.4)),
                ("number line under it: every unit has its own, use a made-up one", (57.0, 159.3, 88.0, 160.9)),
            ],
        ),
    ),
    profile=dict(
        kind="solids",
        base="flat underside of the case",
        c="photo",
        src="UNDER",
        tol=0.6,
        solids=[dict(box=[51.2, 20.9, 0.1], r=1.0)]
        + [
            dict(box=[w, 6.3, 0.02], at=[r2(-19.6 + x), 1.6, 0.1], colour="#1a1a1a")
            for x, w in (
                (0, 0.6),
                (1.7, 1.1),
                (3.6, 0.5),
                (5.2, 0.5),
                (6.6, 1.2),
                (8.6, 0.6),
                (10.4, 1.4),
                (12.6, 0.5),
                (13.9, 1.1),
                (16.1, 0.6),
                (17.6, 0.6),
                (19.0, 1.3),
                (21.2, 0.5),
                (22.7, 1.2),
                (24.9, 0.6),
                (26.3, 0.6),
                (27.7, 1.4),
                (30.1, 0.5),
                (31.4, 1.0),
                (33.4, 0.6),
                (35.0, 1.3),
                (37.2, 0.5),
                (38.6, 0.7),
            )
        ],
    ),
    detail=["Stuck between the divider line and the left end, level with the words PERFORMANCE DJ CONTROLLER."],
    refs=[("UNDER2", "sticker with bar code"), ("UNDER", "the same place on another unit, with a torn right edge")],
    build=["Thin white label with a made-up bar code and number."],
    unknown=["text of the small lines"],
)


def screw(id, name, dia, h, refs, part, look="flat countersunk head", colour="#1d1d1e", **kw):
    cross = kw.pop("cross")
    d_, h_, x_w = float(dia), float(h), float(cross)
    deep = min(0.9, h_ * 0.7)
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        look=dict(type="screw"),
        dims=dict(cross_w=cross, cross_bar_w=est(0.7, "usual cross recess", 0.2)),
        profile=dict(
            kind="solids",
            base="underside of the head",
            solids=[dict(cyl=[r2(d_), r2(h_)], bevel=r2(min(0.6, h_ * 0.35)))]
            + [dict(box=[*q, 2], at=[0, 0, r2(h_ - deep)], cut=True) for q in ((r2(x_w), 0.7), (0.7, r2(x_w)))],
            c="photo",
            src=refs[0][0],
            tol=0.3,
        ),
        material="steel",
        colour=colour,
        finish="black, slightly glossy",
        refs=refs,
        maker_part=part,
        build=[f"{look} with a cross recess."],
        **kw,
    )


SCREW_H = est(0.35, "the head stands almost level with the plate", 0.3)
screw(
    "screw_top",
    "Top plate screw",
    t(5.4, "dimple and head of 47 screws", 0.15),
    SCREW_H,
    [("TOP", "47 black cross-head screws"), ("PSCREW", "the screw itself"), ("SV2", "number, 2.6 x 8 mm")],
    "602-HP1010K-182",
    cross=t(2.9, "cross recess", 0.2),
    detail=["Lies in a round dimple as wide as the head."],
    standard="2.6 x 8 mm tapping screw, flat head",
)
screw(
    "screw_bottom",
    "Bottom case screw",
    photo(5.6, "PSCREWB", "head against the 3 mm thread on the photo", 0.4),
    est(2.0, "usual pan head", 0.5),
    [("SV1", "22 screws on the bottom case, no. 72"), ("PSCREWB", "the screw itself"), ("SV2", "number, 3 x 12 mm")],
    "602-PTP3012-571",
    look="pan head",
    cross=est(3.0, "usual for a 3 mm screw", 0.5),
    standard="3 x 12 mm tapping screw, pan head",
)

# ---- jog wheel ------------------------------------------------------------------------------------------------------------
RIM = [
    [0.0, 1.26],
    [74.27, 1.26],
    [74.24, 2.1],
    [74.13, 2.6],
    [73.89, 3.02],
    [66.61, 14.18],
    [66.38, 14.38],
    [66.08, 14.57],
    [65.6, 14.7],
    [63.35, 14.7],
    [63.35, 14.3],
    [0.0, 14.3],
]
SCOOPS, LEAN = 23, math.degrees(math.atan2(74.19 - 66.61, 14.18 - 2.56))
# A scoop is what a turned cutter leaves: its axis stands in the plane through the wheel's axis, points outward and 19 degrees up and passes 67.6 mm from the
# middle, 14.18 above the top face. The outline (radius, place along the axis) was fitted to the three lines of a scoop in the front drawing (F227, F228, F229):
# they come out within 0.1 mm, 0.2 to 0.5 mm in the two lower corners. The cutter stops at a cylinder of 67.67 mm radius: that upright end face is the dark crescent.
SCOOP_TILT, SCOOP_AT, SCOOP_END = 18.995, (67.6, 14.184), 67.67
CUTTER = (
    [[0, -1.5], [3.8, -1.5]]
    + [
        [round(6.509426 + 3.608514 * u + 0.701031 * u * u - 0.336283 * u**3, 3), u]
        for u in (-1.2, -0.8, -0.4, 0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2)
    ]
    + [[15.0, 4.6], [0, 4.6]]
)
SCOOP_SIDE = [
    [73.88, 6.72, 2.57],
    [73.43, 6.72, 3.25],
    [72.94, 6.65, 4.01],
    [71.63, 6.37, 6.04],
    [70.78, 6.1, 7.38],
    [69.94, 5.69, 8.68],
    [69.1, 5.14, 10.0],
    [68.33, 4.67, 11.3],
    [67.86, 4.05, 12.1],
    [67.67, 3.0, 12.55],
    [67.67, 0, 12.55],
]
SCOOP_END_ARC = [[0, 10.18], [1.0, 10.37], [2.0, 10.72], [3.0, 11.32], [3.6, 11.84], [3.9, 12.16]]
SCOOP_FOOT_ARC = [[0, 1.56], [1.0, 1.6], [2.0, 1.7], [3.0, 1.85], [4.0, 2.09], [5.0, 2.41], [5.8, 2.75], [6.2, 2.93]]


def scoop(a):
    ux, uy = polar(1, a)
    c, s = math.cos(math.radians(SCOOP_TILT)), math.sin(math.radians(SCOOP_TILT))
    return dict(
        rz=CUTTER,
        at=[round(SCOOP_AT[0] * ux, 3), round(SCOOP_AT[0] * uy, 3), SCOOP_AT[1]],
        axis=[round(c * ux, 5), round(c * uy, 5), round(s, 5)],
        cut=True,
    )


P.part(
    "jog_rim",
    "Jog wheel body with finger scoops",
    "jog",
    dict(
        dia=drw(148.52, "M11", "side outline F116: x 42.0 to 190.5"),
        top_dia=drw(131.2, "M11", "flat top edge"),
        h=drw(14.7, "M12", "front drawing 14.70, rear drawing 14.89"),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_large scalloped metal",
        top_finish="metal",
        top_color="#a9a9a9",
        rim_color="#9d9d9e",
        hub_color="#070707",
        scallops=SCOOPS,
        scallop_len_mm=13.6,
    ),
    dims=dict(
        plate_hole_dia=t(158.2, "hole in the plate round the ring", 0.3),
        underside_h=drw(1.26, "M12", "gap under the wheel"),
        wall_foot_h=drw(3.02, "M12", "lower edge of the side wall between two scoops, F261"),
        foot_dia=drw(148.54, "M12", "upright foot under the wall, h 1.26 to 2.6"),
        wall_lean_deg=drw(33.1, "M12", "side wall from h 2.56 to 14.18", 0.5),
        plate_seat_dia=t(126.6, "fine line round the plate", 0.15),
        scoop_count=photo(SCOOPS, "TOP", "counted on both jogs by harmonic analysis", 0),
        scoop_pitch_deg=t(15.652, "360 / 23", 0.01),
        first_scoop_deg=t(0, "one scoop points to the rear edge", 0.4),
        scoop_w_bottom=drw(13.6, "M12", "F227, turned to the front"),
        scoop_w_top=drw(7.8, "M12", "F229"),
        scoop_h0=drw(1.56, "M12", "lowest point of the foot, F228"),
        scoop_h1=drw(12.56, "M12", "upper edge, F227"),
        scoop_end_h0=drw(10.16, "M12", "lowest point of the end face, F229"),
        scoop_end_radius=photo(67.6, "HERO", "the drawn end arc lies on the picture when it stands upright here", 0.3),
        scoop_foot_radius=drw(74.2, "M12", "on the upright foot of the wheel"),
    ),
    profile=dict(
        kind="solids",
        what="turned body, 23 scoops cut into the leaning side wall by a turned cutter; the inner core of 67.67 mm radius goes in after the cuts and gives every scoop its upright end face",
        base="top face",
        rz=RIM,
        solids=[dict(rz=RIM)]
        + [scoop(360 * i / SCOOPS) for i in range(SCOOPS)]
        + [
            dict(rz=[[0, 1.3], [SCOOP_END, 1.3], [SCOOP_END, 12.53], [66.5, 14.1], [0, 14.1]]),
            dict(cyl=[59.9, 10], at=[0, 0, 11.7], cut=True),
        ],
        scoop=dict(
            axes="r from the middle of the wheel, t to both sides, h above the top face",
            upper_edge_r_t_h=SCOOP_SIDE,
            end_face_t_h=SCOOP_END_ARC,
            foot_arc_t_h=SCOOP_FOOT_ARC,
            cutter=dict(axis_point_r_h=list(SCOOP_AT), axis_tilt_up_deg=SCOOP_TILT, radius_along_axis=CUTTER),
        ),
        c="drw",
        src="M12",
        tol=0.15,
    ),
    material="moulded plastic",
    colour="#9d9d9e",
    finish="silver grey paint, satin",
    maker_part="703-S1-1383-HA",
    detail=[
        "23 finger scoops; each is 13.6 mm wide at the foot and 7.8 at its straight upper edge. Its floor is hollow, runs out through the foot of the wheel in a shallow arc and ends at the top in a small upright face, the dark crescent under the edge.",
        "The top is a 2.3 mm wide lip round the metal plate, with a fine dark line between the two.",
        "The wheel turns on a brass sleeve; the centre is an open well 60 mm wide for the display.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="metal top is touch sensitive"),
    refs=[
        ("M12", "side view of both wheels with their scoops"),
        ("M7", "plan"),
        ("TOP", "rim and scoops from above, 9 px/mm"),
        ("PJOG", "the wheel itself from above"),
        ("PJOGB", "the wheel from below"),
        ("CSLIP", "rim close up"),
        ("HERO", "rim at an angle"),
        ("SV1", "wheel, plate, encoder and shaft apart, no. 17"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 23 scoops at 15.652 degree steps, the first one at the rear edge: loft the floor through the end arc, the side edges and the foot arc of profile.scoop, or turn the cutter given there.",
        "Drop the metal plate into the top and the display into the middle.",
    ],
    unknown=["the hollow underside, seen only on the spare part photo"],
)
P.part(
    "jog_ring",
    "Silver ring round the jog wheel",
    "ring",
    dict(dia=t(157.3, "outer edge of the bright ring", 0.2), h=drw(1.38, "M12", "flat top of the ring")),
    dims=dict(
        opening_dia=t(158.2, "hole in the plate round the ring", 0.3),
        inner_dia=t(150.8, "inner edge of the bright ring", 0.2),
        flat_r0=drw(75.4, "M12", "flat top"),
        flat_r1=drw(76.85, "M12", "flat top"),
        foot_h=drw(0.39, "M12", "outer edge"),
    ),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[75.4, -2.5], [78.65, -2.5], [78.65, 0.3], [78.6, 0.39], [76.85, 1.35], [75.4, 1.38], [75.4, -2.5]],
        c="drw",
        src="M12",
        tol=0.15,
    ),
    look=dict(type="ring"),
    material="plastic, silver paint",
    colour="#c6c7c9",
    finish="bright silver, polished",
    maker_part="100-SXMK2-3152",
    detail=["Outer face slopes down to the plate; a black gap 1 mm wide separates it from the wheel."],
    refs=[
        ("M12", "ring in the front elevation"),
        ("TOP", "bright ring from above"),
        ("HERO", "ring at an angle"),
        ("SV4", "part number, JW ring"),
    ],
    build=["Revolve the outline; it stands in the hole of the plate."],
)
P.part(
    "jog_plate",
    "Jog wheel, metal top plate",
    "jog",
    dict(dia=t(126.5, "fine line round the plate", 0.15), h=est(0.4, "thin sheet let into the wheel", 0.2)),
    dims=dict(hole_dia=drw(59.9, "M7", "edge of the display window", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[29.95, 0], [63.25, 0], [63.25, 0.4], [29.95, 0.4], [29.95, 0]],
        base="seat in the wheel, 14.3 mm above the top face",
        c="drw",
        src="M7",
        tol=0.2,
    ),
    look=dict(type="jog_plate"),
    material="aluminium",
    colour="#b9babb",
    finish="spun: circular hairlines with bright fan-shaped highlights",
    refs=[
        ("TOP", "plate from above"),
        ("PJOG", "the plate on the spare wheel"),
        ("SV1", "wheel plate on its own"),
        ("HERO", "plate at an angle"),
    ],
    build=["Flat ring with a radial anisotropic finish."],
    unknown=["thickness"],
)
P.part(
    "jog_display",
    "Jog wheel, centre display window",
    "display",
    dict(dia=drw(59.88, "M7", "edge of the window", 0.2), h=est(1.6, "clear lens over the light guides", 0.8)),
    dims=dict(
        bar_count=t(36, "white bars, one every 10 degrees", 0),
        block_1_r=[t(15.85, "one block", 0.1), t(19.4, "one block", 0.1)],
        block_2_r=[t(19.67, "pair of blocks", 0.1), t(21.2, "pair of blocks", 0.1)],
        block_3_r=[t(21.47, "pair of blocks", 0.1), t(23.25, "pair of blocks", 0.1)],
        bar_angle_deg=t(6.3, "every bar is this wide from its foot to its end", 0.2),
        pair_gap_mm=t(0.27, "dark line between the two blocks of a pair", 0.08),
        red_bars=t(96, "24 in each quarter, one every 3 degrees, from 9.3 to 80.7 degrees", 0),
        red_ring_r0=t(11.7, "red ring", 0.1),
        red_ring_r1=t(13.35, "red ring", 0.1),
        ring2_r0=t(8.98, "outer silver ring", 0.15),
        ring2_r1=t(10.6, "outer silver ring", 0.1),
        ring1_r0=t(6.5, "inner silver ring", 0.15),
        ring1_r1=t(7.6, "inner silver ring", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[59.88, 1.6], bevel=0.25)],
        base="1.6 mm below the top of the wheel",
        c="drw",
        src="M7",
        tol=0.2,
    ),
    look=dict(type="jog_display"),
    light=dict(
        colour="white bars, red ring", where="36 bars show the position of the record, the red ring the state of the deck"
    ),
    material="smoked clear plastic",
    colour="#070708",
    finish="gloss",
    maker_part="100-SX3-2985, 704-SX3-B938",
    detail=[
        "36 bars, 10 degrees apart; every bar spans 6.3 degrees and is one block (r 15.85 to 19.4) with two pairs of small blocks outside it (r 19.67 to 21.2 and r 21.47 to 23.25), 0.27 mm apart. The bars at 30 and 40 degrees are dark in the picture: that gap is the position marker.",
        "Inside them a red ring of 96 short bars, 2.4 degrees wide, 24 in each quarter (9.3 to 80.7 degrees), then two silver rings of 12 pieces each with gaps of 0.35 mm, then a black middle.",
        "The display stands still while the wheel turns round it.",
    ],
    refs=[
        ("TOP", "display from above"),
        ("CJOG", "display close up"),
        ("M7", "bars and rings in the drawing"),
        ("SV1", "lens, diffuser, two covers and light board apart, no. 15 and 35"),
    ],
    build=[
        "Clear disc over a black ground.",
        "Emissive bars and rings 1 mm below the surface: places in the printing list, level 14.75.",
    ],
    unknown=["depth of the light guides under the lens"],
)


# ---- knobs ----------------------------------------------------------------------------------------------------------------
def fluted(rz, low, high, dia, first=0.0, n=12, pointer=None, top=None, extra=()):
    """a turned knob with n round flutes; low, high: [radius of the flute axis, height] at the round lower end and above the top; pointer: [half radius at the top edge, height of the cap, radius and height at the skirt, width]"""
    s = [dict(rz=rz)]
    for i in range(n):
        a = first + 360 * i / n
        (x0, y0), (x1, y1) = polar(low[0], a), polar(high[0], a)
        s += [
            dict(path=[[r2(x0), r2(y0), low[1]], [r2(x1), r2(y1), high[1]]], dia=dia, cut=True),
            dict(ball=dia, at=[r2(x0), r2(y0), r2(low[1] - dia / 2)], cut=True),
        ]
    if top:
        s.append(dict(cyl=[top[0], 0.06], at=[0, 0, top[1] - 0.03], colour=top[2], metal=True))
    if pointer:
        r, h, r_low, h_low, w = pointer
        s.append(
            dict(
                path=[
                    [0, 0.15, r2(h - 0.1)],
                    [0, r2(-r + 0.3), r2(h - 0.1)],
                    [0, r2(-r - 0.12), r2(h - 0.55)],
                    [0, r2(-r_low - 0.05), h_low],
                ],
                dia=w,
                colour=WHITE,
            )
        )
    return s + list(extra)


FXK = [[7.95, 1.3], [7.95, 2.1], [6.85, 2.8], [6.75, 3.8], [6.38, 8.2], [5.81, 14.9], [5.62, 19.1], [5.1, 19.65]]
GAINK = [[8.0, 1.3], [8.0, 2.1], [6.93, 2.8], [5.97, 15.48], [5.43, 16.07]]
FILTK = [
    [7.08, 1.3],
    [6.33, 16.53],
    [5.445, 17.5],
]  # no skirt: the wider foot in the front drawing belongs to the LOW knob behind it
BROWK = [[9.5, 0.0], [9.36, 0.1], [9.0, 12.65], [8.65, 13.16], [7.55, 13.95]]
ROT = dict(kind="rotate", axis="z", range_deg=t(300, "end marks at 210 and 150 degrees", 3))


def knob(
    id,
    name,
    rz,
    solids,
    h,
    top_dia,
    refs,
    part,
    detail,
    build,
    pointer=True,
    kind="knob",
    style="knob_pointer fluted",
    motion=ROT,
    dims=None,
    skirt=None,
    finish="satin black, top matt",
    cap="#363637",
    **kw,
):
    d = dict(
        skirt_h=drw(0.8, "M12", "upright edge of the skirt"),
        underside_h=drw(1.3, "M12", "gap between skirt and panel"),
        top_dia=top_dia,
        flutes=photo(12, "TOP", "counted; one every 30 degrees", 0),
        shaft_dia=drw(5.92, "M12", "shaft under the knob"),
    )
    if pointer:
        d.update(
            pointer_w=photo(1.2, "FRONT", "white line", 0.1),
            pointer_top_h=h,
            pointer_r0=photo(-0.75, "FRONT", "the line starts just behind the middle", 0.15),
        )
    P.part(
        id,
        name,
        kind,
        dict(
            dia=kw.pop("dia", photo(13.86, "FRONT", "body above the skirt", 0.15)),
            skirt_dia=skirt or drw(16.0, "M7", "plan"),
            h=h,
        ),
        look=dict(type="encoder" if kind == "encoder" else "knob", style=style, cap_color=cap, body_color="#1c1c1d", ribs=12),
        dims={k: v for k, v in dict(d, **(dims or {})).items() if v is not None},
        profile=dict(
            kind="solids",
            what="turned outline, 12 flutes"
            + ("" if (dims or {}).get("skirt_h", 1) is None else " with round lower ends")
            + (", white line" if pointer else ""),
            base="top face",
            rz=rz,
            solids=solids,
            c="photo",
            src="FRONT+REAR",
            tol=0.15,
        ),
        material=kw.pop("material", "plastic with a soft matt skin"),
        colour="#1e1e1f",
        finish=finish,
        maker_part=part,
        detail=detail,
        motion=motion,
        mount="pushed on a 6 mm shaft with a flat (est)",
        refs=refs,
        build=build,
        **kw,
    )


LINE = "The white line is a raised rib: it starts just behind the middle of the top, runs over the edge and down the side to the skirt."
BUILD = ["Revolve the outline.", "Cut 12 round flutes; they end about 1.3 mm above the skirt in a round end."]
knob(
    "knob",
    "Tall knob with white line (FX 1 to 3, HI, MID, LOW)",
    FXK,
    fluted(FXK, (7.32, 5.3), (6.1, 20.4), 2.3, pointer=(5.35, 19.65, 6.85, 2.7, 1.2)),
    drw(20.16, "M12", "pointer; the cap is 19.65 high"),
    drw(10.2, "M12", "flat top"),
    [
        ("FRONT", "eight FX and twelve EQ knobs from the front"),
        ("PKNOB", "the knob itself"),
        ("M12", "side outline"),
        ("TOP", "from above"),
        ("CFX", "three knobs close up"),
        ("SV2", "part number, FX rotate knob"),
    ],
    "100-S1-3006",
    [LINE, "Round skirt 16 mm wide, 0.8 mm high, with a sloping upper side."],
    BUILD + ["Add the white rib."],
)
knob(
    "param_knob",
    "Tall knob without a line (BEATS)",
    FXK,
    fluted(FXK, (7.32, 5.3), (6.1, 20.4), 2.3),
    drw(19.65, "M12", "cap"),
    drw(10.2, "M12", "flat top"),
    [
        ("PBEAT", "the knob itself"),
        ("FRONT", "fourth knob of each effect row"),
        ("TOP", "from above, no line"),
        ("SV2", "part number, rotate knob"),
    ],
    "100-S1-3007",
    ["Same body as the FX knob, no white line; it turns without an end."],
    BUILD,
    pointer=False,
    kind="encoder",
    style="encoder fluted",
    motion=dict(kind="rotate", axis="z", range_deg=None),
)
knob(
    "knob_level",
    "Short knob with white line (TRIM, MASTER, BOOTH, SAMPLER, front LEVEL and MIXING)",
    GAINK,
    fluted(GAINK, (7.33, 5.3), (6.42, 17.2), 2.3, pointer=(5.7, 16.07, 6.93, 2.7, 1.2)),
    drw(16.64, "M12", "pointer; the cap is 16.07 high"),
    drw(10.86, "M12", "flat top"),
    [
        ("FRONT", "TRIM row over the front edge and three knobs in the front wall"),
        ("PGAIN", "the knob itself"),
        ("M12", "side outline"),
        ("TOP", "from above"),
        ("SV2", "part number, gain rotate knob"),
    ],
    "100-S1-3008",
    [LINE, "The three front knobs are the same piece, sunk 8.7 mm into round cups."],
    BUILD + ["Add the white rib."],
)
knob(
    "knob_filter",
    "COLOR knob with a spun metal cap",
    FILTK,
    [
        dict(rz=[[0, 1.3], [7.08, 1.3], [6.38, 15.5], [0, 15.5]], colour="#131314"),
        dict(rz=[[0, 15.5], [6.38, 15.5], [6.33, 16.53], [5.445, 17.5], [0, 17.5]], colour="#c4c5c7", metal=True),
    ]
    + [
        dict(
            path=[[r2(v) for v in polar(7.93, 15 + 30 * k)] + [0], [r2(v) for v in polar(6.99, 15 + 30 * k)] + [19]],
            dia=2.5,
            cut=True,
        )
        for k in range(12)
    ]
    + [
        dict(cyl=[10.89, 0.06], at=[0, 0, 17.47], colour="#8d8d8e", metal=True),
        dict(
            path=[[0, 0.15, 17.25], [0, -5.2, 17.25], [0, -5.85, 16.95], [0, -6.35, 16.2], [0, -7.0, 1.9]], dia=1.17, colour=WHITE
        ),
    ],
    photo(17.85, "FRONT", "end of the white line; the metal cap is 17.5 high", 0.25),
    drw(10.89, "M12", "F287, top edge"),
    [
        ("TOP", "four knobs from above, dots of the panel right up to the foot: no skirt"),
        ("HERO", "flutes run down to the foot, metal cap with a bright bevel"),
        ("LAUNCH", "the same on the real unit"),
        ("M9", "plan with 12 flutes, F2845"),
        ("M12", "side outline"),
        ("SV2", "part number, filter rotate knob"),
    ],
    "100-S1-3009",
    [
        "No skirt: the fluted side runs straight down to 1.3 mm above the panel, 14.2 mm wide at the foot.",
        "Metal cap 2 mm high: spun disc 10.9 mm wide, bright bevel 0.9 mm wide with a scalloped lower edge.",
        "12 flutes, shifted by 15 degrees: two of them stand left and right of the white line.",
        LINE.replace("the skirt", "the foot"),
    ],
    [
        "Revolve the outline, black below and metal above 15.5 mm.",
        "Cut 12 round flutes 0.46 mm deep and 1.9 mm wide over the full height, through the metal cap too.",
        "Spun disc on the top, white rib from the middle over the rear edge and down the side.",
    ],
    finish="gloss black sides, spun metal cap with a polished bevel",
    cap="#8d8d8e",
    material="plastic with a metal cap",
    dia=drw(14.16, "M12", "side line of F284 carried on to the foot", 0.2),
    skirt=drw(14.16, "M12", "the foot; there is no skirt", 0.2),
    dims=dict(
        skirt_h=None,
        flute_depth=drw(0.46, "M9", "F2845", 0.1),
        flute_w=drw(1.9, "M9", "F2845", 0.2),
        cap_bevel=drw(0.89, "M12", "F284 to F287"),
        foot_h=photo(1.3, "HERO", "gap under the knob as on the other knobs", 0.5),
    ),
)
knob(
    "browse_knob",
    "Browse knob, press to load",
    BROWK,
    fluted(BROWK, (10.72, 3.4), (10.33, 15.0), 3.98, first=15, top=(15.05, 13.95, "#6d6d6e")),
    drw(13.95, "M12", "flat top"),
    drw(15.1, "M9", "spun top F578"),
    [
        ("TOP", "from above"),
        ("PBROWSE", "the knob itself"),
        ("M9", "plan with 12 flutes"),
        ("M12", "side outline"),
        ("SV2", "part number, browser rotate knob"),
    ],
    "100-S1-3010",
    [
        "Straight sided: 19.0 mm wide at the foot, 18.0 at the top.",
        "The top is spun black metal with bright fan-shaped highlights.",
        "It stands in a round recess 23.6 mm wide.",
    ],
    [
        "Revolve the outline.",
        "Cut 12 wide flutes, 0.7 mm deep, shifted by 15 degrees; they end 1.5 mm above the foot.",
        "Spun disc on the top.",
    ],
    pointer=False,
    kind="encoder",
    style="encoder_large fluted",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    dia=drw(19.0, "M9", "F577"),
    skirt=drw(19.0, "M9", "F577"),
    finish="gloss black sides, spun top",
    cap="#6d6d6e",
    material="metal look plastic with a spun disc",
    dims=dict(skirt_h=None, underside_h=None, recess_dia=drw(23.6, "M9", "F542"), recess_floor_dia=drw(20.12, "M9", "F543")),
)
P.part(
    "browse_well",
    "Recess round the browse knob",
    "bezel",
    dict(dia=drw(23.6, "M9", "F542"), h=est(2.0, "dark dished ring", 1)),
    dims=dict(opening_dia=drw(23.6, "M9", "F542"), inner_dia=drw(20.12, "M9", "F543")),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -2.4], [11.75, -2.4], [11.75, 0], [11.4, 0.04], [10.06, -1.9], [0, -1.9]])],
        base="top face",
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="bezel"),
    material="ABS, part of the case",
    colour="#111112",
    finish="gloss black slope with a light upper edge",
    refs=[("TOP", "dark ring round the knob"), ("M9", "two circles, F542 and F543"), ("HERO", "ring at an angle")],
    build=["Dished ring, 1.9 mm deep."],
    unknown=["true depth"],
)

# ---- keys -----------------------------------------------------------------------------------------------------------------
SMOKE, MILK = (
    "#66676d",
    "#b3bac3",
)  # the plastic of the keys without light, read on RFLIP, RLOOP and RKEY between the white print and the plate (about 15 of 255)
SMOKED = dict(off=SMOKE, letters_off="#7c7a7a")
MILKY = dict(off=MILK, letters_off="#c9c6c2")
OFF = "Moulded in smoke grey translucent plastic with a printed black top, the letters left open in the print. Without light the sides and the edge are grey (#66676d), the letters a dull grey (#7c7a7a) on the black top, as the review close-ups show; the colour comes only from the lamp below."
OFF_MILK = "Moulded in milky, slightly blue translucent plastic. Without light it is pale blue grey (#b3bac3), clearly lighter than the smoke grey keys round it."
PRESS = dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3))
KH = photo(1.34, "FRONT", "keys above the top face on the straight front and rear renders", 0.15)


def key(
    id,
    name,
    w,
    d,
    h,
    colour,
    refs,
    part,
    r=0.75,
    ink=(24.3, 4.45),
    hole=None,
    light=None,
    off=SMOKED,
    where="the edge and the letters glow, the printed top stays dark",
    bevel=0.45,
    style="framed",
    kind="button",
    cap="#1d1d1e",
    finish="satin; the printed top is matt black",
    detail=(),
    build=(),
    look=None,
    material=None,
    solids=None,
    inside=None,
    **kw,
):
    """inside: the piece whose opening this key stands in; its own gap is then given as gap_w, gap_d and nothing more is cut from the plate"""
    w, d = t(w, "lit body", 0.1), t(d, "lit body", 0.1)
    hole = hole or (float(w) + 0.28, float(d) + 0.38, 1.0)
    body = solids or (
        [
            dict(
                inset=[[0, -2.0], [0, r2(float(h) - bevel)], [r2(bevel * 0.9), r2(float(h))]],
                w=r2(w),
                d=r2(d),
                r=r,
                colour=colour,
                glow=0.5 if light else 0,
            )
        ]
        + ([dict(box=[ink[0], ink[1], 0.05], at=[0, 0, r2(float(h) - 0.02)], colour=cap)] if ink else [])
    )
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h, corner_r=est(r, "read by eye on the enlarged top render", 0.3)),
        dims=dict(
            {
                ("gap_" if inside else "opening_") + k: v
                for k, v in dict(
                    w=t(hole[0], "dark gap round the key", 0.2),
                    d=t(hole[1], "dark gap round the key", 0.2),
                    corner_r=drw(hole[2], "M7", "opening", 0.3),
                ).items()
            },
            top_bevel=photo(bevel, "HERO", "bright edge of the key", 0.15),
            **({"print_w": t(ink[0], "black field", 0.1), "print_d": t(ink[1], "black field", 0.1)} if ink else {}),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="solids",
            what="rounded box with a bevelled top edge, black field on top",
            base="top face",
            solids=body,
            c="photo",
            src="TOP+HERO",
            tol=0.15,
        ),
        look=dict(
            dict(type="button", style=style, hole=dict(w=r2(hole[0]), d=r2(hole[1])), cap_color=cap),
            **({"light": light} if light else {}),
            **(look or {}),
        ),
        colour=(
            (f'{colour} lit edge, {off["off"]} without light; {cap} top' if ink else f'{colour} lit, {off["off"]} without light')
            if light
            else colour
        ),
        finish=finish,
        material=material
        or ("milky translucent plastic" if off is MILKY else "smoke grey translucent plastic with a printed top"),
        motion=PRESS,
        refs=refs,
        maker_part=part,
        light=dict(colour=light, where=where, **off) if light else None,
        detail=list(detail) + ([OFF_MILK if off is MILKY else OFF] if light and kind == "button" else []),
        build=["Rounded box, top edge bevelled 0.45 mm."]
        + list(build)
        + [
            (
                f"It stands in the opening of {inside}; nothing more is cut out of the plate."
                if inside
                else "Cut the opening in the plate 0.15 to 0.2 mm larger all round; the gap is black."
            )
        ],
        **kw,
    )


key(
    "key_fx",
    "Effect ON key",
    26.62,
    6.72,
    KH,
    RED,
    [("TOP", "six keys"), ("PON", "the pair of keys itself"), ("CFX", "three keys close up"), ("M7", "openings")],
    "100-S1-2993",
    light=RED,
)
key(
    "key_load",
    "LOAD key",
    26.65,
    6.75,
    KH,
    RED,
    [("TOP", "four keys over the channels"), ("M9", "openings"), ("SV4", "part number")],
    "100-S1D-2993",
    light=RED,
    detail=["Lit red for decks 1 and 2, orange for decks 3 and 4."],
)
key(
    "key_chcue",
    "Headphones CUE key",
    26.61,
    6.72,
    KH,
    RED,
    [("TOP", "four keys under the COLOR knobs"), ("M9", "openings"), ("SV4", "part number")],
    "100-S1B-2993",
    light=RED,
)
key(
    "key_mastercue",
    "MASTER CUE key",
    26.61,
    6.72,
    KH,
    RED,
    [("TOP", "key in the middle of the mixer"), ("CCFX", "key close up"), ("SV4", "part number")],
    "100-SX3-2993",
    light=RED,
)
key(
    "key_autoloop",
    "AUTO LOOP key",
    26.62,
    6.66,
    KH,
    RED,
    [("TOP", "both decks"), ("CFLIP", "key close up"), ("SV4", "part number")],
    "100-S1E-2993",
    light=RED,
)
key(
    "key_mode",
    "Pad mode key (HOT CUE, ROLL, SLICER, SAMPLER)",
    26.45,
    6.63,
    KH,
    RED,
    [("TOP", "four keys over the pads"), ("CPADS", "keys close up"), ("SV4", "part numbers")],
    "100-SX2-3156, 100-SX2A-3156",
    light=RED,
    detail=["The colour of the light tells the mode: HOT CUE red, ROLL orange, SLICER red, SAMPLER yellow green."],
)
PAIR = "Two keys share one opening 27.2 x 7.2 mm; between them the floor lies about 1.5 mm deep and its near end slopes up, which looks light grey."
key(
    "key_assign",
    "FX CH ASSIGN key",
    10.66,
    6.69,
    KH,
    RED,
    [("TOP", "pair right of the BEATS knob"), ("CFX", "effect row close up"), ("SV4", "part number")],
    "100-SX3A-2994",
    ink=(8.35, 4.4),
    light=RED,
    detail=[PAIR],
    inside="pair_floor",
)
key(
    "key_loop",
    "Loop key (1/2X, 2X, IN, OUT)",
    10.67,
    6.67,
    KH,
    RED,
    [("TOP", "two pairs in the LOOP frame"), ("CPADS", "keys beside the pads"), ("SV4", "part numbers")],
    "100-S1A-2994, 100-S1B-2994",
    ink=(8.35, 4.4),
    light=RED,
    detail=[PAIR],
    inside="pair_floor",
)
key(
    "key_param",
    "PARAMETER key",
    10.67,
    6.67,
    KH,
    RED,
    [("TOP", "pair under the LOOP frame"), ("CPADS", "keys beside the pads"), ("SV4", "part number")],
    "100-S1C-2994",
    ink=(8.35, 4.4),
    light=RED,
    detail=[PAIR],
    inside="pair_floor",
)
key(
    "key_library",
    "LIBRARY key (A, B)",
    10.53,
    6.57,
    KH,
    GREEN,
    [("TOP", "two keys under the browse knob"), ("M9", "openings"), ("SV4", "part number")],
    "100-SX3-2994",
    ink=(8.35, 4.4),
    light=GREEN,
)
key(
    "key_colorfx",
    "SOUND COLOR FX key",
    10.65,
    6.67,
    KH,
    BLUE,
    [("TOP", "four keys in the middle of the mixer"), ("CCFX", "four keys close up"), ("SV4", "three part numbers")],
    "100-SX3A-3257, 100-SX3A-3259, 100-SX3B-3258",
    ink=(8.35, 4.3),
    light=BLUE,
)
key(
    "key_censor",
    "CENSOR and KEY LOCK key",
    11.65,
    6.67,
    KH,
    RED,
    [("TOP", "keys in their wells"), ("PCENSOR", "the key itself"), ("HERO", "key in its well"), ("SV4", "part numbers")],
    "100-SX2A-2989, 100-S1B-2989",
    ink=(9.3, 4.45),
    hole=(11.95, 7.05, 0.8),
    inside="key_well",
    light=RED,
    off=MILKY,
    detail=[
        "It stands in a well 20.6 x 12.6 mm.",
        "CENSOR carries an arc with an arrow head, a slanting line and four dots, KEY LOCK one thick dash 5.0 x 1.0 mm with round ends (drawn among the prints).",
    ],
)
key(
    "key_key",
    "KEY UP and KEY DOWN key",
    11.67,
    6.70,
    KH,
    BLUE,
    [("TOP", "two blue keys"), ("CDECK", "keys at an angle"), ("SV4", "part number, button key")],
    "100-SX3-2989",
    ink=None,
    light=BLUE,
    off=dict(off=MILK, letters_off="#3c3c39"),
    where="the whole key, brightest in the middle; the small triangle stays dark",
    finish="satin",
    material="milky translucent plastic",
    detail=[
        "The whole top is lit, light blue #2594f6 in the middle and #2a3cff at the edge; only the small triangle is printed black.",
        OFF_MILK,
    ],
    build=["Black triangle 2.8 mm wide, 1.8 mm high in the middle of the top."],
)
key(
    "key_shift",
    "SHIFT key",
    11.6,
    6.5,
    KH,
    "#18181a",
    [("TOP", "keys on both decks"), ("HERO", "key in its well"), ("SV4", "part number")],
    "100-S1-2989",
    ink=None,
    hole=(11.9, 6.9, 0.8),
    inside="key_well",
    style="rubber",
    finish="satin black",
    material="black plastic",
    detail=[
        "A white field 9.7 x 3.4 mm with thin dark letters lies on the top, clear lacquer over it.",
        "It stands in a well 20.6 x 12.6 mm.",
    ],
    solids=[
        dict(inset=[[0, -2.0], [0, 0.55], [0.9, 1.3], [1.0, 1.34]], w=11.6, d=6.5, r=0.6, colour="#18181a"),
        dict(box=[9.7, 3.4, 0.05], at=[0, 0.0, 1.32], colour="#d9d9d9"),
    ],
)
key(
    "key_back",
    "BACK and LOAD PREPARE key",
    15.3,
    7.3,
    photo(1.3, "HERO", "keys below the browse knob", 0.4),
    "#18181a",
    [("TOP", "two dark keys"), ("PBACK", "the double key itself"), ("M9", "openings"), ("SV4", "part number, 2 key button")],
    "100-S1-2992S",
    ink=None,
    hole=(15.7, 7.7, 0.5),
    r=0.5,
    bevel=0.6,
    style="rubber",
    finish="satin black, no light",
    material="black plastic",
    detail=["Both keys hang on one frame."],
)
key(
    "key_flip",
    "FLIP REC and START key",
    10.9,
    9.1,
    KH,
    RED,
    [("TOP", "two square keys in printed frames"), ("CFLIP", "keys close up"), ("SV4", "part number, 1,2 button")],
    "100-SX2-3159",
    ink=(8.2, 6.6),
    hole=(11.4, 9.6, 1.0),
    light=RED,
    detail=[
        "REC is lit red with a round dot, START white with a triangle.",
        "A printed frame 12.9 x 11.4 mm runs round each key, red for REC, white for START.",
    ],
)
PADH = drw(1.77, "M12", "pads above the top face")
key(
    "pad",
    "Performance pad",
    26.05,
    26.05,
    PADH,
    "#dfe4e8",
    [
        ("TOP", "16 pads"),
        ("CPADS", "pads close up"),
        ("HERO", "side of the pads"),
        ("M12", "height"),
        ("SV3", "the pads as one rubber sheet, no. 55"),
    ],
    "604-SX3-712, 704-S1MK2-A962",
    r=1.6,
    ink=None,
    hole=(26.9, 26.9, 1.7),
    kind="pad",
    light="#ffffff",
    off=dict(off="#e4eaee"),
    where="the whole pad in one of many colours, brightest in the middle",
    style="pad_rgb",
    finish="soft matt",
    material="translucent silicone rubber",
    look=dict(type="performance_pad", photo_color="#dfe4e8"),
    detail=[
        "The whole pad glows in one colour; the light is brightest in the middle.",
        "Without light it is milky white (#e4eaee beside the white print, RDECK and RLOOP).",
    ],
    build=["Round the top edge 1.1 mm."],
    solids=[
        dict(
            inset=[[0, -2.0], [0, 0.67], [0.08, 1.09], [0.32, 1.45], [0.68, 1.69], [1.1, 1.77]],
            w=26.05,
            d=26.05,
            r=1.6,
            glow=0.15,
        )
    ],
    dims=dict(top_edge_r=drw(1.1, "M12", "pad outline")),
)


def round_key(
    id,
    name,
    dia,
    h,
    solids,
    refs,
    part,
    hole,
    colour,
    light=None,
    where="ring and mark",
    off=SMOKED,
    style="round_icon",
    finish="satin",
    material="smoke grey translucent plastic with a printed top",
    dims=None,
    look=None,
    **kw,
):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(gap_dia=hole, **(dims or {})),
        profile=dict(kind="solids", base="top face", solids=solids, c="photo", src="TOP+HERO", tol=0.2),
        look=dict(dict(type="button", style=style, hole_dia=r2(hole)), **({"light": light} if light else {}), **(look or {})),
        colour=colour,
        material=material,
        finish=finish,
        motion=PRESS,
        refs=refs,
        maker_part=part,
        light=dict(colour=light, where=where, **(off or {})) if light else None,
        **kw,
    )


DKH = photo(1.7, "HERO", "round keys above the deck field", 0.4)
round_key(
    "key_deck",
    "DECK key (1 and 2 red, 3 and 4 orange)",
    t(10.6, "lit ring", 0.15),
    DKH,
    [
        dict(rz=[[5.3, -2.0], [5.3, 0.9], [5.1, 1.3], [4.35, 1.7]], colour=RED, glow=0.5),
        dict(cyl=[8.0, 0.05], at=[0, 0, 1.68], colour="#1d1d1e"),
    ],
    [
        ("TOP", "two round keys on each deck"),
        ("HERO", "keys at an angle"),
        ("CDECK", "keys at an angle"),
        ("SV4", "four part numbers"),
    ],
    "100-S1-2990, 100-S1A-2990, 100-S1B-2990, 100-S1C-2990",
    t(11.3, "dark gap round the key", 0.2),
    RED,
    light=RED,
    dims=dict(print_dia=t(8.0, "black field", 0.1), side_lean=photo(0.25, "HERO", "the side leans in a little", 0.15)),
    detail=["The figure is about 4 mm high.", OFF],
    build=["Turned key with a bevelled edge.", "Black field and lit figure on the top."],
)
round_key(
    "key_round",
    "QUANTIZE and SLIP key",
    drw(7.50, "M7", "F2309, F2302; 7.55 on TOP", 0.1),
    KH,
    [
        dict(rz=[[3.75, -2.0], [3.75, 0.95], [3.3, 1.34]], colour=RED, glow=0.5),
        dict(cyl=[6.15, 0.05], at=[0, 0, 1.32], colour="#1d1d1e"),
        dict(cyl=[2.5, 0.05], at=[0, 0, 1.34], colour="#e5241f", glow=0.8),
    ],
    [
        ("TOP", "round keys in dished rings"),
        ("CSLIP", "SLIP close up"),
        ("SV3", "both keys, no. 16 and 32"),
        ("SV4", "part numbers"),
    ],
    "100-S1-2991, 100-SX3-3160B",
    t(8.2, "gap in the ring", 0.3),
    RED,
    light=RED,
    where="ring and dot",
    dims=dict(print_dia=t(6.15, "black field", 0.15), dot_dia=drw(2.50, "M7", "F2307, F2301", 0.1)),
    detail=[OFF],
    build=["Turned key; black field with a lit dot."],
)
round_key(
    "key_slot",
    "FLIP SLOT key",
    drw(7.50, "M7", "F2305", 0.1),
    photo(1.6, "HERO", "key in its ring", 0.5),
    [dict(rz=[[3.75, -2.0], [3.75, 0.6], [3.5, 1.05], [2.7, 1.38], [1.45, 1.55], [0, 1.6]], colour="#1c1c1d")],
    [("TOP", "plain key left of REC"), ("CFLIP", "key close up"), ("SV3", "key on its own, no. 37"), ("SV4", "part number")],
    "100-SXMK2-3160A",
    t(8.2, "gap in the ring", 0.3),
    "#1c1c1d",
    style="rubber",
    material="black plastic",
    finish="semi-gloss, slightly domed top with a soft highlight, no light",
    detail=["Domed top without a mark."],
    build=["Turned key with a domed top."],
)
TH = drw(1.38, "M12", "CUE and PLAY keys above the top face")


def transport(id, name, dia, face, light, hole, refs, detail):
    round_key(
        id,
        name,
        dia,
        TH,
        [
            dict(
                rz=[
                    [float(dia) / 2 - 0.35, -2.4],
                    [float(dia) / 2 - 0.35, 0],
                    [float(dia) / 2 - 0.35, 0.42],
                    [float(face) / 2, 1.38],
                ],
                colour="#d5d6d8",
                metal=True,
            ),
            dict(cyl=[r2(face), 0.04], at=[0, 0, 1.36], colour="#b4b5b7", metal=True),
        ],
        refs,
        "100-SX3-2995",
        hole,
        "#c4c5c7",
        light=light,
        where="only the letters",
        off=dict(letters_off="#3f3d3f"),
        style="transport metal_bezel",
        material="plastic with a metal look skin (est)",
        finish="face spun, bright fan-shaped highlights; polished bevel round it",
        dims=dict(face_dia=face, bevel_rise=drw(0.96, "M12", "sloping edge")),
        look=dict(cap_color="#b4b5b7"),
        detail=detail + ["SYNC, CUE and PLAY/PAUSE sit on one frame."],
        build=[
            "Turned key: short upright foot, sloping polished edge, flat spun face.",
            "Letters cut through the face, lit from below; without light they are dark grey (#3f3d3f; the PLAY/PAUSE sign a dark blue grey, #43464f), RDECK.",
        ],
    )


transport(
    "key_sync",
    "SYNC key",
    t(16.2, "polished edge", 0.3),
    t(12.83, "spun face", 0.1),
    "#f03028",
    t(17.2, "black groove", 0.4),
    [("TOP", "both decks"), ("HERO", "key at an angle"), ("SV3", "three keys on one frame, no. 31"), ("M7", "circles")],
    ["Red letters."],
)
transport(
    "key_cue",
    "CUE key",
    drw(25.93, "M12", "foot of the key"),
    t(22.41, "spun face", 0.1),
    "#f5a21c",
    t(27.4, "black groove", 0.4),
    [("TOP", "both decks"), ("HERO", "key at an angle"), ("M12", "side outline"), ("SV3", "three keys on one frame, no. 31")],
    ["Amber letters."],
)
transport(
    "key_play",
    "PLAY/PAUSE key",
    drw(25.93, "M12", "foot of the key"),
    t(22.41, "spun face", 0.1),
    "#b9f000",
    t(27.4, "black groove", 0.4),
    [("TOP", "both decks"), ("HERO", "key at an angle"), ("M12", "side outline"), ("SV3", "three keys on one frame, no. 31")],
    ["Green play and pause signs, 9 mm wide together."],
)

P.part(
    "pair_floor",
    "Opening and floor under a pair of keys",
    "bezel",
    dict(
        w=t(27.2, "outer ends of the two keys with their gap", 0.2),
        d=t(7.2, "dark gap round the keys", 0.2),
        h=photo(1.5, "HERO", "the floor between the keys lies below the plate", 0.5),
    ),
    dims=dict(
        opening_w=t(27.2, "outer ends of the two keys with their gap", 0.2),
        opening_d=t(7.2, "dark gap round the keys", 0.2),
        opening_corner_r=drw(1.0, "M7", "opening", 0.3),
        window_w=t(5.3, "gap between the two keys", 0.15),
        slope_d=t(2.2, "light grey near end: y 274.9 to 277.0 on the 1/2X, 2X pair", 0.2),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        base="top face; the piece hangs below it",
        solids=[
            dict(box=[27.1, 7.1, 0.6], at=[0, 0, -2.1], colour="#111112"),
            dict(pts=[[1.3, -1.5], [3.5, -1.5], [3.5, -0.2]], d=4.9, turn=90, colour="#6a6a6b"),
        ],
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    material="ABS, part of the case",
    colour="#111112",
    finish="satin black, the sloping near end light grey",
    refs=[
        ("TOP", "floor between the two keys of four pairs on each deck"),
        ("CPADS", "floor between two keys close up"),
        ("HERO", "pairs at an angle"),
    ],
    build=["Cut one opening for both keys.", "Floor 1.5 mm down, the near end slopes up between the keys."],
    unknown=["true depth"],
)

# ---- wells and rings that belong to the deck of the case --------------------------------------------------------------------
WELL = photo(2.0, "HERO", "depth of the wells beside the keys", 0.6)


def well(id, name, w, d, r, floor, refs, depth=2.0, **kw):
    fw, fd = floor
    side, end = (w - 1.2 - fw) / 2, (d - 1.2 - fd) / 2
    tray = [
        dict(inset=[[0, -depth - 0.8], [0, -0.12], [0.12, 0.04]], w=w, d=d, r=r, colour="#2a2a2b"),
        dict(inset=[[r2(min(side, end)), -depth], [0, 0.1]], w=r2(w - 1.2), d=r2(d - 1.2), r=r2(r - 0.6), cut=True),
    ]
    P.part(
        id,
        name,
        "bezel",
        dict(w=t(w, "outer edge", 0.15), d=t(d, "outer edge", 0.15), h=WELL),
        dims=dict(
            opening_w=t(w, "outer edge", 0.15),
            opening_d=t(d, "outer edge", 0.15),
            opening_corner_r=drw(r, "M7", "opening", 0.3),
            floor_w=t(fw, "flat floor", 0.3),
            floor_d=t(fd, "flat floor", 0.3),
            rim_w=t(0.6, "light line round the well", 0.2),
        ),
        profile=dict(kind="solids", base="top face; the piece hangs below it", solids=tray, c="photo", src="TOP+HERO", tol=0.4),
        look=dict(type="bezel"),
        material="ABS, part of the case",
        colour="#161617",
        finish="satin black; the sloping walls catch the light, the near one looks light grey",
        refs=refs,
        build=["Tray with sloping walls, let into the opening of the plate; upper edge level with the plate."],
        **kw,
    )


well(
    "key_well",
    "Well of CENSOR, KEY LOCK and SHIFT",
    20.6,
    12.6,
    2.3,
    (16.2, 8.4),
    [("TOP", "three wells on each deck"), ("HERO", "wells at an angle"), ("M7", "outline F9")],
    detail=["Black slopes at the rear and the ends, a light one at the front."],
    unknown=["true depth"],
)


def dish(id, name, outer, inner, depth, refs, rim=0.35, **kw):
    ro, ri = outer / 2, inner / 2
    P.part(
        id,
        name,
        "bezel",
        dict(dia=t(outer, "outer edge", 0.15), h=photo(depth, "HERO", "depth of the ring beside the key", 0.6)),
        dims=dict(
            opening_dia=t(outer, "outer edge", 0.15),
            inner_dia=t(inner, "inner edge", 0.3),
            rim_w=t(rim, "light line round the ring", 0.15),
        ),
        profile=dict(
            kind="solids",
            base="top face; the piece hangs below it",
            solids=[
                dict(
                    rz=[
                        [ri, -depth - 0.8],
                        [ro, -depth - 0.8],
                        [ro, -0.08],
                        [ro - 0.08, 0.03],
                        [ro - rim, 0.03],
                        [ri + 0.4, -depth],
                        [ri, -depth],
                        [ri, -depth - 0.8],
                    ]
                )
            ],
            c="photo",
            src="TOP+HERO",
            tol=0.4,
        ),
        look=dict(type="bezel"),
        material="ABS, part of the case",
        colour="#161617",
        finish="satin black slope with a fine light edge",
        refs=refs,
        build=["Dished ring let into the opening of the plate."],
        unknown=["true depth"],
        **kw,
    )


dish(
    "ring_round",
    "Dished ring of QUANTIZE, SLIP and SLOT",
    13.4,
    8.2,
    1.6,
    [("TOP", "three rings on each deck"), ("CSLIP", "ring close up"), ("HERO", "ring at an angle")],
)
dish(
    "ring_sync",
    "Ring round the SYNC key",
    18.8,
    17.0,
    2.2,
    [("TOP", "both decks"), ("HERO", "ring at an angle"), ("M7", "circle")],
)
dish(
    "ring_transport",
    "Ring round CUE and PLAY/PAUSE",
    30.2,
    27.2,
    2.2,
    [("TOP", "both decks"), ("HERO", "rings at an angle"), ("M7", "circle")],
)
P.part(
    "deck_field",
    "Grained field round the DECK keys",
    "panel",
    dict(
        w=t(20.4, "field between its black edges", 0.15),
        d=t(60.3, "field between its black edges", 0.15),
        h=est(1.2, "comes up from the deck of the case through the plate", 0.5),
        corner_r=drw(5.3, "M7", "F481.r"),
    ),
    dims=dict(
        opening_w=t(20.9, "black edge", 0.15), opening_d=t(60.8, "black edge", 0.15), opening_corner_r=drw(5.5, "M7", "F481", 0.3)
    ),
    look=dict(type="panel"),
    material="ABS, part of the case (est)",
    colour="#343435",
    finish="fine grain, matt",
    refs=[("TOP", "grey field with two round keys"), ("HERO", "field at an angle"), ("M7", "outline F481")],
    build=["Rounded plate level with the brushed plate, 0.25 mm black gap round it."],
    unknown=["whether it is a part of the case or a print"],
)
P.part(
    "needle_bezel",
    "Trough of the needle search strip",
    "bezel",
    dict(w=drw(143.76, "M7", "F3251"), d=drw(16.78, "M7", "F3251"), h=photo(2.2, "HERO", "depth of the trough", 0.6)),
    dims=dict(
        opening_w=drw(143.76, "M7", "F3251"),
        opening_d=drw(16.78, "M7", "F3251"),
        opening_corner_r=drw(1.38, "M7", "F3251.r"),
        rim_w=drw(0.8, "M7", "F3251 to F3250"),
        strip_y0=drw(-6.38, "M7", "F3252 against the middle"),
        front_slope_d=t(4.2, "slope toward the player", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="top face; the piece hangs below it",
        solids=[
            dict(inset=[[0, -3.0], [0, -0.1], [0.1, 0.03]], w=143.76, d=16.78, r=1.4, colour="#2a2a2b"),
            dict(box=[138.3, 10.0, 4], at=[0, -1.47, -2.2], cut=True),
            dict(pts=[[-3.2, -2.2], [3.6, -2.2], [7.55, 0.1], [-7.6, 0.1], [-6.6, -2.2]], d=141.9, turn=90, cut=True),
        ],
        c="photo",
        src="TOP+HERO",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="ABS, part of the case",
    colour="#161617",
    finish="satin black, light upper edge",
    refs=[("TOP", "both strips"), ("CSLIP", "end of the strip"), ("HERO", "trough at an angle"), ("M7", "F3250 and F3251")],
    detail=["The wall behind the strip is steep, the one in front of it is a slope 4.2 mm wide."],
    build=["Trough with a steep rear wall and a flat front slope."],
    unknown=["true depth"],
)
P.part(
    "needle_strip",
    "Needle search strip",
    "strip",
    dict(
        w=drw(138.14, "M7", "F3252"),
        d=drw(9.82, "M7", "F3252"),
        h=est(1.0, "thin sheet over the touch board", 0.4),
        corner_r=drw(1.25, "M7", "F3252.r"),
    ),
    look=dict(type="touch_strip", style="needle_search"),
    dims=dict(bar_pitch=t(3.9, "white bars", 0.1), bars=t(31, "white bars", 1)),
    material="printed plastic sheet",
    colour="#29292a",
    finish="coarse sparkling grain, dark grey",
    refs=[("TOP", "both strips"), ("CSLIP", "strip close up"), ("SV3", "search panel on its own"), ("M7", "F3252")],
    detail=["White bars every 3.9 mm, a white triangle at each end."],
    build=["Flat strip on the floor of the trough, 1.2 mm below the top face."],
)

# ---- faders, switches, meters -------------------------------------------------------------------------------------------------
TSIDE = [
    [-9.7, 0.15],
    [-9.7, 2.5],
    [-9.3, 3.0],
    [-8.2, 3.15],
    [-7.0, 3.6],
    [-6.0, 4.6],
    [-5.2, 6.3],
    [-4.5, 8.6],
    [-4.0, 10.6],
    [-3.75, 11.6],
    [-3.3, 12.03],
]
TSIDE += [[-a, b] for a, b in reversed(TSIDE)]
TFRONT = [[-9.15, 0.1], [-9.0, 2.7], [-8.58, 10.8], [-8.3, 11.6], [-7.7, 12.1]]
TFRONT += [[-a, b] for a, b in reversed(TFRONT)]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(18.2, "FRONT", "widest place, 17.2 near the top", 0.2),
            d=t(19.4, "from lip to lip", 0.2),
            h=drw(12.03, "M12", "F186 and F150"),
            color="#1f1f20",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        top_w=photo(17.16, "FRONT", "at 10.8 mm", 0.15),
        lip_h=photo(3.0, "LEFT", "thin lips at the rear and the front", 0.4),
        ridge_d=t(6.7, "flat ridge in the middle", 0.15),
        line_len=t(16.2, "white line", 0.1),
        line_w=t(1.15, "white line", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="saddle: side outline pulled across, kept inside the front outline",
        base="top face",
        side_outline=TSIDE,
        front_outline=TFRONT,
        solids=[
            dict(pts=TSIDE, d=20, turn=90, within=dict(pts=TFRONT, d=24)),
            dict(box=[16.2, 1.15, 0.07], at=[0, 0, 12.0], colour=WHITE),
        ],
        c="photo",
        src="FRONT+LEFT+TOP",
        tol=0.3,
    ),
    material="plastic",
    colour="#1f1f20",
    finish="satin black, white line on the ridge",
    maker_part="100-S1-3005",
    detail=[
        "Saddle: a flat ridge 6.7 mm deep in the middle, from it a hollow curve runs down to a thin lip at the rear and at the front."
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(100.0, "M7", "scale from y 100 to 200")),
    refs=[
        ("TOP", "both caps"),
        ("PTEMPO", "the cap itself"),
        ("FRONT", "cap over the front edge"),
        ("HERO", "cap at an angle"),
        ("SV2", "part number, speed push button"),
    ],
    build=[
        "Pull the side outline across the width.",
        "Trim both ends to the front outline.",
        "Round the edges 0.4 mm.",
        "White line on the ridge.",
    ],
    unknown=["stem under the cap"],
)
WIDE = [[-10.35, 1.29], [-9.63, 14.41], [-9.45, 15.2], [-8.95, 15.8], [-8.18, 15.97]]
WIDE += [[-a, b] for a, b in reversed(WIDE)]
NARROW = [[-4.35, 1.29], [-3.0, 14.9], [-2.5, 15.97]]
NARROW += [[-a, b] for a, b in reversed(NARROW)]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(20.7, "FRONT", "foot of the cap", 0.15),
            d=t(8.7, "foot of the cap", 0.15),
            h=drw(15.97, "M12", "top of the cap"),
            color="#1a1a1b",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        underside_h=drw(1.29, "M12", "gap under the cap"),
        top_w=t(18.5, "top face", 0.2),
        top_d=t(5.4, "top face", 0.2),
        top_corner_r=drw(1.45, "M12", "upper corner"),
        line_w=t(1.15, "white line", 0.1),
        line_groove=drw(0.42, "M12", "groove of the line in the crossfader outline", 0.1),
        slot_line_w=t(2.95, "slot in the plate", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="wedge that the wide and the narrow outline share; the white line runs over the top and down both ends",
        base="top face",
        wide_outline=WIDE,
        narrow_outline=NARROW,
        solids=[
            dict(pts=WIDE, d=9, within=dict(pts=NARROW, d=24, turn=90)),
            dict(pts=[[r2(a * 1.003), r2(b + 0.03)] for a, b in WIDE], d=1.15, colour=WHITE),
        ],
        c="photo",
        src="FRONT+M12",
        tol=0.15,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white line",
    maker_part="100-SXMK2-3157",
    detail=["The crossfader carries the same cap turned by 90 degrees; it stands 0.28 mm higher."],
    motion=dict(kind="slide", travel_mm=t(45.1, "scale lines from y 217.4 to 262.5", 0.15)),
    refs=[
        ("FRONT", "four caps from the front, the fifth from its end"),
        ("PFADER", "the cap itself"),
        ("TOP", "five caps from above"),
        ("M12", "both outlines"),
        ("HERO", "caps at an angle"),
        ("SV2", "part number, push button 1"),
    ],
    build=[
        "Shared body of the two outlines.",
        "Bevel the long upper edges 0.5 mm.",
        "White line 1.15 mm wide over the top and down both short ends.",
    ],
    unknown=["stem under the cap"],
)
P.part(
    "slot_cushion",
    "Dust strip under the fader slots",
    "strip",
    dict(
        w=t(2.95, "as wide as the slot shows", 0.1),
        d=t(108.0, "as long as the slot shows", 1),
        h=est(0.8, "soft strip with a slit", 0.4),
    ),
    look=dict(type="strip"),
    dims=dict(slit_w=t(0.4, "light line in the middle of the slot", 0.15)),
    material="black felt or rubber",
    colour="#1a1a1a",
    finish="matt, with a fine light slit along the middle",
    refs=[("SV3", "cushions of the sliders and of the crossfader on their own"), ("TOP", "light line in every slot")],
    build=["Strip 2 mm below the plate, slit along the middle."],
    unknown=["true size: only the slot shows it"],
)
for id, name, d, n, no, colors, src in (
    (
        "meter_lens",
        "Channel level window",
        64.06,
        9,
        "100-SX3-3409",
        "red, red, orange, orange, orange, green x 4 from the rear",
        "F5685",
    ),
    (
        "meter_lens_master",
        "Master level window",
        35.81,
        5,
        "100-SXMK2-3155",
        "red, orange, orange, green, green from the rear",
        "F6424",
    ),
):
    P.part(
        id,
        name,
        "lens",
        dict(
            w=drw(4.50, "M9", src),
            d=drw(d, "M9", src),
            h=est(0.15, "almost level with the plate", 0.15),
            corner_r=drw(0.8, "M9", src + ".r"),
        ),
        look=dict(type="led_meter", style="gloss window"),
        dims=dict(
            opening_w=t(4.7, "dark edge", 0.2),
            opening_d=t(d + 0.2, "dark edge", 0.2),
            leds_below_window_top=est(0.4, "the bars look close to the surface", 0.3),
            led_w=t(1.56, "lit bar", 0.1),
            led_d=t(5.0, "lit bar", 0.1),
            led_pitch=t(7.0, "lit bars", 0.05),
            led_count=t(n, "lit bars", 0),
        ),
        light=dict(colour=colors, count=n),
        material="smoked clear plastic",
        colour="#0a0a0b",
        finish="gloss",
        maker_part=no,
        refs=[
            ("TOP", "windows with lit bars"),
            ("M9", "outlines"),
            ("HERO", "windows at an angle"),
            ("SV3", "lenses on their own, no. 33 and 36"),
        ],
        build=["Flat window level with the plate.", "Emissive bars just below it."],
    )
INP = [[-4.6, -1.6], [-4.6, -0.3], [-3.14, 1.38], [-2.05, 3.2], [-1.57, 3.68]]
INP += [[-a, b] for a, b in reversed(INP)]
P.part(
    "input_knob",
    "Input select slider",
    "switch",
    dict(w=t(9.2, "slider from end to end", 0.2), d=t(5.5, "slider", 0.2), h=drw(3.68, "M12", "top of the slider")),
    look=dict(type="switch", style="slide_switch"),
    dims=dict(
        top_w=drw(3.14, "M12", "top of the slider"),
        block_w=drw(6.27, "M12", "width at 1.38 mm"),
        mark_w=t(0.75, "dark slot in the top", 0.1),
        mark_d=t(3.5, "dark slot in the top", 0.15),
        step_mm=t(2.0, "spacing of the printed dots", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="block with a leaning wing on each side",
        base="top face",
        solids=[dict(pts=INP, d=5.5), dict(box=[0.75, 3.5, 0.06], at=[0, 0, 3.64], colour="#050505")],
        c="drw",
        src="M12",
        tol=0.3,
    ),
    material="plastic",
    colour="#4a4a4b",
    finish="satin dark grey",
    maker_part="100-SX3-3410",
    motion=dict(kind="slide", axis="x", positions="4 on channels 3 and 4, 3 on channels 1 and 2"),
    refs=[
        ("TOP", "four sliders"),
        ("M12", "side outline over the front edge"),
        ("SV3", "slider on its own, no. 49"),
        ("HERO", "sliders at an angle"),
    ],
    build=["Pull the outline along 5.5 mm.", "Dark slot 0.75 x 3.5 mm in the top."],
)
for id, w, n in (("input_slot", 16.5, 4), ("input_slot_short", 14.7, 3)):
    P.part(
        id,
        f"Slot of the input select slider, {n} positions",
        "bezel",
        dict(
            w=t(w, "hole in the plate", 0.15), d=t(7.42, "hole in the plate", 0.1), h=est(1.0, "floor just below the plate", 0.5)
        ),
        dims=dict(
            opening_w=t(w, "hole in the plate", 0.15),
            opening_d=t(7.42, "hole in the plate", 0.1),
            opening_corner_r=t(1.3, "corner", 0.3),
        ),
        look=dict(type="bezel"),
        profile=dict(
            kind="solids",
            solids=[dict(box=[w - 0.1, 7.3, 1.0], at=[0, 0, 0], r=1.2, colour="#4c4a4a")],
            c="photo",
            src="TOP",
            tol=0.2,
        ),
        material="plastic sheet",
        colour="#4c4a4a",
        finish="matt grey, black shadow round the slider",
        refs=[("TOP", "grey floor beside the slider"), ("M9", "outline of the slot"), ("HERO", "slot at an angle")],
        build=["Floor plate 1.5 mm below the top face."],
        unknown=["true depth"],
    )


def switch_frame(id, name, w, h, r, iw, ih, sw, sh, refs, part, src, face="top", knob_at=0.0):
    s = [
        dict(inset=[[0, -5.0], [0, 0.15], [0.35, 0.5]], w=w, d=h, r=r, colour="#1c1c1d"),
        dict(inset=[[0.55, -0.5], [0, 0.6]], w=iw, d=ih, r=r - 0.5, cut=True),
        dict(box=[sw, sh, 6], at=[0, 0, -4.6], cut=True),
        dict(box=[5.65, 6.8, 3.4], at=[knob_at, 0, -4.4], r=0.3, bevel=0.3, colour="#333334"),
        dict(box=[1.05, 5.0, 0.06], at=[knob_at, 0, -1.02], colour=WHITE),
    ]
    return dict(
        profile=dict(
            kind="solids",
            what="frame with a sunk floor, slot and slide knob",
            base="top face" if face == "top" else "front face of the case; the piece stands on the sunk panel",
            solids=s,
            c="drw",
            src=src,
            tol=0.3,
        )
    )


def switch(id, name, dims6, refs, part, src, face, positions, knob_at=0.0, step=2.0):
    w, h, r, iw, ih, sw, sh = dims6
    N = lambda v, how: drw(v, src, how)
    size = dict(w=N(w, "outer frame"), h=est(0.5, "frame stands a little above the plate", 0.4))
    size["d" if face == "top" else "hgt"] = N(h, "outer frame")
    if face != "top":
        size["protrude"] = size.pop("h")
    P.part(
        id,
        name,
        "switch",
        size,
        look=dict(type="switch", style="slide_switch"),
        dims=dict(
            **(
                {"opening_w": N(w, "outer frame"), "opening_d": N(h, "outer frame"), "opening_corner_r": N(r, "outer frame")}
                if face == "top"
                else {}
            ),
            corner_r=N(r, "outer frame"),
            inner_w=N(iw, "inner edge of the frame"),
            inner_d=N(ih, "inner edge of the frame"),
            slot_w=N(sw, "slot"),
            slot_d=N(sh, "slot"),
            knob_w=N(5.65, "slide knob"),
            knob_d=N(6.8, "slide knob"),
            line_w=photo(1.05, "FRONT", "white line on the knob", 0.1),
            line_len=photo(5.0, "FRONT", "white line on the knob", 0.2),
        ),
        material="plastic",
        colour="#1c1c1d frame, #333334 knob",
        finish="satin black frame with a fine light edge, white line on the knob",
        maker_part=part,
        motion=dict(kind="slide", axis="x", positions=positions, step_mm=est(step, "spacing of the printed dots", 0.3)),
        refs=refs,
        build=[
            "Rounded frame with a floor sunk 0.5 mm.",
            "Slot in the floor, slide knob with a white line in it, its top about 1 mm below the frame.",
        ],
        unknown=["depth of the floor and the knob"],
        **switch_frame(id, name, w, h, r, iw, ih, sw, sh, refs, part, src, face, knob_at),
    )


switch(
    "assign_switch",
    "CROSS FADER ASSIGN switch",
    (18.0, 13.6, 3.3, 16.72, 12.22, 10.4, 7.39),
    [
        ("TOP", "four switches under the channel faders"),
        ("M9", "outlines"),
        ("HERO", "switches at an angle"),
        ("SV3", "knob on its own, no. 44"),
    ],
    "100-S1-3003",
    "M9",
    "top",
    3,
)
switch(
    "curve_switch",
    "CROSS FADER CURVE switch",
    (17.83, 13.56, 2.41, 16.11, 11.71, 10.38, 7.32),
    [
        ("FRONT", "switch in the middle of the front wall"),
        ("M12", "outlines"),
        ("SV1", "frame and knob on their own, no. 28"),
        ("HERO", "switch at an angle"),
    ],
    "100-S1-3004",
    "M12",
    "front",
    3,
)
switch(
    "mic_switch",
    "MIC3 OFF/ON switch",
    (15.81, 13.56, 2.41, 14.10, 11.71, 8.36, 7.32),
    [
        ("FRONT", "switch right of the MIC3 level knob"),
        ("CMIC3", "switch close up"),
        ("M12", "outlines"),
        ("SV1", "frame and knob on their own, no. 28"),
    ],
    "100-S1-3004",
    "M12",
    "front",
    2,
    knob_at=0.8,
    step=1.6,
)

# ---- wall panels, sockets and other pieces of the front and rear wall. Own axes: x to the right of the viewer, y down, z out of the wall; z 0 is the edge of the case ----
SINK = float(WALL_SINK)
NICKEL, GOLD = "#c9cbce", "#d9ad52"


def panel(id, name, D_, ids, extra, sign, colour, finish, refs, src):
    pts = PANEL + [(664 - x, z) for x, z in reversed(PANEL)]
    own = lambda x, z: [r2(sign * (x - MID)), r2(26.0 - z)]

    def h(s):
        if s.d["kind"] == "circle":
            return [
                own(
                    float(s.x) + float(s.w) / 2 * math.cos(a * math.pi / 16),
                    float(s.y) + float(s.w) / 2 * math.sin(a * math.pi / 16),
                )
                for a in range(32)
            ]
        if s.d["kind"] == "rrect":
            return [own(float(s.x) + a, float(s.y) + b) for a, b in round_box(s.w, s.h, s.d.get("corner_r", 0.4))]
        return [own(x, z) for x, z in simplify(s.pts, 0.06)][:-1]

    holes = [h(D_[i]) for i in ids] + [
        [own(x + 3.6 * math.cos(a * math.pi / 12), z + 3.6 * math.sin(a * math.pi / 12)) for a in range(24)] for x, z in extra
    ]
    P.part(
        id,
        name,
        "panel",
        dict(w=drw(651.02, src, "F148"), hgt=drw(35.09, src, "F148"), protrude=est(0.3, "skin of the sunk wall", 0.3)),
        look=dict(type="panel"),
        dims=dict(behind_case_edge=WALL_SINK),
        profile=dict(
            kind="solids", solids=[dict(xy=[own(x, z) for x, z in pts], holes=holes, h=0.3)], c="drw", src=src, tol=0.15
        ),
        material="smooth part of the case or a glued sheet (not known)",
        colour=colour,
        finish=finish,
        refs=refs,
        build=["Flat face 1.0 mm behind the edge of the case, inside the 1.4 mm step.", "Holes as drawn."],
        unknown=["whether it is a sheet of its own"],
    )


panel(
    "front_panel",
    "Sunk panel of the front wall",
    F,
    FRONT_HOLES,
    ((134.5, 21.1), (497.1, 21.0)),
    1,
    "#47464a",
    "glossy metallic grey lacquer that mirrors its surroundings: dark grey (#3e3e3f) where nothing is reflected, light violet grey (#77727a) under a lamp",
    [
        ("FRONT", "panel with a light reflex in the middle"),
        ("RFRONT", "the same panel on a real unit: glossy, with mirror images of the room"),
        ("HERO", "panel at an angle"),
        ("M12", "outline"),
    ],
    "M12",
)
panel(
    "rear_panel",
    "Sunk panel of the rear wall",
    R,
    REAR_HOLES,
    (),
    -1,
    "#181819",
    "smooth, matt black",
    [("REAR", "panel with its printing"), ("M11", "outline")],
    "M11",
)
P.part(
    "io_plate",
    "Metal plate behind the rear wall",
    "plate",
    dict(
        w=drw(616.0, "SV1", "plate no. 53 seen in the exploded view", 8),
        hgt=drw(33.0, "SV1", "upright edge of plate no. 53", 4),
        protrude=est(1.0, "usual sheet", 0.4),
    ),
    look=dict(type="plate"),
    dims=dict(behind_case_edge=est(2.3, "it lies against the inside of the wall", 0.8)),
    profile=dict(kind="solids", solids=[dict(box=[616.0, 33.0, 1.0], colour="#77787a", metal=True)], c="est", src="REAR", tol=1),
    material="steel sheet",
    colour="#77787a",
    finish="satin grey, bare or zinc plated",
    maker_part="300-SX3-2402",
    refs=[
        ("SV1", "plate with the socket holes, no. 53"),
        ("REAR", "grey metal in the openings of the RCA and USB sockets"),
        ("CUSB", "grey metal round the USB sockets"),
    ],
    detail=["It shows in the openings of the RCA and USB sockets; a wide flange of it runs under the boards."],
    build=["Flat sheet behind the wall; round holes for the RCA sockets."],
    unknown=["exact outline"],
)


def socket(
    id,
    name,
    size,
    solids,
    refs,
    material,
    colour,
    finish,
    dims=None,
    style="socket",
    kind="socket",
    detail=(),
    build=(),
    src="M11",
    **kw,
):
    P.part(
        id,
        name,
        kind,
        size,
        look=dict(type="socket" if kind == "socket" else kw.pop("type", kind), style=style),
        dims=dims or {},
        profile=dict(
            kind="solids",
            base="edge of the case; x to the right of the viewer, y down, height out of the wall",
            solids=solids,
            c="drw",
            src=src,
            tol=0.3,
        ),
        material=material,
        colour=colour,
        finish=finish,
        refs=refs,
        detail=list(detail),
        build=list(build) or ["Build as given in the profile."],
        **kw,
    )


STICK, LEVEL = t(3.7, "barrel seen from above behind the case", 0.15), photo(
    0.05, "TOP", "nothing shows behind the case edge from above, so it ends level with it or a little inside", 0.3
)


def rca(colour):
    return [
        dict(cyl=[10.6, 1.1], at=[0, 0, -2.3], colour=NICKEL, metal=True),
        dict(rz=[[3.1, -2.3], [4.15, -2.3], [4.15, 3.5], [3.95, 3.7], [3.1, 3.7], [3.1, -2.3]], colour=GOLD, metal=True),
        dict(cyl=[6.25, 5.3], at=[0, 0, -2.2], colour=colour),
        dict(cyl=[3.62, 0.06], at=[0, 0, 3.07], colour="#050505"),
    ]


RCAD = dict(
    rim_dia=R["F442"].w,
    barrel_dia=t(8.3, "barrel seen from above", 0.15),
    insert_dia=R["F441"].w,
    pin_hole_dia=R["F440"].w,
    pitch=R["F439"].x - R["F442"].x,
)
for id, name, c in (("rca", "RCA socket, left (white)", "#ececec"), ("rca_red", "RCA socket, right (red)", "#d0152a")):
    socket(
        id,
        name,
        dict(dia=t(8.3, "barrel seen from above", 0.15), protrude=STICK),
        rca(c),
        [
            ("M11", "three circles each"),
            ("REAR", "ten sockets with white and red inserts"),
            ("TOP", "gold barrels seen from above"),
            ("SV1", "sockets on the board"),
        ],
        "gold-plated barrel, nickel rim, plastic insert",
        f"{c} insert, {GOLD} barrel, {NICKEL} rim",
        "bright metal",
        dims=RCAD,
        style="rca_red" if "red" in id else "rca_white",
        standard="rca-panel-jack",
        detail=[
            "Nickel rim 10.6 mm wide in the metal plate, gold barrel 8.3 mm wide that stands 3.7 mm out of the case, coloured insert 6.2 mm, pin hole 3.6 mm."
        ],
        build=["Rim, barrel, insert, dark pin hole."],
        **(dict(same_as="rca") if "red" in id else {}),
    )
socket(
    "usb_b",
    "USB type B socket",
    dict(w=R["F500"].w, hgt=R["F500"].h, protrude=LEVEL),
    [
        dict(
            xy=[[-6.0, -5.4], [-3.6, -7.2], [3.6, -7.2], [6.0, -5.4], [6.0, 4.6], [-6.0, 4.6]],
            h=2.2,
            at=[0, 1.0, -2.15],
            colour="#d3d4d6",
            metal=True,
        ),
        dict(
            xy=[[-4.39, -2.6], [-2.6, -4.3], [2.6, -4.3], [4.39, -2.6], [4.39, 3.8], [-4.39, 3.8]], h=6, at=[0, 0, -0.6], cut=True
        ),
        dict(box=[8.7, 8.0, 0.1], at=[0, -0.1, -0.65], colour="#a5400c"),
        dict(box=[5.40, 4.73, 0.5], at=[0, 0, -0.6], colour="#ff8210"),
    ],
    [
        ("M11", "shell, opening and tongue"),
        ("REAR", "orange sockets in a steel shell"),
        ("CUSB", "both sockets close up"),
        ("SV1", "sockets on the board"),
    ],
    "steel shell, orange plastic",
    "#d3d4d6 shell, #a5400c well, #ff8210 tongue",
    "plated steel",
    dims=dict(
        opening_inner_w=R["F501"].w,
        opening_inner_h=R["F501"].h,
        tongue_w=R["F502"].w,
        tongue_h=R["F502"].h,
        plate_hole_w=R["F498"].w,
        plate_hole_h=R["F498"].h,
    ),
    style="usb_b",
    standard="usb-b-receptacle",
    detail=["The inside is orange.", "A round tab above the socket carries a small black screw."],
    build=["Standard USB-B with the bevelled corners up.", "Orange inside."],
)
socket(
    "dc_jack",
    "DC IN socket",
    dict(w=R["F507"].w, hgt=R["F507"].h, protrude=LEVEL),
    [
        dict(box=[9.4, 11.75, 2.6], at=[0, 0, -3.2], colour="#343436"),
        dict(cyl=[6.04, 5], at=[0, -1.08, -2.6], cut=True),
        dict(cyl=[6.0, 0.1], at=[0, -1.08, -2.65], colour="#050505"),
        dict(cyl=[2.1, 2.0], at=[0, -1.08, -2.6], colour="#e2e3e5", metal=True),
    ],
    [("M11", "block, hole and pin"), ("REAR", "socket left of the cord hook"), ("SV1", "socket on the board")],
    "black plastic, nickel pin",
    "#343436 block, #e2e3e5 pin",
    "satin",
    dims=dict(hole_dia=R["F509"].w, pin_dia=R["F508"].w),
    style="dc_barrel",
    standard="dc-barrel-jack",
    detail=["Hole 6.0 mm above the middle of the block, bright pin in it."],
    build=["Block level with the sunk wall, round hole, pin."],
)
RIB = lambda x: dict(
    pts=[[-1.05, -1.0], [1.05, -1.0], [0.92, 2.6], [0.75, 3.1], [0.4, 3.4], [0, 3.45], [-0.4, 3.4], [-0.75, 3.1], [-0.92, 2.6]],
    d=17.61,
    at=[x, 0, 0],
    colour="#262627",
)
socket(
    "power_switch",
    "STANDBY/ON button with its frame",
    dict(w=R["F503"].w, hgt=R["F503"].h, protrude=t(3.45, "ribs and button seen from above behind the case", 0.15)),
    [
        dict(box=[24.0, 18.1, 4.6], at=[0, 0, -4.0], r=1.6, colour="#202021"),
        dict(box=[17.3, 13.4, 9], at=[0, 0, -3.0], r=1.2, cut=True),
        RIB(-10.61),
        RIB(10.61),
        dict(box=[16.1, 12.5, 7.4], at=[0.0, 0, -4.0], r=1.1, bevel=0.5, colour="#3c3c3d"),
    ],
    [
        ("M11", "frame, button and two ribs"),
        ("REAR", "button straight on"),
        ("TOP", "button and ribs stand out behind the case"),
        ("SV1", "frame no. 37 and knob no. 52"),
        ("SV2", "part numbers"),
    ],
    "plastic",
    "#202021 frame, #3c3c3d button",
    "satin, fine grain",
    kind="switch",
    type="switch",
    dims=dict(
        button_w=t(16.1, "button seen from above", 0.15),
        button_h=photo(12.5, "REAR", "button straight on", 0.2),
        button_protrude=t(3.4, "button seen from above", 0.15),
        frame_protrude=t(0.6, "frame between button and rib", 0.1),
        hole_w=R["F504"].w,
        hole_h=R["F504"].h,
        rib_w=R["F506"].w,
        rib_h=R["F506"].h,
        rib_spacing=R["F505"].x - R["F506"].x,
    ),
    style="push_push",
    maker_part="100-SX3-3411, 100-HDJ2000-1641",
    motion=dict(kind="push", axis="y", travel_mm=est(3, "latching button, two printed signs show two heights", 1)),
    detail=[
        "Two upright ribs with round backs protect the button from both sides; they stand as far out as the button.",
        "Pushed in = ON, out = STANDBY.",
    ],
    build=["Frame with a rounded opening, two ribs, button with rounded edges."],
)


def ears(pts):
    return [dict(cyl=[7.3, 2.2], at=[x, y, -2.6], colour="#2b2b2c") for x, y in pts]


socket(
    "mic1_combo",
    "MIC1 socket, XLR and 6.35 mm in one",
    dict(
        dia=t(23.4, "body seen from above behind the case", 0.15), protrude=t(2.65, "body seen from above behind the case", 0.15)
    ),
    ears([(9.99, 11.63), (-9.99, -11.31)])
    + [
        dict(rz=[[10.25, -3], [11.7, -3], [11.7, 0.65], [10.8, 2.65], [10.5, 2.65], [10.25, 2.4], [10.25, -3]], colour="#2b2b2c"),
        dict(cyl=[20.6, 0.5], at=[0, 0, -3], colour="#070707"),
        dict(cyl=[14.95, 4.2], at=[0, 0, -3], bevel=0.3, colour="#39393a"),
        dict(cyl=[6.4, 0.06], at=[0, 0, 1.18], colour="#161617"),
    ]
    + [dict(cyl=[2.6, 0.06], at=[x, y, 1.18], colour="#101011") for x, y in ((-3.9, 0), (3.9, 0), (0, 4.0))]
    + [dict(box=[6.5, 2.0, 5.0], at=[0, -9.2, -3], colour="#0b0b0c")],
    [
        ("M11", "four circles and two ears"),
        ("REAR", "socket straight on"),
        ("TOP", "sloping ring stands 2.65 mm out"),
        ("SV1", "socket on the board"),
    ],
    "black plastic",
    "#2b2b2c ring, #39393a insert",
    "satin",
    dims=dict(
        flange_dia=R["F406"].w,
        inner_ring_dia=R["F486"].w,
        insert_dia=R["F471"].w,
        ring_front_dia=t(21.6, "front edge of the sloping ring", 0.15),
        ring_slope_start=t(0.65, "the slope starts here", 0.1),
        ear_dia=drw(7.3, "M11", "F381 and F384"),
        hole_635_dia=drw(6.4, "M11", "middle of the insert", 0.4),
    ),
    style="combo",
    standard="xlr-combo-jack",
    detail=[
        "Two ears for the screws, upper left and lower right.",
        "The ring slopes from 23.4 mm to 21.6 mm; small raised letters stand on its upper face.",
        "Insert with one large hole in the middle and three small ones; release tab at the top.",
    ],
    build=["Sloping ring, dark gap, insert disc, holes, release tab, two ears."],
    unknown=["mechanism inside"],
)
xpts = lambda s: [[r2(-(x - 451.89)), r2(24.78 - z)] for x, z in simplify(s.pts, 0.06)][:-1]
socket(
    "mic2_xlr",
    "MIC2 socket, XLR female",
    dict(dia=R["F448"].w, protrude=LEVEL),
    [
        dict(xy=xpts(R["F418"]), h=2.2, at=[0, 0, -2.9], colour="#2b2b2c"),
        dict(
            rz=[[10.0, -2.8], [11.1, -2.8], [11.1, -0.35], [10.8, 0.0], [10.2, 0.0], [10.0, -0.3], [10.0, -2.8]], colour="#38383a"
        ),
        dict(cyl=[20.0, 0.1], at=[0, 0, -0.72], colour="#070707"),
        dict(cyl=[16.3, 1.0], at=[0, 0.3, -1.3], bevel=0.25, colour="#444446"),
    ]
    + [dict(cyl=[2.56, 0.06], at=[x, y, -0.32], colour="#050505") for x, y in ((-3.95, 0.1), (3.95, 0.1), (0, 4.0))]
    + [dict(box=[8.0, 3.0, 0.12], at=[0, -8.6, -0.7], colour="#0a0a0b")],
    [
        ("M11", "flange, ring and three holes"),
        ("REAR", "socket straight on"),
        ("TOP", "does not stand out behind the case"),
        ("SV1", "socket on the board"),
    ],
    "black plastic",
    "#2b2b2c flange, #444446 insert",
    "satin",
    dims=dict(
        flange_w=R["F418"].w, flange_h=R["F418"].h, insert_dia=photo(16.3, "REAR", "middle disc", 0.2), pin_hole_dia=R["F447"].w
    ),
    style="xlr_female",
    standard="xlr-panel-female",
    detail=["Three holes in a triangle, the single one below.", "Two ears for the screws, upper left and lower right."],
    build=["Flange plate with two ears, ring, dark gap, insert disc with three holes, release tab."],
)
socket(
    "xlr_out",
    "MASTER 1 socket, XLR male",
    dict(dia=R["F368"].w, protrude=LEVEL),
    [
        dict(box=[4.9, 6.88, 2.0], at=[10.5, 0.1, -2.8], r=0.8, colour="#4c4c4e"),
        dict(rz=[[7.9, -8.6], [10.1, -8.6], [10.1, -0.3], [9.8, 0], [8.1, 0], [7.9, -0.3], [7.9, -8.6]], colour="#3a3a3c"),
        dict(cyl=[15.9, 0.3], at=[0, 0, -8.6], colour="#0a0a0b"),
    ]
    + [
        dict(cyl=[2.4, 7.0], at=[x, y, -8.4], bevel=0.7, colour="#e6e7e9", metal=True)
        for x, y in ((0, -3.97), (0, 3.98), (-4.1, 0))
    ],
    [
        ("M11", "two rings and three pins"),
        ("REAR", "two sockets with bright pins"),
        ("TOP", "does not stand out behind the case"),
        ("SV1", "sockets on their board, no. 10"),
    ],
    "black plastic, silver pins",
    "#3a3a3c ring, #0a0a0b well, #e6e7e9 pins",
    "satin",
    dims=dict(
        well_dia=photo(15.9, "REAR", "dark well", 0.2),
        pin_dia=R["F370"].w,
        pin_offset=drw(4.0, "M11", "pins from the middle"),
        tab_w=R["F351"].w,
        tab_h=R["F351"].h,
    ),
    style="xlr_male",
    standard="xlr-panel-male",
    detail=["Pins above, below and on the left of the viewer.", "A grey tab shows on the right of the ring."],
    build=["Ring, dark well, three round-ended pins, tab beside the ring."],
    unknown=["depth of the well"],
)


def jack(ring, hole, out):
    return [
        dict(
            rz=[[ring, -4], [out, -4], [out, 0.1], [out - 0.5, 0.45], [ring + 0.4, 0.45], [ring, 0.2], [ring, -4]],
            colour="#2a2a2b",
        ),
        dict(
            rz=[[hole, -4], [ring, -4], [ring, 0.55], [ring - 0.5, 0.8], [hole + 0.2, 0.8], [hole, 0.5], [hole, -4]],
            colour=GOLD,
            metal=True,
        ),
        dict(cyl=[r2(2 * hole), 0.1], at=[0, 0, -3.9], colour="#040404"),
    ]


socket(
    "jack_booth",
    "BOOTH socket, 6.35 mm",
    dict(dia=drw(13.4, "M11", "F378"), protrude=t(1.8, "body seen from above behind the case", 0.15)),
    [
        dict(
            rz=[[4.65, -3], [6.7, -3], [6.7, -0.6], [6.2, 0.0], [5.25, 0.2], [5.25, 1.5], [4.95, 1.8], [4.65, 1.8], [4.65, -3]],
            colour="#2a2a2b",
        ),
        dict(rz=[[3.25, -3], [4.65, -3], [4.65, 1.6], [3.6, 1.6], [3.25, 1.2], [3.25, -3]], colour=GOLD, metal=True),
        dict(cyl=[6.5, 0.1], at=[0, 0, -2.9], colour="#040404"),
    ],
    [
        ("M11", "circles"),
        ("REAR", "two sockets with gold rings"),
        ("TOP", "collar 10.5 mm wide seen from above"),
        ("SV1", "sockets on the board, no. 25"),
    ],
    "black plastic with a gold-plated ring",
    "#2a2a2b body, #d9ad52 ring",
    "satin black, bright ring",
    dims=dict(
        collar_dia=t(10.5, "collar seen from above", 0.15),
        gold_ring_dia=photo(9.3, "REAR", "gold ring", 0.2),
        hole_dia=R["F379"].w,
    ),
    style="jack_6_35",
    standard="jack-6.35-panel",
    build=["Black collar, gold ring, dark hole."],
)
socket(
    "jack_635",
    "6.35 mm socket in the front wall (HEADPHONES, MIC3)",
    dict(dia=photo(11.0, "FRONT", "black collar", 0.2), protrude=est(0.5, "collar a little proud of the sunk wall", 0.5)),
    jack(4.6, 3.25, 5.6),
    [
        ("M12", "circles F573 to F575"),
        ("FRONT", "two sockets with gold rings"),
        ("CMIC3", "MIC3 socket close up"),
        ("SV1", "sockets on the front board, no. 7"),
    ],
    "black plastic with a gold-plated ring",
    "#2a2a2b collar, #d9ad52 ring",
    "satin black, bright ring",
    dims=dict(gold_ring_dia=photo(9.2, "FRONT", "gold ring", 0.2), hole_dia=drw(6.34, "M12", "F574"), wall_hole_dia=F["F573"].w),
    style="jack_6_35",
    standard="jack-6.35-panel",
    build=["Black collar, gold ring, dark hole."],
    src="M12",
)
socket(
    "jack_35",
    "3.5 mm HEADPHONES socket",
    dict(dia=drw(11.2, "M12", "F576"), protrude=est(0.3, "level with the wall", 0.4)),
    [
        dict(
            rz=[
                [1.85, -3],
                [5.6, -3],
                [5.6, -1.0],
                [5.2, -0.7],
                [3.6, -0.9],
                [3.5, 0.1],
                [3.2, 0.3],
                [2.9, 0.3],
                [2.4, -0.2],
                [2.07, -0.3],
                [1.85, -0.5],
                [1.85, -3],
            ],
            colour="#1c1c1d",
        ),
        dict(cyl=[3.9, 0.1], at=[0, 0, -2.9], colour="#030303"),
    ],
    [("M12", "circles F576 to F579"), ("FRONT", "plain black socket"), ("SV1", "socket on the front board, no. 7")],
    "black plastic",
    "#1c1c1d",
    "satin",
    dims=dict(collar_dia=drw(7.05, "M12", "F579"), inner_ring_dia=drw(5.83, "M12", "F578"), hole_dia=drw(4.14, "M12", "F577")),
    style="jack_3_5 black",
    standard="jack-3.5-panel",
    build=["Flat ring, raised collar, dark hole."],
    src="M12",
)
socket(
    "knob_cup",
    "Cup round a front knob",
    dict(dia=drw(22.4, "M12", "F392"), protrude=est(0.4, "lip a little proud of the sunk wall", 0.3)),
    [
        dict(
            rz=[
                [0, -9.6],
                [11.2, -9.6],
                [11.2, -0.4],
                [10.9, -0.1],
                [9.4, -0.35],
                [9.2, -0.9],
                [8.84, -1.2],
                [8.84, -8.7],
                [0, -8.7],
            ],
            colour="#232324",
        )
    ],
    [("M12", "three circles"), ("FRONT", "three cups"), ("SV1", "cup on its own, no. 27"), ("HERO", "cup at an angle")],
    "plastic",
    "#232324",
    "satin black, fine light edge on the inner step",
    kind="bezel",
    type="bezel",
    dims=dict(inner_dia=drw(17.68, "M12", "F408"), depth=drw(8.7, "M12", "knob height 16.1 less 7.4 that show from above", 0.5)),
    maker_part="100-S1-3002",
    style="cup",
    detail=["The knob stands on the floor of the cup and comes 7.4 mm out of the case."],
    build=["Turned cup with a flat rim and a small step."],
    src="M12",
    unknown=["true depth of the floor"],
)
socket(
    "ground_terminal",
    "SIGNAL GND terminal",
    dict(dia=t(10.0, "knob seen from above", 0.15), protrude=t(6.25, "knob seen from above", 0.15)),
    [
        dict(cyl=[4.0, 3.5], at=[0, 0, -2.5], colour=NICKEL, metal=True),
        dict(rz=[[0, -1.5], [4.1, -1.5], [3.6, 0.7], [0, 0.7]], colour="#8a8b8d", metal=True),
        dict(
            rz=[[0, 0.75], [5.0, 0.75], [5.0, 1.75], [4.85, 1.9], [4.95, 1.95], [4.95, 5.3], [4.5, 5.75], [2.5, 6.15], [0, 6.25]],
            colour=NICKEL,
            metal=True,
        ),
    ],
    [
        ("M11", "two circles"),
        ("REAR", "bright knob"),
        ("TOP", "knurled edge from above"),
        ("SV1", "terminal and washer, no. 39 and 63"),
    ],
    "nickel-plated brass",
    NICKEL,
    "bright, knurled edge, slightly domed face",
    kind="terminal",
    type="terminal",
    dims=dict(
        face_dia=R["F485"].w,
        foot_h=t(0.75, "dark foot under the knob", 0.1),
        smooth_collar_h=t(1.1, "collar below the knurl", 0.1),
        knurl_h=t(3.7, "knurled part", 0.15),
        knurl_count=est(40, "about 17 ridges show on the visible half", 6),
    ),
    maker_part="200-S1-665",
    style="ground_post",
    standard="ground-terminal-post",
    build=["Turned knob 10 mm wide: smooth collar, straight knurl, slightly domed face, on a threaded post with a washer."],
)
socket(
    "line_switch",
    "LINE/PHONO slide switch",
    dict(w=R["F478"].w, hgt=R["F478"].h, protrude=t(1.3, "knob seen from above", 0.1)),
    [
        dict(box=[8.04, 4.95, 1.0], at=[0, 0, -3.0], colour="#2f2f30"),
        dict(box=[4.4, 4.2, 0.1], at=[-0.0, 0, -1.98], colour="#070707"),
        dict(box=[2.5, 4.1, 3.2], at=[-0.95, 0, -2.1], colour="#4d4d4f"),
    ]
    + [dict(box=[0.36, 4.0, 0.35], at=[r2(-0.95 + d), 0, 0.95], colour="#5a5a5c") for d in (-1.05, -0.35, 0.35, 1.05)],
    [
        ("M11", "window and knob"),
        ("REAR", "two switches"),
        ("TOP", "knobs with four small teeth seen from above"),
        ("SV1", "switches on the board"),
    ],
    "black plastic",
    "#2f2f30 body, #4d4d4f knob",
    "satin",
    kind="switch",
    type="switch",
    dims=dict(knob_w=t(2.5, "knob seen from above", 0.1), knob_offset=R["F480"].x - R["F478"].x, teeth=t(4, "counted", 0)),
    style="slide_switch",
    motion=dict(kind="slide", axis="x", positions="2: LINE, PHONO", step_mm=est(2.0, "spacing of the two printed dots", 0.3)),
    detail=["Knob with four teeth; drawn and shown in the LINE position."],
    build=["Window in the wall, dark slot, toothed knob."],
)
socket(
    "kensington_slot",
    "Security slot",
    dict(w=R["F492"].w, hgt=R["F492"].h, protrude=est(0.1, "level with the wall", 0.2)),
    [
        dict(box=[4.38, 8.52, 6], at=[0, 0, -7.0], r=1.25, colour="#3a3a3b"),
        dict(box=[3.3, 7.4, 7], at=[0, 0, -6.6], r=0.9, cut=True),
        dict(box=[3.3, 7.4, 0.1], at=[0, 0, -6.5], r=0.9, colour="#030303"),
    ],
    [("M11", "slot F492"), ("REAR", "slot over the lock mark"), ("CUSB", "slot beside the USB sockets")],
    "opening in the case",
    "#030303",
    "dark, light edge",
    dims=dict(edge_w=photo(0.5, "REAR", "light edge round the hole", 0.15)),
    style="kensington",
    standard="kensington-slot",
    build=["Rounded slot with a thin bevelled edge."],
)
socket(
    "cord_hook",
    "Hook for the power cord",
    dict(w=R["F511"].w, hgt=R["F511"].h, protrude=t(6.75, "hook seen from above", 0.15)),
    [
        dict(
            xy=[[-8.9, 10.3], [8.9, 10.3], [8.9, -0.8], [6.0, -10.7], [-6.0, -10.7], [-8.9, -0.8]],
            h=1.1,
            at=[0, 0, 5.65],
            colour="#2d2d2e",
            round=0.3,
        ),
        dict(box=[17.6, 4.0, 6.6], at=[0, 8.3, -0.9], r=0.8, colour="#29292a"),
        dict(box=[2.2, 11.0, 6.6], at=[-7.6, 4.8, -0.9], r=0.6, colour="#29292a"),
        dict(box=[2.2, 11.0, 6.6], at=[7.6, 4.8, -0.9], r=0.6, colour="#29292a"),
        dict(box=[13.0, 5.6, 9], at=[0, 6.5, 0.4], r=1.2, cut=True),
        dict(box=[13.0, 6.0, 0.9], at=[0, 6.4, 0.2], colour="#29292a"),
    ],
    [
        ("M11", "outline F511"),
        ("REAR", "hook with its screw"),
        ("LEFT", "hook from the side: z 13.8 to 34.4"),
        ("TOP", "hook from above"),
        ("SV1", "hook and screw, no. 54 and 77"),
    ],
    "black plastic",
    "#2d2d2e",
    "fine grain, satin",
    kind="other",
    type="bracket",
    dims=dict(
        screw_x=R["F514"].x - R["F511"].x,
        screw_z=R["F514"].z,
        base_w=t(17.5, "foot at the wall, seen from above", 0.15),
        front_w=t(17.1, "front, seen from above", 0.15),
        plate_t=t(1.1, "thickness of the front plate, seen from above", 0.15),
        tongue_gap=t(2.35, "round-ended bar seen in the opening from above: y -3.3 to -5.65", 0.15),
    ),
    maker_part="100-S1-3000",
    style="hook",
    detail=[
        "The plate stands free of the wall above the screw, so the cord can be pushed in from above.",
        "Seen from above a bar with round ends, 11.7 x 2.35 mm, lies behind the front plate.",
    ],
    build=["Front plate 1.1 mm thick with a rounded outline, held at the foot by a block with the screw in it."],
    unknown=["inner shape behind the plate"],
)
screw(
    "screw_wall",
    "Screw in the front wall",
    photo(4.5, "FRONT", "head", 0.2),
    est(1.6, "usual pan head", 0.5),
    [("FRONT", "two black cross-head screws in round holes"), ("SV1", "screws no. 73"), ("SV2", "number, 3 x 5 mm")],
    "602-MP3-324",
    look="pan head",
    cross=photo(2.6, "FRONT", "cross recess", 0.2),
    detail=["Each stands in a round hole 7.2 mm wide, its head behind the sunk wall."],
    standard="3 x 5 mm machine screw, pan head",
)
screw(
    "screw_rear",
    "Screw of the rear sockets",
    photo(4.7, "REAR", "head", 0.2),
    est(1.8, "usual pan head", 0.5),
    [("REAR", "thirteen black cross-head screws"), ("SV1", "screws no. 68"), ("SV2", "part number")],
    "602-MK7-131",
    look="pan head",
    cross=photo(2.6, "REAR", "cross recess", 0.2),
    standard="3 mm screw, pan head",
)
screw(
    "screw_usb",
    "Screw of a USB socket",
    photo(3.3, "REAR", "head", 0.2),
    est(1.2, "usual flat head", 0.4),
    [("REAR", "small screw in the tab above each socket"), ("SV1", "screws no. 67"), ("SV2", "part number")],
    "602-HP1010K-181",
    look="flat countersunk head",
    cross=photo(1.8, "REAR", "cross recess", 0.2),
    standard="2.6 mm screw, flat head",
)
screw(
    "screw_hook",
    "Screw of the cord hook",
    R["F514"].w,
    est(2.0, "usual pan head", 0.5),
    [("M11", "F514"), ("REAR", "screw in the hook"), ("SV2", "number, 3 x 12 mm, black")],
    "602-BTB3012-446B",
    look="pan head",
    cross=photo(3.4, "REAR", "cross recess", 0.2),
    standard="3 x 12 mm screw, pan head, black",
)

# ---- placement: case ------------------------------------------------------------------------------------------------------
top = float(H)
c_ = lambda x, y, tol=0.12: (t(x, "centre", tol), t(y, "centre", tol))
P.place("chassis_frame", "case", MID, D / 2, FOOT)
P.place("bottom_case", "bottom", MID, photo(170.1, "LEFT", "middle of the lower case: y 2.2 to 338.0", 0.3), FOOT, parent="case")
[
    P.place(
        f"top_cover_{q}",
        f"cover_{q}",
        drw(x, "M9", "middle of its outline", 0.2),
        drw(170.04, "M9", "F3", 0.2),
        H - PLATE_H,
        parent="case",
    )
    for q, x in (("left", 116.48), ("mixer", 331.93), ("right", 547.45))
]
for n, x in (("left", 228.52), ("right", 435.34)):
    P.place("case_rib", f"rib_{n}", drw(x, "M9", "middle of the rib", 0.2), drw(170.04, "M9", "F3", 0.2), H - 5.96, parent="case")
for i, f in enumerate(("F145", "F146", "F147")):
    for j, y in enumerate((27.3, 312.6)):
        P.place(
            "foot",
            f'foot_{"lcr"[i]}{("rear", "front")[j]}',
            F[f].x,
            photo(y, "UNDER+SV1", "exploded view, checked on two solved photos", 0.7),
            0,
            parent="bottom",
        )
for f, x in (("left", 0.73), ("right", 664 - 0.73)):
    P.put(
        "end_badge",
        f"{f}.badge",
        (photo(170.5, "LEFT", "middle of the lettering", 0.4), photo(34.75, "LEFT", "middle of the lettering", 0.3)),
        "case",
        f"Maker lettering, {f} end",
        face=f,
        face_x=x,
    )
DECK_SCREWS = (
    (9.22, 219.2),
    (9.22, 330.4),
    (9.33, 24.9),
    (9.33, 107.0),
    (46.44, 214.2),
    (46.56, 107.0),
    (116.0, 8.8),
    (116.0, 79.3),
    (116.0, 262.0),
    (116.0, 333.3),
    (185.44, 107.2),
    (185.44, 214.2),
    (222.67, 25.0),
    (222.67, 107.1),
    (222.67, 219.1),
    (222.67, 330.3),
)
MIXER_SCREWS = (
    (234.0, 25.0),
    (234.0, 107.0),
    (234.0, 219.0),
    (233.9, 330.4),
    (265.33, 152.2),
    (270.33, 8.7),
    (303.78, 68.0),
    (331.78, 292.1),
    (359.78, 68.0),
    (393.22, 9.1),
    (398.11, 152.2),
    (429.56, 25.0),
    (429.56, 107.2),
    (429.56, 219.1),
    (429.56, 330.3),
)
for g, L, dx in (("left", DECK_SCREWS, 0), ("mixer", MIXER_SCREWS, 0), ("right", DECK_SCREWS, DX)):
    for i, (x, y) in enumerate(L):
        P.place("screw_top", f"screw_{g}_{i + 1}", *c_(x + dx, y), Z(-0.3), parent=f"cover_{g}", face="top")
for i, (x, y) in enumerate(BOTTOM_SCREWS):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        under(x, "middle of its hole, both halves averaged", 0.4),
        under(y, "middle of its hole", 0.4),
        r2(float(FOOT) + float(WELL)),
        parent="bottom",
        face="bottom",
        note="seat of the head: the floor of its well",
    )
P.place(
    "print_type",
    "bottom.print_type",
    under(560.65, "middle of the block"),
    under(169.1, "middle of the block"),
    FOOT,
    rot=180,
    parent="bottom",
    face="bottom",
    note="reads with the rear edge up",
)
P.place(
    "print_model",
    "bottom.print_model",
    under(103.6, "middle of the block", 0.8),
    under(168.0, "middle of the block"),
    FOOT,
    rot=180,
    parent="bottom",
    face="bottom",
    note="reads with the rear edge up",
)
P.place(
    "serial_sticker",
    "bottom.serial_sticker",
    under(72.1, "middle of the sticker", 0.7),
    under(152.5, "middle of the sticker"),
    FOOT,
    rot=180,
    parent="bottom",
    face="bottom",
    note="reads with the rear edge up",
)
P.place("front_panel", "panel_front", MID, D - SINK - 0.3, 26.0, parent="case", face="front")
P.place("rear_panel", "panel_rear", MID, est(SINK + 0.3, "behind the sunk wall face", 0.4), 26.0, parent="case", face="rear")
P.place(
    "io_plate",
    "plate_io",
    MID,
    est(3.3, "against the inside of the rear wall", 0.8),
    est(26.0, "middle of the wall", 2),
    parent="case",
    face="rear",
)

for key, shows, ids in (
    (
        "RDECK",
        "on a real unit without light",
        "pad key_mode key_sync key_cue key_play key_shift key_slot key_round key_autoloop key_loop key_param ring_transport ring_sync ring_round",
    ),
    ("RFLIP", "close up on a real unit, no light", "key_flip key_slot ring_round screw_top tempo_cap"),
    ("RLOOP", "close up on a real unit, no light", "key_autoloop key_loop key_param pair_floor pad"),
    ("RKEY", "close up on a real unit, no light", "key_censor key_key key_well jog_rim jog_ring"),
    ("RCUE", "close up on a real unit, one key lit, one dark", "key_chcue knob_filter"),
    (
        "RMIX",
        "on a real unit without light",
        "knob knob_level key_load key_library key_colorfx key_back input_knob meter_lens meter_lens_master browse_knob",
    ),
    ("RFADE", "on a real unit without light", "fader_cap assign_switch key_mastercue key_deck deck_field"),
    ("RTOP", "whole top of a real unit without light", "jog_plate jog_display key_fx key_assign"),
    ("RFRONT", "front wall of a real unit", "jack_635 jack_35 knob_cup curve_switch mic_switch"),
    (
        "RREAR",
        "rear wall of a real unit",
        "rear_panel io_plate rca xlr_out jack_booth mic1_combo mic2_xlr usb_b dc_jack power_switch cord_hook ground_terminal line_switch kensington_slot",
    ),
    ("ULIT2", "used unit with every key lit", "key_mode key_load"),
):
    for q in ids.split():
        P.parts[q]["references"].append(P.ref((key, shows)))


def twin(id, of, name, lamp):
    """the same moulded key over a lamp of another colour: only the colour of the light differs"""
    q = P.parts[of]
    old = q["light"]["colour"]

    def swap(v):
        return (
            {k: swap(w) for k, w in v.items()}
            if isinstance(v, dict)
            else [swap(w) for w in v] if isinstance(v, (list, tuple)) else v.replace(old, lamp) if type(v) is str else v
        )

    P.parts[id] = dict(swap(q), id=id, name=name, same_as=of)


twin("key_load_orange", "key_load", "LOAD key, orange lamp (decks 3 and 4)", ORANGE)
twin("key_deck_orange", "key_deck", "DECK key, orange lamp (decks 3 and 4)", ORANGE)
twin("key_flip_start", "key_flip", "FLIP START key, white lamp", "#f4f2ff")
twin("key_mode_orange", "key_mode", "Pad mode key, orange lamp (ROLL)", "#f58a1a")
twin("key_mode_green", "key_mode", "Pad mode key, yellow green lamp (SAMPLER)", "#8fd400")

# ---- placement: decks (the right deck repeats the left one at + 431.54) ----------------------------------------------------------
PADS = ("#f0483f", "#f0a052", "#4f9dff", "#d9c03c", "#38cc74", "#cf9cff", "#4fd2ff", "#9a84ff")
for s, dx, fx, one, two in (("deck_left", 0.0, "FX1", "1", "3"), ("deck_right", DX, "FX2", "2", "4")):
    at = lambda x, y, tol=0.12: c_(x + dx, y, tol)
    m = lambda q: dict(manual_ref=f"deck {q}")
    e = lambda q: dict(manual_ref=f"effect {q}")
    for i, x in enumerate((57.43, 96.55, 135.68)):
        P.put(
            "knob",
            f"{s}.fx_level_{i + 1}",
            at(x, 21.58),
            s,
            f"{fx} level, effect {i + 1}",
            label=str(i + 1),
            scale=dict(dots=9, end_marks=2, r_mm=9.8),
            **e(1),
        )
        P.put(
            "key_fx",
            f"{s}.fx_on_{i + 1}",
            at(x + 0.05, 44.11),
            s,
            f"{fx} effect {i + 1} on",
            cap_text="ON",
            sublabel="FX SELECT",
            **e(3),
        )
    P.put(
        "param_knob",
        f"{s}.fx_beats",
        at(174.81, 21.65),
        s,
        f"{fx} beats, push for tap",
        label="BEATS",
        sublabel="·TAP/−AUTO",
        scale=dict(dots=12, r_mm=9.8),
        **e(2),
    )
    P.place("pair_floor", f"{s}.floor_assign", *at(174.83, 44.12), H, parent=f"cover_{s[5:]}")
    [
        P.place("pair_floor", f"{s}.floor_{n}", *at(206.62, y), H, parent=f"cover_{s[5:]}")
        for n, y in (("beats", 274.14), ("inout", 292.70), ("param", 315.39))
    ]
    for x, n, q in ((166.82, 1, 3), (182.84, 2, 4)):
        P.put(
            "key_assign",
            f"{s}.fx_assign_{n}",
            at(x, 44.12),
            s,
            f"{fx} to channel {n} (with SHIFT: channel {q})",
            cap_text=f"CH{n}",
            sublabel=f"CH{q}",
            group_label="CH ASSIGN",
            manual_ref=f"effect {4 if dx == 0 else 5}",
        )
    for n, x, y in (("censor", 22.15, 66.39), ("key_lock", 210.18, 66.39), ("shift", 22.17, 206.78)):
        P.place("key_well", f"{s}.well_{n}", *at(x, y), H, parent=f"cover_{s[5:]}")
    P.put(
        "key_censor",
        f"{s}.censor",
        at(22.15, 66.39),
        s,
        "Censor",
        cap_icon="censor",
        label="CENSOR",
        sublabel="REVERSE",
        **m("s"),
    )
    P.put(
        "key_censor",
        f"{s}.key_lock",
        at(210.18, 66.39),
        s,
        "Key lock",
        cap_text="—",
        label="KEY LOCK",
        sublabel="TEMPO RANGE",
        **m("3"),
    )
    P.put("key_shift", f"{s}.shift", at(22.17, 206.78), s, "Shift", cap_text="SHIFT", cap_text_color="#1c1c1d", **m("o"))
    P.put(
        "key_key",
        f"{s}.key_up",
        at(22.15, 96.83),
        s,
        "Key up",
        cap_text="▲",
        cap_text_color="#111112",
        label="UP",
        sublabel="SYNC",
        group_label="KEY",
        **m("r"),
    )
    P.put(
        "key_key",
        f"{s}.key_down",
        at(22.15, 116.83),
        s,
        "Key down",
        cap_text="▼",
        cap_text_color="#111112",
        label="DOWN",
        sublabel="RESET",
        group_label="KEY",
        **m("q"),
    )
    P.place("deck_field", f"{s}.deck_field", *at(22.05, 162.83), Z(-1.2), parent=f"cover_{s[5:]}")
    P.put("key_deck", f"{s}.deck_{one}", at(22.11, 143.92), s, f"Deck {one}", cap_text=one, label="DECK", **m("p"))
    P.put(
        "key_deck_orange",
        f"{s}.deck_{two}",
        at(22.13, 181.94),
        s,
        f"Deck {two}",
        cap_text=two,
        label="DECK",
        light=ORANGE,
        **m("p"),
    )
    P.place("needle_bezel", f"{s}.needle_trough", *at(116.13, 66.43), H, parent=f"cover_{s[5:]}")
    P.put(
        "needle_strip",
        f"{s}.needle_search",
        at(116.13, 64.96),
        s,
        "Needle search strip",
        label="NEEDLE SEARCH",
        z_base=Z(-2.2),
        **m("2"),
    )
    J = at(116.11, 162.92, 0.1)
    P.put("jog_rim", f"{s}.jog", J, s, "Jog wheel", sublabel="REV FWD", **m("1"))
    P.place("jog_ring", f"{s}.jog_ring", *J, H, parent=f"cover_{s[5:]}")
    P.place("jog_plate", f"{s}.jog_plate", *J, Z(14.3), parent=f"{s}.jog")
    P.place(
        "jog_display",
        f"{s}.jog_display",
        *J,
        Z(13.1),
        parent=f"cover_{s[5:]}",
        note="stands still while the wheel turns round it",
    )
    for n, x, y in (("slip", 181.92, 95.40), ("quantize", 50.3, 229.35), ("slot", 182.0, 229.4)):
        P.place("ring_round", f"{s}.ring_{n}", *at(x, y), H, parent=f"cover_{s[5:]}")
    P.put("key_round", f"{s}.slip", at(181.92, 95.40), s, "Slip", cap_icon="dot", label="SLIP", sublabel="VINYL", **m("4"))
    P.put("key_round", f"{s}.quantize", at(50.3, 229.35), s, "Quantize", cap_icon="dot", label="QUANTIZE", **m("n"))
    P.put(
        "key_slot",
        f"{s}.flip_slot",
        at(182.0, 229.4),
        s,
        "Flip slot",
        label="SLOT",
        sublabel="SAVE",
        group_label="FLIP",
        **m("6"),
    )
    P.put(
        "key_flip",
        f"{s}.flip_rec",
        at(198.63, 229.3),
        s,
        "Flip record",
        cap_icon="dot",
        label="REC",
        sublabel="LOOP",
        group_label="FLIP",
        **m("7"),
    )
    P.put(
        "key_flip_start",
        f"{s}.flip_start",
        at(214.6, 229.3),
        s,
        "Flip start",
        cap_text="►",
        label="START",
        sublabel="ON/OFF",
        group_label="FLIP",
        light="#f4f2ff",
        **m("8"),
    )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at(210.05, 149.94),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=r2(210.07 + dx), y0=96.5, y1=203.48, w=3.0),
        travel=dict(y0=100.0, y1=200.0),
        **m("5"),
    )
    P.place("slot_cushion", f"{s}.cushion", *at(210.07, 149.99), Z(-2.0), parent=f"cover_{s[5:]}")
    for n, r, k, x, y, u in (
        ("sync", "ring_sync", "key_sync", 25.55, 242.9, dict(cap_text="SYNC", sublabel="SYNC OFF", **m("m"))),
        ("cue", "ring_transport", "key_cue", 25.56, 277.2, dict(cap_text="CUE", **m("j"))),
        ("play", "ring_transport", "key_play", 25.55, 317.2, dict(cap_icon="play_pause", label="PLAY/PAUSE", **m("i"))),
    ):
        P.place(r, f"{s}.ring_{n}", *at(x, y), H, parent=f"cover_{s[5:]}")
        P.put(k, f"{s}.{n}", at(x, y), s, dict(sync="Sync", cue="Cue", play="Play/pause")[n], **u)
    for x, n, l, c, q in (
        (68.16, "HOT CUE", "CUE LOOP", RED, "k"),
        (100.12, "ROLL", "SAVED LOOP", "#f58a1a", "l"),
        (132.12, "SLICER", "SLICER LOOP", RED, "9"),
        (164.07, "SAMPLER", "PITCH PLAY", "#8fd400", "b"),
    ):
        P.put(
            dict(ROLL="key_mode_orange", SAMPLER="key_mode_green").get(n, "key_mode"),
            f'{s}.mode_{n.lower().replace(" ", "_")}',
            at(x, 254.42),
            s,
            f"Pad mode {n.lower()}",
            cap_text=n,
            sublabel=l,
            group_label="PAD MODE",
            light=c,
            **m(q),
        )
    for i in range(8):
        P.put(
            "pad",
            f"{s}.pad_{i + 1}",
            at((68.14, 100.15, 132.13, 164.07)[i % 4], (283.48, 315.44)[i // 4]),
            s,
            f"Performance pad {i + 1}",
            photo_color=PADS[i],
            **m("h"),
        )
    P.put(
        "key_autoloop",
        f"{s}.auto_loop",
        at(206.61, 254.41),
        s,
        "Auto loop",
        cap_text="AUTO LOOP",
        sublabel="LOOP ACTIVE",
        group_label="LOOP",
        **m("a"),
    )
    P.put(
        "key_loop",
        f"{s}.loop_half",
        at(198.61, 274.14),
        s,
        "Loop length half",
        cap_text="1/2X",
        label="BEATS",
        sublabel="LOOP SHIFT",
        group_label="LOOP",
        **m("d"),
    )
    P.put(
        "key_loop",
        f"{s}.loop_double",
        at(214.63, 274.14),
        s,
        "Loop length double",
        cap_text="2X",
        label="BEATS",
        sublabel="LOOP SHIFT",
        group_label="LOOP",
        **m("c"),
    )
    P.put(
        "key_loop",
        f"{s}.loop_in",
        at(198.61, 292.70),
        s,
        "Loop in",
        cap_text="IN",
        label="4 BEAT",
        sublabel="SLOT SELECT",
        group_label="LOOP",
        **m("f"),
    )
    P.put(
        "key_loop",
        f"{s}.loop_out",
        at(214.63, 292.70),
        s,
        "Loop out",
        cap_text="OUT",
        sublabel="RELOOP/ EXIT",
        group_label="LOOP",
        **m("e"),
    )
    P.put(
        "key_param",
        f"{s}.param_left",
        at(198.61, 315.39),
        s,
        "Parameter down",
        cap_text="◄",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        **m("g"),
    )
    P.put(
        "key_param",
        f"{s}.param_right",
        at(214.63, 315.39),
        s,
        "Parameter up",
        cap_text="►",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        **m("g"),
    )

# ---- placement: mixer ---------------------------------------------------------------------------------------------------------
x_ = lambda q: dict(manual_ref=f"mixer {q}")
CH = {3: 249.9, 1: 290.9, 2: 372.88, 4: 413.9}
LEVEL_X = {3: 265.55, 1: 306.64, 2: 357.22, 4: 398.26}
SLIDER = {3: (249.9, 246.9), 1: (290.90, 288.8), 2: (372.83, 374.7), 4: (413.9, 416.9)}
LEDS = ["#ff2020", "#ff2020", "#ffa81c", "#ffa81c", "#ffa81c", "#b8ff00", "#b8ff00", "#b8ff00", "#b8ff00"]
for c in (3, 1, 2, 4):
    x = CH[c]
    far = c > 2
    n = f"mixer.{{}}_{c}".format
    P.put(
        "key_load_orange" if far else "key_load",
        n("load"),
        c_(x, 17.60),
        "mixer",
        f"Load to deck {c}, press twice for instant doubles",
        cap_text="LOAD",
        label="INST. DOUBLES",
        sublabel={3: "KEY", 1: "BPM", 2: "SONG", 4: "ARTIST"}[c],
        light=ORANGE if far else RED,
        manual_ref="browser",
    )
    P.place("input_slot" if far else "input_slot_short", n("input_slot"), *c_(SLIDER[c][0], 36.77), Z(-2.5), parent="cover_mixer")
    P.put(
        "input_knob",
        n("input"),
        c_(SLIDER[c][1], 36.77, 0.2),
        "mixer",
        f"Input select, channel {c}",
        label="USB A USB B",
        sublabel=f"LINE MIC {1 if c == 3 else 2}" if far else "PHONO/LINE",
        positions=["USB A", "LINE", f"MIC {1 if c == 3 else 2}", "USB B"] if far else ["USB A", "PHONO/LINE", "USB B"],
        **x_(1),
    )
    P.put(
        "knob_level",
        n("trim"),
        c_(x, 59.88),
        "mixer",
        f"Trim, channel {c}",
        label="TRIM",
        scale=dict(dots=9, end_marks=2, r_mm=9.8, low="-∞", high="+9"),
        **x_(2),
    )
    for q, y in (("hi", 87.87), ("mid", 115.86), ("low", 143.86)):
        P.put(
            "knob",
            n(q),
            c_(x, y),
            "mixer",
            f"EQ {q}, channel {c}",
            label=q.upper(),
            scale=dict(dots=8, centre_mark=True, end_marks=2, r_mm=9.8, low="-26", high="+6"),
            **x_(3),
        )
    P.put(
        "knob_filter",
        n("color"),
        c_(x, 171.2),
        "mixer",
        f"Colour, channel {c}",
        sublabel="LOW HI",
        scale=dict(arc=True, arc_r_mm=9.0),
        **x_(5),
    )
    P.put(
        "key_chcue",
        n("cue"),
        c_(x, 193.94),
        "mixer",
        f"Headphones cue, channel {c}" + (" (hold: mic reverb)" if far else ""),
        cap_text="CUE",
        **(dict(label="MIC REVERB") if far else {}),
        **x_(6 if far else 7),
    )
    P.put(
        "meter_lens",
        n("level_meter"),
        c_(LEVEL_X[c], 111.89),
        "mixer",
        f"Channel level, channel {c}",
        leds=dict(count=9, pitch=7.0, y0=83.75, columns=[LEVEL_X[c]], w=1.56, d=5.0, colors=LEDS, shape="bar"),
        **x_(4),
    )
    P.put(
        "fader_cap",
        n("fader"),
        c_(x, 239.9),
        "mixer",
        f"Channel fader {c}",
        label=str(c),
        slot=dict(x=x, y0=213.9, y1=266.1, w=2.95),
        travel=dict(y0=217.4, y1=262.5),
        **x_(8),
    )
    P.place("slot_cushion", n("cushion"), *c_(x, 240.0), Z(-2.0), parent="cover_mixer", note="same strip, 53 mm of it show here")
    P.put(
        "assign_switch",
        n("assign"),
        c_(x, 285.97),
        "mixer",
        f"Crossfader assign, channel {c}",
        label="A THRU B",
        group_label="CROSS FADER ASSIGN",
        positions=["A", "THRU", "B"],
        **x_(9),
    )
P.place("browse_well", "mixer.browse_well", *c_(331.9, 21.67), H, parent="cover_mixer")
P.put("browse_knob", "mixer.browse", c_(331.9, 21.5), "mixer", "Browse, press to load", manual_ref="browser")
P.put("key_back", "mixer.back", c_(321.84, 43.15), "mixer", "Back", label="BACK", sublabel="VIEW", manual_ref="browser")
P.put(
    "key_back",
    "mixer.load_prepare",
    c_(341.94, 43.11),
    "mixer",
    "Load prepare",
    label="LOAD PREPARE",
    sublabel="AREA",
    manual_ref="browser",
)
for x, a in ((323.94, "A"), (339.94, "B")):
    P.put(
        "key_library",
        f"mixer.library_{a.lower()}",
        c_(x, 65.44),
        "mixer",
        f"Library of computer {a}",
        cap_text=a,
        label="LIBRARY",
        manual_ref="browser",
    )
P.put(
    "knob_level",
    "mixer.master_level",
    c_(331.9, 87.87),
    "mixer",
    "Master level",
    label="MASTER LEVEL",
    scale=dict(dots=7, end_marks=2, r_mm=9.8, low="-∞", high="0"),
    **x_("b"),
)
for n, x, side in (("left", 324.96, "L"), ("right", 338.84, "R")):
    P.put(
        "meter_lens_master",
        f"mixer.master_meter_{n}",
        c_(x, 125.80),
        "mixer",
        f"Master level, {n}",
        label=side,
        leds=dict(
            count=5,
            pitch=7.0,
            y0=111.75,
            columns=[x],
            w=1.56,
            d=5.0,
            colors=["#ff1010", "#ffa81c", "#ffa81c", "#b8ff00", "#b8ff00"],
            shape="bar",
        ),
        **x_("c"),
    )
for n, x, y in (("ECHO", 321.65, 162.95), ("JET", 342.11, 162.95), ("NOISE", 321.65, 177.96), ("FILTER", 342.11, 177.96)):
    P.put(
        "key_colorfx",
        f"mixer.fx_{n.lower()}",
        c_(x, y),
        "mixer",
        f"Sound colour effect {n.lower()}",
        cap_text=n,
        group_label="SOUND COLOR FX",
        cap_text_color="#19d9ff",
        **x_("d"),
    )
P.put(
    "key_mastercue", "mixer.master_cue", c_(331.91, 193.94), "mixer", "Headphones cue, master", cap_text="MASTER CUE", **x_("e")
)
P.put(
    "knob_level",
    "mixer.booth_level",
    c_(331.9, 222.94),
    "mixer",
    "Booth monitor level",
    label="BOOTH MONITOR LEVEL",
    scale=dict(dots=9, end_marks=2, r_mm=9.8, low="-∞", high="0"),
    **x_("f"),
)
P.put(
    "knob_level",
    "mixer.sampler_volume",
    c_(331.9, 257.44),
    "mixer",
    "Sampler volume",
    label="SAMPLER VOLUME",
    scale=dict(dots=9, end_marks=2, r_mm=9.8, low="-∞", high="0"),
    **x_("g"),
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    c_(331.9, 320.45),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(
        w=t(8.7, "foot of the cap", 0.15),
        d=photo(20.7, "FRONT", "foot of the cap", 0.15),
        h=drw(16.25, "M12", "top of the cap, .28 higher than the channel faders"),
        color="#1a1a1b",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    z_base=Z(0.28),
    slot=dict(y=320.45, x0=305.8, x1=357.9, w=2.95),
    travel=dict(x0=310.4, x1=353.4),
    **x_("a"),
)
P.place(
    "slot_cushion",
    "mixer.crossfader_cushion",
    *c_(331.85, 320.45),
    Z(-2.0),
    90,
    parent="cover_mixer",
    note="same strip, 53 mm of it show here",
)

# ---- placement: front wall ------------------------------------------------------------------------------------------------------
f_ = lambda q: dict(manual_ref=f"front {q}", face="front")
KNOB_Y = r2(float(D) + 7.37 - 16.64)
DF = float(D)
P.put("jack_635", "front.phones_635", F["F573"], "front", "Headphones, 6.35 mm", label="HEADPHONES", **f_(1))
P.put("jack_35", "front.phones_35", F["F576"], "front", "Headphones, 3.5 mm", label="HEADPHONES", **f_(1))
P.put("jack_635", "front.mic3", F["F405"], "front", "MIC3 input, 6.35 mm", label="MIC3", sublabel="BALANCED", **f_(5))
for n, f, name, lab, q, sc in (
    ("phones_level", "F392", "Headphones level", "LEVEL", 2, dict(low="-∞", high="0", arc=True, arc_r_mm=13.0)),
    (
        "phones_mixing",
        "F453",
        "Headphones mixing, cue to master",
        "MIXING",
        3,
        dict(low="CUE", high="MASTER", centre_mark=True, end_marks=2, r_mm=12.7),
    ),
    ("mic3_level", "F515", "MIC3 level", "LEVEL", 6, dict(low="-∞", high="0", end_marks=2, r_mm=12.7)),
):
    P.place("knob_cup", f"front.cup_{n}", F[f].x, D, F[f].z, parent="case", face="front")
    P.put("knob_level", f"front.{n}", (F[f].x, F[f].z), "front", name, label=lab, face_y=KNOB_Y, scale=sc, **f_(q))
P.put(
    "curve_switch",
    "front.crossfader_curve",
    F["F305"],
    "front",
    "Crossfader curve",
    label="CROSS FADER CURVE",
    face_y=DF - SINK,
    positions=["cut", "medium", "slow"],
    **f_(4),
)
P.put(
    "mic_switch",
    "front.mic3_switch",
    F["F309"],
    "front",
    "MIC3 on or off",
    label="OFF ON",
    face_y=DF - SINK,
    positions=["OFF", "ON"],
    **f_(7),
)
for i, (x, z) in enumerate(((134.5, 21.1), (497.1, 21.0))):
    P.place(
        "screw_wall",
        f"screw_front_{i + 1}",
        photo(x, "FRONT", "middle of the head", 0.2),
        est(DF - SINK - 1.4, "head behind the wall panel", 0.5),
        photo(z, "FRONT", "middle of the head", 0.2),
        parent="case",
        face="front",
    )

# ---- placement: rear wall -------------------------------------------------------------------------------------------------------
b_ = lambda q: dict(manual_ref=f"rear {q}", face="rear")
P.put("cord_hook", "rear.cord_hook", R["F511"], "rear", "Hook for the power cord", **b_("e"))
P.put("dc_jack", "rear.dc_in", R["F507"], "rear", "DC IN", label="DC IN 5V", **b_("d"))
P.put("power_switch", "rear.power", R["F503"], "rear", "Standby/on", label="STANDBY ON", **b_("c"))
P.put("kensington_slot", "rear.lock_slot", R["F492"], "rear", "Security slot", **b_("a"))
for x, a, f in ((132.47, "A", "F500"), (161.56, "B", "F500")):
    P.put(
        "usb_b",
        f"rear.usb_{a.lower()}",
        (drw(x, "M11", "middle of the socket", 0.15), R[f].z),
        "rear",
        f"USB port {a}",
        label="USB",
        sublabel=a,
        **b_("b"),
    )
    P.place(
        "screw_usb",
        f"screw_usb_{a.lower()}",
        drw(x, "M11", "round tab", 0.15),
        est(1.9, "head on the metal plate", 0.6),
        R["F499"].z,
        parent="plate_io",
        face="rear",
    )
for x, a, n, lab, q in (
    (242.92, 256.93, "line_3", "CH3 LINE", 5),
    (284.10, 298.11, "line_1", "CH1 LINE / PHONO", 6),
    (365.99, 380.00, "line_2", "CH2 LINE / PHONO", 6),
    (406.99, 421.00, "line_4", "CH4 LINE", 5),
    (524.98, 538.99, "master_2", "MASTER 2", 2),
):
    for v, side, part in ((x, "L", "rca"), (a, "R", "rca_red")):
        P.put(
            part,
            f"rear.{n}_{side.lower()}",
            (drw(v, "M11", "middle of the socket", 0.15), drw(18.83, "M11", "middle of the socket", 0.15)),
            "rear",
            f'{"Output" if q == 2 else "Input"} {n.replace("_", " ")}, {"left" if side == "L" else "right"}',
            label=lab,
            sublabel=side,
            **b_(q),
        )
P.put(
    "mic1_combo",
    "rear.mic1",
    (drw(212.02, "M11", "F486", 0.15), drw(27.54, "M11", "F486", 0.15)),
    "rear",
    "MIC1 input",
    label="CH3 MIC1",
    sublabel="BALANCED",
    **b_(9),
)
P.put("mic2_xlr", "rear.mic2", R["F448"], "rear", "MIC2 input", label="CH4 MIC2", sublabel="BALANCED", **b_(4))
P.put("ground_terminal", "rear.signal_gnd", R["F483"], "rear", "Signal ground", label="SIGNAL GND", **b_(7))
P.put(
    "line_switch",
    "rear.phono_switch_1",
    R["F478"],
    "rear",
    "Line or phono, channel 1",
    label="LINE PHONO",
    positions=["LINE", "PHONO"],
    **b_(8),
)
P.put(
    "line_switch",
    "rear.phono_switch_2",
    R["F456"],
    "rear",
    "Line or phono, channel 2",
    label="LINE PHONO",
    positions=["LINE", "PHONO"],
    **b_(8),
)
P.put("jack_booth", "rear.booth_l", R["F382"], "rear", "Booth output, left", label="BOOTH BALANCED", sublabel="L", **b_(3))
P.put("jack_booth", "rear.booth_r", R["F378"], "rear", "Booth output, right", label="BOOTH BALANCED", sublabel="R", **b_(3))
P.put("xlr_out", "rear.master_1_l", R["F368"], "rear", "Master output 1, left", label="MASTER 1", sublabel="L", **b_(1))
P.put("xlr_out", "rear.master_1_r", R["F363"], "rear", "Master output 1, right", label="MASTER 1", sublabel="R", **b_(1))
RS = lambda x, z, y, i, why: P.place(
    "screw_rear",
    f"screw_rear_{i}",
    photo(x, "REAR", "middle of the head", 0.2),
    est(y, why, 0.6),
    photo(z, "REAR", "middle of the head", 0.2),
    parent="case",
    face="rear",
)
for i, x in enumerate((250.0, 291.0, 373.0, 414.0, 532.0)):
    RS(x, 25.8, 2.3, i + 1, "head on the metal plate")
for i, (x, z) in enumerate(((202.03, 15.91), (222.01, 38.85))):
    RS(x, z, 0.9, 6 + i, "on the ear of the socket; no screw shows behind the case edge from above")
for i, (x, z) in enumerate(((442.06, 14.60), (461.91, 34.80))):
    RS(x, z, 1.7, 8 + i, "on the ear of the socket; no screw shows behind the case edge from above")
for i, (x, z) in enumerate(((147.0, 14.6), (231.0, 14.7), (344.7, 27.7), (433.0, 14.6))):
    RS(x, z, 2.0, 10 + i, "in a dimple of the sunk wall; no screw shows behind the case edge from above")
P.place(
    "screw_hook",
    "screw_hook",
    R["F514"].x,
    est(-1.1, "on the floor of the hook", 0.6),
    R["F514"].z,
    parent="rear.cord_hook",
    face="rear",
)


# ---- printing on the top (mm; every word measured on the straight top render, both decks agree within 0.1) --------------------------------
def box_of(pts, w=0.0):
    return [
        r2(min(p[0] for p in pts) - w / 2),
        r2(min(p[1] for p in pts) - w / 2),
        r2(max(p[0] for p in pts) + w / 2),
        r2(max(p[1] for p in pts) + w / 2),
    ]


def say(q, x0, y0, x1, y1, dx=0.0, color=WHITE, src="TOP", **k):
    P.print("printed_text", [r2(x0 + dx), y0, r2(x1 + dx), y1], src, text=q, size_mm=r2(y1 - y0), color=color, **k)


TAGS = {
    "·TAP/−AUTO": [("·TAP/−AUTO", -8.44, -1.08, 8.52, 1.03)],
    "FX SELECT": [("FX SELECT", -7.53, -1.05, 7.47, 1.06)],
    "CH3": [("CH3", -2.91, -1.11, 2.85, 1.0)],
    "CH4": [("CH4", -2.91, -1.11, 2.85, 1.0)],
    "REVERSE": [("REVERSE", -6.17, -1.14, 6.22, 1.08)],
    "SYNC": [("SYNC", -4.21, -1.24, 4.13, 1.2)],
    "RESET": [("RESET", -4.92, -1.24, 4.91, 1.09)],
    "SYNC OFF": [("SYNC OFF", -7.51, -1.21, 7.65, 1.12)],
    "CUE LOOP": [("CUE LOOP", -7.07, -1.06, 6.98, 1.05)],
    "SAVED LOOP": [("SAVED LOOP", -8.9, -1.06, 8.49, 1.05)],
    "SLICER LOOP": [("SLICER LOOP", -8.95, -1.06, 9.22, 1.05)],
    "PITCH PLAY": [("PITCH PLAY", -8.0, -1.06, 7.88, 1.05)],
    "VINYL": [("VINYL", -3.92, -1.06, 3.85, 0.94)],
    "TEMPO RANGE": [("TEMPO RANGE", -10.22, -1.14, 9.9, 1.08)],
    "SAVE": [("SAVE", -3.45, -1.0, 3.44, 1.11)],
    "LOOP": [("LOOP", -3.7, -1.05, 3.74, 1.11)],
    "ON/OFF": [("ON/OFF", -5.43, -1.11, 5.23, 1.11)],
    "LOOP ACTIVE": [("LOOP ACTIVE", -9.15, -1.06, 8.97, 1.05)],
    "◄  LOOP SHIFT  ►": [
        ("◄", -12.5, -0.69, -10.82, 0.64),
        ("LOOP SHIFT", -8.04, -1.02, 8.18, 1.09),
        ("►", 10.74, -0.69, 12.41, 0.64),
    ],
    "◄ PARAMETER2 ►": [
        ("◄", -12.5, -0.73, -10.8, 0.68),
        ("PARAMETER2", -9.24, -1.06, 9.32, 1.05),
        ("►", 10.72, -0.73, 12.43, 0.72),
    ],
    "SLOT SELECT": [("SLOT", -3.69, -2.45, 3.37, -0.23), ("SELECT", -5.24, 0.21, 5.2, 2.44)],
    "RELOOP/ EXIT": [("RELOOP/", -5.46, -2.45, 5.43, -0.23), ("EXIT", -2.68, 0.32, 2.6, 2.32)],
    "KEY": [("KEY", -3.19, -1.03, 2.14, 0.97)],
    "BPM": [("BPM", -3.01, -1.03, 2.88, 0.97)],
    "SONG": [("SONG", -4.21, -1.14, 3.56, 0.97)],
    "ARTIST": [("ARTIST", -4.54, -1.03, 5.13, 1.08)],
    "VIEW": [("VIEW", -3.57, -1.13, 3.43, 0.87)],
    "AREA": [("AREA", -3.74, -1.13, 3.71, 0.87)],
}


def tag(q, cx, cy, w, h, dx=0.0, **k):
    """a grey field with dark letters: what the key does together with SHIFT. TAGS: every line of its letters from the middle of the field, read on the flat top render, mean of both decks"""
    P.print(
        "printed_box",
        [r2(cx - w / 2 + dx), r2(cy - h / 2), r2(cx + w / 2 + dx), r2(cy + h / 2)],
        "TOP",
        color=TAG,
        corner_r=0.2,
        note=f"grey field under the letters {q}: what the key does together with SHIFT",
        **k,
    )
    for word, x0, y0, x1, y1 in TAGS[q]:
        say(word, r2(cx + x0), r2(cy + y0), r2(cx + x1), r2(cy + y1), dx=dx, color="#1b1b1c", group="letters in the grey fields")


def line(pts, w, dx=0.0, color=WHITE, src="TOP", **k):
    q = [[r2(x + dx), r2(y)] for x, y in pts]
    P.print("printed_line", box_of(q, w), src, points=q, line_mm=w, color=color, **k)


def dots(pts, d, dx=0.0, color=WHITE, src="TOP", **k):
    q = [[r2(x + dx), r2(y)] for x, y in pts]
    P.print("printed_dots", box_of(q, d), src, points=q, dot_mm=d, color=color, **k)


def arc(cx, cy, r_out, w, a0, a1, color=WHITE, src="TOP", w1=None, **k):
    P.print(
        "printed_arc",
        ring(cx, cy, r_out),
        src,
        centre=[r2(cx), r2(cy)],
        r_outer=r_out,
        arcs=[dict(a0=a0, a1=a1, w0=w, w1=w1 if w1 is not None else w)],
        color=color,
        **k,
    )


def swell(cx, cy, table, color=WHITE, src="TOP", **k):
    """an arc that grows wider: table = [(angle, inner radius, outer radius), ...], printed as one short piece between two rows"""
    for (a, i0, o0), (b, i1, o1) in zip(table, table[1:]):
        w0, w1, mid = o0 - i0, o1 - i1, (i0 + o0 + i1 + o1) / 4
        arc(cx, cy, r2(mid + max(w0, w1) / 2), r2(w0), a, b, color, src, r2(w1), r_inner_outer=[[i0, o0], [i1, o1]], **k)


def scale(cx, cy, src="TOP", centre_mark=False, dots_deg=(-120, -90, -60, -30, 0, 30, 60, 90, 120), ends=True, **k):
    P.print(
        "printed_dots",
        ring(cx, cy, 10.3),
        src,
        centre=[r2(cx), r2(cy)],
        r_mm=9.8,
        dot_mm=1.0,
        angles_deg=[a for a in dots_deg if not (centre_mark and a == 0)],
        **(dict(end_dashes=dict(angles_deg=[-150, 150], r0=7.9, r1=10.0, w=0.55)) if ends else {}),
        color=WHITE,
        note="degrees from the rear edge, clockwise seen from above",
        **k,
    )
    if centre_mark:
        line([(cx, cy - 10.45), (cx, cy - 7.9)], 0.6)


def sign(what, x0, y0, x1, y1, src="TOP", **k):
    P.print(
        "printed_sign",
        [r2(x0), r2(y0), r2(x1), r2(y1)],
        src,
        what=what,
        note="the lines, dots and arcs of this sign are listed one by one after it",
        **k,
    )


def laptop(x0, y0, x1, y1, dx=0.0, color=WHITE, src="TOP", **k):
    P.print(
        "printed_icon",
        [r2(x0 + dx), y0, r2(x1 + dx), y1],
        src,
        icon="laptop: screen frame 0.35 mm wide on a foot that widens downwards",
        color=color,
        **k,
    )


def flag(pts, dx=0.0, color=WHITE, **k):
    q = [[r2(x + dx), r2(y)] for x, y in pts]
    P.print("printed_line", box_of(q), "TOP", points=q + [q[0]], line_mm=0.25, filled=True, color=color, **k)


JC = (116.11, 162.92)


def jp(r, a, dx):
    return (JC[0] + dx + polar(r, a)[0], JC[1] + polar(r, a)[1])


# lettering of the keys: boxes read on the flat top render, mean of both decks (they agree within 0.05); the drawing M7 has ON at the same place within 0.1. level = height above the top face
CAP, RL = r2(float(KH) + 0.02), "#fb6456"
KEYS = (
    ("ON", 54.45, 42.78, 59.23, 45.44, RL),
    ("ON", 93.57, 42.78, 98.34, 45.44, RL),
    ("ON", 132.67, 42.78, 137.45, 45.44, RL),
    ("CH1", 163.45, 42.78, 169.78, 45.38, "#f8493f"),
    ("CH2", 179.34, 42.78, 186.23, 45.33, "#f8493f"),
    ("HOT CUE", 60.67, 253.11, 75.57, 255.78, "#ffa08a"),
    ("ROLL", 95.78, 253.11, 104.57, 255.78, "#ffe282"),
    ("SLICER", 125.9, 253.11, 138.01, 255.78, "#ffa08a"),
    ("SAMPLER", 155.9, 253.11, 172.23, 255.78, "#dbfa00"),
    ("AUTO LOOP", 196.57, 253.17, 216.67, 255.78, RL),
    ("1/2X", 194.9, 272.89, 202.12, 275.44, "#fb443a"),
    ("2X", 212.45, 272.89, 216.57, 275.44, "#fb4c42"),
    ("IN", 197.01, 291.44, 200.01, 293.89, "#fb4c42"),
    ("OUT", 211.01, 291.33, 218.12, 294.0, "#f9473d"),
)
KEYS_MIX = (
    ("LOAD", 245.44, 16.33, 254.56, 18.89, "#ffdbb0"),
    ("LOAD", 286.44, 16.33, 295.56, 18.89, RL),
    ("LOAD", 368.44, 16.33, 377.56, 18.89, RL),
    ("LOAD", 409.44, 16.33, 418.56, 18.89, "#ffdbb0"),
    ("CUE", 246.11, 192.67, 253.11, 195.22, RL),
    ("CUE", 287.11, 192.67, 294.11, 195.22, RL),
    ("CUE", 369.11, 192.67, 376.11, 195.22, RL),
    ("CUE", 410.11, 192.67, 417.11, 195.22, RL),
    ("A", 322.56, 64.0, 325.22, 67.0, "#b3ff32"),
    ("B", 338.67, 64.0, 341.0, 67.0, "#b3ff32"),
    ("ECHO", 317.89, 161.89, 325.44, 164.0, "#14b4e8"),
    ("JET", 339.56, 161.89, 344.44, 164.0, "#14b4e8"),
    ("NOISE", 317.78, 176.89, 325.44, 179.0, "#17aae0"),
    ("FILTER", 338.22, 176.89, 345.89, 179.0, "#17aae0"),
    ("MASTER CUE", 320.67, 192.67, 343.0, 195.22, "#f85d50"),
)


def mark(what, glyph, cx, cy, shapes, color, level, **k):
    """a sign on a key: filled outlines measured from the middle of the key"""
    q = [[[r2(cx + x), r2(cy + y)] for x, y in S] for S in shapes]
    P.print(
        "printed_icon", box_of([p for S in q for p in S]), "TOP", icon=what, text=glyph, outlines=q, color=color, level=level, **k
    )


def disc(cx, cy, r, n=20):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def bar(x0, y0, x1, y1, w, n=8):
    """a thick stroke with round ends"""
    a = math.atan2(y1 - y0, x1 - x0)
    cap = lambda x, y, b: [
        (x + w / 2 * math.cos(b + math.pi * i / n), y + w / 2 * math.sin(b + math.pi * i / n)) for i in range(n + 1)
    ]
    return cap(x1, y1, a - math.pi / 2) + cap(x0, y0, a + math.pi / 2)


def bow(cx, cy, r0, r1, a0, a1, n=16):
    return [(cx + polar(r1, a0 + (a1 - a0) * i / n)[0], cy + polar(r1, a0 + (a1 - a0) * i / n)[1]) for i in range(n + 1)] + [
        (cx + polar(r0, a1 - (a1 - a0) * i / n)[0], cy + polar(r0, a1 - (a1 - a0) * i / n)[1]) for i in range(n + 1)
    ]


CENSOR_SIGN = [
    bow(0.02, 0.06, 1.12, 1.56, 226, 340),
    [(-0.48, -1.85), (0.68, -1.17), (-0.45, -0.55)],
    bar(-1.02, 1.02, 0.9, -0.8, 0.44),
] + [disc(x, y, 0.25) for x, y in ((1.19, -0.21), (1.07, 0.67), (0.43, 1.28), (-0.41, 1.30))]
PLAY_SIGN = [
    [(-5.22, -1.45), (-1.55, 0.02), (-5.22, 1.47)],
    [(-0.66, 1.47), (-0.27, 1.47), (0.89, -1.42), (0.50, -1.42)],
    [(2.01, -1.53), (3.18, -1.53), (3.18, 1.58), (2.01, 1.58)],
    [(3.98, -1.53), (5.12, -1.53), (5.12, 1.58), (3.98, 1.58)],
]
for q in KEYS_MIX:
    say(*q[:5], color=q[5], level=CAP, group="lettering of the keys")

for dx, fx, one in ((0.0, "FX1", 1), (DX, "FX2", 2)):
    for q in KEYS:
        say(*q[:5], dx=dx, color=q[5], level=CAP, group="lettering of the keys")
    say("SHIFT", 17.73, 205.51, 26.52, 207.89, dx=dx, color="#1c1c1d", level=CAP, group="lettering of the keys")
    say(
        str(one),
        *((20.89, 142.0, 22.56, 146.0) if one == 1 else (20.68, 141.89, 23.35, 145.89)),
        dx=dx,
        color="#ff6f5f",
        level=1.72,
        group="lettering of the keys",
    )
    say(
        str(one + 2),
        *((20.67, 180.0, 23.44, 184.0) if one == 1 else (20.46, 180.0, 23.24, 183.89)),
        dx=dx,
        color="#ffe7be",
        level=1.72,
        group="lettering of the keys",
    )
    say("SYNC", 20.95, 241.56, 30.23, 244.22, dx=dx, color="#ff0303", level=1.39, group="lettering of the keys")
    say("CUE", 21.34, 275.44, 29.56, 278.56, dx=dx, color="#ffd100", level=1.39, group="lettering of the keys")
    mark("PLAY/PAUSE: triangle, slanting line, two bars", "►/II", 25.55 + dx, 317.2, PLAY_SIGN, "#b7ff00", 1.39)
    mark(
        "CENSOR: three quarter circle that ends in an arrow head and goes on as four dots, a slanting line across it",
        "◔",
        22.15 + dx,
        66.39,
        CENSOR_SIGN,
        "#ff5448",
        CAP,
    )
    mark("KEY LOCK: thick dash with round ends", "—", 210.18 + dx, 66.39, [bar(-2.12, 0, 1.88, 0, 1.0)], "#f75347", CAP)
    mark("KEY UP: triangle", "▲", 22.15 + dx, 96.83, [[(-0.1, -0.88), (1.29, 0.95), (-1.48, 0.95)]], "#1a1411", KH)
    mark("KEY DOWN: triangle", "▼", 22.15 + dx, 116.83, [[(-1.48, -0.94), (1.29, -0.94), (-0.1, 0.98)]], "#1a1411", KH)
    mark("REC: round dot", "●", 198.61 + dx, 229.28, [disc(0, 0, 1.5, 32)], "#f57161", CAP)
    mark("START: triangle", "►", 214.6 + dx, 229.3, [[(-1.6, -1.21), (1.51, 0.03), (-1.6, 1.26)]], "#ffffff", CAP)
    mark("PARAMETER left: triangle", "◄", 198.61 + dx, 315.39, [[(-1.5, 0.05), (0.95, -0.97), (0.95, 1.07)]], "#f64f44", CAP)
    mark("PARAMETER right: triangle", "►", 214.63 + dx, 315.39, [[(1.37, 0.05), (-1.19, -0.97), (-1.19, 1.07)]], "#f64f44", CAP)
    W_ = lambda *a, **k: say(*a, dx=dx, **k)
    G_ = lambda *a, **k: say(*a, dx=dx, color=TAG, **k)
    T_ = lambda *a: tag(*a, dx=dx)
    L_ = lambda p, w, **k: line(p, w, dx=dx, **k)
    # effect row
    for q in (
        ("1", 56.56, 7.33, 57.67, 9.83),
        ("2", 95.67, 7.27, 97.34, 9.83),
        ("3", 134.73, 7.27, 136.45, 9.83),
        ("BEATS", 160.9, 7.28, 169.34, 9.89),
        ("CH ASSIGN", 165.79, 36.44, 184.06, 39.05),
    ):
        W_(*q)
    for x in (57.43, 96.55, 135.68):
        scale(x + dx, 21.58)
    scale(174.81 + dx, 21.65, dots_deg=tuple(range(0, 360, 30)), ends=False)
    T_("·TAP/−AUTO", 179.55, 8.64, 18.2, 3.05)
    [T_("FX SELECT", x, 50.72, 27.0, 3.0) for x in (57.42, 96.53, 135.68)]
    T_("CH3", 166.8, 50.77, 10.0, 3.05)
    T_("CH4", 182.8, 50.77, 10.0, 3.05)
    for x in (57.43, 96.55, 135.68):
        L_([(x, 31.12), (x, 39.1)], 0.5)
    for x in (77.01, 116.13, 155.25):
        L_([(x - 4.56, 44.17), (x + 4.56, 44.17)], 0.5)
    L_([(162.0, 54.72), (164.45, 54.72)], 0.55, color=TAG)
    G_("AUX", 165.57, 53.78, 171.01, 55.78)
    # CENSOR, KEY, DECK, SHIFT
    for q in (
        ("CENSOR", 14.79, 56.0, 29.06, 58.67),
        ("KEY", 18.73, 83.95, 25.4, 86.62),
        ("UP", 19.95, 89.28, 24.51, 91.78),
        ("DOWN", 16.9, 109.22, 27.28, 111.78),
        ("NEEDLE SEARCH", 45.79, 77.89, 74.01, 80.56),
    ):
        W_(*q)
    T_("REVERSE", 22.12, 75.7, 20.6, 3.0)
    T_("SYNC", 22.1, 103.8, 12.0, 3.55)
    T_("RESET", 22.1, 123.8, 12.0, 3.55)
    G_("DUAL", 5.57, 161.89, 11.12, 164.0)
    P.print(
        "halftone",
        [r2(12.3 + dx), 82.35, r2(31.5 + dx), 127.5],
        "TOP",
        color=WHITE,
        dot_mm=0.4,
        x_pitch=1.10,
        row_pitch=0.55,
        row_shift=0.55,
        alpha=0.55,
        note="field of fine white dots behind KEY UP and DOWN; free of dots round the words, keys and grey fields",
    )
    W_("DECK", 17.45, 161.67, 26.67, 164.22, level=0.02)
    arc(22.10 + dx, 162.93, 7.45, 0.4, 0, 360, what="circle round DECK", level=0.02)
    L_([(12.1, 143.95), (8.75, 143.95), (8.75, 160.5)], 0.35, color=TAG)
    L_([(8.75, 165.5), (8.75, 181.95), (12.1, 181.95)], 0.35, color=TAG)
    # skip label and jog arrows, on circles round the jog
    P.print(
        "printed_arc",
        ring(JC[0] + dx, JC[1], 81.85),
        "TOP",
        centre=[r2(JC[0] + dx), JC[1]],
        r_outer=81.85,
        arcs=[dict(a0=-50.5, a1=-29.5, w0=0.6, w1=0.6)],
        color=TAG,
        what="foot line of the SKIP label",
    )
    for a, b in ((-50.5, -53.8), (-29.5, -26.2)):
        flag([jp(81.25, a, dx), jp(82.6, a, dx), jp(81.3, b, dx)], color=TAG, what="half arrow head")
    P.print(
        "printed_arc",
        ring(JC[0] + dx, JC[1], 85.0),
        "TOP",
        centre=[r2(JC[0] + dx), JC[1]],
        r_outer=85.0,
        arcs=[dict(a0=-46.0, a1=-34.0, w0=3.3, w1=3.3)],
        color=TAG,
        what="grey field of the SKIP label",
        corners_deg_r=[[-47.0, 81.8], [-46.2, 84.5], [-45.4, 85.0], [-34.5, 85.0], [-33.7, 84.5], [-33.0, 81.8]],
    )
    P.print(
        "printed_arc_text",
        ring(JC[0] + dx, JC[1], 84.1),
        "TOP",
        text="SKIP",
        centre=[r2(JC[0] + dx), JC[1]],
        r_mm=82.0,
        from_deg=-42.8,
        to_deg=-37.8,
        size_mm=2.15,
        color="#1b1b1c",
    )
    L_([jp(83.05, -45.1, 0), jp(83.05, -43.4, 0)], 0.45, color="#1b1b1c")
    L_([jp(83.0, -37.3, 0), jp(83.0, -35.7, 0)], 0.45, color="#1b1b1c")
    L_([jp(81.9, -36.5, 0), jp(84.1, -36.5, 0)], 0.45, color="#1b1b1c")
    for a, b, c, d in ((140.1, 150.1, 150.1, 153.6), (210.1, 220.1, 210.1, 206.7)):
        arc(JC[0] + dx, JC[1], 82.0, 0.6, a, b, what="arrow along the jog")
        flag([jp(81.4, c, dx), jp(82.95, c, dx), jp(81.4, d, dx)], what="half arrow head")
    for q in (
        ("REV", 64.56, 239.44, 71.29, 242.0),
        ("FWD", 160.34, 239.56, 168.01, 242.11),
        ("QUANTIZE", 42.23, 219.22, 57.67, 221.67),
        ("PLAY/PAUSE", 14.57, 297.44, 36.62, 300.11),
        ("PAD MODE", 107.01, 246.44, 125.18, 249.11),
    ):
        W_(*q)
    L_([(66.9, 237.22), (69.18, 237.22)], 0.45)
    L_([(162.79, 237.22), (165.23, 237.22)], 0.45)
    L_([(164.01, 236.0), (164.01, 238.44)], 0.45)
    L_([(54.5, 247.8), (105.0, 247.8)], 0.5)
    L_([(127.1, 247.8), (177.6, 247.8)], 0.5)
    T_("SYNC OFF", 25.63, 256.43, 17.1, 3.33)
    for x, q in ((68.14, "CUE LOOP"), (100.13, "SAVED LOOP"), (132.12, "SLICER LOOP"), (164.07, "PITCH PLAY")):
        T_(q, x, 261.06, 27.0, 3.02)
    for x, q, a, b in (
        (57.84, "SAVED FLIP", 61.17, 76.73),
        (90.79, "EDIT GRID", 94.12, 107.45),
        (151.29, "VELOCITY SAMPLER", 154.57, 175.57),
    ):
        L_([(x, 265.05), (x + 2.4, 265.05)], 0.55, color=TAG)
        G_(q, a, 264.0, b, 266.11)
    # right column of the deck
    for q in (
        ("SLIP", 173.45, 84.56, 180.73, 87.22),
        ("KEY LOCK", 201.79, 56.05, 218.45, 58.67),
        ("TEMPO", 203.9, 92.33, 216.01, 95.0),
        ("0", 196.84, 148.67, 198.57, 151.22),
        ("FLIP", 206.79, 213.56, 213.73, 216.05),
        ("SLOT", 178.01, 219.22, 185.9, 221.67),
        ("START", 209.79, 219.22, 219.45, 221.67),
        ("LOOP", 201.9, 246.44, 211.12, 249.11),
        ("BEATS", 201.73, 266.78, 211.51, 269.11),
        ("PARAMETER1", 195.23, 307.78, 217.67, 310.33),
        ("◄", 194.9, 267.11, 196.9, 268.78),
        ("►", 216.23, 267.11, 218.23, 268.78),
    ):
        W_(*q)
    W_("REC", 195.57, 219.22, 201.62, 221.67, color="#d2100a")
    T_("VINYL", 186.93, 85.95, 10.2, 3.3)
    T_("TEMPO RANGE", 210.17, 75.7, 21.4, 3.0)
    L_([(195.12, 99.95), (197.67, 99.95)], 0.55)
    L_([(195.12, 199.95), (197.67, 199.95)], 0.5)
    L_([(196.4, 198.67), (196.4, 201.22)], 0.5)
    for i in range(21):
        y, w = 100.0 + 5 * i, 1.1 if i in (0, 20) else 0.95 if i == 10 else 0.5
        for a, b in ((200.23, 208.63), (211.63, 220.03)):
            L_([(a, y), (b, y)], w, group="tempo scale")
    sign("FLIP: arrow bent over a dot", 200.1 + dx, 212.95, 204.75 + dx, 216.5)
    arc(202.14 + dx, 214.95, 2.05, 0.62, -90, 90)
    L_([(200.4, 214.95), (200.4, 216.2)], 0.62)
    L_([(203.88, 214.95), (203.88, 215.6)], 0.62)
    flag([(203.1, 215.5), (204.72, 215.5), (203.92, 216.42)])
    dots([(202.1, 215.9)], 1.1, dx)
    L_([(189.05, 229.33), (191.63, 229.33)], 0.3, color=TAG)
    L_([(205.56, 229.33), (207.57, 229.33)], 0.3, color=TAG)
    P.print(
        "printed_frame",
        [r2(192.45 + dx), 224.0, r2(204.82 + dx), 234.8],
        "TOP",
        line_mm=0.55,
        corner_r=1.7,
        color="#c4100a",
        what="frame round REC",
    )
    P.print(
        "printed_frame",
        [r2(208.28 + dx), 224.0, r2(220.82 + dx), 234.8],
        "TOP",
        line_mm=0.55,
        corner_r=1.7,
        color=WHITE,
        what="frame round START",
    )
    T_("SAVE", 181.9, 238.78, 10.0, 3.05)
    T_("LOOP", 198.6, 238.78, 10.0, 3.05)
    T_("ON/OFF", 214.55, 238.78, 13.0, 3.05)
    P.print(
        "printed_frame",
        [r2(190.4 + dx), 247.8, r2(222.9 + dx), 305.8],
        "TOP",
        line_mm=0.42,
        corner_r=1.3,
        color="#c4100a",
        title="LOOP",
        gaps_top=[[r2(200.2 + dx), r2(212.7 + dx)]],
    )
    T_("LOOP ACTIVE", 206.6, 261.06, 27.0, 3.02)
    T_("◄  LOOP SHIFT  ►", 206.6, 280.8, 27.0, 3.02)
    T_("◄ PARAMETER2 ►", 206.58, 322.06, 27.0, 3.02)
    T_("SLOT SELECT", 198.58, 300.67, 12.0, 5.73)
    T_("RELOOP/ EXIT", 214.58, 300.67, 12.0, 5.73)
    L_([(192.12, 286.6), (194.56, 286.6)], 0.55, color=TAG)
    G_("4 BEAT", 195.39, 285.56, 204.45, 287.56)
    L_([(180.01, 315.45), (190.56, 315.45)], 0.45, color=TAG)
    # needle strip: bars and end marks
    [L_([(57.4 + 3.912 * i, 63.0), (57.4 + 3.912 * i, 66.7)], 0.44, level=-1.15, group="needle search strip") for i in range(31)]
    [flag([(x - 1.05, 67.6), (x + 1.05, 67.6), (x, 62.5)], dx, level=-1.15, group="needle search strip") for x in (52.72, 179.44)]
    # jog display
    c0 = [r2(JC[0] + dx), JC[1]]
    bars = [10 * i for i in range(36) if i not in (3, 4)]
    DA = lambda r0, r1, w, angles, color, what: P.print(
        "printed_dots",
        ring(*c0, r1),
        "TOP",
        level=14.75,
        centre=c0,
        r_mm=r1,
        dot_mm=0,
        angles_deg=[],
        end_dashes=dict(angles_deg=angles, r0=r0, r1=r1, w=w),
        color=color,
        what=what,
    )
    DA(15.85, 19.4, 1.94, bars, "#ffffff", "34 lit bars, inner block, every one 6.3 degrees wide")
    DA(19.67, 21.2, 1.0, [r2(a + s) for a in bars for s in (-1.75, 1.75)], "#ffffff", "pairs of blocks")
    DA(21.47, 23.25, 1.1, [r2(a + s) for a in bars for s in (-1.75, 1.75)], "#ffffff", "pairs of blocks")
    DA(11.7, 13.35, 0.52, [r2(90 * q + 10.5 + 3 * i) for q in range(4) for i in range(24)], "#ff0a06", "96 red bars")
    for ro, w, gap in ((10.6, 1.6, 1.0), (7.6, 1.1, 1.4)):
        P.print(
            "printed_arc",
            ring(*c0, ro),
            "TOP",
            level=14.75,
            centre=c0,
            r_outer=ro,
            arcs=[dict(a0=30 * i + gap, a1=30 * i + 30 - gap, w0=w, w1=w) for i in range(12)],
            color="#cfd0d2",
            what="silver ring of 12 pieces",
        )

# only on the left deck: lines to the sockets behind; only one badge and one partner mark on each deck
sign("power", 77.15, 3.55, 80.8, 7.65)
arc(79.0, 5.75, 1.87, 0.35, 28, 332)
line([(79.0, 3.55), (79.0, 5.8)], 0.4)
line([(82.78, 5.8), (89.1, 5.8)], 0.45)
line([(89.4, 3.78), (89.4, 6.0)], 0.85)
laptop(120.33, 4.33, 123.78, 6.89)
say("A", 124.44, 4.33, 126.78, 6.89)
line([(128.11, 5.62), (132.0, 5.62)], 0.5)
line([(132.35, 3.78), (132.35, 5.87)], 0.85)
laptop(149.33, 4.33, 152.78, 6.89)
say("B", 153.89, 4.33, 156.0, 6.89)
line([(157.11, 5.62), (161.0, 5.62)], 0.5)
line([(161.45, 3.78), (161.45, 5.87)], 0.85)
for q, xs, tx in (("FX1", (198.3, 201.3, 220.4), (205.89, 213.67)), ("FX2", (465.55, 462.5, 443.45), (448.89, 457.56))):
    line(
        [(xs[0], 44.17), (xs[1], 40.8), (xs[2], 40.8), (xs[2], 47.55), (xs[1], 47.55), (xs[0], 44.17)],
        0.42,
        color="#e0100a",
        what=f"arrow shaped frame round {q}",
    )
    say(q, tx[0], 42.38, tx[1], 45.89)
P.brand([15.5, 11.2, 28.9, 32.3], "TOP", "partner mark: word, white disc 13.5 mm wide and a second word")
P.brand([441.9, 8.2, 472.5, 15.8], "TOP", "partner logo")
P.brand([307.0, 278.5, 357.5, 286.0], "TOP", "maker logo")
P.brand([393.0, 327.3, 424.3, 333.3], "TOP", "model name")

# mixer
for c in (3, 1, 2, 4):
    x = CH[c]
    far = c > 2
    O = lambda q, a, y0, b, y1, **k: say(q, r2(x + a), y0, r2(x + b), y1, **k)
    dots([(x - 11.93, 11.5), (x - 10.53, 11.5)], 0.62)
    O("INST. DOUBLES", -8.9, 10.44, 11.66, 12.67)
    a, b = {3: (237.25, 263.35), 4: (400.4, 426.45)}.get(c, (x - 13.5, x + 13.5))
    P.print(
        "printed_box",
        [r2(a), 22.52, r2(b), 25.54],
        "TOP",
        text={3: "KEY", 1: "BPM", 2: "SONG", 4: "ARTIST"}[c],
        text_color="#7c7879",
        color="#dcdcdc",
        note=(
            "white field with grey letters; the plate screw stands where its outer end would be"
            if far
            else "white field with grey letters"
        ),
    )
    if far:
        O("LINE", -10.9, 27.11, -5.2, 29.11)
        O(f"MIC {1 if c == 3 else 2}", 4.99, 27.0, 12.1, 29.16)
        O("USB A", -13.46, 30.56, -5.2, 32.67)
        O("USB B", 4.99, 30.56, 13.32, 32.67)
        dots([(x + d, 31.62) for d in (-3.03, -1.03, 0.97, 2.87)], 1.05)
        line([(x - 4.1, 28.1), (x - 1.3, 28.1), (x - 1.0, 28.4), (x - 1.0, 30.4)], 0.42)
        line([(x + 4.1, 28.1), (x + 1.25, 28.1), (x + 0.95, 28.4), (x + 0.95, 30.4)], 0.42)
        sign("sun: hold the key to reach this", x - 11.35, 186.22, x - 8.24, 189.44)
        dots([(x - 9.85, 187.85)], 1.7)
        P.print(
            "printed_dots",
            ring(x - 9.85, 187.85, 1.65),
            "TOP",
            centre=[r2(x - 9.85), 187.85],
            r_mm=1.6,
            dot_mm=0,
            angles_deg=[],
            end_dashes=dict(angles_deg=list(range(0, 360, 45)), r0=1.15, r1=1.65, w=0.35),
            color=WHITE,
            what="eight rays",
        )
        O("MIC REVERB", -7.18, 186.78, 9.37, 188.89)
    else:
        O("PHONO/LINE", -8.78, 27.44, 8.67, 29.56)
        O("USB A", -12.45, 30.56, -4.22, 32.67)
        O("USB B", 4.11, 30.56, 12.33, 32.67)
        dots([(x + d, 31.62) for d in (-2.05, -0.05, 1.95)], 1.05)
    for y, q, y0, y1 in (
        (59.88, "TRIM", 45.89, 48.4),
        (87.87, "HI", 73.67, 76.22),
        (115.86, "MID", 101.67, 104.22),
        (143.86, "LOW", 129.78, 132.44),
    ):
        w = dict(TRIM=(-4.18, 4.12), HI=(-1.57, 1.43), MID=(-3.12, 3.0), LOW=(-3.82, 3.66))[q]
        O(q, w[0], y0, w[1], y1)
        scale(x, y, centre_mark=q != "TRIM")
        lo, hi = ("-∞", "+9") if q == "TRIM" else ("−26", "+6")
        u0, u1 = (69.44, 71.56) if q == "TRIM" else (r2(y + 10.14), r2(y + 12.25))
        O(lo, -9.73 if q == "TRIM" else -10.88, u0, -4.7 if q == "TRIM" else -5.67, u1)
        O(hi, 4.78 if q == "TRIM" else 5.33, u0, 8.67 if q == "TRIM" else 9.2, u1)
    P.print(
        "halftone",
        dict(
            zip(
                (3, 1, 2, 4),
                (
                    [231.3, 157.45, 269.5, 183.85],
                    [271.5, 157.45, 310.4, 183.85],
                    [353.5, 157.45, 392.4, 183.85],
                    [394.6, 157.45, 432.4, 183.85],
                ),
            )
        )[c],
        "TOP",
        color=WHITE,
        dot_mm=0.4,
        x_pitch=1.10,
        row_pitch=0.55,
        row_shift=0.55,
        alpha=0.8,
        note="field of fine white dots, 49 rows; every second row shifted by half a pitch",
    )
    SW = [(2, 8.25, 8.95), (30, 8.27, 8.95), (60, 8.38, 9.2), (90, 8.63, 9.75), (120, 8.83, 10.28), (149.5, 9.0, 10.55)]
    swell(x, 171.2, SW, what="COLOR scale, right half")
    swell(x, 171.2, [(-a, i, o) for a, i, o in reversed(SW)], what="COLOR scale, left half")
    O("LOW", -13.95, 179.35, -7.75, 181.7)
    O("HI", 8.05, 179.35, 10.5, 181.7)
    O(str(c), {3: -1.34, 1: -1.12, 2: -1.44, 4: -1.57}[c], 206.0, {3: 1.32, 1: 0.54, 2: 1.23, 4: 1.21}[c], 210.0)
    [
        P.print(
            "printed_box",
            [r2(x + a), 207.0, r2(x + b), 209.0],
            "TOP",
            text="",
            corner_r=0.4,
            color=WHITE,
            what="bar beside the channel figure",
        )
        for a, b in ((-12.9, -3.75), (3.8, 12.95))
    ]
    for i in range(11):
        [
            line(
                [(x + a, 217.45 + 4.5 * i), (x + b, 217.45 + 4.5 * i)], 1.1 if i in (0, 10) else 0.55, group="channel fader scale"
            )
            for a, b in ((-12.9, -1.55), (1.5, 12.95))
        ]
    line([(x - 6.65, 295.67), (x - 6.65, 294.95), (x - 6.3, 294.75), (x - 3.3, 294.75)], 0.42)
    line([(x + 6.65, 295.67), (x + 6.65, 294.95), (x + 6.3, 294.75), (x + 3.2, 294.75)], 0.42)
    dots([(x + d, 294.75) for d in (-2.0, 0, 2.0)], 1.05)
    O("A", -7.33, 297.22, -5.56, 299.22)
    O("THRU", -3.83, 297.22, 3.6, 299.33)
    O("B", 5.72, 297.22, 7.4, 299.33)
for xx in (270.33, 393.33):
    [
        say(
            str(10 - i),
            r2(xx - (1.5 if i == 0 else 0.72)),
            r2(216.45 + 4.5 * i),
            r2(xx + (1.27 if i == 0 else 0.7)),
            r2(218.56 + 4.5 * i),
            group="channel fader figures",
        )
        for i in range(11)
    ]
for x, y0, y1 in (
    (270.4, 12.7, 214.0),
    (270.4, 266.0, 299.3),
    (393.4, 12.7, 214.0),
    (393.4, 266.0, 299.3),
    (311.4, 8.5, 266.0),
    (352.4, 8.5, 266.0),
):
    line([(x, y0), (x, y1)], 0.55, what="line between two channels")
for r, n in (
    ([313.0, 8.5, 350.6, 71.5], "round the browse keys"),
    ([312.5, 157.45, 351.4, 183.85], "round the SOUND COLOR FX keys"),
):
    P.print(
        "halftone",
        r,
        "TOP",
        color=WHITE,
        dot_mm=0.4,
        x_pitch=1.10,
        row_pitch=0.55,
        row_shift=0.55,
        alpha=0.8,
        note="field of fine white dots " + n,
    )
for q in (
    ("BACK", 317.22, 35.44, 326.33, 37.89),
    ("LOAD PREPARE", 330.78, 35.44, 350.44, 37.89),
    ("LIBRARY", 326.22, 56.89, 343.44, 59.78),
    ("MASTER LEVEL", 319.44, 73.67, 345.0, 76.22),
    ("-∞", 322.11, 97.44, 327.22, 99.56),
    ("0", 337.78, 97.44, 339.11, 99.56),
    ("15", 330.44, 110.78, 333.22, 112.89),
    ("9", 331.11, 117.78, 332.56, 119.89),
    ("0", 331.11, 124.78, 332.56, 126.89),
    ("−15", 329.33, 131.78, 333.89, 133.89),
    ("−30", 329.22, 138.78, 334.11, 140.89),
    ("L", 324.33, 147.22, 325.67, 149.33),
    ("dB", 330.0, 147.22, 333.44, 149.33),
    ("R", 338.22, 147.22, 339.78, 149.28),
    ("SOUND COLOR FX", 316.56, 169.11, 347.22, 171.78),
    ("BOOTH MONITOR", 317.67, 203.78, 347.11, 206.44),
    ("LEVEL", 326.78, 207.89, 337.22, 210.33),
    ("-∞", 322.22, 232.56, 327.22, 234.67),
    ("0", 337.78, 232.56, 339.11, 234.67),
    ("SAMPLER VOLUME", 315.89, 242.22, 347.78, 244.89),
    ("-∞", 322.22, 267.05, 327.22, 269.11),
    ("0", 337.78, 267.05, 339.11, 269.11),
    ("CROSS FADER ASSIGN", 313.11, 296.89, 351.11, 299.44),
    ("A", 291.22, 318.44, 294.89, 322.44),
    ("B", 369.33, 318.44, 372.56, 322.44),
    ("PERFORMANCE", 241.78, 326.78, 268.0, 329.33),
    ("DJ CONTROLLER", 241.78, 330.89, 270.33, 333.56),
):
    say(*q)
laptop(320.55, 56.89, 324.75, 59.9)
[
    P.print(
        "printed_box",
        [r2(x - 7.65), 48.3, r2(x + 7.65), 51.3],
        "TOP",
        text=q,
        text_color="#5c5859",
        color="#dcdcdc",
        note="white field with grey letters",
    )
    for x, q in ((321.9, "VIEW"), (341.85, "AREA"))
]
scale(331.9, 87.87, dots_deg=(-120, -90, -60, -30, 0, 30))
arc(331.9, 87.87, 10.0, 0.78, 57.5, 121, what="bracket of the recommended range")
P.print(
    "printed_dots",
    ring(331.9, 87.87, 10.7),
    "TOP",
    centre=[331.9, 87.87],
    r_mm=10.7,
    dot_mm=0,
    angles_deg=[],
    end_dashes=dict(angles_deg=[58.5, 90, 119.5], r0=9.9, r1=10.7, w=0.5),
    color=WHITE,
    what="three ticks of the bracket",
)
scale(331.9, 222.94)
scale(331.9, 257.44)
line([(288.5, 318.5), (287.1, 320.44), (288.5, 322.4)], 0.75, what="sign < beside A")
line([(374.95, 318.5), (376.35, 320.44), (374.95, 322.4)], 0.75, what="sign > beside B")
for i in range(11):
    [
        line([(310.4 + 4.3 * i, a), (310.4 + 4.3 * i, b)], 1.1 if i in (0, 5, 10) else 0.6, group="crossfader scale")
        for a, b in ((307.5, 318.9), (322.0, 333.4))
    ]

# ---- printing on the front and rear wall (x, z) -------------------------------------------------------------------------------------------
FG = "#b9b9ba"
fs = lambda q, a, z0, b, z1: say(q, a, z0, b, z1, color=FG, src="FRONT", face="front")
fl = lambda p, w, **k: line(p, w, color=FG, src="FRONT", face="front", **k)
fd = lambda p, d, **k: dots(p, d, color=FG, src="FRONT", face="front", **k)
for q in (
    ("HEADPHONES", 186.22, 21.59, 209.78, 24.15),
    ("LEVEL", 224.67, 37.15, 235.11, 39.71),
    ("-∞", 215.22, 9.59, 220.22, 11.59),
    ("0", 239.11, 9.59, 240.56, 11.71),
    ("MIXING", 264.33, 37.15, 276.44, 39.71),
    ("CUE", 256.56, 9.48, 262.11, 11.71),
    ("MASTER", 278.56, 9.48, 289.78, 11.71),
    ("CROSS FADER CURVE", 313.56, 37.15, 350.56, 39.71),
    ("MIC3", 388.33, 36.71, 398.67, 39.71),
    ("BALANCED", 386.22, 31.93, 400.89, 34.04),
    ("LEVEL", 429.67, 37.15, 439.78, 39.71),
    ("-∞", 421.44, 9.59, 426.44, 11.59),
    ("0", 442.67, 9.59, 444.0, 11.59),
    ("OFF", 468.56, 31.37, 473.78, 33.48),
    ("ON", 478.22, 31.37, 482.11, 33.48),
):
    fs(*q)
for a, b in ((156.22, 165.33), (181.33, 184.78), (211.22, 214.78), (245.0, 256.89), (401.22, 421.33), (447.67, 464.89)):
    fl([(a, 22.82), (b, 22.82)], 0.45)
swell(
    229.42,
    22.89,
    [
        (212 - 360, 12.2, 12.6),
        (240 - 360, 12.2, 12.7),
        (270 - 360, 12.25, 12.85),
        (300 - 360, 12.25, 13.0),
        (330 - 360, 12.3, 13.1),
        (0, 12.35, 13.25),
        (30, 12.4, 13.3),
        (60, 12.5, 13.5),
        (90, 12.55, 13.7),
        (120, 12.45, 13.75),
        (149, 12.4, 13.85),
    ],
    color=FG,
    src="FRONT",
    face="front",
    what="LEVEL scale, grows wider clockwise",
)


def ticks(cx, cz, angles, r0, r1):
    P.print(
        "printed_dots",
        ring(cx, cz, r1),
        "FRONT",
        face="front",
        centre=[cx, cz],
        r_mm=r1,
        dot_mm=0,
        angles_deg=[],
        end_dashes=dict(angles_deg=angles, r0=r0, r1=r1, w=0.45),
        color=FG,
        what="tick lines, degrees clockwise from the top",
    )


ticks(229.42, 22.89, [210.5], 11.7, 13.8)
ticks(270.40, 22.95, [150, 210], 11.7, 13.8)
ticks(270.40, 22.95, [0], 11.6, 13.0)
ticks(434.44, 22.95, [150, 210], 11.7, 13.8)
sign("headphones", 158.67, 29.59, 162.89, 34.48, src="FRONT", face="front")
arc(160.75, 32.6, 2.1, 0.45, -100, 100, color=FG, src="FRONT", face="front")
fl([(158.87, 32.2), (159.1, 31.4)], 0.45)
fl([(162.63, 32.2), (162.4, 31.4)], 0.45)
fl([(159.25, 30.95), (159.6, 29.75)], 0.8)
fl([(162.25, 30.95), (161.9, 29.75)], 0.8)
sign("three crossfader curves: steep, medium, slow", 323.89, 32.04, 340.11, 34.15, src="FRONT", face="front")
fl([(323.9, 33.95), (327.25, 33.95)], 0.27)
fl([(325.15, 33.9), (324.0, 32.1)], 0.27)
fl([(326.05, 33.9), (327.2, 32.1)], 0.27)
CV = [(-1.62, 33.95), (-0.8, 33.85), (0, 33.45), (0.8, 32.8), (1.62, 32.05)]
XV = [(-1.62, 33.95), (-1.05, 33.88), (0, 33.1), (1.55, 32.05)]
for cx, v in ((332.05, CV), (338.55, XV)):
    fl([(cx + a, z) for a, z in v], 0.27)
    fl([(cx - a, z) for a, z in v], 0.27)
fl([(325.52, 30.82), (325.52, 30.2), (325.8, 29.95), (328.85, 29.95)], 0.35)
fl([(338.58, 30.82), (338.58, 30.2), (338.3, 29.95), (335.35, 29.95)], 0.35)
fd([(330.05, 29.98), (332.06, 29.98), (334.06, 29.98)], 1.0)
fd([(474.5, 29.98), (476.5, 29.98)], 1.0)
P.brand([44.0, 18.2, 109.0, 33.8], "FRONT", "partner logo", "front")
P.brand([511.5, 15.6, 631.5, 33.0], "FRONT", "maker logo", "front")

rs = lambda q, a, z0, b, z1, color=WHITE: say(q, a, z0, b, z1, color=color, src="REAR", face="rear")
rl = lambda p, w, **k: line(p, w, src="REAR", face="rear", **k)
rc = lambda x, z, r, w, a0=0, a1=360: arc(x, z, r, w, a0, a1, src="REAR", face="rear")
DARK = "#151516"
for x0, x1 in (
    (120.35, 173.84),
    (194.81, 270.45),
    (270.55, 324.79),
    (339.29, 393.45),
    (393.55, 469.28),
    (475.92, 513.75),
    (513.85, 549.95),
    (550.05, 635.25),
):
    P.print(
        "printed_box",
        [x0, 36.95, x1, 42.0],
        "REAR",
        face="rear",
        text="",
        corner_r=1.9,
        color="#efefef",
        note="white head of the field; only its upper corners are round",
    )
for x0, x1, low in (
    (120.35, 173.84, None),
    (194.81, 324.79, None),
    (339.29, 469.28, None),
    (475.92, 635.25, [[475.92, 571.6], [582.4, 608.0], [619.0, 635.25]]),
):
    P.print(
        "printed_frame",
        [x0 + 0.25, 9.7, x1 - 0.25, 38.0],
        "REAR",
        face="rear",
        line_mm=0.5,
        corner_r=0,
        color="#efefef",
        **(dict(lower_pieces=[[a, b] for a, b in low], note="the lower line stops at the two XLR rings") if low else {}),
    )
for x in (270.5, 393.5, 513.8, 550.0):
    rl([(x, 9.5), (x, 37.5)], 0.5, what="line between two fields")
for q in (
    ("USB", 141.11, 38.04, 148.22, 40.71),
    ("CH3", 228.56, 37.82, 236.78, 40.93),
    ("CH1", 293.89, 37.82, 301.56, 40.93),
    ("CH2", 362.33, 37.82, 370.67, 40.93),
    ("CH4", 427.22, 37.82, 435.33, 40.93),
    ("BOOTH", 489.11, 38.04, 500.89, 40.71),
    ("MASTER 2", 523.56, 38.04, 540.44, 40.71),
    ("MASTER 1", 587.33, 38.04, 603.22, 40.71),
):
    rs(*q, color=DARK)
laptop(149.22, 38.15, 152.44, 40.59, color=DARK, src="REAR", face="rear")
for q in (
    ("A", 130.89, 31.59, 134.22, 35.15),
    ("B", 160.11, 31.59, 163.0, 35.04),
    ("STANDBY", 80.22, 38.04, 93.11, 40.26),
    ("ON", 89.33, 33.15, 93.22, 35.26),
    ("DC IN", 55.56, 37.59, 64.56, 40.26),
    ("5V", 58.0, 31.93, 62.11, 34.48),
    ("MIC1", 228.89, 32.04, 236.56, 34.71),
    ("LINE", 246.44, 32.04, 253.56, 34.48),
    ("BALANCED", 209.56, 10.82, 224.44, 12.93),
    ("LINE / PHONO", 279.56, 32.04, 302.56, 34.59),
    ("LINE / PHONO", 361.44, 32.04, 384.56, 34.59),
    ("LINE", 315.0, 21.82, 320.33, 23.82),
    ("PHONO", 305.67, 21.71, 313.11, 23.82),
    ("LINE", 351.44, 21.82, 356.89, 23.82),
    ("PHONO", 342.22, 21.71, 349.56, 23.82),
    ("SIGNAL", 326.89, 28.26, 336.89, 30.37),
    ("GND", 329.0, 25.26, 334.89, 27.37),
    ("MIC2", 427.11, 32.04, 435.22, 34.59),
    ("BALANCED", 426.89, 27.71, 438.0, 29.82),
    ("LINE", 410.44, 32.04, 417.67, 34.48),
    ("BALANCED", 487.33, 32.04, 502.33, 34.15),
    ("1 GND", 552.11, 33.48, 558.78, 35.48),
    ("3 COLD", 559.44, 28.48, 568.11, 30.48),
    ("2 HOT", 551.89, 23.59, 558.78, 25.48),
):
    rs(*q)
for x, q, z in (
    (256.94, "R", 28.82),
    (242.89, "L", 28.77),
    (297.94, "R", 28.82),
    (283.89, "L", 28.82),
    (379.94, "R", 28.82),
    (365.89, "L", 28.82),
    (420.94, "R", 28.82),
    (406.89, "L", 28.77),
    (504.61, "R", 28.82),
    (485.45, "L", 28.82),
    (538.94, "R", 28.82),
    (524.83, "L", 28.82),
    (613.27, "R", 32.48),
    (577.22, "L", 32.43),
):
    rs(q, r2(x - (0.83 if q == "R" else 0.67)), r2(z - 1), r2(x + (0.83 if q == "R" else 0.67)), r2(z + 1))
for x in (313.83, 350.28):
    dots([(x - 1.0, 20.76), (x + 1.0, 20.76)], 1.0, src="REAR", face="rear")
sign("button out", 94.56, 38.15, 99.0, 40.15, src="REAR", face="rear")
rl([(94.6, 38.32), (99.0, 38.32)], 0.35)
P.print("printed_box", [95.65, 38.45, 97.9, 40.15], "REAR", face="rear", text="", color=WHITE, what="button out")
sign("button in", 94.56, 33.15, 99.0, 34.3, src="REAR", face="rear")
rl([(94.6, 33.32), (99.0, 33.32)], 0.35)
P.print("printed_box", [95.65, 33.45, 97.9, 34.3], "REAR", face="rear", text="", color=WHITE, what="button in")
sign("polarity: middle is plus", 53.0, 26.15, 67.11, 29.82, src="REAR", face="rear")
rc(65.3, 28.05, 1.85, 0.35)
rl([(64.25, 28.05), (66.3, 28.05)], 0.35)
rl([(63.5, 28.05), (61.65, 28.05)], 0.35)
rc(59.8, 28.05, 1.85, 0.35, -45, 225)
dots([(59.8, 28.05)], 1.45, src="REAR", face="rear")
rl([(59.2, 28.05), (56.6, 28.05)], 0.35)
rc(54.8, 28.05, 1.85, 0.35)
rl([(53.8, 28.05), (55.8, 28.05)], 0.35)
rl([(54.8, 27.05), (54.8, 29.05)], 0.35)
sign("frame ground", 330.33, 9.37, 334.0, 13.71, src="REAR", face="rear")
rl([(332.0, 13.7), (332.0, 10.4)], 0.3)
rl([(333.55, 10.4), (330.4, 10.4)], 0.3)
[rl([(x, 10.4), (x + 0.47, 9.4)], 0.3) for x in (333.48, 332.0, 330.47)]
sign("pins of the XLR socket", 552.2, 25.9, 559.0, 33.1, src="REAR", face="rear")
rc(555.4, 29.5, 3.2, 0.3)
[rc(x, z, 0.72, 0.27) for x, z in ((555.4, 31.3), (557.2, 29.5), (555.4, 27.7))]
rl([(555.4, 33.1), (555.4, 32.0)], 0.27)
rl([(559.0, 29.5), (557.9, 29.5)], 0.27)
rl([(555.4, 25.9), (555.4, 27.0)], 0.27)
P.brand([182.33, 12.26, 185.78, 17.26], "REAR", "padlock sign of the lock maker", "rear")
P.brand([120.5, 27.3, 220.5, 42.2], "LEFT", "maker lettering", "left")
P.brand([120.5, 27.3, 220.5, 42.2], "HERO", "maker lettering", "right")


# ---- spare parts: pictures of single pieces (instrumentalparts.com) -----------------------------------------------------------------------
def spare(parts, number, key, shows, of=None):
    q = next(r for r in P.saved if "bigcommerce" in r["file"] and key in r["file"])
    P.spare(parts, number, q["url"], q["page"], shows, of)


for a in (
    ("knob", "100-S1-3006", "fx-rotate-knob-3", "tall knob with white line"),
    ("param_knob", "100-S1-3007", "100-S1-3007", "tall knob without a line"),
    ("knob_level", "100-S1-3008", "100-S1-3008", "short knob with white line"),
    ("browse_knob", "100-S1-3010", "browser-rotate-knob-2", "browse knob with its spun top"),
    ("tempo_cap", "100-S1-3005", "speed-push-button-3", "cap of the tempo slider"),
    ("fader_cap", "100-SXMK2-3157", "100-SXMK2-3157", "cap of the channel faders and the crossfader"),
    (["curve_switch", "mic_switch"], "100-S1-3004", "button-33", "slide knob of the front switches"),
    ("key_back", "100-S1-2992S", "100-S1-2992S", "both keys on one frame"),
    ("key_fx", "100-S1-2993", "100-S1-2993-HA", "ON keys, unlit: milky plastic with a printed top"),
    ("key_chcue", "100-S1B-2993", "button-cue-15", "CUE key, unlit"),
    ("key_load", "100-S1D-2993", "100-S1D-2993", "LOAD key, unlit"),
    ("key_autoloop", "100-S1E-2993", "auto-loop-button-3", "AUTO LOOP key, unlit"),
    ("key_flip", "100-SX2-3159", "100-SX2-3159", "square keys on one frame"),
    ("key_censor", "100-S1B-2989", "censor-button-3", "KEY LOCK key, unlit"),
    ("meter_lens_master", "100-SXMK2-3155", "100-SXMK2-3155", "clear lens of the master meter"),
    ("ground_terminal", "200-S1-665", "200-S1-665", "terminal on its own"),
    ("screw_top", "602-HP1010K-182", "screw-55", "black countersunk screw"),
    ("screw_bottom", "602-PTP3012-571", "602-PTP3012-571", "long black screw"),
    ("pad", "704-S1MK2-A962", "pad-sensor-fsr", "touch sensor sheet under the eight pads"),
    (
        ["jog_rim", "jog_plate"],
        "703-S1-1383-HA",
        "703-S1-1383-HA__",
        "whole wheel from above: rim, scoops, spun plate, open middle",
    ),
    ("jog_rim", "703-S1-1383-HA", "703-S1-1383-HA_2", "whole wheel from below"),
):
    spare(*a)
for a in (
    ("key_play", "100-S1-2995", "play-sync-button-3", "the same frame with SYNC, CUE and PLAY/PAUSE"),
    ("usb_b", "420-S1-377", "pioneer-usb-port-jack-connector", "orange USB socket"),
    ("dc_jack", "420-CDMIX1-078", "jack-dc-jk1", "DC socket"),
    ("jack_35", "420-HDJ7100-063", "420-HDJ7100-063", "3.5 mm socket"),
    ("jack_booth", "420-CDMIX1-086", "420-CDMIX1-086", "6.35 mm socket of the booth output"),
    ("input_knob", "403-S1-420", "pioneer-switch-ddj-sx", "slide switch under the input selector"),
):
    spare(*a, of="DDJ-SX family")

P.materials = [
    dict(
        part="deck plates",
        material="thin metal sheet (est)",
        finish="black, brushed from left to right, satin",
        color="#141415",
        src="TOP",
    ),
    dict(
        part="mixer plate",
        material="thin metal sheet (est)",
        finish="warm dark grey with a fine sandy grain",
        color="#2b2827",
        src="TOP",
    ),
    dict(part="case", material="ABS (est)", finish="fine grained matt black", color="#202021", src="LEFT"),
    dict(
        part="jog wheel",
        material="plastic with silver paint, spun aluminium plate on top",
        finish="satin rim, plate with circular hairlines",
        color="#9d9d9e",
        src="TOP",
    ),
    dict(part="front wall panel", material="smooth plastic", finish="semi-gloss dark grey", color="#414142", src="FRONT"),
]
P.gaps = [
    "Underside: two photos of real units (768 and 960 px) show everything on it; the address lines and the bar code are too small to read letter by letter, and how deep the screw heads sit is not visible.",
    "No straight-on picture of the right end: a photo of a real unit and the three-quarter render show the same lettering, slope and grip as on the left end, so it is taken as its mirror.",
    "No picture of the opened unit was found; the two exploded views of the service manual show every inside piece.",
    "The manual drawing of page 9 puts the channel 4 level window at x 429.5; the picture shows it at 398.3, in line with the other three. The picture is used.",
    "The manual drawing of page 7 is up to 0.9 mm off on the pad and mode key columns; places come from the straight top render.",
    "The published depth of 354.4 mm (354 in some shops, 353.4 on others) holds the cord hook and the front knobs; the case alone is 340.1 mm deep.",
    "Depths of wells, rings and of the needle trough are read on the three-quarter render (+-0.5 mm); no picture shows them in section.",
]
P.brief = dict(
    summary="Four-deck, four-channel controller: two black brushed-metal decks with large silver jog wheels and a warm dark grey mixer between them, red lit keys, eight coloured pads on each side.",
    start_from="No finished sister unit yet: this is the first of the SX family. DDJ-SX2 and DDJ-SX share the case shape, the jog wheel (703-S1-1383-HA fits SX2 and SX3), all knobs, the caps and most keys; DDJ-RX shares the case and the caps.",
    new_shapes=[
        "Jog wheel 148.5 mm wide with 23 finger scoops cut into a side wall that leans in by 33 degrees, spun metal plate, smoked centre window with 36 light bars, bright silver ring round it.",
        "Case with both lower ends cut away at 32.5 degrees, end walls that lean in, a black step and a sunk panel on the front and rear wall, hand grips in both ends.",
        "Three separate thin top plates with two ribs of the case between them; 47 countersunk screws show.",
        "Keys in black wells: CENSOR, KEY LOCK, SHIFT; round keys in dished rings; double keys that share one opening with a sloping floor between them.",
        "CUE, PLAY/PAUSE and SYNC with a spun face, polished bevel and letters that light.",
        "Fields of fine white halftone dots round the browse keys, the KEY keys and the COLOR row.",
        "Tall and short knobs with 12 round flutes and a raised white line; COLOR knobs with a spun metal top.",
    ],
)
P.play = [
    "LOAD puts the chosen track on that deck; pressed twice it copies the track that plays on the other side.",
    "FX 1 to 3 with the ON keys and level knobs: effects of Serato DJ; BEATS sets their time; CH ASSIGN sends a channel to FX1 or FX2.",
    "CENSOR plays backwards while held; KEY LOCK keeps the pitch when the tempo changes; KEY UP and DOWN shift the key.",
    "NEEDLE SEARCH: touch the strip to jump inside the track.",
    "DECK 1/3 and 2/4 switch the side between two decks.",
    "Jog wheel: the metal top scratches or stops, the rim bends the tempo; the centre display shows the position.",
    "SLIP lets the track run on silently; QUANTIZE snaps to the beat; FLIP records and replays cue point sequences.",
    "SYNC, CUE and PLAY/PAUSE: transport. TEMPO slider: speed.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; PARAMETER keys change their setting.",
    "AUTO LOOP, 1/2X, 2X, IN, OUT: loops.",
    "Per channel: input selector, TRIM, HI, MID, LOW, COLOR, headphones CUE, fader, crossfader assign.",
    "ECHO, JET, NOISE, FILTER choose the effect of the COLOR knobs.",
    "MASTER LEVEL, BOOTH MONITOR LEVEL, SAMPLER VOLUME; headphones level and mix, crossfader curve and MIC3 sit on the front wall.",
]
RAW = P.raw
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note=FLAT_NOTE)
for k, f in CAMERAS:
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
