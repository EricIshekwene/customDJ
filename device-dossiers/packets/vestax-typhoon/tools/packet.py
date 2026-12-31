"""Vestax Typhoon packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

x right, y toward the player, origin = rear-left corner of the red frame seen from above. z counts from the desk. Heights h count from
the printed surface of the black plate, which lies H above the desk; the red frame stands a little above it.
Plan places come from work/layout.json (tools/layout_readings.py); heights from the rear picture and the solved three-quarter picture.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-typhoon"
P = Packet(ID, raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID), kit=KIT)
TEST = os.environ.get("POSE") == "angle"  # only for the overlay test: faders and jogs as they stand on the three-quarter picture

# ---- sources ---------------------------------------------------------------------------------------------------------------
P.source(
    "FLAT",
    "sera_vestex-typhoon-top-down-flat-xl.jpg",
    title="Serato hardware page, straight-on top view, 1800 px",
    tag="photo",
    tol=0.2,
)
P.source("ANGLE", "sera_vestex-typhoon-top-down-angle-xl.jpg", title="Serato hardware page, three-quarter view, lit, 1800 px")
P.source("REAR", "sera_vestex-typhoon-reverse-xl.jpg", title="Serato hardware page, straight rear view, 1800 px")
P.source("HERO", "sera_vestex-typhoon-hero-shot-xl.jpg", title="Serato hardware page, the straight-on picture on a dark ground")
P.source("SERATO", url="https://serato.com/dj/hardware/vestax-typhoon", title="Serato hardware page of the Typhoon", kind="page")
P.source(
    "SPINSPEC",
    url="https://openers.jp/en/design/design_digital/7942",
    title="openers.jp, November 2009: Vestax Spin, 354 (W) x 240 (D) x 35 (H) mm without protrusions, 45 mm with them, 1.5 kg",
    kind="page",
)
P.source(
    "BAX",
    url="https://www.bax-shop.co.uk/products-out-of-stock/vestax-typhoon-midi-controller",
    title="Bax Music product page of the Typhoon: 356 x 241 x 38 mm, 1.5 kg, USB 5 V 500 mA (read from the search text, the page is closed from here)",
    kind="page",
)
P.source(
    "BAG",
    url="https://www.sonovente.com/zomo-flightbag-typhoon-p107066.html",
    title="Zomo flight bag made for the Typhoon: inside 420 x 260 x 68 mm",
    kind="page",
)
P.source(
    "DJBOOTH",
    url="https://djbooth.net/pro-audio/vestax-typhoon/",
    title="DJBooth review: materials of the case, the jogs and the caps, front and rear sockets",
    kind="page",
)
P.source(
    "DJTT",
    url="https://www.digitaldjtips.com/review-vestax-typhoon-dj-controller/",
    title="Digital DJ Tips review with pictures",
    kind="page",
)
P.source(
    "KNOBSHOP",
    url="https://www.audiolights.gr/eshop/index.php?cPath=22_119&language=EN",
    title="Spare part shop, page of knobs: Vestax fader knob s2677s",
    kind="page",
)
T = P.drawing("work/layout.json", "FLAT")

# ---- the levels: change them here only ------------------------------------------------------------------------------------
UP = "REAR+ANGLE"
ph = lambda v, how, tol=0.3, src=UP: photo(v, src, how, tol)
fl = lambda v, how, tol=0.2: photo(v, "FLAT", how, tol)
rr = lambda v, how, tol=0.4: photo(v, "REAR", how, tol)
an = lambda v, how, tol=0.4: photo(v, "ANGLE", how, tol)
FRAME_TOP = rr(37.9, "bright upper edge of the frame, camera solved on the desk line and the caps", 0.3)
FRAME_UP = ph(0.7, "inner edge of the frame against the print, both pictures", 0.2)
H = photo(37.2, UP, "frame top less 0.7", 0.4)
FRAME_LOW, CASE_TOP, FOOT = (
    rr(30.7, "lower edge of the red band", 0.3),
    rr(30.2, "upper edge of the case below the dark gap", 0.4),
    rr(2.35, "case bottom above the desk", 0.4),
)
KNOB, EQCAP, TEMPO, FADER = (
    ph(16.6, "outline above the rear edge", 0.3),
    ph(11.4, "outline above the rear edge and four caps fitted on the three-quarter picture", 0.4),
    ph(12.3, "outline above the rear edge", 0.3),
    ph(13.6, "outline above the rear edge; the fit on the three-quarter picture gives 13.0 to 13.8", 0.5),
)
CAPBASE = an(1.3, "lower edge of the cap over the plate, three caps fitted", 0.4)
JOGTOP, JOGPLATE = ph(8.7, "upper edge of the plate over the rim", 0.3), ph(
    0.9, "thickness of the bright edge of the plate", 0.25
)
RIMTOP, RIMLOW = ph(7.6, "upper edge of the rim; read with the mirror image in the gloss plate", 0.5), ph(
    3.0, "lower edge of the rim; 1.5 when read from the three-quarter picture alone", 1.0
)
KEY = an(0.3, "upper edge of eight keys against the print", 0.15)
PANEL_R, PANEL_F = est(
    9.0, "depth of the rear recess: width of its sloped border and where the wall meets the curved bottom", 1.5
), an(232.9, "front recess laid out through the solved camera", 1.0)

W, D = T["frame"].w, T["frame"].h
P.identity = dict(
    brand="Vestax",
    model="Typhoon",
    maker="Vestax Corporation (closed 2014)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2010, "DJTT", "reviewed as a new product in August 2010"),
    status="discontinued",
    naming='Show as "in the style of a compact red and black 2-channel controller"; never as the maker\'s product.',
    colours=["red frame, red caps, black plates", 'purple "Murasaki" edition (sales pages only, not opened)'],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(15.4, "FLAT", "circle through the corner, four corners", 0.2),
    published=dict(
        width_mm=tp(356, "BAX"),
        depth_mm=tp(241, "BAX"),
        height_mm=tp(38, "BAX", "desk to the top of the frame"),
        weight_kg=tp(1.5, "BAX"),
        sister_unit_spin=dict(
            width_mm=tp(354, "SPINSPEC"),
            depth_mm=tp(240, "SPINSPEC"),
            height_mm=tp(35, "SPINSPEC", "without protrusions, so without the feet"),
            height_over_all_mm=tp(45, "SPINSPEC"),
            weight_kg=tp(1.5, "SPINSPEC"),
        ),
    ),
    measured=dict(
        frame_top_above_desk_mm=FRAME_TOP,
        frame_lower_edge_above_desk_mm=FRAME_LOW,
        case_top_above_desk_mm=CASE_TOP,
        case_bottom_above_desk_mm=FOOT,
        overall_height_mm=H + KNOB,
        case_width_mm=rr(351.5, "widest line of the case below the frame", 0.5),
        case_depth_mm=ph(239.6, "the case steps in by the same 1.25 mm on all sides", 0.6),
        scale_proof="the size comes from the straight-on picture; its scale rests on fader scales of 60.0, 45.0 and 30.0 mm, on key sizes in whole millimetres and on the shell of the USB socket (12.0 mm); the widely copied 380 x 265 x 47 is not the unit: a bag made for it is 260 mm deep inside",
    ),
    feet=dict(
        count=4,
        dia_mm=19.3,
        centres_mm=[[41.9, 30], [312.2, 30], [41.9, 212], [312.2, 212]],
        note="x of the rear pair read on the rear picture; y and the front pair are estimates, no picture of the bottom could be opened",
    ),
    engine=dict(
        body_color="#191617",
        face_color="#1b191a",
        top_color="#1c1a1b",
        accent_color="#a81f22",
        legend_color="#f0f0f2",
        legend_dim_color="#8d93a8",
        top_roughness=0.12,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="upper_plate", y=[3.4, 83.3], finish="black gloss with a fine chequered print"),
        dict(id="lower_plate", y=[87.0, 238.6], finish="black gloss with a fine chequered print"),
    ],
)
P.materials = [
    dict(part="frame", material="hard plastic (DJBooth)", finish="red metallic paint, gloss", color="#a81f22", src="ANGLE"),
    dict(
        part="plates",
        material="clear or gloss plastic sheet with a print (est)",
        finish="mirror gloss; chequered print like carbon fibre",
        color="#1c1a1b",
        src="FLAT",
    ),
    dict(part="case", material="hard plastic (DJBooth)", finish="rough black texture", color="#191617", src="REAR"),
    dict(part="jog plate", material="metal (DJBooth)", finish="spun, bright", color="#b7b7b7", src="FLAT"),
    dict(
        part="jog rim", material="frosted translucent plastic", finish="matt, lit blue from below", color="#41424a", src="ANGLE"
    ),
    dict(part="caps and knobs", material="hard plastic (DJBooth)", finish="red metallic, gloss", color="#c5373b", src="FLAT"),
]
P.specs = dict(
    power="USB bus 5 V 500 mA, or adaptor DC 7.5 V 1 A; a slide switch at the rear chooses ADAPTOR, OFF or USB",
    weight_kg=1.5,
    jog="touch plate, sensitivity set by two trims at the rear",
    software="Serato DJ Intro and Virtual DJ",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="TOUCH SENSOR LEVEL trims", count=2),
    dict(panel="rear", what="DC in 7.5 V 1 A", count=1),
    dict(panel="rear", what="power source switch ADAPTOR / OFF / USB", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="MIC in 6.35 mm jack with level knob", count=1),
    dict(panel="front", what="headphones 6.35 mm jack with level knob", count=1),
]
P.check("frame width against the published width of the sister unit Spin", W, 354, "SPINSPEC", 0.5)
P.check("frame depth against the published depth of the Typhoon", D, 241, "BAX", 1.0)
P.check("frame depth against the published depth of the Spin", D, 240, "SPINSPEC", 1.0)
P.check("frame width against the published width of the Typhoon", W, 356, "BAX", 1.0)
P.check("top of the frame above the desk against the published height", FRAME_TOP, 38, "BAX", 2.0)
P.check("frame top to case bottom, without feet, against the Spin", FRAME_TOP - FOOT, 35, "SPINSPEC", 2.0)
P.check("shell of the USB type B socket, width (standard 12.0)", rr(12.1, "shell", 0.2), 12.0, "REAR", 1.5)
P.check("distance of the two RCA sockets (usual 14.0)", rr(14.05, "centres", 0.2), 14.0, "REAR", 1.5)
P.check("channel fader scale, first to last tick (60 mm fader)", fl(60.0, "11 ticks", 0.15), 60.0, "FLAT", 1.0)
P.check("tempo scale, first to last tick (45 mm fader)", fl(45.2, "11 ticks", 0.15), 45.0, "FLAT", 1.0)
P.check("crossfader scale, mark to mark (45 mm fader)", fl(44.99, "outer marks", 0.15), 45.0, "FLAT", 1.0)


# ---- helpers for outlines --------------------------------------------------------------------------------------------------
def rrect(x0, y0, x1, y1, r, n=8):
    """rounded rectangle as points; r = one radius or (rear-left, rear-right, front-right, front-left)"""
    a, b, c, d = r if isinstance(r, tuple) else (r,) * 4
    out = []
    for cx, cy, q, w0 in ((x1 - b, y0 + b, b, 0), (x1 - c, y1 - c, c, 90), (x0 + d, y1 - d, d, 180), (x0 + a, y0 + a, a, 270)):
        for i in range(n + 1):
            t = math.radians(w0 + 90 * i / n)
            out.append([round(cx + q * math.sin(t), 3), round(cy - q * math.cos(t), 3)])
    return out


def barrel(w, d_mid, d_end, r=0.8, n=10):
    """a bar along x whose long sides bulge"""
    top = [
        [w / 2 * (2 * i / n - 1) * (1 - 0.0), -(d_end / 2 + (d_mid - d_end) / 2 * (1 - (2 * i / n - 1) ** 2))]
        for i in range(n + 1)
    ]
    return [[round(x, 3), round(y, 3)] for x, y in top + [[-x, -y] for x, y in top]]


polar = lambda cx, cy, r, a: [round(cx + r * math.sin(math.radians(a)), 3), round(cy - r * math.cos(math.radians(a)), 3)]
hw, hd = float(W) / 2, float(D) / 2

# ---- case, frame, plates ---------------------------------------------------------------------------------------------------
Z0 = float(FOOT)
SIDE = [
    [24.0, 2.35],
    [20.0, 2.85],
    [15.55, 3.4],
    [12.25, 4.5],
    [10.35, 5.65],
    [8.95, 6.8],
    [7.75, 7.9],
    [6.85, 9.0],
    [5.85, 10.1],
    [4.85, 11.25],
    [4.15, 12.35],
    [3.55, 14.7],
    [2.35, 19.1],
    [0.95, 23.5],
    [0.0, 30.2],
]
RC, FC = (31.2 - 3.1 + 325.9) / 2, (19.5 + 334.2) / 2  # middle of the rear and of the front recess
P.part(
    "bottom_case",
    "Lower case with the socket recesses",
    "chassis",
    dict(w=rr(351.5, "widest line of the case", 0.5), d=ph(239.6, "steps in as much as at the ends", 0.6), h=CASE_TOP - FOOT),
    dims=dict(
        corner_r=fl(14.15, "frame corner less the step", 0.5),
        step_behind_frame=rr(1.25, "frame edge to case edge, both ends", 0.3),
        gap_under_frame=rr(0.5, "dark line between the red band and the case", 0.3),
        side_profile=[
            [photo(a, "REAR", "outline of both ends", 0.5), photo(b, "REAR", "outline of both ends", 0.4)] for a, b in SIDE
        ],
        rear_recess_x0=rr(27.8, "outer edge", 0.4),
        rear_recess_x1=rr(325.9, "outer edge", 0.4),
        rear_recess_top_z=rr(26.8, "outer edge", 0.4),
        rear_recess_border=rr(3.1, "sloped border between the edge and the flat panel", 0.3),
        rear_panel_y=PANEL_R,
        rear_panel_low_z=rr(6.0, "lower edge of the flat panel", 0.4),
        rear_recess_corner_r=rr(4.0, "upper corners", 0.8),
        front_recess_x0=an(19.5, "outer edge", 1.0),
        front_recess_x1=an(334.2, "outer edge", 1.0),
        front_recess_top_z=an(26.3, "outer edge", 0.8),
        front_panel_y=PANEL_F,
        front_panel_low_z=an(6.5, "lower edge of the flat panel", 1.0),
        wall=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        what="rounded box whose four sides lean and curve in toward the bottom, a narrower neck up into the frame, one recess in the rear and one in the front wall, both open below",
        base="lowest point of the case, 2.35 above the desk",
        c="photo",
        src="REAR",
        tol=0.5,
        solids=[
            dict(inset=[[a, round(b - Z0, 2)] for a, b in SIDE], w=351.5, d=239.58, r=14.15),
            dict(inset=[[0, 0], [0, 6.6]], w=346.6, d=235.0, r=12.0, at=[0, 0, 27.4]),
            dict(box=[338, 219, 60], r=8, at=[0, 0, 13]),
        ],
    ),
    look=dict(type="chassis"),
    material="hard plastic",
    colour="#191617",
    finish="rough black texture, matt",
    detail=[
        "All four walls have the same outline: nearly upright at the top, then a soft curve in to a flat bottom.",
        "Between the red frame and the case runs a dark gap about 0.5 mm high; the case steps in 1.25 mm behind the frame.",
        "Rear recess: 298 mm wide, the border slopes in on three sides, open at the bottom; the flat panel carries all sockets.",
        "Front recess: 315 mm wide with round upper corners, open at the bottom; jacks and level knobs sit at its two ends.",
    ],
    refs=[
        ("REAR", "outline of both ends, rear recess"),
        ("ANGLE", "front wall with its recess, left end"),
        ("DJBOOTH", "rough black texture of the case"),
        ("SPINSPEC", "height without protrusions of the sister unit"),
    ],
    build=[
        "Rounded box 351.5 x 239.6 mm, corner radius 14.15; move its sides in by side_profile [inset, height above the desk].",
        "Neck 2.5 mm further in, up into the red frame.",
        "Hollow it with 2.5 mm walls.",
        "Cut the rear and the front recess with a sloped border, both open at the bottom.",
        "Fine rough texture on every outer face.",
    ],
    unknown=[
        "the whole underside: screws, vents, label, battery or no battery door",
        "ribs and screw posts inside",
        "how deep the two recesses are, better than 1.5 mm",
    ],
)
b = P.parts["bottom_case"]["profile"]["solids"]
b[2]["cut"] = True
b += [
    dict(
        inset=[[-0.35, 0], [3.1, 10.0]],
        w=298.1,
        d=36.8,
        r=4.0,
        at=[round(RC - hw, 2), -hd - 1.0, 8.4 - Z0],
        axis=[0, 1, 0],
        cut=True,
    ),
    dict(
        inset=[[-0.35, 0], [3.1, 10.2]],
        w=314.7,
        d=36.8,
        r=9.0,
        at=[round(FC - hw, 2), hd + 1.0, 7.9 - Z0],
        axis=[0, -1, 0],
        cut=True,
    ),
]

P.part(
    "red_frame",
    "Red frame with its cross bar",
    "bezel",
    dict(w=W, d=D, h=rr(7.2, "height of the red band", 0.3)),
    dims=dict(
        corner_r=fl(15.4, "circle through the corner", 0.2),
        side_bar_w=fl(2.8, "left and right", 0.2),
        rear_bar_w=fl(2.54, "rear", 0.2),
        front_bar_w=fl(2.77, "front", 0.2),
        inner_corner_r=fl(12.5, "circle through the inner corner", 0.3),
        crossbar_y0=fl(83.74, "flat part", 0.15),
        crossbar_y1=fl(86.15, "flat part", 0.15),
        crossbar_bevel_y0=fl(83.3, "rear bevel", 0.2),
        crossbar_bevel_y1=fl(87.01, "front bevel", 0.2),
        crossbar_corner_r=fl(5.1, "corners where the cross bar meets the sides", 0.4),
        outer_edge_r=rr(0.8, "bright line along the rounded upper edge", 0.3),
        inner_edge_bevel=fl(0.4, "bright line along the inner edge", 0.15),
        stands_above_plate=FRAME_UP,
        crossbar_h=est(7.2, "taken as high as the frame; how deep it goes is not visible", 3.0),
    ),
    profile=dict(
        what="outline from above with two windows, pulled up; heights from the lower edge of the red band",
        c="photo",
        src="FLAT+REAR",
        tol=0.3,
        solids=[
            dict(
                xy=rrect(-hw, -hd, hw, hd, 15.4),
                h=7.2,
                round=0.45,
                holes=[
                    rrect(2.8 - hw, 2.54 - hd, 351.2 - hw, 83.55 - hd, (12.5, 12.5, 5.1, 5.1)),
                    rrect(2.8 - hw, 86.6 - hd, 351.2 - hw, 239.31 - hd, (5.1, 5.1, 12.5, 12.5)),
                ],
            )
        ],
    ),
    look=dict(type="bezel"),
    material="hard plastic",
    colour="#a81f22",
    finish="red metallic paint, gloss; #c62021 at the rear, #e23d36 where it catches the light, #941512 in the shade",
    detail=[
        "One piece all round, 7.2 mm high at the outside, with a rounded upper edge.",
        "A cross bar 2.4 mm wide with a 0.45 mm bevel on both sides parts the two black plates at y 83.7 to 86.2.",
        "Its top stands 0.7 mm above the print of the plates; a dark gap of about 0.4 mm runs between frame and plates.",
    ],
    refs=[
        ("FLAT", "outline, bars and corners"),
        ("ANGLE", "red side wall and cross bar"),
        ("REAR", "height of the red band"),
        ("HERO", "frame on a dark ground"),
    ],
    build=[
        "Outline from above, pulled up 7.2 mm.",
        "Cut the two windows; corners 12.5 mm outside, 5.1 mm at the cross bar.",
        "Round the outer upper edge 0.8 mm, bevel the inner edges 0.4 mm.",
        "Metallic red paint with a clear coat.",
    ],
    unknown=["how the cross bar goes down between the plates", "how the frame is fixed"],
)

P.part(
    "top_cover",
    "Two black gloss plates with all the printing (upper and lower sheet)",
    "plate",
    dict(
        w=T["plate_up"].w,
        d=T["plate_low"].y1 - T["plate_up"].y0,
        h=est(1.5, "usual sheet for a printed gloss cover; the edge is only seen from above", 0.7),
    ),
    dims=dict(
        upper_sheet_y0=T["plate_up"].y0,
        upper_sheet_y1=T["plate_up"].y1,
        lower_sheet_y0=T["plate_low"].y0,
        lower_sheet_y1=T["plate_low"].y1,
        sheet_x0=T["plate_up"].x0,
        sheet_x1=T["plate_up"].x1,
        outer_corner_r=fl(11.9, "corners at the frame", 0.4),
        inner_corner_r=fl(4.5, "corners at the cross bar", 0.8),
        gap_to_frame=fl(0.4, "dark line round each sheet", 0.2),
        polished_edge=fl(0.4, "lighter edge of the sheet inside the gap", 0.2),
        pattern_cell_w=fl(2.94, "chequered print, mean of 20 cells", 0.05),
        pattern_cell_d=fl(3.31, "chequered print, mean of 20 cells", 0.05),
        pattern_starts_from_edge=fl(7.0, "plain border outside it", 1.0),
    ),
    look=dict(type="plate"),
    material="gloss plastic sheet, printed",
    colour="#1c1a1b",
    finish="mirror gloss over a fine chequered print, #161517 and #23201f",
    detail=[
        "Really two sheets: the upper one from y 3.4 to 83.3, the lower one from 87.0 to 238.6; the red cross bar lies between them. Here they are one part so that all openings and all printing stay on one plate: cut out the strip between them.",
        "The surface mirrors every knob and cap (seen on the three-quarter picture).",
        "The chequered print is very faint: two near-black tones, cells 2.94 mm wide and 3.31 mm deep, plain along the edge.",
    ],
    refs=[
        ("FLAT", "all printing, both sheets, chequered print"),
        ("ANGLE", "mirror gloss and the edge at the frame"),
        ("HERO", "the plates with the contrast raised"),
        ("DJBOOTH", "smooth plastic top with a carbon fibre look"),
    ],
    build=[
        "Two flat sheets with rounded corners.",
        "Cut one opening for every control from assembly.json.",
        "Gloss clear coat over the print, roughness about 0.1.",
        "Chequered print from two tones.",
    ],
    unknown=[
        "true thickness",
        "whether the print lies on the surface or on the back of a clear sheet: the frame edge and the mirror images speak for a clear layer of about 1 mm",
    ],
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=rr(19.3, "width of both feet of the rear pair", 0.4), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#44363c",
    finish="matt, dark grey",
    refs=[("REAR", "two feet from behind"), ("ANGLE", "shadow under the front edge"), ("DJTT", "review pictures")],
    build=["Low round disc, edge rounded 0.3 mm."],
    unknown=["whether it is round or a rounded square: only its width is seen", "place along the depth", "the front pair"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
LIT = dict(red="#ffb3b6", blue="#acaeff", green="#cfd993")


def key(id, name, k, opening, refs, lit, kind="button", **kw):
    a, o = T[k], T[opening]
    w, d = float(a.w), float(a.h)
    P.part(
        id,
        name,
        kind,
        dict(w=a.w, d=a.h, h=KEY, corner_r=fl(1.2, "corner of the key", 0.2)),
        dims=dict(
            opening_w=o.w - 0.8,
            opening_d=o.h - 0.8,
            opening_corner_r=fl(1.6, "corner of the opening", 0.3),
            edge_ring_w=fl(0.4, "bright line round the opening: a bevel or the edge of the sheet", 0.1),
            gap=fl(0.4, "dark line round the key", 0.15),
            top_bevel=fl(0.35, "bright line along the edge of the key", 0.1),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            what="flat key with a small bevel; it goes down through the plate",
            c="photo",
            src="FLAT",
            tol=0.2,
            solids=[
                dict(
                    inset=[[0, 0], [0, round(1.5 + float(KEY) - 0.3, 2)], [0.3, round(1.5 + float(KEY), 2)]],
                    w=w,
                    d=d,
                    r=1.2,
                    at=[0, 0, -1.5],
                )
            ],
        ),
        look=dict(type="button", style="flat"),
        material=kw.pop("material", "translucent plastic"),
        colour=kw.pop("colour", "#dadae4"),
        finish=kw.pop("finish", "milky white, satin; unlit it is a cool light grey"),
        light=dict(colour=lit[0], where="the whole key glows", seen=lit[1]) if lit else None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        refs=refs,
        build=[
            "Rounded box, 1.2 mm corners, small bevel.",
            "Opening 0.35 to 0.45 mm larger on every side, with a bright edge line 0.4 mm wide.",
            "Milky plastic that can glow in one colour.",
        ]
        + kw.pop("build", []),
        **kw,
    )


R2 = lambda what: [("FLAT", what), ("ANGLE", what + ", lit"), ("HERO", what + ", on a dark ground")]
key(
    "key_16",
    "Small key 16 x 6 mm (loop, SONG LIST, SHIFT)",
    "loop_set_l",
    "open_16",
    R2("loop keys, SONG LIST and SHIFT"),
    (LIT["red"], "LOOP SET lit red, the right loop + key lit blue"),
)
key("key_8", "Small key 8 x 6 mm (pitch bend - and +)", "nudge_minus_l", "open_8", R2("keys - and + beside SYNC"), None)
key("key_14", "SYNC key 14 x 6 mm", "sync_l", "open_14", R2("SYNC keys"), (LIT["green"], "SYNC lit yellow-green"))
key(
    "key_20",
    "FILTER and headphones key 20 x 10 mm",
    "filter_l",
    "open_20",
    R2("FILTER and headphones keys"),
    (LIT["blue"], "the right FILTER key and the left headphones key lit blue"),
    printed="dark grey sign on the top",
)
key(
    "key_24",
    "Play key 24 x 14 mm",
    "play_l",
    "open_24",
    R2("play keys"),
    (LIT["blue"], "left play key lit blue-violet"),
    dims=dict(window_w=fl(20.2, "dark window", 0.2), window_d=fl(10.6, "dark window", 0.2)),
    printed="dark window with a light play sign; the rim round it glows",
    build=["Dark window 20.2 x 10.6 mm in the middle of the top, so that a lit frame 1.9 mm wide stays."],
)
key(
    "key_cue",
    "CUE and CUP key 20 x 10 mm with a window",
    "cuekey_l",
    "open_cue",
    R2("CUE and CUP keys"),
    (LIT["green"], "left CUP key lit yellow-green"),
    dims=dict(window_w=fl(17.0, "dark window", 0.2), window_d=fl(7.6, "dark window", 0.2)),
    printed="dark window with light letters; the rim round it glows",
    build=["Dark window 17.0 x 7.6 mm in the middle of the top, so that a lit frame about 1.3 mm wide stays."],
)
P.part(
    "key_round",
    "Round FX key",
    "button",
    dict(dia=T["fx1"].dia, h=KEY),
    dims=dict(
        opening_dia=T["open_fx"].dia - 0.6,
        edge_ring_w=fl(0.4, "bright line round the opening", 0.1),
        top_bevel=fl(0.35, "bright line along the edge", 0.1),
    ),
    profile=dict(
        what="flat round key, goes down through the plate",
        c="photo",
        src="FLAT",
        tol=0.2,
        solids=[dict(rz=[[4.41, 0], [4.41, 1.5], [4.11, 1.8]], at=[0, 0, -1.5])],
    ),
    look=dict(type="button", style="flat round"),
    material="translucent plastic",
    colour="#dadae4",
    finish="milky white, satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
    refs=R2("FX 1 and FX 2 keys"),
    build=["Low cylinder with a small bevel in a round opening."],
)
CH, CV = T["cross_h"], T["cross_v"]
P.part(
    "key_cross",
    "Four-way browse key",
    "button",
    dict(w=CH.w, d=CV.h, h=an(0.45, "upper edge against the print", 0.25)),
    dims=dict(
        arm_w=CV.w,
        arm_d=CH.h,
        corner_r=fl(1.1, "corners of the arms", 0.2),
        opening_w=T["open_cross"].w - 0.8,
        opening_d=fl(8.2, "opening round the arm", 0.2),
        edge_ring_w=fl(0.4, "bright line round the opening", 0.1),
    ),
    profile=dict(
        what="a cross with rounded arm ends; it goes down through the plate",
        c="photo",
        src="FLAT",
        tol=0.2,
        solids=[
            dict(inset=[[0, 0], [0, 1.65], [0.3, 1.95]], w=25.12, d=7.16, r=1.1, at=[-0.06, 0, -1.5]),
            dict(inset=[[0, 0], [0, 1.65], [0.3, 1.95]], w=7.02, d=25.25, r=1.1, at=[0.06, 0, -1.5]),
        ],
    ),
    look=dict(type="button", style="cross"),
    material="translucent plastic",
    colour="#dadae4",
    finish="milky white, satin",
    motion=dict(kind="rock, four ways", axis="z", travel_mm=est(0.5, "tact switches under the arms", 0.3)),
    refs=R2("cross key between the LOAD signs"),
    build=["Two bars 25.1 x 7.1 mm crossed, 1.1 mm corners.", "Opening of the same outline, 0.45 mm larger on every side."],
    unknown=["whether the middle is raised or hollow"],
)

# ---- knobs and caps --------------------------------------------------------------------------------------------------------
KRZ = [
    [5.92, -1.5],
    [5.92, 3.14],
    [5.82, 4.26],
    [5.77, 5.37],
    [5.6, 6.8],
    [5.3, 6.8],
    [5.21, 7.6],
    [5.01, 8.71],
    [4.74, 10.05],
    [4.45, 10.94],
    [3.88, 12.73],
    [3.19, 14.29],
    [2.05, 15.85],
    [0, 16.6],
]
flute = lambda a: dict(
    path=[
        [round(r * math.sin(math.radians(a)), 3), round(r * math.cos(math.radians(a)), 3), z]
        for r, z in ((5.62, 7.5), (5.42, 8.7), (5.15, 10.05), (4.85, 10.95), (4.3, 12.7), (3.75, 14.0))
    ],
    dia=1.45,
    cut=True,
)
P.part(
    "knob",
    "Bullet knob, red, fluted (FX 1, FX 2, OUTPUT)",
    "knob",
    dict(
        dia=rr(11.84, "widest part above the plate, mean of three knobs", 0.2),
        h=KNOB,
        top_dia=rr(6.4, "smooth dome above the flutes", 0.6),
    ),
    dims=dict(
        opening_dia=T["knob_fx1"].dia,
        flute_count=fl(18, "counted, one every 20 degrees", 0),
        flute_z0=ph(6.8, "lower round ends", 0.3),
        flute_z1=ph(14.0, "upper round ends", 0.4),
        flute_w=an(1.35, "between two ribs", 0.3),
        flute_depth=est(0.45, "from the light on the ribs", 0.2),
        step_at_flute_foot=rr(0.3, "small ledge at 6.8 mm", 0.15),
        collar_dia_at_step=rr(11.2, "outline", 0.2),
        pointer_groove_w=an(0.8, "groove from the dome over the edge", 0.3),
        pointer_deg=an(216, "both FX knobs, clockwise from the rear: turned fully down", 4),
    ),
    profile=dict(
        kind="revolve",
        rz=KRZ,
        base="print of the plate; the smooth skirt goes on down into the hole",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[dict(rz=KRZ)] + [flute(20 * i) for i in range(18)],
    ),
    look=dict(type="knob", style="knob_bullet fluted", cap_color="#b8282c", body_color="#a81f22", ribs=18),
    material="hard plastic",
    colour="#a81f22",
    finish="red metallic, gloss",
    detail=[
        "Smooth skirt that runs down into a 14.2 mm hole, 1.2 mm clear all round.",
        "18 flutes with round ends between 6.8 and 14 mm, a smooth dome above them.",
        "The pointer is a groove, not a printed line; it runs from the dome over the edge.",
        "A bright line 0.4 mm wide runs round the hole.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=est(288, "the two end marks printed below the knob stand at 216 and 144 degrees", 12)
    ),
    mount="push fit on a shaft (est)",
    refs=[
        ("ANGLE", "three knobs from the side, flutes and dome"),
        ("REAR", "outline above the rear edge"),
        ("FLAT", "18 flutes from above, hole and end marks"),
        ("DJBOOTH", "metallic red plastic"),
    ],
    build=[
        "Turn the outline.",
        "Cut 18 round-ended flutes at 20 degree steps.",
        "Cut the pointer groove 0.8 mm wide from the dome over the edge at 216 degrees.",
        "Black hole 14.2 mm wide under it.",
    ],
    unknown=["how the skirt ends inside the hole", "shaft"],
)
EQT = float(EQCAP)
P.part(
    "eq_cap",
    "Small fader cap (LOW, MID, HIGH, GAIN)",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(11.1, "FLAT+ANGLE", "widest at the base", 0.3),
            d=photo(8.9, "ANGLE", "base, front to rear", 0.4),
            h=EQCAP,
            color="#b8282c",
            finish="metallic gloss",
            line=False,
        )
    ),
    dims=dict(
        top_w=fl(10.0, "round ends of the top", 0.2),
        top_d=fl(5.9, "between the two flat faces at the top", 0.2),
        base_above_plate=CAPBASE,
        groove_w=fl(0.7, "dark line across the top", 0.2),
        groove_depth=est(0.5, "from its shadow", 0.2),
    ),
    profile=dict(
        what="a cone cut by two flat faces that lean out; heights from the print of the plate",
        c="photo",
        src="ANGLE+FLAT",
        tol=0.4,
        solids=[
            dict(
                rz=[[5.55, 1.3], [5.05, EQT - 0.6], [4.75, EQT - 0.15], [4.3, EQT]],
                within=dict(
                    pts=[[-4.45, 1.3], [-3.0, EQT - 0.4], [-2.7, EQT], [2.7, EQT], [3.0, EQT - 0.4], [4.45, 1.3]], d=14, turn=90
                ),
            ),
            dict(box=[12, 0.7, 2], at=[0, 0, EQT - 0.5], cut=True),
        ],
    ),
    look=dict(type="channel_fader"),
    material="hard plastic",
    colour="#b8282c",
    finish="red metallic, gloss",
    motion=dict(kind="slide", axis="y", travel_mm=fl(30.1, "first to last tick", 0.2)),
    refs=[
        ("ANGLE", "eight caps from the side"),
        ("FLAT", "caps from above"),
        ("REAR", "outline above the rear edge"),
        ("KNOBSHOP", "the shop lists one Vestax fader knob, s2677s; which of the caps it is, is not known"),
    ],
    build=[
        "Turn a cone 11.1 to 10 mm wide.",
        "Cut it with two leaning planes, 5.9 mm apart at the top and 8.9 mm at the base.",
        "Groove 0.7 mm wide across the top, left to right.",
        "Round the upper edge 0.4 mm.",
    ],
    unknown=["inside and lever"],
)
CT = float(FADER)
arch = lambda w, top, drop, n=8: [
    [round(w * (2 * i / n - 1), 3), round(top - drop * (2 * i / n - 1) ** 2, 3)] for i in range(n + 1)
]
crest = arch(8.9, CT, 0.7)
P.part(
    "fader_cap",
    "Fader cap (both channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(19.2, "ANGLE+FLAT", "base, long side", 0.3),
            d=photo(8.4, "ANGLE", "base, short side", 0.4),
            h=FADER,
            color="#b8282c",
            finish="metallic gloss",
            line=False,
        )
    ),
    dims=dict(
        top_w=fl(18.6, "from above", 0.2),
        top_d=fl(7.7, "middle, from above", 0.2),
        top_d_ends=fl(5.9, "at the two ends, from above", 0.4),
        base_above_plate=CAPBASE,
        crest_w=rr(17.8, "flat of the crest", 0.3),
        crest_drop=rr(0.7, "both ends lower than the middle", 0.2),
        groove_w=fl(1.2, "along the middle of the top", 0.2),
        groove_depth=an(0.55, "notch at the end of the crest", 0.2),
    ),
    profile=dict(
        what="bar with bulged long sides and an arched top; heights from the print of the plate",
        c="photo",
        src="ANGLE+FLAT+REAR",
        tol=0.4,
        solids=[
            dict(
                xy=barrel(19.2, 8.4, 6.4),
                h=CT + 0.5,
                within=[
                    dict(
                        pts=[[-9.6, 1.3], [-9.3, CT - 1.3], [-8.9, CT - 0.7]]
                        + crest[1:-1]
                        + [[8.9, CT - 0.7], [9.3, CT - 1.3], [9.6, 1.3]],
                        d=14,
                    ),
                    dict(
                        pts=[[-4.2, 1.3], [-3.85, CT - 0.7], [-3.5, CT + 0.3], [3.5, CT + 0.3], [3.85, CT - 0.7], [4.2, 1.3]],
                        d=30,
                        turn=90,
                    ),
                ],
            ),
            dict(
                pts=[[-11, CT - 1.4], [-8.9, CT - 1.25]]
                + [[x, round(z - 0.55, 3)] for x, z in crest[1:-1]]
                + [[8.9, CT - 1.25], [11, CT - 1.4], [11, CT + 2], [-11, CT + 2]],
                d=1.2,
                cut=True,
            ),
            dict(box=[1.5, 1.2, 20], at=[-9.6, 0, 0], cut=True),
            dict(box=[1.5, 1.2, 20], at=[9.6, 0, 0], cut=True),
        ],
    ),
    look=dict(type="channel_fader"),
    material="hard plastic",
    colour="#b8282c",
    finish="red metallic, gloss",
    motion=dict(
        kind="slide", axis="y (channel), x (crossfader)", travel_mm=fl(60.0, "channel, first to last tick; crossfader 45", 0.2)
    ),
    detail=[
        "The same cap is used three times: it stands across its slot on both channel faders and is turned by 90 degrees on the crossfader."
    ],
    refs=[
        ("ANGLE", "all three caps from the side"),
        ("FLAT", "all three from above"),
        ("REAR", "crests above the rear edge"),
        ("KNOBSHOP", "the shop lists one Vestax fader knob, s2677s; which of the caps it is, is not known"),
    ],
    build=[
        "Outline from above with bulged long sides, 19.2 x 8.4 mm at the base.",
        "Taper it to 18.6 x 7.7 mm and arch the top by 0.7 mm.",
        "Groove 1.2 mm wide and 0.55 mm deep along the top and down both ends.",
        "Round all edges about 0.4 mm.",
    ],
    unknown=["inside and lever"],
)
TT = float(TEMPO)
P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(15.65, "ANGLE+FLAT", "base", 0.3),
            d=fl(16.3, "lip to lip, from above", 0.3),
            h=TEMPO,
            color="#b8282c",
            finish="metallic gloss",
            line=False,
        )
    ),
    dims=dict(
        top_w=fl(14.0, "ridge", 0.2),
        ridge_d=fl(5.8, "ridge from above", 0.2),
        base_above_plate=CAPBASE,
        lip_h=an(3.0, "upper edge of the front lip", 0.4),
        hollow_top_h=an(5.95, "where the hollow face meets the ridge", 0.5),
        lip_bulge=fl(1.1, "front and rear edge curve out in the middle", 0.2),
        crest_drop=rr(0.6, "both ends lower than the middle", 0.2),
        groove_w=fl(1.0, "along the middle of the ridge", 0.2),
        groove_depth=est(0.5, "as on the other caps", 0.2),
    ),
    profile=dict(
        what="a ridge between two hollow faces that run out into low lips; heights from the print of the plate",
        c="photo",
        src="ANGLE+FLAT+REAR",
        tol=0.5,
        solids=[
            dict(
                xy=[
                    [round(x, 3), round(y, 3)]
                    for x, y in [[7.83 * (2 * i / 10 - 1), -(7.05 + 1.1 * (1 - (2 * i / 10 - 1) ** 2))] for i in range(11)]
                    + [[7.83 * (1 - 2 * i / 10), 7.05 + 1.1 * (1 - (2 * i / 10 - 1) ** 2)] for i in range(11)]
                ],
                h=TT + 0.5,
                within=[
                    dict(
                        pts=[
                            [-7.83, 1.3],
                            [-7.75, 3.0],
                            [-7.15, 6.0],
                            [-7.0, TT - 0.9],
                            [-6.7, TT - 0.6],
                            [-3.5, TT - 0.15],
                            [0, TT],
                            [3.5, TT - 0.15],
                            [6.7, TT - 0.6],
                            [7.0, TT - 0.9],
                            [7.15, 6.0],
                            [7.75, 3.0],
                            [7.83, 1.3],
                        ],
                        d=30,
                    ),
                    dict(
                        pts=[
                            [-8.2, 1.3],
                            [-8.2, 3.0],
                            [-6.6, 3.25],
                            [-5.2, 3.9],
                            [-4.0, 4.8],
                            [-3.15, 5.95],
                            [-2.9, TT - 0.5],
                            [-2.5, TT + 0.2],
                            [2.5, TT + 0.2],
                            [2.9, TT - 0.5],
                            [3.15, 5.95],
                            [4.0, 4.8],
                            [5.2, 3.9],
                            [6.6, 3.25],
                            [8.2, 3.0],
                            [8.2, 1.3],
                        ],
                        d=30,
                        turn=90,
                    ),
                ],
            ),
            dict(box=[20, 1.0, 3], at=[0, 0, TT - 0.75], cut=True),
        ],
    ),
    look=dict(type="pitch_fader"),
    material="hard plastic",
    colour="#b8282c",
    finish="red metallic, gloss",
    motion=dict(kind="slide", axis="y", travel_mm=fl(45.2, "first to last tick", 0.2)),
    refs=[("ANGLE", "both caps from the side"), ("FLAT", "both from above"), ("REAR", "crests above the rear edge")],
    build=[
        "Side outline: low lip, hollow face, ridge, hollow face, low lip.",
        "Front outline 15.65 mm wide at the base, 14.0 mm at the ridge.",
        "Groove 1 mm wide along the ridge.",
        "Round all edges about 0.4 mm.",
    ],
    unknown=["inside and lever"],
)

# ---- jog wheels ------------------------------------------------------------------------------------------------------------
JX, JY = {
    "l": photo(64.2, "FLAT+ANGLE", "middle of the plate, put back by its height", 0.3),
    "r": photo(289.9, "FLAT+ANGLE", "middle of the plate, put back by its height", 0.3),
}, photo(147.3, "FLAT+ANGLE", "middle of the plate, put back by its height", 0.3)
RT, RL, PT = float(RIMTOP), float(RIMLOW), float(JOGTOP)
P.part(
    "jog_rim",
    "Jog wheel, frosted rim that glows",
    "jog",
    dict(
        dia=photo(115.2, "FLAT+ANGLE", "outer edge", 0.4),
        h=RIMTOP,
        top_dia=photo(114.8, "ANGLE", "upper edge", 0.5),
        recess_dia=photo(115.2, "FLAT", "no recess: the disc stands above the plate", 0.4),
    ),
    dims=dict(
        wall_z0=RIMLOW,
        wall_z1=RIMTOP,
        top_ring_inner_dia=photo(102.4, "FLAT+ANGLE", "edge of the metal plate", 0.3),
        top_ring_w=photo(6.4, "FLAT+ANGLE", "frosted ring outside the metal plate", 0.3),
    ),
    profile=dict(
        what="flat disc with an upright wall; heights from the print of the plate",
        c="photo",
        src="ANGLE+REAR",
        tol=0.8,
        solids=[dict(rz=[[0, RL], [57.65, RL], [57.4, RT - 0.3], [57.1, RT], [0, RT]])],
    ),
    look=dict(
        type="jog_wheel",
        style="jog_flat_disc",
        top_finish="frosted",
        rim_color="#41424a",
        top_color="#b7b7b7",
        hub_color="#b7b7b7",
        light="#473c9d",
    ),
    material="frosted translucent plastic",
    colour="#41424a",
    finish="matt, slightly see-through; dark grey-blue unlit",
    detail=[
        "The wall is upright and smooth, without grips or scallops.",
        "Lit, the whole rim glows blue-violet; it is brightest along its lower edge.",
        "It floats above the gloss plate, which mirrors it.",
    ],
    light=dict(
        colour="#473c9d",
        where="lamps under the disc; the light comes through the wall and the ring outside the metal plate",
        seen="both jogs lit on the three-quarter picture",
    ),
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("ANGLE", "both rims from the side, lit, and their mirror images"),
        ("FLAT", "ring outside the metal plate"),
        ("REAR", "rims in the background above the rear edge"),
        ("HERO", "both jogs from above"),
    ],
    build=[
        "Disc 115.2 mm wide with an upright wall.",
        "Frosted see-through material with a blue light below.",
        "Metal plate on top.",
    ],
    unknown=[
        "the gap below the wall: 1.5 mm when read on the three-quarter picture, 3.0 on the rear one",
        "bearing and board inside",
    ],
)
P.part(
    "jog_base",
    "Black cone under the jog",
    "ring",
    dict(dia=an(56, "seen in the gap under the rim", 6), h=an(3.4, "upper end, hidden by the disc", 1.0)),
    profile=dict(
        what="low cone in the shade under the disc",
        c="photo",
        src="ANGLE",
        tol=1.0,
        solids=[dict(rz=[[28, 0], [28, 1.3], [11.6, 3.4], [0, 3.4]])],
    ),
    look=dict(type="ring"),
    material="plastic (est)",
    colour="#0c0c0d",
    finish="black",
    refs=[("ANGLE", "dark cone in the gap under the left jog"), ("FLAT", "covered by the disc")],
    build=["Low cone from 56 mm to 23 mm wide."],
    unknown=["its true shape: only its front edge shows in the shade"],
)
P.part(
    "jog_plate",
    "Jog wheel, spun metal plate",
    "jog",
    dict(dia=photo(102.4, "FLAT+ANGLE", "edge", 0.3), h=JOGPLATE),
    dims=dict(
        top_above_print=JOGTOP,
        dot_dia=fl(1.5, "black dots", 0.15),
        dot_radii=[fl(v, "mean of 12 dots on each jog", 0.15) for v in (27.71, 31.92, 36.49, 41.30, 46.27)],
        dot_angles_deg=[
            fl(v, "clockwise from the rear, then every 30 degrees", 0.3) for v in (16.85, 23.83, 29.12, 33.21, 36.43)
        ],
        hub_print_dia=fl(46.4, "outermost ring line", 0.2),
        screw_circle_r=fl(13.6, "three screws at 0, 120 and 240 degrees", 0.2),
        countersink_dia=fl(6.5, "bright ring round each screw", 0.3),
        edge_bevel=est(0.2, "bright edge line", 0.1),
    ),
    profile=dict(
        what="flat disc with a small bevel, three countersunk screw holes",
        c="photo",
        src="FLAT",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [51.2, 0], [51.2, round(float(JOGPLATE) - 0.2, 2)], [51.0, float(JOGPLATE)], [0, float(JOGPLATE)]])
        ]
        + [
            dict(
                rz=[
                    [0, round(float(JOGPLATE) - 0.75, 2)],
                    [2.4, round(float(JOGPLATE) - 0.75, 2)],
                    [3.25, float(JOGPLATE) + 0.01],
                    [0, float(JOGPLATE) + 0.01],
                ],
                at=[round(13.6 * math.sin(math.radians(a)), 3), round(-13.6 * math.cos(math.radians(a)), 3), 0],
                cut=True,
            )
            for a in (0, 120, 240)
        ],
    ),
    look=dict(type="jog_plate"),
    material="metal",
    colour="#b7b7b7",
    finish="spun: fine circles, bright fans of light",
    detail=[
        "60 black dots, dia 1.5 mm, in 12 bent rows of five.",
        "Middle: ring lines 0.75 mm apart from r 23.1 down to 12, left free in a three-armed field with a screw in each arm.",
        "The maker sign in the middle is lit red: leave it blank.",
    ],
    refs=[
        ("FLAT", "print, screws and spun finish"),
        ("ANGLE", "both plates, lit sign"),
        ("DJBOOTH", "the plate is metal"),
        ("HERO", "both plates"),
    ],
    build=[
        "Disc 102.4 x 0.9 mm with a spun metal finish.",
        "Three countersunk holes on a 13.6 mm radius.",
        "Print the dots and the ring lines.",
    ],
    unknown=["thickness better than 0.25 mm"],
)
P.part(
    "jog_screw",
    "Cross-head countersunk screw",
    "screw",
    dict(dia=T["jogscrew_l0"].dia, h=est(0.3, "head level with the plate", 0.2)),
    look=dict(type="screw"),
    dims=dict(cross_w=fl(3.2, "end to end of the cross", 0.3)),
    material="steel, bright",
    colour="#b8babd",
    finish="bright with a dark ring round it",
    profile=dict(
        what="flat head with a cross",
        c="photo",
        src="FLAT",
        tol=0.3,
        solids=[
            dict(rz=[[2.0, 0], [2.38, 0.3], [0, 0.3]]),
            dict(box=[3.2, 0.8, 1], at=[0, 0, 0.12], cut=True),
            dict(box=[0.8, 3.2, 1], at=[0, 0, 0.12], cut=True),
        ],
    ),
    refs=[("FLAT", "three screws in each jog"), ("HERO", "three screws in each jog"), ("ANGLE", "screws at an angle")],
    build=["Flat countersunk head 4.8 mm wide with a cross slot."],
    unknown=["thread, probably M2.5 or M3"],
)

# ---- lamps -----------------------------------------------------------------------------------------------------------------
P.part(
    "status_lamp",
    "Round status window (platter sign)",
    "lens",
    dict(dia=T["status"].dia, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="lamp", light="#e0202c"),
    material="translucent window in the print",
    colour="#d1d6e6",
    finish="milky, dark print of a small platter",
    light=dict(colour="#e0202c", where="a three-cornered field in the middle glows red", seen="on the three-quarter picture"),
    refs=R2("small platter sign between the headphones keys"),
    build=["Flat window 11.1 mm wide.", "Print 36 dots, three dark lens-shaped fields and a black dot in the middle."],
    unknown=["its use: no page that could be opened names it"],
)
P.part(
    "channel_led",
    "Round lamp (five beside each GAIN fader)",
    "led",
    dict(dia=T["led_l0"].dia, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="led"),
    material="window in the print",
    colour="#313d31 (green ones, unlit), #56514f (clear), #502f2c (red)",
    finish="smooth",
    light=dict(
        colour="#c0cc57",
        where="lower three yellow-green, then clear or amber, red at the top",
        seen="the lower three on the left lit on the three-quarter picture",
    ),
    refs=R2("two columns of five lamps"),
    build=["Flat round window 2.5 mm wide; pitch 7.5 mm."],
)
P.part(
    "meter_bar",
    "Output meter bar",
    "led",
    dict(w=T["seg_l1"].w, d=T["seg_l1"].h, h=est(0.05, "level with the plate", 0.1)),
    look=dict(type="led"),
    material="window in the print",
    colour="#2f342e (1 to 4, green), #444140 (5, clear), #3c2f2c (6 and 7, red)",
    finish="smooth",
    refs=R2("two rows of seven bars"),
    build=["Flat bar 4.35 x 1.35 mm; pitch 6.0 mm; rows 6.0 mm apart."],
)

# ---- front and rear parts --------------------------------------------------------------------------------------------------
P.part(
    "jack_635",
    "6.35 mm jack socket (MIC, headphones)",
    "socket",
    dict(dia=an(10.4, "collar", 0.8), protrude=est(0.8, "a low black collar", 0.5)),
    dims=dict(hole_dia=photo(6.35, "std:6.35 mm jack", "plug diameter", 0.1), hole_depth=est(12, "dark", 5)),
    profile=dict(
        what="round collar with the hole",
        c="photo",
        src="ANGLE",
        tol=0.6,
        solids=[
            dict(rz=[[3.2, -3], [5.2, -3], [5.2, 0.5], [4.9, 0.8], [3.2, 0.8], [3.2, -3]]),
            dict(cyl=[6.6, 0.2], at=[0, 0, -3], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="black plastic",
    colour="#151314",
    finish="satin",
    refs=[
        ("ANGLE", "both ends of the front wall"),
        ("DJBOOTH", "two 6.35 mm jacks at the front, each with its volume knob"),
        ("DJTT", "review text on the sockets"),
    ],
    build=["Ring 10.4 mm wide with a 6.35 mm hole."],
    unknown=["nut or no nut", "no straight front picture"],
)
P.part(
    "front_knob",
    "Level knob at the front, red",
    "knob",
    dict(dia=an(9.2, "at the panel", 0.8), protrude=an(7.6, "tip to panel", 1.0), top_dia=an(8.0, "front end", 0.8)),
    dims=dict(panel_hole_dia=an(11.0, "dark ring round the knob", 1.0)),
    profile=dict(
        what="smooth bullet",
        c="photo",
        src="ANGLE",
        tol=0.8,
        solids=[
            dict(rz=[[4.6, -2], [4.6, 0], [4.5, 3.0], [4.2, 5.6], [3.5, 6.9], [2.2, 7.45], [0, 7.6]]),
            dict(cyl=[11.0, 0.1], at=[0, 0, -0.05], colour="#050505"),
        ],
    ),
    look=dict(type="knob", style="knob_bullet smooth", cap_color="#b8282c", body_color="#a81f22"),
    material="hard plastic",
    colour="#a81f22",
    finish="red metallic, gloss",
    motion=dict(kind="rotate", axis="y", range_deg=None),
    refs=[
        ("ANGLE", "one knob beside each jack"),
        ("DJBOOTH", "volume knob for MIC and headphones"),
        ("DJTT", "review text on the front"),
    ],
    build=["Turn the bullet outline.", "Dark ring 11 mm wide round it."],
    unknown=["pointer mark", "exact outline: only seen from above at an angle"],
)
RP = lambda x, z, tx=0.3: (rr(x, "rear picture through its camera", tx), rr(z, "rear picture through its camera", tx))
for col, nam, code in (("red", "right", "#c8202c"), ("white", "left", "#e9e6e4")):
    P.part(
        f"rca_{col}",
        f"RCA socket, {col} ring ({nam} channel)",
        "socket",
        dict(dia=rr(8.4, "metal barrel (standard 8.3)", 0.2), protrude=est(8.5, "usual RCA socket from its panel", 1.5)),
        dims=dict(
            ring_dia=rr(5.95, "coloured insulator", 0.2),
            hole_dia=rr(3.2, "centre hole", 0.2),
            bush_dia=rr(9.0, "black bush behind the barrel", 0.3),
        ),
        profile=dict(
            what="barrel with the coloured insulator; the base is the panel",
            c="photo",
            src="REAR",
            tol=0.3,
            solids=[
                dict(rz=[[2.98, 0], [4.2, 0], [4.2, 8.3], [4.0, 8.5], [2.98, 8.5], [2.98, 0]], metal=True, colour="#b9babd"),
                dict(rz=[[1.6, 0], [2.97, 0], [2.97, 8.1], [1.6, 8.1], [1.6, 0]], colour=code),
                dict(cyl=[3.2, 1.0], colour="#0a0a0a"),
                dict(cyl=[9.0, 0.8], colour="#0d0d0e"),
            ],
        ),
        look=dict(type="socket", style=f"rca_{col}"),
        material="nickel-plated metal, plastic insulator",
        colour=code,
        finish="bright barrel",
        refs=[("REAR", "MASTER OUT pair straight from behind"), ("DJTT", "rear panel strip"), ("DJBOOTH", "RCA master output")],
        build=["Metal barrel 8.4 mm wide.", f"{col.title()} insulator with a 3.2 mm hole.", "Black bush 9 mm wide behind it."],
        same_as="rca_red" if col == "white" else None,
        unknown=["how far it stands out"],
    )
P.part(
    "rca_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=rr(6.1, "head", 0.3), h=est(1.6, "low round head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(3.0, "usual cross", 0.5)),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("REAR", "head above and between the two sockets"), ("DJTT", "rear panel strip")],
    build=["Round head 6.1 mm wide with a cross."],
    profile=dict(
        what="low round head",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(rz=[[3.05, 0], [3.0, 0.8], [2.3, 1.4], [0, 1.6]]),
            dict(box=[3.0, 0.7, 1.2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 3.0, 1.2], at=[0, 0, 0.8], cut=True),
        ],
    ),
    unknown=["thread"],
)
P.part(
    "trim_knob",
    "Touch sensor trim (small sunk knob)",
    "knob",
    dict(dia=rr(5.9, "black cap", 0.3), protrude=est(1.0, "nearly level with the panel", 1.0)),
    dims=dict(ring_dia=rr(7.4, "hole or ring round it", 0.3), notch_w=est(0.8, "small notch at the top", 0.3)),
    profile=dict(
        what="low cap with a notch",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(cyl=[7.4, 0.15], colour="#050506"),
            dict(rz=[[2.95, 0], [2.95, 0.8], [2.7, 1.0], [0, 1.0]]),
            dict(box=[0.7, 1.6, 1], at=[0, -2.2, 0.6], cut=True),
        ],
    ),
    look=dict(type="knob", style="trim"),
    material="black plastic",
    colour="#19171a",
    finish="satin",
    motion=dict(kind="rotate", axis="y", range_deg=est(280, "MIN and MAX stand to the lower left and right", 30)),
    refs=[("REAR", "two trims with MIN and MAX"), ("DJBOOTH", "touch sensor knobs at the back"), ("DJTT", "rear panel strip")],
    build=["Low round cap 5.9 mm in a 7.4 mm ring, with a small notch as pointer."],
    unknown=["how far it stands out"],
)
P.part(
    "dc_jack",
    "DC socket 7.5 V",
    "socket",
    dict(w=rr(9.5, "block", 0.3), hgt=rr(11.3, "block", 0.3), protrude=est(0.3, "block level with the panel", 0.5)),
    dims=dict(
        hole_dia=rr(5.95, "round hole", 0.2),
        pin_ring_dia=rr(3.65, "metal round the pin", 0.3),
        hole_above_block_middle=rr(1.1, "hole centre", 0.2),
    ),
    profile=dict(
        what="block with a round hole and a pin",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(box=[9.5, 11.3, 3.3], at=[0, 0, -3]),
            dict(cyl=[5.95, 4], at=[0.0, -1.1, -2.5], cut=True),
            dict(cyl=[2.0, 2.6], at=[0.0, -1.1, -2.6], metal=True, colour="#b9babd"),
        ],
    ),
    look=dict(type="socket", style="dc_barrel"),
    material="black plastic",
    colour="#111012",
    finish="satin",
    refs=[("REAR", "socket above DC 7.5V 1A"), ("DJTT", "rear panel strip"), ("BAX", "power data")],
    build=["Block 9.5 x 11.3 mm with a 5.95 mm hole and a pin."],
    unknown=["pin 2.1 or 2.5 mm"],
)
P.part(
    "power_switch",
    "Slide switch ADAPTOR / OFF / USB",
    "switch",
    dict(w=rr(8.2, "opening", 0.2), hgt=rr(4.2, "opening", 0.2), protrude=est(1.5, "ribbed slider in the opening", 0.8)),
    dims=dict(
        slider_w=rr(2.4, "ribbed slider in its middle position", 0.2),
        slider_hgt=rr(4.0, "slider", 0.3),
        travel_each_way=rr(2.8, "from the three printed dots, 4 mm apart, and the free space", 0.6),
    ),
    profile=dict(
        what="opening with a small ribbed slider",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[dict(box=[8.2, 4.2, 0.1], colour="#060607"), dict(box=[2.4, 3.9, 1.5], bevel=0.2)]
        + [dict(box=[0.3, 5, 0.6], at=[x, 0, 1.2], cut=True) for x in (-0.7, 0, 0.7)],
    ),
    look=dict(type="switch", style="slide_3"),
    material="black plastic",
    colour="#1b1a1c",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=["ADAPTOR", "OFF", "USB"]),
    refs=[("REAR", "switch in OFF, straight from behind"), ("DJTT", "rear panel strip"), ("BAX", "USB or adaptor power")],
    build=["Opening 8.2 x 4.2 mm.", "Ribbed slider 2.4 mm wide in the middle (OFF)."],
    unknown=["how far the slider stands out"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rr(12.1, "metal shell (standard 12.0)", 0.2),
        hgt=rr(10.5, "metal shell (standard 10.7 to 11.0)", 0.3),
        protrude=est(0.3, "about level with the panel", 0.5),
    ),
    dims=dict(
        opening_w=rr(9.4, "inner opening", 0.3),
        opening_hgt=rr(8.4, "inner opening", 0.3),
        tongue_w=photo(5.6, "std:USB type B", "tongue", 0.2),
        tongue_hgt=photo(3.2, "std:USB type B", "tongue", 0.2),
    ),
    profile=dict(
        what="shell with the opening and its tongue",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(box=[12.1, 10.5, 4.3], at=[0, 0, -4], metal=True, colour="#a9abae"),
            dict(
                pts=[[-4.7, 0], [4.7, 0], [4.7, 6.6], [3.1, 8.4], [-3.1, 8.4], [-4.7, 6.6]],
                d=9,
                at=[0, 4.2, 0.4],
                axis=[0, 1, 0],
                turn=0,
                cut=True,
            ),
            dict(box=[5.6, 3.2, 3.9], at=[0, 0, -4], colour="#e6e4e0"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="nickel-plated shell, white tongue",
    colour="#a9abae",
    finish="bright",
    refs=[("REAR", "socket above (DC5V-500mA)"), ("DJTT", "rear panel strip"), ("BAX", "USB connection")],
    build=["Shell 12.1 x 10.5 mm.", "Opening with two cut upper corners.", "White tongue 5.6 x 3.2 mm."],
    unknown=["how deep it sits"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=rr(3.3, "slot, stands upright", 0.2), hgt=rr(7.6, "slot (standard 3 x 7)", 0.2), protrude=est(0.1, "only a hole", 0.1)
    ),
    dims=dict(depth=est(6, "standard slot", 3)),
    look=dict(type="socket", style="kensington"),
    material="hole in the case",
    colour="#050505",
    finish="dark",
    refs=[("REAR", "upright slot beside the lock sign"), ("DJTT", "rear panel strip")],
    build=["Rounded slot 3.3 x 7.6 mm."],
)
P.part(
    "maker_plate",
    "Printed maker field at the rear",
    "label",
    dict(
        w=rr(36.7, "frame of the field", 0.3),
        hgt=rr(15.65, "frame of the field", 0.3),
        protrude=est(0.05, "a print or a thin label", 0.05),
    ),
    look=dict(type="label"),
    material="print or label",
    colour="#2e2428",
    finish="as the panel, light lettering",
    refs=[("REAR", "field with the maker lettering and the serial number"), ("DJTT", "rear panel strip")],
    build=["Leave as a blank zone: maker lettering."],
)

# ---- places: top -----------------------------------------------------------------------------------------------------------
P.place("bottom_case", "body.case", W / 2, D / 2, FOOT, note="lowest point of the case")
P.place("red_frame", "body.frame", W / 2, D / 2, FRAME_LOW, parent="body.case")
P.place("top_cover", "body.plates", W / 2, D / 2, H - P.parts["top_cover"]["size"]["h"], parent="body.frame")
for i, (x, y) in enumerate(((41.9, 30.0), (312.2, 30.0), (41.9, 212.0), (312.2, 212.0))):
    P.place(
        "foot",
        f"body.foot{i + 1}",
        rr(x, "rear pair on the rear picture", 0.5) if i < 2 else est(x, "taken in line with the rear pair", 4),
        est(y, "no picture of the bottom: about 30 mm in from the edge", 15),
        0.0,
        parent="body.case",
    )

SL = lambda n: dict(x=T[n].x, y0=T[n].y0, y1=T[n].y1, w=T[n].w)
back = lambda seen, c0, h: c0 + (seen - c0) * (
    1 - h / 1262.0
)  # straight-on picture: puts a point h above the print back to its true place
POSE = dict(
    low_l=69.0,
    mid_l=59.4,
    high_l=50.9,
    gain_l=48.8,
    gain_r=58.3,
    low_r=56.6,
    mid_r=64.1,
    high_r=51.1,
    ch_l=138.2,
    ch_r=153.9,
    cross=175.9,
    tempo_l=37.4,
    tempo_r=37.4,
)
at = lambda n, v: POSE[n] if TEST else v
for s, deck, n in (("l", "deck_left", 1), ("r", "deck_right", 2)):
    side = "left" if n == 1 else "right"
    m = lambda k: T[f"{k}_{s}"]
    for k, nam, lab in (
        ("loop_set", "Loop set", "LOOP SET"),
        ("loop_minus", "Loop shorter", "−"),
        ("loop_plus", "Loop longer", "+"),
    ):
        P.put("key_16", f"{deck}.{k}", m(k), deck, f"{nam}, {side} deck", label=lab)
    P.put("key_8", f"{deck}.nudge_minus", m("nudge_minus"), deck, f"Pitch bend down, {side} deck", label="−")
    P.put("key_14", f"{deck}.sync", m("sync"), deck, f"Sync, {side} deck", label="SYNC")
    P.put("key_8", f"{deck}.nudge_plus", m("nudge_plus"), deck, f"Pitch bend up, {side} deck", label="+")
    P.put(
        "tempo_cap",
        f"{deck}.tempo",
        (T[f"slot_tempo_{s}"].x, fl(at(f"tempo_{s}", 37.4), "middle position, true place of the ridge", 0.3)),
        deck,
        f"Tempo fader, {side} deck",
        label="TEMPO",
        slot=SL(f"slot_tempo_{s}"),
        scale=dict(
            x0=22.15 if n == 1 else 312.4,
            x1=41.1 if n == 1 else 331.35,
            y0=14.51,
            y1=59.71,
            ticks_note="11 ticks on each side, drawn as prints",
        ),
    )
    P.put("jog_rim", f"{deck}.jog", (JX[s], JY), deck, f"Jog wheel, {side} deck")
    P.place("jog_base", f"{deck}.jog_base", JX[s], JY, H, parent="body.plates")
    P.place(
        "jog_plate",
        f"{deck}.jog_plate",
        JX[s],
        JY,
        H + JOGTOP - JOGPLATE,
        parent=f"{deck}.jog",
        rot=(1.6 if n == 1 else 1.0) if TEST else None,
    )
    for i, a in enumerate((0, 120, 240)):
        x, y = polar(float(JX[s]), float(JY), 13.6, a)
        P.place(
            "jog_screw",
            f"{deck}.jog_screw{i + 1}",
            fl(x, "13.6 mm from the middle", 0.2),
            fl(y, "13.6 mm from the middle", 0.2),
            H + JOGTOP - 0.55,
            parent=f"{deck}.jog_plate",
            face="top",
            rot=[8, 25, -20][i],
        )
    P.put("key_24", f"{deck}.play", m("play"), deck, f"Play / pause, {side} deck", light=LIT["blue"], sublabel="|◄")
    P.put("key_cue", f"{deck}.cue", m("cuekey"), deck, f"Cue, {side} deck", light=LIT["green"], label="CUE", sublabel="◄◄")
    P.put(
        "key_cue",
        f"{deck}.cup",
        m("cup"),
        deck,
        f"Cue and play on release, {side} deck",
        light=LIT["green"],
        label="CUP",
        sublabel="►►",
    )
    P.put(
        "key_20", f"mixer.filter_{n}", m("filter"), "mixer", f"Filter by the jog, {side} deck", light=LIT["blue"], label="FILTER"
    )
    P.put("key_20", f"mixer.phones_{n}", m("cue"), "mixer", f"Headphones cue, {side} deck", light=LIT["blue"])
    for k, nam in (("low", "LOW"), ("mid", "MID"), ("high", "HIGH"), ("gain", "GAIN")):
        P.put(
            "eq_cap",
            f"mixer.{k}_{n}",
            (T[f"slot_{k}_{s}"].x, fl(at(f"{k}_{s}", 60.5), "middle position, true place of the cap", 0.4)),
            "mixer",
            f"{nam}, {side} deck",
            label=nam,
            slot=SL(f"slot_{k}_{s}"),
        )
    P.put(
        "fader_cap",
        f"mixer.channel_{n}",
        (T[f"slot_ch_{s}"].x, fl(at(f"ch_{s}", 153.8), "middle position, true place of the cap", 0.3)),
        "mixer",
        f"Channel fader, {side} deck",
        slot=SL(f"slot_ch_{s}"),
    )
    for i in range(5):
        P.put(
            "channel_led",
            f"mixer.led_{n}_{i + 1}",
            T[f"led_{s}{i}"],
            "mixer",
            f"Level lamp {i + 1} from the rear, {side} deck",
            light=("#ff3b30", "#ffb84a", "#d7e34a", "#d7e34a", "#d7e34a")[i],
            inside=True,
        )
    for i in range(7):
        P.put(
            "meter_bar",
            f"mixer.meter_{'LR'[n - 1]}{i + 1}",
            T[f"seg_{s}{i + 1}"],
            "mixer",
            f"Output level {'LR'[n - 1]}, bar {i + 1} from the left",
            light=("#7fd84a",) * 4 and ("#7fd84a", "#7fd84a", "#7fd84a", "#7fd84a", "#ffb84a", "#ff3b30", "#ff3b30")[i],
            label="LR"[n - 1] if i == 0 else None,
        )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (fl(at("cross", 177.0), "middle position, true place of the cap", 0.3), T["slot_cross"].y),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["slot_cross"].y, x0=T["slot_cross"].x0, x1=T["slot_cross"].x1, w=T["slot_cross"].h),
)
P.put("knob", "mixer.fx_level_1", T["knob_fx1"], "mixer", "Effect amount, left", label="DRY / WET(FX1)")
P.put("knob", "mixer.fx_level_2", T["knob_fx2"], "mixer", "Effect amount, right", label="DRY / WET(FX2)")
P.put("knob", "mixer.output", T["knob_out"], "mixer", "Output level", label="OUTPUT")
P.put("key_round", "mixer.fx_1", T["fx1"], "mixer", "Effect 1 on or off", label="FX 1")
P.put("key_round", "mixer.fx_2", T["fx2"], "mixer", "Effect 2 on or off", label="FX 2")
P.put("key_16", "browse.song_list", T["song_list"], "browse", "Song list", label="SONG LIST")
P.put("key_16", "browse.shift", T["shift"], "browse", "Shift: second use of the keys on the same grey ground", label="SHIFT")
P.put(
    "key_cross",
    "browse.cross",
    (CH.x + 0.06, CV.y),
    "browse",
    "Browse up and down, load left and right",
    label="UP",
    sublabel="DOWN",
    slot=dict(x=CV.x, y0=T["open_cross"].y0 + 0.4, y1=T["open_cross"].y1 - 0.4, w=fl(8.0, "opening round the arm", 0.2)),
)
P.put("status_lamp", "browse.status", T["status"], "browse", "Status window with a small platter sign")

# ---- places: rear and front ------------------------------------------------------------------------------------------------
rear = dict(face="rear", face_y=PANEL_R)
P.put("rca_red", "rear.master_r", RP(230.76, 16.05), "rear", "Master out, right", label="MASTER OUT", **rear)
P.put("rca_white", "rear.master_l", RP(216.71, 16.05), "rear", "Master out, left", **rear)
P.place("rca_screw", "rear.rca_screw", *[RP(223.72, 19.77)[0], PANEL_R, RP(223.72, 19.77)[1]], face="rear")
P.put("trim_knob", "rear.touch_1", RP(176.57, 16.48), "rear", "Touch sensor level, one deck", label="TOUCH SENSOR LEVEL", **rear)
P.put("trim_knob", "rear.touch_2", RP(156.77, 16.49), "rear", "Touch sensor level, the other deck", **rear)
P.put("dc_jack", "rear.dc", RP(136.76, 15.07), "rear", "DC in 7.5 V", label="DC 7.5V 1A", **rear)
P.put(
    "power_switch",
    "rear.power",
    RP(116.80, 14.41),
    "rear",
    "Power source: ADAPTOR, OFF or USB",
    label="ADAPTOR",
    sublabel="USB",
    **rear,
)
P.put("usb_b", "rear.usb", RP(96.63, 15.26), "rear", "USB", label="(DC5V-500mA)", **rear)
P.put("kensington", "rear.lock", RP(248.65, 17.82), "rear", "Security slot", **rear)
P.put("maker_plate", "rear.maker_plate", RP(279.25, 14.48), "rear", "Maker field, left blank", **rear)
FP = lambda x, z: (
    an(x, "laid out through the solved camera on the front panel", 1.0),
    an(z, "laid out through the solved camera on the front panel", 1.0),
)
front = dict(face="front", face_y=PANEL_F)
P.put("jack_635", "front.mic", FP(37.7, 16.5), "front", "Microphone in", **front)
P.put("front_knob", "front.mic_level", FP(65.4, 16.0), "front", "Microphone level", **front)
P.put("front_knob", "front.phones_level", FP(288.8, 16.0), "front", "Headphones level", **front)
P.put("jack_635", "front.phones", FP(314.5, 16.4), "front", "Headphones", **front)

# ---- printing on the plates ------------------------------------------------------------------------------------------------
WHITE, GREY, FIELD, DARK = "#f0f0f2", "#a6a8b4", "#54596f", "#4a4b4a"
KL, PL = float(KEY), round(PT + 0.03, 2)


def say(t, x0, y0, x1, y1, src="FLAT", size=None, **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(size or y1 - y0, 2), color=k.pop("color", WHITE), **k)


def line(points, w, src="FLAT", **k):
    x, y = [p[0] for p in points], [p[1] for p in points]
    P.print("printed_line", [min(x), min(y), max(x), max(y)], src, points=points, line_mm=w, color=k.pop("color", WHITE), **k)


def fill(x0, y0, x1, y1, color, src="FLAT", r=0.2, **k):
    P.print("printed_fill", [x0, y0, x1, y1], src, color=color, corner_r=r, **k)


def arc(cx, cy, r_outer, w, a0, a1, src="FLAT", **k):
    P.print(
        "printed_arc",
        [round(cx - r_outer, 2), round(cy - r_outer, 2), round(cx + r_outer, 2), round(cy + r_outer, 2)],
        src,
        centre=[cx, cy],
        r_outer=r_outer,
        w_centre=w,
        w_ends=w,
        arcs=[dict(a0=a0, a1=a1, w0=w, w1=w)],
        color=k.pop("color", WHITE),
        **k,
    )


def spots(points, dia, src="FLAT", **k):
    x, y = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_dots",
        [round(min(x) - dia / 2, 2), round(min(y) - dia / 2, 2), round(max(x) + dia / 2, 2), round(max(y) + dia / 2, 2)],
        src,
        points=points,
        dot_mm=dia,
        color=k.pop("color", WHITE),
        **k,
    )


for t, *q in (
    ("TEMPO", 25.62, 4.38, 37.38, 6.88),
    ("TEMPO", 315.88, 4.25, 327.63, 6.75),
    ("DRY / WET(FX1)", 80.75, 7.5, 104.76, 10.5),
    ("DRY / WET(FX2)", 108.25, 7.5, 132.38, 10.5),
    ("OUTPUT", 276.75, 7.5, 290.38, 10.0),
    ("FX 1", 141.38, 10.75, 147.62, 13.13),
    ("FX 2", 204.88, 10.5, 212.26, 13.12),
    ("SONG LIST", 168.25, 11.62, 185.12, 14.12),
    ("OUTPUT LEVEL", 233.75, 9.62, 258.0, 12.13),
    ("L", 222.88, 14.12, 224.5, 16.74),
    ("R", 222.62, 19.88, 224.62, 22.5),
    ("LOOP SET", 62.38, 35.12, 77.88, 37.63),
    ("LOOP SET", 275.75, 35.12, 291.38, 37.63),
    ("EQ", 106.62, 32.62, 110.88, 35.37),
    ("EQ", 242.5, 32.5, 246.88, 35.38),
    ("LOW", 89.5, 36.4, 96.12, 38.6),
    ("MID", 106.0, 36.4, 111.5, 38.6),
    ("HIGH", 121.25, 36.4, 128.26, 38.6),
    ("GAIN", 140.5, 36.4, 148.74, 38.6),
    ("GAIN", 204.5, 36.4, 212.74, 38.6),
    ("LOW", 225.38, 36.4, 232.12, 38.6),
    ("MID", 241.88, 36.4, 247.5, 38.6),
    ("HIGH", 257.12, 36.4, 264.13, 38.6),
    ("UP", 174.88, 30.5, 178.5, 32.62),
    ("DOWN", 172.0, 61.5, 181.25, 63.75),
    ("LOAD", 161.12, 36.88, 169.0, 39.0),
    ("1", 164.5, 39.88, 165.38, 41.88),
    ("LOAD", 184.25, 36.75, 192.13, 39.0),
    ("2", 187.38, 39.75, 188.88, 42.0),
    ("SYNC", 27.5, 68.62, 36.12, 71.0),
    ("SYNC", 317.38, 68.62, 326.0, 71.0),
):
    say(t, *q)
for x0, x1, y in ((68.75, 71.63, 52.25), (282.0, 284.88, 52.25), (15.25, 18.13, 69.4), (305.25, 308.13, 69.4)):
    say("−", x0, y, x1, y + 0.5)
for x0, x1, y0, y1 in (
    (68.75, 71.63, 67.38, 70.26),
    (282.0, 284.88, 67.38, 70.26),
    (45.38, 48.26, 68.38, 71.26),
    (335.0, 337.88, 68.38, 71.26),
):
    say("+", x0, y0, x1, y1)
for a, b, c, d in (
    (92.4, 104.3, 112.7, 125.3),
    (227.7, 239.8, 248.2, 260.9),
):  # brackets that tie LOW, MID and HIGH to the word EQ
    line([[a, 34.95], [a, 33.65], [b, 33.65]], 0.35, note="bracket beside EQ")
    line([[c, 33.65], [d, 33.65], [d, 34.95]], 0.35, note="bracket beside EQ")
for xs in (
    (85.6, 90.0, 95.6, 100.0),
    (101.6, 106.0, 111.6, 116.0),
    (117.6, 122.0, 127.6, 132.0),
    (137.6, 142.0, 147.6, 152.0),
    (201.5, 205.9, 211.5, 215.9),
    (221.4, 225.9, 231.4, 235.8),
    (237.4, 241.8, 247.4, 251.8),
    (253.4, 257.9, 263.4, 267.8),
):
    for i in range(11):
        y = round(44.86 + 3.01 * i, 2)
        line([[xs[0], y], [xs[1], y]], 0.45)
        line([[xs[2], y], [xs[3], y]], 0.45)
spots([[84.44, 59.85], [133.1, 59.85], [220.3, 59.85], [268.94, 59.85]], 1.3, note="middle position of LOW, MID and HIGH")
for xs in ((22.15, 29.1, 34.2, 41.1), (312.4, 319.26, 324.5, 331.35)):
    for i in range(11):
        y = round(14.51 + 4.52 * i, 2)
        line([[xs[0], y], [xs[1], y]], 0.45)
        line([[xs[2], y], [xs[3], y]], 0.45)
spots([[20.3, 37.07], [43.2, 37.1], [310.57, 37.07], [333.4, 37.0]], 1.35, note="middle position of the tempo faders")
for xs in ((143.9, 153.5, 159.0, 168.6), (184.85, 194.4, 199.95, 209.5)):
    for i in range(11):
        y = round(124.3 + 6.0 * i, 2)
        line([[xs[0], y], [xs[1], y]], 0.45)
        line([[xs[2], y], [xs[3], y]], 0.45)
for x in (154.38, 176.9, 199.37):
    line([[x, 208.1], [x, 216.9]], 0.45)
    line([[x, 224.0], [x, 232.6]], 0.45)
for x, y in ((88.2, 27.0), (115.7, 27.0), (278.9, 26.9)):
    arc(x, y, 0.85, 0.4, 0, 360, note="open ring: turned down")
spots([[97.3, 26.9], [124.8, 26.9], [288.0, 26.8]], 1.6, note="full dot: turned up")

# grey grounds that show the second use of a key with SHIFT
f = T["field_shift"]
fill(f.x0, f.y0, f.x1, f.y1, "#707b95", r=1.4, note="ground round the SHIFT key")
say("SHIFT", 172.75, 68.72, 179.84, 70.79)
for n, t, q in (
    ("play_l", "|◄", (34.9, 229.1, 37.0, 231.5)),
    ("cue_l", "◄◄", (66.1, 227.1, 69.1, 229.1)),
    ("cup_l", "►►", (91.9, 227.1, 95.1, 229.1)),
    ("play_r", "|◄", (260.75, 229.1, 262.87, 231.5)),
    ("cue_r", "◄◄", (291.9, 227.1, 295.0, 229.1)),
    ("cup_r", "►►", (317.9, 227.1, 321.0, 229.1)),
):
    f = T[f"field_{n}"]
    fill(f.x0, f.y0, f.x1, f.y1, FIELD, r=0.4, note="ground of the second use with SHIFT")
    say(t, *q)


def headphones(cx, cy, r, w, box, cup, color, **k):
    """band as an arc, two cushions and two outer shells; all in mm from the middle of the band"""
    arc(cx, cy, r, w, -112, 112, color=color, icon="headphones", **k)
    for s in (-1, 1):
        fill(
            *[
                round(v, 2)
                for v in (min(cx + s * box[0], cx + s * box[1]), cy + box[2], max(cx + s * box[0], cx + s * box[1]), cy + box[3])
            ],
            color,
            r=0.1,
            icon="headphones",
            **k,
        )
        fill(
            *[
                round(v, 2)
                for v in (min(cx + s * cup[0], cx + s * cup[1]), cy + cup[2], max(cx + s * cup[0], cx + s * cup[1]), cy + cup[3])
            ],
            color,
            r=0.4,
            icon="headphones",
            **k,
        )


headphones(336.37, 231.3, 4.43, 0.66, (1.18, 2.33, -0.75, 4.0), (2.52, 3.32, -0.1, 3.35), WHITE)
arc(19.3, 228.95, 1.55, 1.5, 0, 360, icon="microphone", note="head of the microphone, a full disc 3.1 mm wide")
line(
    [[18.45, 230.25], [16.2, 233.65]],
    2.2,
    icon="microphone",
    polygon=[[17.55, 229.35], [19.65, 230.65], [16.9, 234.1], [15.35, 233.2]],
    note="body: the polygon gives its true corners",
)
line([[16.0, 233.9], [16.05, 235.2], [15.7, 235.95], [14.95, 236.6]], 0.5, icon="microphone", note="cable")

# prints on the keys (level: the top of the key)
for dx, n in ((0.0, "l"), (226.0, "r")):
    fill(25.7 + dx, 213.4, 45.9 + dx, 224.0, "#585857", r=0.9, level=KL, note="dark window of the play key")
    line(
        [[33.6 + dx, 215.8], [33.6 + dx, 221.7], [39.6 + dx, 218.75], [33.6 + dx, 215.8]],
        0.7,
        level=KL,
        color="#dadae4",
        polygon=[[33.3 + dx, 215.4], [33.3 + dx, 222.1], [40.2 + dx, 218.75]],
        note="play sign: a full triangle",
    )
    for t, x0, wx0, wx1 in (("CUE", 59.0, 61.75, 72.62), ("CUP", 85.1, 87.88, 99.0)):
        fill(
            round(x0 + dx, 2),
            214.9,
            round(x0 + 17.0 + dx, 2),
            222.5,
            "#585857",
            r=0.8,
            level=KL,
            note=f"dark window of the {t} key",
        )
        say(t, round(wx0 + dx, 2), 216.62, round(wx1 + dx, 2), 220.75, level=KL, color="#dadae4")
for cx in (155.12, 199.12):
    headphones(cx, 95.85, 3.98, 0.35, (1.1, 2.03, -0.45, 3.7), (2.35, 2.95, 0.05, 3.0), DARK, level=KL)
say("FILTER", 128.3, 94.55, 136.9, 96.4, level=KL, color=DARK)
say("FILTER", 217.0, 94.55, 225.8, 96.4, level=KL, color=DARK)
for cx, s in ((121.0, 1), (232.8, -1)):  # quarter of a platter with a double arrow; mirrored on the right key
    deg = (0, 90) if s == 1 else (-90, 0)
    arc(
        cx,
        99.06,
        6.0,
        2.55,
        *deg,
        level=KL,
        color="#545452",
        icon="quarter platter",
        note="full quarter disc r 6.0 with a light lens-shaped field at r 3.2 to 0.6 and ten light dots 0.4 mm wide",
    )
    line(
        [[round(cx + s * 0.35, 2), 98.9], [round(cx + s * 1.0, 2), 98.9]], 0.5, level=KL, color="#545452", icon="quarter platter"
    )
    spots(
        [
            [round(cx + s * a, 2), b]
            for a, b in (
                (0.48, 94.44),
                (1.02, 95.29),
                (2.44, 94.15),
                (2.46, 95.13),
                (2.52, 96.1),
                (4.38, 95.83),
                (3.88, 96.71),
                (3.42, 97.58),
                (5.13, 98.29),
                (4.31, 98.81),
            )
        ],
        0.4,
        level=KL,
        color="#e6e6ec",
        icon="quarter platter",
    )
    line(
        [[round(cx + s * a, 2), b] for a, b in ((5.3, 94.0), (6.1, 95.2), (6.75, 96.5), (7.1, 98.3))],
        0.35,
        level=KL,
        color=DARK,
        icon="double arrow",
        note="arrow heads 1.2 mm wide at both ends",
    )

# status window: a small platter
SX, SY = float(T["status"].x), float(T["status"].y)
spots(
    [polar(SX, SY, r, a + 30 * i) for i in range(12) for r, a in ((4.9, 3.7), (4.05, -3.0), (3.27, -13.2))],
    0.4,
    color="#3a3c44",
    note="12 bent rows of three dots",
)
arc(SX, SY, 0.88, 0.85, 0, 360, color="#141416", note="black dot 1.75 mm wide in the middle")
for a in (60, 180, 300):
    arc(
        SX,
        SY,
        2.67,
        0.75,
        a - 34,
        a + 34,
        color="#17171c",
        note="dark lens: outer edge r 2.67, inner edge a flat arc 1.55 mm from the middle, ends at +-44 degrees",
    )

# jog plates (level: the top of the plate); angles clockwise from the rear
for s in "lr":
    cx, cy = float(JX[s]), float(JY)
    turn = (1.6 if s == "l" else 1.0) if TEST else 0.0
    spots(
        [
            polar(cx, cy, r, a + 30 * i + turn)
            for i in range(12)
            for r, a in ((27.71, 16.85), (31.92, 23.83), (36.49, 29.12), (41.30, 33.21), (46.27, 36.43))
        ],
        1.5,
        level=PL,
        color="#101012",
        note="12 bent rows of five dots",
    )
    arc(cx, cy, 23.3, 0.3, 0, 360, level=PL, color="#101012", note="outer ring line of the middle")
    for i in range(1, 16):
        r = round(23.3 - 0.75 * i, 2)
        c = (r * r + 59.1**2 - 47.0**2) / (2 * r * 59.1)
        if c < 1:
            q = round(math.degrees(math.acos(max(-1, c))), 2)
            P.print(
                "printed_arc",
                [round(cx - r, 2), round(cy - r, 2), round(cx + r, 2), round(cy + r, 2)],
                "FLAT",
                level=PL,
                centre=[cx, cy],
                r_outer=r,
                w_centre=0.32,
                w_ends=0.32,
                color="#101012",
                arcs=[dict(a0=a - q + turn, a1=a + q + turn, w0=0.32, w1=0.32) for a in (60, 180, 300)],
                note="ring lines, only inside three arcs of radius 47",
            )
    for a in (60, 180, 300):
        px, py = polar(cx, cy, 59.1, a + turn)
        arc(
            px,
            py,
            47.15,
            0.3,
            a + 180 + turn - 21.6,
            a + 180 + turn + 21.6,
            level=PL,
            color="#101012",
            note="edge of the free three-armed field",
        )
    P.brand([round(cx - 5.3, 2), 142.4, round(cx + 5.3, 2), 152.0], "FLAT", "lit maker sign in the middle of the jog", level=PL)
P.brand([45.8, 11.0, 79.5, 26.3], "FLAT", "maker lettering, left rear")
P.brand([159.2, 107.9, 196.5, 115.6], "FLAT", "model name with a swirl, middle")

# ---- printing on the rear panel (x, z; it lies about 9 mm behind the edge of the frame) ---------------------------------------------
for t, *q in (
    ("MASTER OUT", 214.3, 8.5, 232.5, 10.8),
    ("MIN", 179.0, 9.8, 183.0, 11.5),
    ("MAX", 170.0, 9.8, 174.6, 11.5),
    ("MIN", 159.1, 9.8, 163.0, 11.5),
    ("MAX", 150.1, 9.8, 154.7, 11.5),
    ("TOUCH SENSOR LEVEL", 152.3, 7.0, 180.9, 9.0),
    ("DC 7.5V⎓1A", 128.7, 7.0, 144.8, 8.95),
    ("ADAPTOR", 120.0, 20.2, 130.7, 22.2),
    ("OFF", 113.9, 20.2, 118.6, 22.2),
    ("USB", 107.1, 20.2, 112.1, 22.2),
    ("(DC5V-500mA)", 88.7, 7.1, 104.2, 9.0),
):
    say(t, *q, src="REAR", face="rear", color="#d8d4d6")
spots(
    [[120.8, 19.2], [116.8, 19.2], [112.9, 19.2]],
    1.0,
    src="REAR",
    face="rear",
    color="#d8d4d6",
    note="the three places of the switch",
)
for x in (176.57, 156.77):
    line(
        [[round(x + 3.4, 2), 12.6], [round(x + 3.0, 2), 13.3]],
        0.4,
        src="REAR",
        face="rear",
        color="#d8d4d6",
        note="end tick of the trim",
    )
    line(
        [[round(x - 3.4, 2), 12.6], [round(x - 3.0, 2), 13.3]],
        0.4,
        src="REAR",
        face="rear",
        color="#d8d4d6",
        note="end tick of the trim",
    )
    line([[x, 21.0], [x, 22.0]], 0.4, src="REAR", face="rear", color="#d8d4d6", note="middle tick of the trim")
P.print(
    "printed_icon", [122.3, 9.2, 130.6, 12.3], "REAR", face="rear", icon="polarity of the DC plug: centre plus", color="#d8d4d6"
)
P.print("printed_icon", [240.0, 8.1, 245.3, 15.7], "REAR", face="rear", icon="padlock (draw a plain one)", color="#d8d4d6")
P.print("printed_icon", [313.9, 11.7, 320.5, 17.0], "REAR", face="rear", icon="CE sign", color="#d8d4d6")
P.print("printed_icon", [302.9, 7.9, 309.9, 18.4], "REAR", face="rear", icon="crossed-out bin with a bar below", color="#d8d4d6")
P.print(
    "printed_frame",
    [32.4, 16.1, 86.7, 22.7],
    "REAR",
    face="rear",
    line_mm=0.3,
    color="#d8d4d6",
    note="frame with two lines of small warning text",
)
P.print(
    "printed_frame",
    [32.7, 6.3, 74.6, 15.4],
    "REAR",
    face="rear",
    line_mm=0.3,
    color="#d8d4d6",
    note="frame with the word CAUTION, two warning triangles and small text",
)
say("CAUTION", 44.0, 12.6, 63.0, 14.6, src="REAR", face="rear", color="#d8d4d6", note="place inside the frame read to 1 mm")
P.brand([260.9, 6.65, 297.6, 22.3], "REAR", "maker name, address and serial number", face="rear")

# ---- variants, gaps, brief -------------------------------------------------------------------------------------------------
P.extra["variants"] = [
    dict(name="Typhoon", colours="red frame and red caps", measured=True),
    dict(
        name='Typhoon "Murasaki" edition',
        colours="purple (the word in the sales titles); probably the same parts in another colour",
        measured=False,
        pages=["https://www.ebay.com/itm/386593535405", "https://www.ebay.de/itm/205848542215"],
    ),
]
P.extra["sister_unit"] = dict(
    id="vestax-spin",
    same_size="published 354 x 240 x 35 mm for the Spin, measured 354.0 x 242.1 x 35.6 mm (without feet) for the Typhoon",
    proof="only sizes: no picture of the Spin could be opened from here, so no piece is proven to be the same",
)
P.gaps = [
    "No picture of the bottom could be opened: feet along the depth, screws, vents and labels below are not known.",
    "No picture of the inside was found.",
    "No straight picture of the front, the left or the right end: front parts come from the three-quarter picture (+-1 mm), both ends from their outline on the rear picture.",
    "The maker's quick start guide and manual are on hosts that are closed from here (serato.com downloads, archive.org, manualslib.com, elektrotanya.com); no drawing with sizes was seen.",
    "Spare parts: one shop lists a Vestax fader knob s2677s (audiolights.gr), its picture could not be opened, so it is not known which of the three caps it is.",
    "Lower edge of the jog rim: 1.5 mm above the print on the three-quarter picture, 3.0 mm on the rear picture; both jogs are drawn with 3.0.",
    "The size 380 x 265 x 47 mm that circulates is wrong for this unit; no page of the maker with a size could be opened.",
]
P.brief = dict(
    summary="Small two-deck, two-channel controller: red metallic frame with a cross bar, two black mirror-gloss plates, white glowing keys, red bullet knobs and fader caps, spun metal jogs on blue glowing discs.",
    start_from="No built unit shares its parts. The Spin of the same maker has the same published size and may share the case (not proven on pictures).",
    new_shapes=[
        "Red frame with two windows, 0.7 mm proud of the plates.",
        "Case that curves in all round to a small flat bottom, with a recessed socket wall at the rear and at the front.",
        "Flat keys level with the gloss plate, each in a bright-edged opening.",
        "Bullet knob with 18 round-ended flutes that dips into a wide hole.",
        "Three fader caps: small cone with two flats, long grooved bar, tempo cap with hollow faces.",
        "Jog: frosted disc with an upright glowing wall, thin spun metal plate, print of 60 dots and ring lines.",
    ],
)
P.play = [
    "TEMPO faders: speed of each deck. - and + beside SYNC: bend the pitch; SYNC: match the beats.",
    "LOOP SET with - and +: loop on, shorter, longer.",
    "LOW, MID, HIGH, GAIN: faders, not knobs, for each channel.",
    "FX 1, FX 2 with DRY / WET: effect on and its amount.",
    "SONG LIST, cross key: browse up and down, load left and right.",
    "FILTER: the jog turns the filter while it is held. Headphones keys: listen to that deck.",
    "Jog: scratch on the metal plate, bend on the rim.",
    "Play, CUE and CUP; with SHIFT back to the start, search back, search forward.",
    "MIC and headphones level: red knobs at the front.",
]

# ---- cameras ---------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note="")
P.camera_file("ANGLE", "work/cam-hero.json", note="matched against the straight-on picture on printed marks and pieces")

if __name__ == "__main__":
    out = [a for a in sys.argv[1:] if not a.startswith("-")]
    sys.exit(0 if P.write(out[0] if out else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1)
