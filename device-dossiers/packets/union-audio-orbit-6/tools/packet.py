"""Union Audio orbit.6 packet (six channel rotary rack mixer, 4 U).
Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

How the unit lies in this file: on its back, controls up. x = to the right, y = from the upper edge of the front panel (as mounted in a rack) toward the
lower edge = toward the player, z = up, out of the front panel. The sockets point DOWN: they are pieces with face="bottom" and are listed once more, with
their printing, under "bottom_panel" in dossier.json. The rear is measured from behind: x_rear = 482.5 - x."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "union-audio-orbit-6"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
WORK = f"{P.raw}/work"

# ---- sources ---------------------------------------------------------------------------------------------------------------
G = "manual/orbit.6_User_Guide_Issue_2.pdf"
P.source("FRONTD", G, page=9, title="orbit.6 user guide p.9: front view line drawing (8.856 px per mm)", tag="drw", tol=0.1)
P.source("REARD", G, page=9, title="orbit.6 user guide p.9: rear view line drawing (8.857 px per mm)", tag="drw", tol=0.1)
P.source(
    "DIM",
    G,
    page=25,
    title="orbit.6 user guide p.25: dimension drawing, front, lower side and right end (3.782 px per mm)",
    tag="drw",
    tol=0.2,
)
P.source("SPEC", G, page=20, title="orbit.6 user guide p.20: specifications")
P.source("GDESC", G, page=6, title="orbit.6 user guide p.6: description; 6 mm 5083 aluminium front, 1.5 mm Zintec case")
P.source("GCH", G, page=11, title="orbit.6 user guide p.10 to 12: channel controls and channel meter")
P.source("GMAS", G, page=14, title="orbit.6 user guide p.13 and 14: master section, VU meters, booth, phones")
P.source("GREAR", G, page=16, title="orbit.6 user guide p.12 and 15 to 17: rear panel connections")
P.source("GPSU", G, page=22, title="orbit.6 user guide p.22: Europa power supply, pictures")
P.source("GCABLE", G, page=23, title="orbit.6 user guide p.23: cable between Europa and orbit.6")
P.source("PSUD", G, page=26, title="orbit.6 user guide p.26: dimension drawing of the Europa power supply", tag="drw", tol=0.5)
P.source("PSUPDF", "manual/europa-specifications.pdf", title="Union Audio: Europa specifications")
P.source(
    "EQG",
    "manual/Union_Audio_Orbit.6_EQ_XFDR_User_Guide_Iss_1.1.pdf",
    title="orbit.6 eq.xfader user guide (matching rack unit with the same knobs)",
)
P.source(
    "SONO",
    "photo/sonovente_115449_1.jpg",
    title="Studio photo, black unit, front panel straight on, 3000 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "SONOR", "photo/sonovente_115449_2.jpg", title="Studio photo, black unit, rear straight on, 3000 px", tag="photo", tol=0.4
)
P.source(
    "LIGHT",
    "photo/cdm_Orbit-Front-Light.jpg",
    title="Press photo, black unit, front panel straight on, 2480 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "SETUP",
    "photo/cdm_Orbit-Setup-scaled.jpg",
    title="Press photo, black unit seen low from its right end, one cue key lit, 2560 px",
    tag="photo",
    tol=0.2,
)
P.source("REAR", "photo/cdm_Orbit-Rear.jpg", title="Press photo, rear straight on, 2362 px", tag="photo", tol=0.4)
P.source(
    "GOLD",
    "photo/shopify_orbit_gold.jpg",
    title="Maker photo, gold 10-year edition from the front left, 3543 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "UV",
    "photo/futuremusic_Union-Audio-UV-Meters-FutureMusic.jpg",
    title="Press photo, both VU meters close and straight on",
    tag="photo",
    tol=0.15,
)
P.source(
    "DARK",
    "photo/futuremusic_Union-Audio-Orbit6-Mixer-Featured-FutureMusic.jpg",
    title="Press photo in the dark: meters glow blue white, red light round the faders",
)
P.source("SHOPF", "photo/shopify_orbit-6-2048.png", title="Maker picture, black unit, front panel, cut out, 2048 px")
P.source("SHOPR", "photo/shopify_orbit.6Rear_nobackground_2048.png", title="Maker picture, rear, cut out, 2048 px")
P.source("WDJ", "photo/co_union-audio-orbit-6-black-front.jpg", title="Shop photo, black unit, front panel, 2400 px")
P.source(
    "EQX",
    "photo/prosoundweb_Union-Audio-black_gold.jpg",
    title="Press photo, eq.xfader in gold and black: the same knobs from another side",
)
P.source("YT", "photo/ytimg_maxresdefault.jpg", title="Video still: the mixer standing on a table")
P.source("GP7", G, page=7, title="orbit.6 user guide p.7: photo of the controls from the side")
P.source("GP28", G, page=28, title="orbit.6 user guide p.28: front panel photo, 3117 px", tag="photo", tol=0.2)
P.source("PAGE", url="https://www.unionaudio.co.uk/pages/downloads-2026", title="Union Audio download page", kind="page")
P.source("CDM", url="https://cdm.link/union-audio-orbit-6/", title="CDM launch article with the press photos", kind="page")
P.source(
    "KNOBSCI",
    url="https://www.rapidonline.com/sci-rn-99-series-control-knobs-for-6-35mm-in-shafts-screw-fixing-549225",
    title="SCI RN-99 knobs: the same family (phenolic, seven scoops, white line, spun aluminium inlay)",
    kind="page",
)
P.source(
    "KNOBTE",
    url="https://www.farnell.com/datasheets/3980373.pdf",
    title="TE Alcoswitch PKES data sheet: skirted knobs of the same family",
    kind="page",
)
P.source(
    "CUEPDF",
    url="http://cdn.sparkfun.com/datasheets/Components/Switches/com-11966.pdf",
    title="Data sheet of a 16 mm ring-lit metal push button (type of the cue key)",
    kind="page",
)
P.source(
    "CUESHOP",
    url="https://www.sparkfun.com/metal-pushbutton-momentary-16mm-red-1.html",
    title="16 mm metal push button with ring light, shop page",
    kind="page",
)
P.source(
    "RCAJ",
    url="https://www.sameskydevices.com/product/resource/rcj-04.pdf",
    title="Same Sky RCJ-04 phono socket data sheet: type of the RCA sockets",
    kind="page",
)
P.source(
    "HIDJAX",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/specs/211750_datasheet.pdf",
    page=1,
    title="Switchcraft Hi-D Jax data sheet: 6.35 mm jack with threaded metal bush",
    kind="page",
)
P.source(
    "XLRD",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    page=19,
    title="Neutrik connector guide p.19: A series XLR for circuit boards",
    kind="page",
)
P.source(
    "TOGGLE",
    url="https://raw.githubusercontent.com/nophead/NopSCADlib/master/vitamins/toggles.scad",
    title="Sizes of miniature toggle switches (bush 6.1 mm)",
    kind="page",
)
P.source(
    "LEDPDF", url="https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10ID.pdf", title="3 mm LED data sheet", kind="page"
)
P.source(
    "ISO14581",
    url="https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
    title="ISO 14581 countersunk screw with Torx socket, table 1",
    kind="page",
)

# ---- small helpers ---------------------------------------------------------------------------------------------------------
fr = lambda v, how=None, tol=0.1: drw(v, "FRONTD", how, tol)
rd = lambda v, how=None, tol=0.12: drw(v, "REARD", how, tol)
dm = lambda v, how=None, tol=0.25: drw(v, "DIM", how, tol)
TWO = "GOLD+SETUP"  # two photos with solved cameras, measured together
fit = lambda v, how=None, tol=0.2: photo(v, TWO, how, tol)
W, D = pub(482.5, "SPEC"), drw(
    178.0,
    "FRONTD",
    "outer edge, also in the slot chain 38.2 + 101.6 + 38.2 of p.25; the 176 of the specification is the flat face inside the chamfer (174 to 176)",
    0.4,
)
PLATE, BACK, TIP = (
    drw(6.0, "DIM", "dimension 6.00", 0.05),
    drw(150.0, "DIM", "case behind the panel, 897.5 - 330.5 px", 0.3),
    drw(169.66, "DIM", "dimension: back of the panel to the tips of the mic knobs", 0.05),
)
H = PLATE + TIP
FOOT = TIP - BACK
Wf, Df, Hf = 482.5, 178.0, float(H)
ZR = float(FOOT)  # outer face of the rear panel above the "desk"
ZB = Hf - 6.0  # back of the front panel
xp = lambda x: round(482.5 - x, 2)  # rear reading to plan
polar = lambda r, a: (
    round(r * math.sin(math.radians(a)), 3),
    round(-r * math.cos(math.radians(a)), 3),
)  # clock angle: 0 = rear edge, clockwise
circle = lambda r, x=0.0, y=0.0, n=40: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
ring_of = lambda a, b, z0, z1: [[a, z0], [b, z0], [b, z1], [a, z1], [a, z0]]
hexagon = lambda af: [
    [
        round(af / math.sqrt(3) * math.cos(math.radians(60 * i + 30)), 3),
        round(af / math.sqrt(3) * math.sin(math.radians(60 * i + 30)), 3),
    ]
    for i in range(6)
]
star = lambda r: [polar(r if i % 2 == 0 else r * 0.72, 30 * i) for i in range(12)]  # Torx socket
slot_ = lambda w, h, n=10: [
    [round((w - h) / 2 + h / 2 * math.sin(math.radians(180 * i / n)), 3), round(-h / 2 * math.cos(math.radians(180 * i / n)), 3)]
    for i in range(n + 1)
] + [
    [round(-(w - h) / 2 - h / 2 * math.sin(math.radians(180 * i / n)), 3), round(h / 2 * math.cos(math.radians(180 * i / n)), 3)]
    for i in range(n + 1)
]


def arc_pts(cx, cy, r, a0, a1, n=6):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def shape(id, *solids, base=None, c="photo", src=None, tol=0.2):
    old = dict(P.parts[id].get("profile") or {})
    P.parts[id]["profile"] = {
        **old,
        **dict(kind="solids", solids=list(solids), c=old.get("c", c), src=old.get("src", src), tol=old.get("tol", tol)),
        **({"base": base} if base else {}),
    }


# ---- body --------------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Union Audio",
    model="orbit.6",
    maker="Union Audio, Cornwall, England",
    category="mixer",
    decks=0,
    mixer_channels=6,
    year_released=tp(2022, "CDM", "press photos and launch in autumn 2022; the list says 2021, the guide is marked 2022"),
    status="current",
    measured_version="black unit; places proved on the gold 10-year edition too",
    naming='Show as "in the style of a 6-channel rotary rack mixer"; never as the maker\'s product.',
    colours=["black anodised, white print", "gold 10-year edition: gold anodised with brushed grain, dark blue print"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=fit(0.3, "sharp corners", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(176, "SPEC", "height of the front panel in the rack; see D"),
        depth_behind_panel_mm=pub(170, "SPEC", "printed 170; the drawing says 169.66 with the mic knobs"),
        weight_kg=pub(6.35, "SPEC"),
    ),
    measured=dict(
        front_panel_mm=PLATE,
        case_width_mm=drw(440.0, "DIM", "dimension"),
        case_height_in_the_rack_mm=drw(171.5, "DIM", "dimension"),
        case_behind_the_panel_mm=BACK,
        panel_to_fader_knob_top_mm=drw(20.0, "DIM", "dimension from the back of the panel; 21.1 on the photos"),
        overall_front_to_rear_mm=H + fit(15.1, "top of the fader knobs"),
    ),
    feet=dict(
        count=0,
        note="No feet. In this file the unit lies on its back; the height of 19.66 mm under the case is the room its rear knobs take.",
    ),
    engine=dict(
        body_color="#262626",
        face_color="#262626",
        top_color="#19191a",
        legend_color="#f2f2f2",
        legend_dim_color="#f2f2f2",
        top_roughness=0.55,
        top_metalness=0.2,
        body_roughness=0.7,
        top_plate_mm=6.0,
        top_plate_color="#19191a",
    ),
)
P.materials = [
    dict(
        part="front panel",
        material="5083 aluminium tooling plate, 6 mm",
        finish="glass bead blasted, black anodised, white silk screen",
        color="#19191a",
        src="GDESC+SETUP",
    ),
    dict(
        part="case",
        material="1.5 mm Zintec steel sheet, folded",
        finish="black texture powder coat, white print",
        color="#262626",
        src="GDESC+REAR",
    ),
    dict(
        part="knobs",
        material="phenolic plastic, high gloss black, spun aluminium inlay, white line",
        finish="gloss",
        color="#0b0b0c",
        src="GOLD+SETUP",
    ),
    dict(part="meter frames", material="glossy black plastic", finish="high gloss, bevelled edge", color="#0a0a0a", src="UV"),
]
P.specs = dict(
    power="external Europa supply: +16 V, -16 V, +12 V",
    valves="six ECC82 (12AU7)",
    weight_kg=pub(6.35, "SPEC"),
    packed="62 x 31 x 38 cm, 12.35 kg",
    high_pass="up to 1100 Hz at -3 dB, fully clockwise",
    isolator="crossover 320 Hz and 3800 Hz, off to +6 dB",
    booth_eq="100 Hz and 5000 Hz",
    headphones="1 W into 40 ohm",
    max_output="+26 dBu",
)
P.io = [
    dict(panel="rear (points down in this file)", what="Booth Out and Master Out, XLR male", count=4),
    dict(panel="rear", what="Mic in, XLR female with latch", count=1),
    dict(panel="rear", what="Record Out, RCA", count=2),
    dict(panel="rear", what="channel inputs, RCA (one to four RIAA and line, five and six line A and line B)", count=24),
    dict(panel="rear", what="earth posts", count=4),
    dict(panel="rear", what="Aux Out, Aux Return, Master Insert, 6.35 mm", count=6),
    dict(panel="rear", what="Channel Direct Out L and R, 6.35 mm", count=12),
    dict(panel="rear", what="power inlet, 4-pin Kycon", count=1),
    dict(panel="front", what="phones, 6.35 mm", count=1),
]
P.check(
    "front panel width in the drawing against the slot chain (6.38 + 3.25/2 both sides, centres 8.005 and 474.6)",
    474.6 + 8.005,
    482.5,
    "SPEC",
    0.2,
)
P.check("height of the front panel: slot chain 38.20 + 101.60 + 38.20 against the printed 176", 178.0, 176, "SPEC", 1.3)
P.check("depth behind the panel, drawing against the specification", 169.66, 170, "SPEC", 0.5)
P.check("case width in the rear drawing (scaled on its height of 171.5)", 440.0, 440.0, "DIM", 0.5)
P.check("knob top above the back of the panel, photos against the drawing (6 + 15.1)", 21.1, 20.0, "DIM", 6)
P.check("large knob against the 33 mm of the guide", 33.8, 33.0, "GDESC", 3)
P.check("cue key bezel against the drawing of that button type", 18.4, 17.97, "CUEPDF", 3)

# ---- case pieces ----------------------------------------------------------------------------------------------------------------
P.part(
    "front_panel",
    "Front panel (top cover)",
    "plate",
    dict(w=W, d=D, h=PLATE),
    dims=dict(
        chamfer_w=fr(2.0, "bevel along all four upper edges", 0.15),
        chamfer_h=dm(2.0, "2.0 x 2.0 = 45 degrees in the end view", 0.2),
        rack_slot_w=fr(10.05, "slot, round ends", 0.15),
        rack_slot_h=fr(6.8, "slot", 0.15),
        corner_r=fit(0.3, "sharp corners", 0.3),
        pot_hole_dia=est(7.5, "hidden by the knobs", 1.0),
    ),
    look=dict(type="plate"),
    material="5083 aluminium tooling plate",
    colour="#19191a",
    finish="glass bead blasted and black anodised: matt, very fine even grain, slight metallic sheen; white silk screen",
    detail=[
        "Four edges bevelled 2 x 2 mm at 45 degrees; the bevel is as black and matt as the face and catches a thin light line.",
        "Four open rack slots go right through; through them one sees what is behind the mixer.",
        "Six milled grooves for the level LEDs (piece led_groove).",
        "Gold edition: the same plate with brushed grain along x, gold anodised (#e3ad4a), dark blue print (#24325f).",
    ],
    refs=[
        ("FRONTD", "outline, bevel, every opening"),
        ("DIM", "thickness and bevel"),
        ("SETUP", "surface and bevel from low down"),
        ("GOLD", "slots and edge"),
        ("GDESC", "material and finish"),
    ],
    build=[
        "Plate 482.5 x 178 x 6 mm.",
        "Bevel the four upper edges 2 mm at 45 degrees.",
        "Cut the four slots, the grooves and one hole for each control from assembly.json.",
        "Fine bump (bead blast), white print from the printing list.",
    ],
    unknown=["true size of the hidden holes"],
)
P.part(
    "rack_slot",
    "Rack slot (opening)",
    "other",
    dict(w=fr(10.05, None, 0.15), d=fr(6.8, None, 0.15), h=est(0.1, "an opening, no piece", 0.1)),
    dims=dict(
        opening_w=10.05,
        opening_d=6.8,
        opening_corner_r=3.399,
        to_the_edge=drw(6.38, "DIM", "dimension: outer edge to the first slot radius centre", 0.05),
        radius_centres_apart=drw(3.25, "DIM", "dimension", 0.05),
    ),
    look=dict(type="hole"),
    material="none",
    colour="#0a0a0a",
    finish="open hole; the 6 mm deep wall of the plate shows",
    refs=[("DIM", "sizes and places"), ("GOLD", "slots with the light behind")],
    build=["Cut through the front panel: a slot with round ends."],
)
sheet_u = (
    [[-220.0, 85.75], [-220.0, -82.75]]
    + arc_pts(-217, -82.75, 3.0, 180, 270)[1:]
    + arc_pts(217, -82.75, 3.0, 270, 360)
    + [[220.0, 85.75], [218.5, 85.75], [218.5, -82.75]]
    + arc_pts(217, -82.75, 1.5, 360, 270)[1:]
    + arc_pts(-217, -82.75, 1.5, 270, 180)
    + [[-218.5, 85.75]]
)
wedge = [[86.0, -0.2], [86.0, 3.2], [85.75, 3.2]] + arc_pts(82.55, 3.2, 3.2, 0, -90)[1:] + [[82.55, -0.2]]
P.part(
    "case_shell",
    "Case cover: upper side in the rack and both ends",
    "chassis",
    dict(w=drw(440.0, "DIM", "dimension", 0.1), d=drw(171.5, "DIM", "dimension", 0.1), h=BACK),
    dims=dict(
        sheet=pub(1.5, "GDESC"),
        long_bends_outer_r=rd(3.0, "seen from behind", 0.4),
        lower_rear_corner_r=dm(3.2, "both ends, where the lower side meets the rear panel", 0.4),
        relief_slot_x=rd(20.4, "small slots in the fold behind both upper corners, from the outer face of the end", 0.4),
        relief_slot_h=rd(4.9, "drawn from the outer face", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="U of 1.5 mm sheet, seen from above in this file; its height is the 150 mm behind the front panel",
        c="drw",
        src="REARD+DIM",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="1.5 mm Zintec steel",
    colour="#262626",
    finish="black texture powder coat, fine and even",
    detail=[
        "One folded sheet: the upper side of the rack unit and both ends.",
        "The rear edge of this sheet shows as a dark rim round the rear panel; the panel lies level with it.",
        "Five screws in each end, none in the upper side. The left end is not on any picture: taken as the mirror image of the right one.",
    ],
    refs=[
        ("DIM", "right end and lower side"),
        ("REARD", "sheet edge, bends and slots from behind"),
        ("REAR", "edge of the sheet from behind"),
        ("GDESC", "material"),
    ],
    build=[
        "Outline of the U, pulled up 150 mm.",
        "Round the two corners beside the lower rear edge with 3.2 mm.",
        "Weld nothing: the second sheet (rear_panel + vent_wall) closes it with screws.",
    ],
    unknown=["upper side: plain in no picture, not shown anywhere", "left end"],
)
shape("case_shell", dict(xy=sheet_u, h=150.0), dict(pts=wedge, d=460, turn=90, cut=True))

# rear panel, in its own axes: x to the right and y down as seen from behind, from the middle of the case
rx, ry = lambda x: round(x - 241.25, 2), lambda y: round(y - 89.0, 2)
XLRM = [(40.45, 37.51), (40.45, 77.51), (76.46, 37.51), (76.46, 77.51)]
CH = {6: 176.47, 5: 226.5, 4: 276.49, 3: 326.48, 2: 376.52, 1: 426.51}
JACKS = dict(
    aux_out=45.06,
    aux_return=81.08,
    insert=125.59,
    direct_6=190.63,
    direct_5=240.61,
    direct_4=290.59,
    direct_3=340.64,
    direct_2=390.62,
    direct_1=440.66,
)
GND = [258.49, 308.49, 358.5, 408.51]
hole_ = lambda x, y, r, n=32: circle(r, rx(x), ry(y), n)
rear_holes = (
    [hole_(x, y, 11.1, 40) for x, y in XLRM + [(153.48, 36.98)]]
    + [hole_(x, 44.22, 5.0) for x in (111.5, 125.46)]
    + [hole_(x + dx, y, 5.0) for x in CH.values() for dx in (0, 14.0) for y in (30.0, 44.03)]
)
rear_holes += (
    [hole_(x, y, 4.8) for x in JACKS.values() for y in (132.64, 152.64)]
    + [hole_(105.06, 114.04, 6.6), hole_(147.44, 20.02, 3.3)]
    + [hole_(150.95, y, 3.6) for y in (58.95, 77.0, 94.98)]
)
bend = arc_pts(82.55, -1.7, 3.2, 90, 0) + arc_pts(82.55, -1.7, 1.7, 0, 90)
P.part(
    "rear_panel",
    "Rear panel, one sheet with the vented wall",
    "panel",
    dict(
        w=rd(437.0, "between the two ends", 0.3),
        d=rd(170.0, "from the inner face of the upper side to the lower side", 0.4),
        hgt=rd(170.0, None, 0.4),
        h=pub(1.5, "GDESC"),
    ),
    dims=dict(
        bend_outer_r=dm(3.2, "lower rear edge, in the end view", 0.4),
        xlr_hole_dia=est(22.2, "just inside the 23 mm flange", 0.5),
        jack_hole_dia=est(9.6, "hole for the threaded bush", 0.4),
        rca_hole_dia=est(10.0, "hidden by the socket body", 0.3),
    ),
    profile=dict(
        kind="solids", what="flat sheet with all holes, and the bend at its lower edge", c="drw", src="REARD+DIM", tol=0.2
    ),
    look=dict(type="panel"),
    material="1.5 mm Zintec steel",
    colour="#262626",
    finish="black texture powder coat, white silk screen",
    detail=[
        "Level with the edges of the cover sheet, a fine dark joint between them; both lower corners are rounded.",
        "White bars are printed between each pair of sockets: they belong to the print, not to the metal.",
        "The lower edge bends into the vented wall (piece vent_wall): the same sheet.",
    ],
    refs=[
        ("REARD", "every hole and all lettering"),
        ("REAR", "surface, real sockets"),
        ("SONOR", "straight on, 3000 px"),
        ("DIM", "bend in the end view"),
    ],
    build=[
        "Sheet 437 x 170 mm with its holes.",
        "Bend r 3.2 at the lower edge.",
        "Print from bottom_panel.prints in dossier.json.",
    ],
    unknown=["true hole sizes under flanges and nuts"],
)
shape(
    "rear_panel",
    dict(xy=[[-218.5, -84.25], [218.5, -84.25], [218.5, 82.55], [-218.5, 82.55]], holes=rear_holes, h=1.5),
    dict(pts=bend, d=437.0, turn=90),
    base="inner face of the sheet",
)
VROW, VX = [14.8 + 5.0 * j for j in range(12)], lambda j: 94.9 if j % 2 == 0 else 92.5
WALL_Z = round((ZR + 3.2 + ZB) / 2, 2)  # middle of the wall
WALL_H = round(ZB - ZR - 3.2, 2)
vent_holes = [
    circle(1.6, round(VX(j) + 5.0 * i - 241.25, 2), round(WALL_Z - (ZB - v), 2), 12)
    for j, v in enumerate(VROW)
    for i in range(60)
]
P.part(
    "vent_wall",
    "Vented wall (lower side in the rack)",
    "panel",
    dict(w=rd(437.0, "between the two ends", 0.3), hgt=dm(WALL_H, "from the bend to the front panel", 0.4), h=pub(1.5, "GDESC")),
    dims=dict(
        hole_dia=dm(3.2, "round holes", 0.25),
        hole_pitch=dm(5.0, "along x", 0.03),
        row_pitch=dm(5.0, "rows; every second row shifted by half a pitch", 0.03),
        holes_per_row=dm(60, "counted", 0),
        rows=dm(12, "counted", 0),
        first_row_behind_front_panel=dm(14.8, None, 0.3),
        first_hole_x_even_rows=dm(94.9, "from the left edge of the front panel", 0.3),
        first_hole_x_odd_rows=dm(92.5, None, 0.3),
    ),
    profile=dict(kind="solids", what="flat sheet with 720 round holes", c="drw", src="DIM", tol=0.3),
    look=dict(type="panel"),
    material="1.5 mm Zintec steel",
    colour="#262626",
    finish="black texture powder coat",
    detail=[
        "720 holes in 12 staggered rows, a field of about 298 x 58 mm nearer to the front panel.",
        "Two screws right of the field, at x 375.95.",
        "Only the maker's drawing shows this side; no photo was found.",
    ],
    refs=[("DIM", "the only view of this side"), ("GDESC", "material")],
    build=["Sheet with the hole field."],
    unknown=["no photo of this side", "what shows through the holes (circuit boards and pots are hinted in the drawing)"],
)
shape(
    "vent_wall",
    dict(xy=[[-218.5, -WALL_H / 2], [218.5, -WALL_H / 2], [218.5, WALL_H / 2], [-218.5, WALL_H / 2]], holes=vent_holes, h=1.5),
    base="inner face of the sheet",
)
ear = [[-9.8, -63.0], [-6.8, -66.0], [9.8, -66.0], [9.8, 66.0], [-6.8, 66.0], [-9.8, 63.0]]
P.part(
    "mounting_ear",
    "Mounting ear behind the front panel",
    "other",
    dict(w=rd(19.6, "x 1.6 to 21.25", 0.3), d=rd(132.0, "y 23.0 to 155.0", 0.3), h=est(1.5, "same sheet as the case", 0.5)),
    dims=dict(
        slot_w=rd(10.2, None, 0.2),
        slot_h=rd(6.9, None, 0.2),
        slot_centre_from_outer_edge=rd(6.4, None, 0.2),
        screw_hole_dia=rd(3.0, None, 0.3),
    ),
    profile=dict(kind="solids", c="drw", src="REARD", tol=0.4, what="plate with two rack slots and two screw holes"),
    look=dict(type="bracket"),
    material="steel sheet (est)",
    colour="#262626",
    finish="black powder coat (est)",
    detail=[
        "Only the rear drawing shows it. It lies behind the front panel, with the same two slots, held by the two panel screws of that side.",
        "The side drawing shows no thickness of its own behind the 6 mm panel: taken as let into the back of the panel.",
    ],
    refs=[("REARD", "outline, slots and holes"), ("DIM", "nothing stands out behind the panel")],
    build=["Sheet with two slots and two holes; hidden once the panel is on."],
    unknown=["thickness", "whether it is one with the case"],
)
shape(
    "mounting_ear",
    dict(
        xy=ear,
        holes=[[[round(x - 1.8, 2), round(y - s, 2)] for x, y in slot_(10.2, 6.9)] for s in (50.8, -50.8)]
        + [circle(1.5, -1.8, y, 16) for y in (-38.1, 38.1)],
        h=1.5,
    ),
)


# ---- screws ---------------------------------------------------------------------------------------------------------------------
def screw(id, name, dia, h, rz, socket, deep, colour, finish, refs, detail, src, **dims):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=est(h, "height of the visible head", 0.4)),
        dims=dims,
        look=dict(type="screw"),
        material="steel",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=refs,
        build=["Head from its outline, socket cut " + str(deep) + " mm deep."],
        unknown=["length and thread"],
    )
    P.parts[id]["profile"] = dict(
        kind="solids",
        c="photo",
        src=src,
        tol=0.3,
        solids=[dict(rz=rz), dict(xy=[list(q) for q in socket], h=3, at=[0, 0, h - deep], cut=True)],
    )


screw(
    "panel_screw",
    "Front panel screw, countersunk",
    fr(6.3, "outer line; the bright head measures 5.6 on the gold unit", 0.2),
    1.7,
    [[0, 0], [1.5, 0], [2.75, 1.5], [2.8, 1.7], [0, 1.7]],
    star(1.45),
    1.2,
    "#3a3a3c",
    "black on the black unit, bright steel on the gold one",
    [
        ("FRONTD", "place and size"),
        ("GOLD", "Torx socket, bright"),
        ("SONO", "black on the black unit"),
        ("DIM", "end stands 2.7 mm out of the back of the panel"),
    ],
    ["Flush with the panel, in a countersink of 6.3 mm.", "The drawing shows a hexagon socket, the photos a Torx socket."],
    "GOLD+FRONTD",
    opening_dia=fr(6.3, None, 0.2),
    end_dia=dm(3.0, "behind the panel", 0.3),
    end_out=dm(2.7, "behind the panel", 0.3),
)
screw(
    "case_screw",
    "Case screw",
    dm(6.2, "outer line in the end view", 0.3),
    1.65,
    [[0, 0], [1.5, 0], [2.95, 1.45], [3.1, 1.65], [0, 1.65]],
    star(1.3),
    1.1,
    "#1a1a1b",
    "black",
    [("DIM", "places and size"), ("ISO14581", "sizes of the type")],
    ["Drawn flush in a round ring; no photo shows these screws."],
    "DIM",
    socket_across=dm(2.6, None, 0.4),
)
screw(
    "meter_screw",
    "Meter screw",
    photo(4.5, "UV+GOLD", "head", 0.2),
    1.2,
    [[0, 0], [1.2, 0], [2.2, 1.05], [2.25, 1.2], [0, 1.2]],
    star(1.15),
    0.9,
    "#77777a",
    "satin steel, greyish; looks black in low light",
    [("UV", "straight on, close"), ("GOLD", "Torx socket"), ("FRONTD", "places")],
    ["Sits flush in a countersink of 5.5 mm; a thin black ring stays round the head."],
    "UV",
    countersink_dia=fr(5.5, "outer line", 0.15),
    end_out=dm(2.3, "behind the front panel", 0.3),
)
P.part(
    "zero_screw",
    "Zero adjuster of the meter",
    "screw",
    dict(dia=photo(4.4, "UV+GOLD", "head; the drawing gives 5.0 for its recess", 0.2), h=est(0.5, "stands a little proud", 0.3)),
    dims=dict(recess_dia=fr(5.0, "outer line", 0.15), slot_w=photo(0.6, "GOLD", None, 0.15)),
    look=dict(type="screw"),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin, domed",
    detail=["Domed head with one straight slot that runs up and down on this unit."],
    refs=[("UV", "close"), ("GOLD", "slot"), ("SETUP", "from the side"), ("FRONTD", "place")],
    build=["Domed disc with a straight slot."],
    unknown=["depth of the slot"],
)
shape(
    "zero_screw",
    dict(rz=[[0, -0.5], [2.2, -0.5], [2.2, 0.15], [1.7, 0.38], [0.9, 0.5], [0, 0.5]]),
    dict(box=[0.6, 5, 2], at=[0, 0, 0.1], cut=True),
    src="UV",
)
screw(
    "rear_screw_small",
    "Rear screw at the XLR sockets",
    rd(4.76, None, 0.15),
    1.5,
    [[0, 0], [2.3, 0], [2.38, 0.3], [2.15, 1.0], [1.5, 1.4], [0.8, 1.5], [0, 1.5]],
    star(1.0),
    0.9,
    "#151516",
    "black, glossy",
    [("REARD", "places and size"), ("REAR", "domed black heads"), ("DIM", "stand 1.5 mm out")],
    ["The drawing shows a cross, the photo a small star or cross socket in a domed black head."],
    "REAR+REARD",
    head_out=dm(1.5, None, 0.3),
)
screw(
    "rear_screw_large",
    "Rear screw between the RCA sockets",
    rd(5.51, None, 0.15),
    1.8,
    [[0, 0], [2.7, 0], [2.76, 0.4], [2.5, 1.2], [1.8, 1.65], [0.9, 1.8], [0, 1.8]],
    star(1.15),
    1.0,
    "#151516",
    "black, glossy",
    [("REARD", "places and size"), ("REAR", "domed black heads")],
    ["Holds the block of RCA sockets."],
    "REAR+REARD",
    head_out=dm(1.6, None, 0.4),
)

# ---- knobs ----------------------------------------------------------------------------------------------------------------------
KNOB_NOTE = "Same family as the SCI RN-99 / TE Alcoswitch PKES knobs. The aluminium discs have the same three diameters as those of the two.valve; skirt and height differ. The elara uses other knobs (ribbed caps without a disc)."


def knob(id, name, rz, dia, h, disc, crest, axis_top, axis_base, cutter, floor, base_z, top_z, pointer, count, src_h, how_dia):
    phi = 360 / 7
    lean = (axis_top - axis_base) / (top_z - base_z)
    P.part(
        id,
        name,
        "knob",
        dict(dia=fit(dia, how_dia, 0.3), h=fit(h, src_h, 0.15)),
        look=dict(type="knob", style="cap", cap_color="#c9c4c0", body_color="#0b0b0c", ribs=7),
        dims=dict(
            opening_dia=est(7.5, "hidden shaft hole", 1),
            disc_dia=fit(disc, "aluminium disc", 0.15),
            body_dia_across_crests=fit(2 * crest, "at the top", 0.3),
            scoop_count=fit(7, "counted", 0),
            scoop_cutter_r=fit(cutter, "each scoop is part of a cylinder", 0.4),
            scoop_floor_r_top=fit(round(axis_top - cutter, 2), "smallest radius at the top", 0.3),
            scoop_ends_at_z=fit(floor, "the scoops stop on the skirt", 0.4),
            pointer_w=fit(pointer, "white line", 0.12),
            pointer_run="from the disc over the crest, down the body and over the skirt to its edge",
            shaft_dia=est(6.0, "bore 6.1 to 6.4 mm in this family", 0.4),
        ),
        profile=dict(
            kind="solids",
            rz=rz,
            what="outline through a crest; seven scoops are cut from it",
            base="top face of the front panel; the skirt sits almost on it",
            c="photo",
            src=TWO,
            tol=0.25,
        ),
        material="phenolic plastic with a glued spun aluminium disc",
        colour="#0b0b0c",
        finish="high gloss black; white line inlaid",
        detail=[
            "Seven concave scoops, 51.43 degrees apart, end in a crisp arch on the skirt; seven crests between them, the white line runs down the middle of one crest.",
            "The skirt is round, slopes gently and ends in a soft edge just above the panel.",
            KNOB_NOTE,
            count,
        ],
        motion=dict(kind="rotate", axis="z", range_deg=fr(294, "end dots of the printed ring at 213 and 147 degrees", 4)),
        mount="set screw on a 6 mm shaft (est)",
        refs=[
            ("GOLD", "body, scoops and line, close"),
            ("SETUP", "from low down"),
            ("FRONTD", "plan"),
            ("DIM", "side outline as the maker draws it"),
            ("EQX", "the same knobs on the eq.xfader"),
            ("KNOBSCI", "the knob family"),
        ],
        build=[
            "Revolve the outline through the crests.",
            "Cut seven scoops with a cylinder that leans slightly outward toward its foot.",
            "Sink a 0.5 mm seat for the disc.",
            "Inlay the white line along one crest.",
            "Round the scoop edges by 0.2 mm.",
        ],
        unknown=["maker of the knob", "bore and set screw"],
    )
    scoops = []
    foot = axis_base + (floor - base_z) * lean
    for i in range(7):
        u, v = polar(1.0, phi * (i + 0.5))
        scoops.append(
            dict(
                cyl=[2 * cutter, round(h + 3 - floor, 2)],
                at=[round(foot * u, 3), round(foot * v, 3), floor],
                axis=[round(lean * u, 4), round(lean * v, 4), 1.0],
                cut=True,
            )
        )
    wide = max(range(len(rz)), key=lambda i: rz[i][0])
    crest_ = rz[wide:]
    n_ = lambda pts, by: [
        [
            round(q[0] - by * (b[1] - a[1]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1), 3),
            round(q[1] + by * (b[0] - a[0]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1), 3),
        ]
        for q, a, b in ((pts[i], pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]) for i in range(len(pts)))
    ]
    line_ = n_(crest_, -0.03) + n_(crest_, 0.4)[::-1]
    P.parts[id]["profile"]["solids"] = [
        dict(rz=[[0, rz[0][1]]] + rz + [[disc / 2, h - 0.5], [0, h - 0.5]]),
        *scoops,
        dict(pts=line_, d=pointer, turn=-90, colour="#ececec"),
    ]
    P.part(
        id + "_disc",
        "Aluminium disc of the " + name.lower(),
        "other",
        dict(dia=fit(disc, "bright disc", 0.15), h=est(0.5, "thin disc let into the knob", 0.2)),
        look=dict(type="disc"),
        material="aluminium",
        colour="#c9c4c0",
        finish="spun: fine circles, two bright fans that turn with the light; anisotropic",
        detail=["Level with the black rim round it."],
        refs=[("GOLD", "close"), ("SETUP", "from low down"), ("SONO", "straight on")],
        build=["Flat disc, radial anisotropic metal."],
    )
    P.parts[id + "_disc"]["profile"] = dict(
        kind="solids", c="photo", src=TWO, tol=0.15, solids=[dict(cyl=[disc, 0.5], metal=True)]
    )


knob(
    "knob_small",
    "Small knob",
    [
        [10.0, 0.25],
        [10.4, 0.6],
        [10.4, 1.1],
        [10.1, 1.55],
        [9.4, 1.9],
        [8.8, 2.2],
        [8.45, 2.7],
        [8.3, 3.5],
        [8.2, 6.0],
        [8.12, 8.8],
        [7.95, 9.5],
        [7.6, 9.95],
        [7.0, 10.3],
        [6.2, 10.55],
        [5.5, 10.67],
        [4.95, 10.7],
    ],
    20.8,
    10.7,
    9.8,
    8.15,
    11.45,
    11.6,
    4.42,
    2.0,
    2.4,
    10.0,
    1.1,
    "18 on the mixer: Aux and Trim on six channels, Master, Booth, HF, LF, Phones, Add Mix.",
    "aluminium disc above the panel; the drawing gives 9.9 for the simplified knob",
    "skirt, by the drawing (20.8) and the photos (20.8 to 21.3)",
)
knob(
    "knob_medium",
    "Medium knob",
    [
        [13.6, 0.3],
        [14.0, 0.7],
        [14.0, 1.6],
        [13.7, 2.3],
        [13.1, 2.9],
        [12.5, 3.35],
        [12.15, 4.0],
        [12.05, 5.2],
        [11.95, 9.0],
        [11.9, 13.0],
        [11.8, 13.7],
        [11.5, 14.2],
        [11.0, 14.5],
        [10.0, 14.8],
        [9.0, 14.95],
        [7.9, 15.05],
    ],
    28.0,
    15.05,
    15.8,
    11.95,
    19.4,
    19.55,
    8.44,
    3.2,
    3.6,
    14.2,
    1.35,
    "Six on the mixer: the high-pass knobs. The isolator uses the same knob set about 1 mm lower (knob_isolator).",
    "aluminium disc above the panel; 12.5 in the simplified drawing",
    "skirt, by drawing and photos",
)
knob(
    "knob_isolator",
    "Medium knob (isolator)",
    [
        [13.4, 0.1],
        [13.75, 0.4],
        [13.75, 1.1],
        [13.5, 1.7],
        [12.9, 2.2],
        [12.4, 2.6],
        [12.1, 3.2],
        [12.0, 4.3],
        [11.95, 8.0],
        [11.9, 12.05],
        [11.8, 12.75],
        [11.5, 13.25],
        [11.0, 13.55],
        [10.0, 13.85],
        [9.0, 14.0],
        [7.9, 14.1],
    ],
    27.5,
    14.1,
    15.8,
    11.95,
    19.4,
    19.55,
    8.44,
    2.5,
    2.9,
    13.2,
    1.35,
    "Three on the mixer: isolator High, Mid, Low. Disc and body as on the high-pass knob; it stands 1 mm lower and the drawing gives it a skirt 0.5 mm smaller.",
    "aluminium disc above the panel; 12.5 in the simplified drawing",
    "skirt, by the drawing",
)
knob(
    "knob_large",
    "Large knob (channel fader)",
    [
        [16.6, 0.3],
        [17.0, 0.8],
        [17.0, 1.7],
        [16.7, 2.35],
        [16.1, 2.9],
        [15.6, 3.3],
        [15.25, 3.9],
        [15.05, 4.8],
        [14.95, 7.0],
        [14.95, 13.0],
        [14.85, 13.8],
        [14.6, 14.4],
        [14.1, 14.72],
        [13.3, 14.92],
        [12.4, 15.03],
        [11.5, 15.1],
    ],
    34.0,
    15.1,
    22.95,
    14.95,
    20.9,
    21.05,
    7.11,
    3.1,
    3.5,
    14.3,
    1.35,
    "Six on the mixer: the rotary channel faders. The guide calls them 33 mm knobs.",
    "aluminium disc above the panel; 14.0 in the simplified drawing",
    "skirt; the drawing has 34.0, the photos 33.6 to 35",
)
P.parts["knob_large"]["light"] = dict(
    colour="#e8263a",
    where="weak red light comes out from under the skirt, left and right, over the panel and the scale ticks",
    off="nothing to see",
)

# ---- keys, toggle, LEDs -------------------------------------------------------------------------------------------------------------
P.part(
    "key_pre",
    "Pre key (aux before or after the fader)",
    "button",
    dict(dia=fit(4.8, "black cap", 0.15), h=fit(3.6, "standing out; the same in the end drawing", 0.2)),
    dims=dict(
        opening_dia=fr(6.0, "hole in the front panel", 0.15),
        top_rim_w=fit(0.4, "raised rim round the dished top", 0.15),
        dish_depth=est(0.3, "shading", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src=TWO,
        tol=0.2,
        solids=[dict(rz=[[0, -4], [2.4, -4], [2.4, 3.35], [2.3, 3.55], [2.15, 3.6], [2.0, 3.52], [1.8, 3.3], [0, 3.28]])],
    ),
    look=dict(type="button", style="unlit", shape="round", cap_color="#252527", hole_dia=6.0),
    material="black plastic",
    colour="#252527",
    finish="satin, not lit",
    detail=[
        "Push-push key: pressed = aux before the fader.",
        "A thin rim stands round the dished top; all round it a dark gap of 0.6 mm to the panel.",
    ],
    motion=dict(
        kind="press", axis="z", travel_mm=est(2.0, "usual latching key; the pressed key is on no picture", 1.0), latching=True
    ),
    refs=[("GOLD", "dished top, close"), ("SETUP", "side"), ("DIM", "height in the end view"), ("GCH", "what it does")],
    build=["Revolve the outline."],
    unknown=["height when pressed"],
)
LEAN = 14.0
P.part(
    "toggle",
    "Input toggle",
    "switch",
    dict(w=fr(6.3, "round bush, outer line 6.5", 0.15), d=fr(6.3, "round bush", 0.15), h=dm(5.4, "tip of the lever", 0.3)),
    dims=dict(
        opening_dia=fr(6.6, "hole in the front panel", 0.15),
        bush_bore_dia=fr(4.0, None, 0.2),
        lever_dia=fit(2.3, "round lever", 0.25),
        throw_deg=dm(LEAN, "lean of the lever to each side", 3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src=TWO + "+DIM",
        tol=0.3,
        solids=[
            dict(rz=ring_of(2.0, 3.15, -2.0, 0.1), metal=True),
            dict(cyl=[4.1, 0.3], at=[0, 0, -2.0], colour="#090909"),
            dict(
                rz=[[0, -1.6], [1.15, -1.6], [1.15, 4.3], [1.1, 4.85], [0.85, 5.3], [0.45, 5.55], [0, 5.6]],
                at=[0, -0.4, 0],
                axis=[0, -math.tan(math.radians(LEAN)), 1.0],
                metal=True,
            ),
        ],
    ),
    look=dict(type="switch", style="toggle metal", positions=["RIAA / Line A", "Line / Line B"], position=0),
    material="nickel plated brass bush, steel lever",
    colour="#b4aea6",
    finish="bright nickel, warm reflections",
    detail=[
        "Two positions, up and down. All pictures and drawings show it up: RIAA (channels 1 to 4), Line A (5), Line A/Mic (6).",
        "No nut: the bush ends level with the panel, one looks into its dark bore.",
    ],
    motion=dict(kind="tilt", axis="x", positions_deg=[-LEAN, LEAN]),
    refs=[
        ("SETUP", "lever and bush from low down"),
        ("GOLD", "from the front"),
        ("DIM", "height and lean in the end view"),
        ("FRONTD", "place"),
        ("TOGGLE", "sizes of the type"),
    ],
    build=["Bush: ring 6.3 / 4.0 mm, level with the panel.", "Lever 2.3 mm with a round tip, leaning 14 degrees up."],
)
P.part(
    "cue_key",
    "Cue key: 16 mm metal push button with ring light",
    "button",
    dict(
        dia=fr(18.4, "bezel, outer line", 0.15),
        h=photo(2.75, "SETUP", "middle button, the same type as on the two.valve; seen here from low down", 0.4),
    ),
    dims=dict(
        opening_dia=est(16.2, "16 mm thread", 0.3),
        bezel_cone_top_dia=fr(14.0, "end of the cone", 0.2),
        ring_outer_dia=fr(11.9, "ring light", 0.15),
        ring_inner_dia=fr(9.5, "ring light", 0.2),
        button_above_bezel=photo(1.15, "SETUP", None, 0.3),
        body_length_below=tp(31.0, "CUEPDF", "with terminals", 1.0),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="SETUP+FRONTD",
        tol=0.3,
        solids=[
            dict(rz=[[5.95, 0], [9.2, 0], [9.2, 0.35], [7.0, 1.6], [5.95, 1.6], [5.95, 0]], metal=True),
            dict(rz=[[0, 0], [4.7, 0], [4.7, 1.6], [4.65, 2.6], [4.5, 2.75], [0, 2.75]], metal=True),
        ],
    ),
    look=dict(
        type="button",
        style="halo metal_bezel",
        shape="round",
        cap_color="#1b1b1c",
        ring_light=dict(inner_dia=9.5, outer_dia=11.9, color="#ff2a1e", lit=False),
        light="#ff2a1e",
        hole_dia=16.2,
    ),
    material="black anodised metal",
    colour="#1a1a1c",
    finish="polished black bezel, middle button spun with fine circles",
    detail=[
        "A cone rises from a thin edge to a flat ring, then the light ring (piece cue_ring), then the round middle button, which stands higher.",
        "On: only the ring glows red. The third press photo shows the key of one channel lit.",
    ],
    motion=dict(
        kind="press",
        axis="z",
        travel_mm=est(1.5, "usual for 16 mm metal buttons", 0.7),
        latching=False,
        note="the logic toggles, the button springs back",
    ),
    standard="similar: 16 mm ring-lit metal push button (SparkFun COM-11966)",
    refs=[
        ("SETUP", "lit key from low down"),
        ("GOLD", "unlit, close"),
        ("FRONTD", "rings"),
        ("GP28", "straight on"),
        ("CUEPDF", "sizes of the type"),
        ("GCH", "what it does"),
    ],
    build=["Revolve the outlines.", "Set the light ring into the groove."],
    unknown=["maker of the button"],
)
P.part(
    "cue_ring",
    "Light ring of the cue key",
    "light",
    dict(dia=fr(11.9, "outer edge", 0.15), h=est(0.5, "only its top shows", 0.2)),
    dims=dict(inner_dia=fr(9.5, None, 0.2)),
    look=dict(type="light"),
    material="milky translucent plastic",
    colour="#77777a",
    finish="satin",
    light=dict(colour="#ff2a1e", where="the whole ring; almost orange white in its core on the photo", off="milky grey #77777a"),
    refs=[("SETUP", "lit"), ("GOLD", "off"), ("GP28", "off, straight on")],
    build=["Flat ring, emissive red when cue is on."],
)
P.parts["cue_ring"]["profile"] = dict(
    kind="solids", c="photo", src="SETUP+FRONTD", tol=0.2, solids=[dict(rz=ring_of(4.7, 5.95, 0, 0.5))]
)
GROOVE = 1.5
P.part(
    "led_groove",
    "Milled groove with the ten level LEDs",
    "bezel",
    dict(
        w=fr(4.1, "groove, round ends", 0.15),
        d=fr(56.0, "groove", 0.15),
        h=est(6 - GROOVE, "the panel left below the groove", 0.8),
    ),
    dims=dict(
        opening_w=4.1,
        opening_d=56.0,
        opening_corner_r=2.049,
        depth=photo(GROOVE, "GOLD", "from the width of the shaded wall", 0.7),
        led_hole_dia=fr(3.2, None, 0.2),
        led_pitch=fr(5.08, None, 0.02),
        first_led_from_top_end=fr(5.2, None, 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="FRONTD+GOLD",
        tol=0.3,
        solids=[
            dict(
                xy=[[y, -x] for x, y in slot_(56.0, 4.08)],
                holes=[circle(1.6, 0.0, round(-22.83 + 5.08 * i, 2), 20) for i in range(10)],
                h=6 - GROOVE,
            )
        ],
    ),
    look=dict(type="bezel"),
    material="part of the front panel",
    colour="#19191a",
    finish="as the front panel",
    detail=[
        "Not a separate piece on the real mixer: a groove milled into the front panel. Listed so that the openings and the ten holes can be cut."
    ],
    refs=[("FRONTD", "outline and holes"), ("GOLD", "depth and round ends, close"), ("SONO", "black unit")],
    build=["Mill 1.5 mm deep into the panel, 4.1 x 56 mm with round ends; drill ten 3.2 mm holes in its floor."],
    unknown=["exact depth"],
)
LEDC = dict(red=("#ff2a22", "PK"), orange=("#ff8a1e", "+9, +6, +3"), green=("#7ddc2c", "0 to -25"))
for c_, (hx, wh) in LEDC.items():
    P.part(
        f"led_{c_}",
        f"Level LED, {c_}",
        "led",
        dict(dia=photo(2.9, "GOLD", "lens in its hole", 0.2), h=est(0.3, "flat top just above the floor of the groove", 0.4)),
        dims=dict(hole_dia=fr(3.2, None, 0.2)),
        look=dict(type="led", style="lens", shape="round", light=hx, lit=False, off_color="#4b4b4d"),
        material="milky epoxy, flat top",
        colour="#4b4b4d",
        finish="satin",
        light=dict(colour=hx, where="the whole lens: " + wh, off="dark grey #4b4b4d"),
        detail=[
            "The guide names green for 0, orange for +3 and red for PK; +6 and +9 are taken as orange, below 0 as green, as on the maker's other mixers. No picture shows the LEDs lit."
        ],
        refs=[("GOLD", "off, close"), ("SONO", "off"), ("GCH", "colours of 0, +3 and PK"), ("LEDPDF", "sizes of a 3 mm LED")],
        build=["Flat disc in its hole."],
        unknown=["lit colour as a hex value"],
    )
    P.parts[f"led_{c_}"]["profile"] = dict(
        kind="solids", c="photo", src="GOLD", tol=0.3, solids=[dict(rz=[[0, -3], [1.45, -3], [1.45, 0.2], [1.3, 0.3], [0, 0.3]])]
    )

# ---- meters ------------------------------------------------------------------------------------------------------------------------
WIN = json.load(open(f"{WORK}/window.json"))


def thin(pts, step):
    out = [pts[0]]
    for q in pts[1:]:
        if math.hypot(q[0] - out[-1][0], q[1] - out[-1][1]) >= step:
            out.append(q)
    return out


WIN = [[round(x * 1.004, 2), round(y * 1.004, 2)] for x, y in thin(WIN, 1.3)]  # middle of the drawn line
FLOOR = 3.9  # dial below the front panel
P.part(
    "meter_frame",
    "VU meter frame",
    "bezel",
    dict(
        w=fr(58.6, "outer line of the frame", 0.15),
        d=fr(58.6, "outer line", 0.15),
        h=dm(0.95, "above the front panel, end view", 0.2),
    ),
    dims=dict(
        opening_w=est(49, "hidden, larger than the window", 2),
        opening_d=est(49, "hidden, larger than the window", 2),
        corner_r=photo(6.2, "UV", "outer corners", 0.4),
        bevel_w=fit(1.9, "bright line along the bevel", 0.4),
        window_w=fr(45.6, "widest", 0.2),
        window_h=fr(35.6, "highest", 0.2),
        dial_below_panel=photo(
            3.8, "SETUP", "inner wall of the window seen from low down: dial about 4.7 mm below the face of the frame", 0.8
        ),
        hub_r=fr(9.5, "round hub that covers the needle bearing", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="UV+FRONTD+DIM",
        tol=0.25,
        solids=[
            dict(inset=[[0, 0], [0, 0.2], [0.8, 0.55], [1.9, 0.9], [2.4, 0.95]], w=58.6, d=58.6, r=6.2),
            dict(xy=[[-24, -24], [24, -24], [24, 24], [-24, 24]], h=3.6, at=[0, 0, -3.6]),
            dict(xy=WIN, h=12, at=[0, 0, -6], cut=True),
        ]
        + [
            dict(rz=[[0, -0.35], [2.2, -0.35], [2.75, 1.2], [0, 1.2]], at=[x, y, 0], cut=True)
            for x in (-22.5, 22.5)
            for y in (-22.52, 22.5)
        ]
        + [dict(cyl=[5.0, 3], at=[0, 20.2, 0.35], cut=True)],
    ),
    look=dict(type="bezel"),
    material="glossy black plastic",
    colour="#0a0a0a",
    finish="high gloss, like piano lacquer",
    detail=[
        "A low frame with a wide soft bevel: a bright line runs along it where the light hits.",
        "Kidney shaped window: a circle of about 45 mm whose lower part is filled by a round hub, smooth curves between them; thin polished edge.",
        "The inner wall of the window is black and glossy down to the dial.",
    ],
    refs=[
        ("UV", "both frames, close and straight on"),
        ("SETUP", "bevel, window wall and hub from low down"),
        ("GOLD", "from the front left"),
        ("FRONTD", "outline of frame and window"),
        ("DIM", "height above the panel"),
    ],
    build=[
        "Rounded square with the bevel.",
        "Cut the window from its outline.",
        "Four countersinks, one recess for the zero adjuster.",
    ],
    unknown=["body of the meter behind the panel", "maker of the meter"],
)
P.part(
    "meter_glass",
    "VU meter window",
    "lens",
    dict(w=est(47, "wider than the window", 1), d=est(38, "higher than the window", 1), h=est(0.8, "thin clear window", 0.4)),
    look=dict(type="glass"),
    material="clear acrylic or glass",
    colour="#f4f6f6",
    finish="clear, high gloss",
    detail=[
        "No bright reflection shows on the photos: it lies at the lower end of the frame wall, just above the dial, or is very well lit. Place estimated."
    ],
    refs=[("UV", "clear view of the dial"), ("SETUP", "dial from low down")],
    build=["Clear plate below the frame."],
    unknown=["how deep it sits"],
)
P.parts["meter_glass"]["profile"] = dict(kind="solids", c="est", src="UV", tol=0.8, solids=[dict(box=[47, 38, 0.8], alpha=0.05)])
P.part(
    "meter_dial",
    "VU meter dial",
    "display",
    dict(w=est(47, "wider than the window", 1), d=est(38, "higher than the window", 1), h=est(0.3, "printed plate", 0.2)),
    dims=dict(
        pivot_from_frame_centre=photo(17.1, "UV", "bearing of the needle, below the centre of the frame, under the hub", 0.5),
        scale_arc_r=photo(28.5, "UV", "black line", 0.3),
        red_band_w=photo(1.4, "UV", None, 0.2),
    ),
    look=dict(type="display", style="analogue vu", accent="#f03022", screen_color="#f4f6f4"),
    material="printed plate, white",
    colour="#f4f6f4",
    finish="matt white, fluorescent white and blue-white under UV light",
    light=dict(
        colour="#cfeeff",
        where="the whole dial, lit from the edge by UV LEDs: cool blue white",
        overload="#ff2a22: the light turns bright red above +3 VU",
        off="white, darker toward the upper edge",
    ),
    detail=[
        "Scale -20 to +3 VU above the arc, 0 to 100 % below it with a row of dots; red band from 0 to +3; minus left, red plus right.",
        "The maker's sign stands in the middle: leave it blank.",
        "The figures are slim geometric letters (Futura type).",
    ],
    refs=[
        ("UV", "close, straight on"),
        ("GOLD", "close"),
        ("SETUP", "figures near"),
        ("DARK", "glow in the dark"),
        ("GMAS", "what the light means"),
    ],
    build=["Flat plate; print it from the printing list, level -3.6 mm."],
    unknown=["true outline behind the frame"],
)
P.parts["meter_dial"]["profile"] = dict(kind="solids", c="est", src="UV", tol=0.8, solids=[dict(box=[47, 38, 0.3], glow=0.35)])
P.part(
    "meter_needle",
    "VU meter needle",
    "other",
    dict(
        w=photo(0.25, "UV", "black needle", 0.08),
        d=photo(23.0, "UV", "visible part, from the hub to its tip at 30.7 mm from the bearing", 0.6),
        h=est(0.2, "thin wire or strip", 0.1),
    ),
    look=dict(type="needle"),
    material="blackened metal",
    colour="#141414",
    finish="matt",
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(71.4, "UV", "36.9 degrees left at rest to 34.5 right at +3", 1.0),
        pivot="17.1 mm toward the player from the middle of the frame",
    ),
    refs=[("UV", "at rest"), ("SETUP", "near the middle of the scale"), ("GOLD", "at rest")],
    build=["Thin bar on the line from the bearing to the tip."],
)
P.parts["meter_needle"]["profile"] = dict(kind="solids", c="photo", src="UV", tol=0.2, solids=[dict(box=[0.25, 23.0, 0.2])])
P.part(
    "phones_jack",
    "Phones socket, 6.35 mm",
    "socket",
    dict(dia=fr(11.3, "black collar", 0.15), h=photo(0.3, "GOLD", "nearly level with the panel", 0.3)),
    dims=dict(
        opening_dia=fr(11.4, None, 0.15),
        bush_outer_dia=photo(9.0, "GOLD", "gold coloured threaded bush, set back", 0.3),
        bore_dia=fr(6.4, None, 0.15),
    ),
    look=dict(type="socket", style="jack_635"),
    material="plastic body, gold coloured metal bush",
    colour="#c9964a",
    finish="collar black gloss, bush gold",
    profile=dict(
        kind="solids",
        c="photo",
        src="GOLD+FRONTD",
        tol=0.4,
        solids=[
            dict(rz=[[4.5, -3], [5.6, -3], [5.6, 0.1], [5.4, 0.3], [5.1, 0.15], [4.5, -0.7], [4.5, -3]], colour="#0c0c0d"),
            dict(
                rz=[[3.2, -9], [4.5, -9], [4.5, -0.9], [4.2, -0.6], [3.7, -0.7], [3.2, -1.2], [3.2, -9]],
                colour="#c9964a",
                metal=True,
            ),
            dict(cyl=[6.4, 0.3], at=[0, 0, -9], colour="#040404"),
        ],
    ),
    detail=[
        "The black collar slopes inward to a gold coloured bush that lies about 0.7 mm below the panel; the bore is black, a contact shines in it."
    ],
    standard="jack-635",
    refs=[("GOLD", "close"), ("FRONTD", "rings"), ("SONO", "black unit"), ("GMAS", "phones output"), ("HIDJAX", "similar type")],
    build=["Revolve the outlines."],
    unknown=["maker"],
)

# ---- rear pieces -----------------------------------------------------------------------------------------------------------------------
R_ = "REAR+SONOR"
pin = [[0, 0], [1.2, 0], [1.2, 11.0], [0.9, 11.7], [0, 12.0]]
P.part(
    "xlr_male",
    "XLR output socket, male",
    "socket",
    dict(dia=rd(22.6, "flange", 0.15), h=dm(1.3, "flange above the rear panel", 0.3)),
    dims=dict(
        mouth_dia=rd(15.93, "opening for the plug", 0.2),
        pin_circle_r=rd(4.0, "contacts", 0.15),
        pin_dia=est(2.4, "XLR standard", 0.1),
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic body, gold plated contacts",
    colour="#121213",
    finish="satin black, glossy edge",
    profile=dict(
        kind="solids",
        c="photo",
        src=R_,
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [8.0, -14],
                    [11.0, -14],
                    [11.0, 0],
                    [11.3, 0],
                    [11.3, 0.9],
                    [11.0, 1.3],
                    [9.6, 1.3],
                    [9.2, 0.6],
                    [8.4, 0.2],
                    [8.0, -0.6],
                    [8.0, -14],
                ]
            ),
            dict(cyl=[16.4, 0.5], at=[0, 0, -14], colour="#0c0c0d"),
            dict(cyl=[2.0, 13], at=[5.4, -5.6, -13], cut=True),
            *[dict(rz=pin, at=[x, y, -13.8], colour="#d9a14a", metal=True) for x, y in ((-4.0, 0), (4.05, 0), (0, 4.0))],
        ],
    ),
    detail=["Three gold contacts: two level, one below them.", "A thin bright ring of light runs round the edge of the flange."],
    standard="xlr-3-male",
    refs=[("REAR", "all four"), ("SONOR", "3000 px"), ("REARD", "flange, mouth, contacts"), ("XLRD", "sizes of the type")],
    build=["Revolve the ring, add the floor and three pins, cut the key slot."],
)
P.part(
    "xlr_female",
    "Mic input, XLR female with latch",
    "socket",
    dict(dia=rd(22.6, "flange", 0.15), h=dm(1.3, "flange above the rear panel", 0.3)),
    dims=dict(
        insert_dia=rd(15.7, "insert with three holes", 0.2),
        groove_outer_dia=rd(19.36, None, 0.2),
        hole_dia=photo(2.9, R_, None, 0.3),
        hole_circle_r=rd(4.0, None, 0.15),
        latch_w=photo(5.4, R_, "clear latch right of the socket", 0.8),
        latch_h=dm(3.4, "above the rear panel", 0.5),
    ),
    look=dict(type="socket", style="xlr_female"),
    material="black plastic, clear plastic latch",
    colour="#121213",
    finish="satin black",
    profile=dict(
        kind="solids",
        c="photo",
        src=R_,
        tol=0.5,
        solids=[
            dict(
                rz=[[9.7, -14], [11.0, -14], [11.0, 0], [11.3, 0], [11.3, 0.9], [11.0, 1.3], [10.2, 1.3], [9.7, 0.7], [9.7, -14]]
            ),
            dict(cyl=[19.4, 0.4], at=[0, 0, -14], colour="#060606"),
            dict(cyl=[15.7, 13.6], at=[0, 0, -13.6], colour="#1d1d1f"),
            *[dict(cyl=[2.9, 6], at=[x, y, -5.9], cut=True) for x, y in ((0, -4.0), (0, 4.0), (-4.0, 0))],
            dict(box=[5.0, 8.4, 3.2], r=1.6, at=[13.4, 0, 0.2], colour="#cfd2d2", alpha=0.45, round=0.5),
        ],
    ),
    detail=[
        "Three black holes: above, left, below.",
        "The latch at the right is clear plastic with a rough, sparkling surface; it carries the word PUSH in the drawing's own version.",
    ],
    standard="xlr-3-female",
    refs=[
        ("REAR", "with the clear latch"),
        ("SONOR", "3000 px"),
        ("REARD", "rings and holes"),
        ("GREAR", "what it does"),
        ("DIM", "height of the latch"),
    ],
    build=["Ring, insert with three holes, clear latch."],
    unknown=["exact shape of the latch"],
)
P.part(
    "rca",
    "Phono (RCA) socket",
    "socket",
    dict(dia=rd(10.8, "black body round the shell", 0.15), h=dm(7.1, "end of the shell above the rear panel", 0.3)),
    dims=dict(shell_dia=rd(8.4, None, 0.15), bore_dia=rd(3.4, None, 0.2), insert_dia=rd(6.1, None, 0.2)),
    look=dict(type="socket", style="rca_black"),
    material="gold plated shell, black insert and body",
    colour="#d59a3a",
    finish="shell bright gold, body satin black",
    profile=dict(
        kind="solids",
        c="photo",
        src=R_ + "+DIM",
        tol=0.4,
        solids=[
            dict(rz=[[3.0, -3], [5.4, -3], [5.4, 0.8], [5.2, 1.0], [4.2, 1.0], [3.0, 0.9], [3.0, -3]], colour="#141415"),
            dict(
                rz=[[3.05, 0], [4.2, 0], [4.2, 6.3], [4.0, 6.9], [3.6, 7.1], [3.2, 6.9], [3.05, 6.4], [3.05, 0]],
                colour="#d59a3a",
                metal=True,
            ),
            dict(rz=[[1.6, -3], [3.06, -3], [3.06, 6.3], [2.2, 6.4], [1.6, 6.0], [1.6, -3]], colour="#17181b"),
            dict(cyl=[3.3, 0.3], at=[0, 0, -3], colour="#040404"),
        ],
    ),
    detail=["All shells gold, all inserts black: left and right are told apart only by the print."],
    standard="rca",
    refs=[("REAR", "all of them"), ("SONOR", "3000 px"), ("REARD", "rings"), ("DIM", "height"), ("RCAJ", "similar type")],
    build=["Revolve body, shell and insert."],
)
P.part(
    "jack_rear",
    "6.35 mm jack with hex nut",
    "socket",
    dict(
        w=rd(11.4, "nut across the flats", 0.3),
        d=rd(13.2, "nut across the corners, one corner points up on the drawing", 0.3),
        h=dm(7.4, "end of the bush above the rear panel", 0.3),
    ),
    dims=dict(
        bore_dia=rd(6.4, None, 0.3),
        bush_dia=dm(8.7, None, 0.3),
        collar_dia=dm(9.9, "ring above the nut", 0.3),
        nut_h=dm(2.1, None, 0.3),
        collar_top=dm(3.8, None, 0.3),
    ),
    look=dict(type="socket", style="jack_635"),
    material="nickel plated metal",
    colour="#a9a9ab",
    finish="nickel: bright edges, dark reflections",
    profile=dict(
        kind="solids",
        c="drw",
        src="DIM+REARD+REAR",
        tol=0.4,
        solids=[
            dict(xy=hexagon(11.4), h=2.1, within=dict(rz=[[0, 0], [6.6, 0], [6.6, 1.5], [5.9, 2.1], [0, 2.1]])),
            dict(cyl=[6.5, 12], at=[0, 0, -6], cut=True),
            dict(rz=ring_of(3.25, 4.95, 2.1, 3.8)),
            dict(rz=[[3.25, -8], [4.3, -8], [4.3, 7.0], [4.05, 7.4], [3.6, 7.4], [3.25, 7.0], [3.25, -8]]),
            dict(cyl=[6.5, 0.3], at=[0, 0, -8], colour="#040404"),
        ],
    ),
    detail=[
        "On the real unit every nut is turned a little differently; the drawing shows them all with a corner up.",
        "Bore completely black.",
    ],
    standard="jack-635",
    refs=[
        ("REAR", "all of them"),
        ("SONOR", "3000 px"),
        ("REARD", "rings and nut"),
        ("DIM", "side view with nut, collar and bush"),
        ("HIDJAX", "similar type"),
    ],
    build=["Hexagon nut with chamfer, collar, threaded bush, dark bore."],
)
P.part(
    "power_socket",
    "Power inlet, 4-pin Kycon",
    "socket",
    dict(dia=rd(14.0, "outer ring", 0.2), h=dm(1.0, "hardly stands out", 0.6)),
    dims=dict(mouth_dia=rd(11.9, None, 0.2), contact_dia=rd(1.8, None, 0.2)),
    look=dict(type="socket", style="din"),
    material="black plastic with a metal shield inside",
    colour="#0f0f10",
    finish="satin black, thin bright shield ring",
    profile=dict(
        kind="solids",
        c="photo",
        src=R_,
        tol=0.5,
        solids=[
            dict(rz=[[5.95, -9], [7.0, -9], [7.0, 0.7], [6.7, 1.0], [6.1, 1.0], [5.95, 0.7], [5.95, -9]]),
            dict(rz=ring_of(5.55, 5.95, -9, 0.4), colour="#8d8d8f", metal=True),
            dict(cyl=[9.6, 7.5], at=[0, 0, -9], colour="#111112"),
            *[dict(cyl=[1.6, 5], at=[x, y, -6], cut=True) for x, y in ((-1.4, -2.2), (1.8, -1.7), (-1.4, 2.0), (1.8, 1.6))],
            dict(box=[2.0, 3.0, 9], at=[-4.7, 0, -8.8], colour="#18181a"),
        ],
    ),
    detail=[
        "Snap and lock connector; the flat side of the plug faces left as seen from behind.",
        "Four contacts, one wide key at the left, two small ones above and below.",
    ],
    refs=[
        ("REAR", "with the thin bright ring"),
        ("SONOR", "3000 px"),
        ("REARD", "keys and contacts"),
        ("GCABLE", "plug and how it is turned"),
        ("GDESC", "names Kycon"),
    ],
    build=["Ring, shield, insert with four holes and keys."],
    unknown=["type number"],
)
P.part(
    "mic_knob",
    "Mic knob (Trim, High, Low)",
    "knob",
    dict(dia=dm(12.1, "body, end view", 0.3), h=dm(19.66, "dimension 169.66 less 150", 0.2)),
    dims=dict(
        starts_at=dm(5.4, "gap to the nut below it", 0.4),
        top_dia=photo(10.0, R_, "dark top", 0.6),
        pointer_w=rd(1.3, None, 0.3),
        skirt_ring_dia=photo(14.0, R_, "bright ring round the foot of the knob, of metal or clear plastic", 1.0),
    ),
    look=dict(type="knob", style="pointer", cap_color="#2c2c2d", body_color="#2c2c2d"),
    material="plastic",
    colour="#2c2c2d",
    finish="matt dark grey, white pointer, bright ring at its foot",
    profile=dict(
        kind="solids",
        c="photo",
        src="DIM+" + R_,
        tol=0.8,
        solids=[
            dict(rz=[[0, 5.4], [6.05, 5.4], [6.05, 14.5], [5.6, 18.2], [5.1, 19.1], [4.4, 19.4], [0, 19.4]]),
            dict(box=[1.3, 4.6, 0.6], at=[0, -3.4, 19.06], colour="#f4f4f4"),
            dict(rz=ring_of(5.9, 7.0, 5.4, 6.4), colour="#c8c8c8", metal=True),
            dict(cyl=[6.2, 5.4], colour="#1a1a1b"),
        ],
    ),
    detail=[
        "The drawing shows a fluted knob with a pointer bar, the photos a smooth dark knob with a bright ring round its foot: height and width follow the drawing, the look follows the photos.",
        "White pointer from near the middle to the edge.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=rd(294, "printed ring", 6)),
    refs=[
        ("REAR", "from above"),
        ("SONOR", "3000 px"),
        ("DIM", "side view"),
        ("REARD", "place and rings"),
        ("GREAR", "what they do"),
    ],
    build=["Turned body on a shaft, white bar on top, bright ring at the foot."],
    unknown=["side outline of the real knob: no photo from the side", "what the bright ring is made of"],
)
P.part(
    "mic_nut",
    "Hex nut of the mic knobs",
    "other",
    dict(dia=rd(12.8, "across the corners", 0.4), h=dm(2.0, None, 0.4)),
    dims=dict(across_flats=rd(11.1, None, 0.4)),
    look=dict(type="nut"),
    material="nickel plated steel",
    colour="#8e8e90",
    finish="satin nickel, in the shadow of the knob",
    refs=[("REARD", "hexagon round the knob"), ("DIM", "side view")],
    build=["Hexagon 11.1 mm across flats."],
    unknown=["not seen on the photos: the knob covers it"],
)
P.parts["mic_nut"]["profile"] = dict(
    kind="solids", c="drw", src="REARD+DIM", tol=0.4, solids=[dict(xy=hexagon(11.1), h=2.0, holes=[circle(3.2)])]
)
P.part(
    "key_mic",
    "Key: channel six, Line A to MIC",
    "button",
    dict(dia=dm(5.7, "end view", 0.25), h=dm(4.8, "above the rear panel", 0.3)),
    dims=dict(hole_dia=rd(6.6, None, 0.2)),
    look=dict(type="button", style="unlit", shape="round", cap_color="#1d1d1e"),
    material="black plastic",
    colour="#1d1d1e",
    finish="satin",
    profile=dict(
        kind="solids",
        c="drw",
        src="DIM+REARD",
        tol=0.3,
        solids=[dict(rz=[[0, -3], [2.85, -3], [2.85, 4.5], [2.6, 4.8], [0, 4.8]])],
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(2.5, "usual latching key", 1.0), latching=True),
    refs=[("REAR", "from above"), ("REARD", "place"), ("DIM", "height"), ("GREAR", "what it does")],
    build=["Round black cap."],
    unknown=["height when pressed"],
)
teeth = [polar(6.2 - 0.15 * (i % 2), 360 * i / 160) for i in range(160)]
P.part(
    "ground_post",
    "Earth post with knurled nut",
    "terminal",
    dict(dia=rd(12.4, "knurled disc", 0.2), h=dm(7.4, "top above the rear panel", 0.3)),
    dims=dict(stem_dia=dm(5.9, None, 0.3), disc_from=dm(4.8, "lower side of the disc", 0.3)),
    look=dict(type="terminal", style="ground"),
    material="nickel plated or stainless steel",
    colour="#cfcfd0",
    finish="turned top: fine circles with a bright fan; knurled edge",
    profile=dict(
        kind="solids",
        c="drw",
        src="DIM+REAR",
        tol=0.3,
        solids=[
            dict(cyl=[5.9, 4.9]),
            dict(
                xy=[list(q) for q in teeth],
                h=2.6,
                at=[0, 0, 4.8],
                within=dict(rz=[[0, 4.8], [5.9, 4.8], [6.25, 5.1], [6.25, 7.1], [5.9, 7.4], [0, 7.4]]),
            ),
        ],
    ),
    detail=["Four of them, between the six RCA blocks, each with an earth sign printed below."],
    refs=[("REAR", "from above, bright fan"), ("SONOR", "3000 px"), ("DIM", "side view"), ("REARD", "place and size")],
    build=["Stem and disc, knurl the edge."],
)
P.part(
    "type_plate",
    "Plate for the maker's initials and the serial number",
    "label",
    dict(w=rd(70.3, None, 0.3), d=rd(12.1, None, 0.3), h=est(0.5, "thin plate", 0.3)),
    dims=dict(
        corner_r=rd(3.0, None, 0.5),
        field_x0=photo(12.9, R_, "first white field, from the left edge", 0.4),
        field_x1=photo(35.3, R_, None, 0.4),
        field2_x0=photo(37.1, R_, None, 0.4),
        field2_x1=photo(64.1, R_, None, 0.4),
        fields_y0=photo(4.9, R_, None, 0.4),
        fields_y1=photo(10.9, R_, None, 0.4),
    ),
    look=dict(type="label"),
    material="white or bare aluminium plate, printed black",
    colour="#eeeeee",
    finish="satin",
    profile=dict(
        kind="solids",
        c="photo",
        src=R_,
        tol=0.4,
        solids=[
            dict(box=[70.3, 12.1, 0.45], r=3.0),
            dict(box=[58.4, 10.8, 0.05], at=[0.2, 0, 0.45], colour="#101011"),
            dict(box=[22.4, 6.0, 0.05], at=[-11.05, 1.85, 0.48]),
            dict(box=[27.0, 6.0, 0.05], at=[15.45, 1.85, 0.48]),
        ],
    ),
    detail=[
        "Black field with two white fields to write on; above them in white: Assembled by, Serial Number.",
        "The maker's sign in its lower left corner: leave blank.",
        "The drawing shows the plate empty; the photo has no serial number on it.",
    ],
    refs=[("REAR", "print and screws"), ("SONOR", "3000 px"), ("REARD", "outline and screws")],
    build=["Thin plate, print, two screws."],
)
P.part(
    "plate_screw_rear",
    "Screw of the type plate",
    "screw",
    dict(dia=rd(4.76, None, 0.15), h=est(1.3, "domed head", 0.4)),
    look=dict(type="screw"),
    material="nickel plated steel",
    colour="#b9b9ba",
    finish="bright",
    refs=[("REAR", "bright cross heads"), ("REARD", "place and size")],
    build=["Domed head with a cross slot."],
    detail=["The only two bright screws at the rear."],
)
P.parts["plate_screw_rear"]["profile"] = dict(
    kind="solids",
    c="photo",
    src=R_,
    tol=0.3,
    solids=[
        dict(rz=[[0, 0], [2.3, 0], [2.38, 0.3], [2.1, 0.9], [1.4, 1.2], [0, 1.3]]),
        dict(box=[2.6, 0.6, 2], at=[0, 0, 0.6], cut=True),
        dict(box=[0.6, 2.6, 2], at=[0, 0, 0.6], cut=True),
    ],
)

# ---- power supply (loose, not shown) ----------------------------------------------------------------------------------------------------
P.part(
    "psu",
    "Europa power supply (separate box)",
    "chassis",
    dict(w=pub(200, "SPEC"), d=pub(200, "SPEC"), h=drw(52.3, "PSUD", "with feet and lamps; 48.10 for the case", 0.05)),
    dims=dict(
        case_h=drw(48.1, "PSUD", "dimension", 0.05),
        socket_ring_dia=drw(19.0, "PSUD", "dimension", 0.05),
        socket_out=drw(7.5, "PSUD", "dimension", 0.05),
        socket_x=drw(100.0, "PSUD", "dimension", 0.05),
        mains_side_left=drw(75.03, "PSUD", "dimension", 0.05),
        mains_side_right=drw(74.17, "PSUD", "dimension", 0.05),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="PSUD",
        tol=0.6,
        solids=[
            dict(box=[200, 200, 48.1], r=1.5, at=[0, 0, 4.2]),
            dict(cyl=[19, 7.5], at=[0, -100, 28.0], axis=[0, -1, 0], colour="#101011"),
            *[dict(cyl=[14, 4.2], at=[x, y, 0], colour="#0c0c0c") for x in (-85, 85) for y in (-85, 85)],
            *[dict(cyl=[4, 0.6], at=[x, -49, 52.0], colour="#6aff5a") for x in (-8, 8)],
        ],
    ),
    look=dict(type="case"),
    material="folded steel sheet (est)",
    colour="#1c1c1d",
    finish="black powder coat, white print",
    detail=[
        "Two status lamps on top: green good, amber too hot, red shut down.",
        "Front: round 5-pin socket with screw ring between two fields of holes; louvres in both ends.",
        "The guide calls for no other supply; the box stands away from the mixer.",
    ],
    light=dict(colour="#58e04a", where="two status lamps"),
    refs=[("PSUD", "all sizes"), ("GPSU", "photos from above and of both ends"), ("PSUPDF", "data"), ("GCABLE", "socket")],
    build=["Box with four feet, socket ring, lamps."],
    unknown=["foot sizes, screws and hole fields were not measured one by one"],
)
P.part(
    "psu_cable",
    "Cable between Europa and mixer",
    "other",
    dict(w=est(1000, "length is not published", 700), d=est(16, "plug", 3), h=est(16, "plug", 3)),
    profile=dict(
        kind="solids",
        c="est",
        src="GCABLE",
        tol=3,
        solids=[
            dict(path=[[-450, 0, 8], [450, 0, 8]], dia=7, colour="#111112"),
            dict(cyl=[14, 40], at=[-490, 0, 8], axis=[1, 0, 0], colour="#151516"),
            dict(cyl=[16, 45], at=[490, 0, 8], axis=[-1, 0, 0], colour="#b8b8ba", metal=True),
        ],
    ),
    look=dict(type="cable"),
    material="rubber or pvc cable",
    colour="#111112",
    finish="matt; plug at the supply bright metal, plug at the mixer black",
    refs=[("GCABLE", "picture of the cable"), ("PSUPDF", "supply")],
    build=["Cable with a black Kycon plug and a metal 5-pin plug with screw ring."],
    unknown=["length and all sizes"],
)

# ---- places: case -----------------------------------------------------------------------------------------------------------------------------
P.place("front_panel", "front_panel", 241.25, 89.0, ZB, note="its top face carries the controls")
P.place(
    "case_shell",
    "case_shell",
    241.25,
    drw(89.0, "REARD", "3.25 mm of panel stand over on both long sides", 0.2),
    ZR,
    parent="front_panel",
)
P.place(
    "rear_panel",
    "rear_panel",
    241.25,
    89.0,
    round(ZR + 1.5, 2),
    rot=180,
    parent="case_shell",
    face="bottom",
    note="outer face level with the ends of the cover sheet; own x to the right and y down as seen from behind",
)
P.place("vent_wall", "vent_wall", 241.25, 173.25, WALL_Z, parent="rear_panel", face="front", note="outer face at y 174.75")
for side, x in (("left", 11.45), ("right", 471.05)):
    P.place(
        "mounting_ear",
        f"ear_{side}",
        rd(x, None, 0.3),
        89.0,
        est(ZB, "let into the back of the panel", 1.5),
        parent="front_panel",
        mirror=side == "right" or None,
    )
for i, (x, y) in enumerate(((8.005, 38.2), (8.005, 139.8), (474.6, 38.2), (474.6, 139.8))):
    P.place(
        "rack_slot",
        f"rack_slot_{i + 1}",
        fr(x, "slot centre", 0.05),
        drw(y, "DIM", "38.20 from the edge", 0.05),
        ZB,
        parent="front_panel",
    )
for i, (x, y) in enumerate(((7.94, 50.9), (7.94, 127.1), (474.5, 50.9), (474.5, 127.1))):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        fr(x, "screw centre", 0.05),
        fr(y, "screw centre", 0.05),
        Hf - 1.75,
        rot=(12, 47, 20, 5)[i],
        parent="front_panel",
        face="top",
        note="flush",
    )
SIDE = [(167.7, 29.9), (167.7, 119.9), (144.7, 142.9), (90.2, 142.9), (35.7, 142.9)]
for side, x in (("right", 461.25 - 1.6), ("left", 21.25 + 1.6)):
    for i, (y, back) in enumerate(SIDE):
        P.place(
            "case_screw",
            f"{side}_screw_{i + 1}",
            x,
            dm(y, "screw centre", 0.2) if side == "right" else est(y, "mirror image of the right end", 2),
            (
                dm(round(ZB - back, 2), "screw centre", 0.2)
                if side == "right"
                else est(round(ZB - back, 2), "mirror image of the right end", 2)
            ),
            parent="case_shell",
            face=side,
        )
for i, back in enumerate((83.4, 123.4)):
    P.place(
        "case_screw",
        f"lower_screw_{i + 1}",
        dm(375.95, "screw centre", 0.2),
        174.75 - 1.6,
        dm(round(ZB - back, 2), "screw centre", 0.2),
        parent="vent_wall",
        face="front",
    )

# ---- places: channels -------------------------------------------------------------------------------------------------------------------------------
POSE = json.load(open(f"{WORK}/turns.json"))
turn_ = lambda k: 210 if k == "hpf6" else POSE[k]["gold"][0]
WORDS = ["one", "two", "three", "four", "five", "six"]
KZ = dict(knob_isolator=14.1, knob_small=10.7, knob_medium=15.05, knob_large=15.1)


def put_knob(part, id, x, y, section, name, pose, label, z=0.0, **kw):
    P.put(
        part,
        id,
        (fr(x, "knob centre", 0.05), fr(y, "knob centre", 0.05)),
        section,
        name,
        rot_deg=turn_(pose),
        label=label,
        scale=dict(dots=0),
        z_base=round(Hf + z, 2),
        **kw,
    )
    P.place(part + "_disc", id + ".disc", x, y, round(Hf + z + KZ[part] - 0.5, 2), parent=id, face="top")


for n, word in enumerate(WORDS):
    c, dx, k = f"channel_{n + 1}", 50.0 * n, n + 1
    put_knob("knob_small", f"{c}.aux", 48 + dx, 17.5, c, f"Aux send, channel {k}", f"aux{k}", "Aux", manual_ref="guide p.10")
    P.put(
        "key_pre",
        f"{c}.pre",
        (fr(41.9 + dx, "key centre", 0.05), fr(31.1, "key centre", 0.05)),
        c,
        f"Aux pre / post fader, channel {k}",
        label="pre",
        manual_ref="guide p.10",
    )
    put_knob("knob_small", f"{c}.trim", 48 + dx, 47.5, c, f"Trim, channel {k}", f"trim{k}", "Trim", manual_ref="guide p.10")
    P.put(
        "toggle",
        f"{c}.input",
        (fr(41.2 + dx, "bush centre", 0.05), fr(63.65, "bush centre", 0.05)),
        c,
        f"Input select, channel {k}",
        side_labels=[["RIAA", "Line"], ["Line A", "Line B"], ["Line A/Mic", "Line B"]][max(0, n - 3)],
        manual_ref="guide p.10",
    )
    put_knob(
        "knob_medium", f"{c}.hpf", 48 + dx, 87.5, c, f"High-pass filter, channel {k}", f"hpf{k}", "HPF", manual_ref="guide p.10"
    )
    P.put(
        "cue_key",
        f"{c}.cue",
        (fr(63 + dx, "key centre", 0.05), fr(117.5, "key centre", 0.05)),
        c,
        f"Cue, channel {k}",
        label="Cue",
        manual_ref="guide p.11",
    )
    P.place("cue_ring", f"{c}.cue.ring", 63 + dx, 117.5, round(Hf + 1.0, 2), parent=f"{c}.cue", face="top")
    P.place(
        "led_groove",
        f"{c}.meter",
        fr(40.6 + dx, "groove centre", 0.05),
        fr(141.55, "groove centre", 0.05),
        ZB,
        parent="front_panel",
        face="top",
    )
    for i, lab in enumerate(("PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25")):
        P.put(
            "led_" + ("red" if i == 0 else "orange" if i < 4 else "green"),
            f"{c}.level_{('pk', 'p9', 'p6', 'p3', '0', 'm3', 'm6', 'm9', 'm12', 'm25')[i]}",
            (fr(40.6 + dx, "LED column", 0.05), fr(round(118.72 + 5.08 * i, 2), "LED row", 0.05)),
            c,
            f"Level LED {lab} dB, channel {k}",
            side_label=lab,
            z_base=round(Hf - GROOVE, 2),
            manual_ref="guide p.11",
        )
    put_knob(
        "knob_large", f"{c}.fader", 63 + dx, 153.5, c, f"Channel fader, channel {k}", f"fad{k}", None, manual_ref="guide p.11"
    )
# ---- places: master ------------------------------------------------------------------------------------------------------------------------------------
for nm, y in (("High", 82.75), ("Mid", 119.75), ("Low", 156.75)):
    put_knob(
        "knob_isolator", f"isolator.{nm.lower()}", 363.0, y, "isolator", f"Isolator {nm}", nm.lower(), nm, manual_ref="guide p.13"
    )
for nm, id, x, y, pose in (
    ("Master", "master", 407.5, 79.5, "master"),
    ("Phones", "phones", 407.5, 122.5, "phones"),
    ("Add Mix", "add_mix", 407.5, 160.0, "addmix"),
    ("Booth", "booth", 443.5, 79.5, "booth"),
    ("HF", "booth_hf", 443.5, 106.5, "hf"),
    ("LF", "booth_lf", 443.5, 133.5, "lf"),
):
    put_knob(
        "knob_small",
        f"master.{id}",
        x,
        y,
        "master",
        {"HF": "Booth high EQ", "LF": "Booth low EQ"}.get(nm, nm),
        pose,
        nm,
        manual_ref="guide p.14",
    )
MET = [("left", 363.09, "LEFT"), ("right", 425.08, "RIGHT")]
REST = -36.9
for nm, x, lab in MET:
    P.put(
        "meter_dial",
        f"meters.{nm}",
        (fr(x, "frame centre", 0.1), fr(31.0, "middle of the dial plate", 0.5)),
        "meters",
        f"VU meter {nm}",
        label=lab,
        z_base=round(Hf - FLOOR, 2),
        needle_deg=REST,
        manual_ref="guide p.13",
    )
    P.place(
        "meter_frame",
        f"meters.{nm}.frame",
        fr(x, "frame centre", 0.05),
        fr(36.08, "frame centre", 0.05),
        Hf,
        parent="front_panel",
        face="top",
    )
    P.place(
        "meter_glass",
        f"meters.{nm}.glass",
        x,
        31.0,
        est(round(Hf - 1.6, 2), "between dial and frame face", 1.5),
        parent=f"meters.{nm}.frame",
        face="top",
        shown=False,
        note="clear: left off in the normal view",
    )
    a = math.radians(REST)
    rm = 30.7 - 11.5
    P.place(
        "meter_needle",
        f"meters.{nm}.needle",
        round(x + rm * math.sin(a), 2),
        round(36.0 + 17.1 - rm * math.cos(a), 2),
        est(round(Hf - 3.0, 2), "just above the dial", 0.5),
        rot=REST,
        parent=f"meters.{nm}",
        face="top",
        note="at rest; it turns round x of the frame, y 53.1",
    )
    for i, (sx, sy) in enumerate(((-22.5, 13.47), (22.5, 13.47), (-22.5, 58.49), (22.5, 58.49))):
        P.place(
            "meter_screw",
            f"meters.{nm}.screw_{i + 1}",
            fr(round(x + sx, 2), "screw centre", 0.05),
            fr(sy, "screw centre", 0.05),
            round(Hf - 0.35, 2),
            rot=(10, 35, 52, 0)[i],
            parent=f"meters.{nm}.frame",
            face="top",
        )
    P.place(
        "zero_screw",
        f"meters.{nm}.zero",
        fr(x, "screw centre", 0.05),
        fr(56.2, "screw centre", 0.05),
        round(Hf + 0.65, 2),
        parent=f"meters.{nm}.frame",
        face="top",
    )
P.put(
    "phones_jack",
    "master.phones_socket",
    (fr(437.6, "socket centre", 0.05), fr(162.5, "socket centre", 0.05)),
    "master",
    "Phones socket, 6.35 mm",
    manual_ref="guide p.14",
)

# ---- places: rear, pieces that point down ----------------------------------------------------------------------------------------------------------------
BOT = []


def rear(part, id, x, y, name, label=None, sublabel=None, rot=0.0, z=0.0, control=True, tol=0.05):
    P.place(
        part,
        id,
        rd(xp(x), "read from behind", tol),
        rd(y, None, tol),
        round(ZR - z, 2),
        rot=round((180 + rot) % 360, 1),
        parent="rear_panel",
        face="bottom",
    )
    if control:
        q = P.parts[part]
        BOT.append(
            dict(
                id=id,
                part=part,
                section="rear",
                surface="bottom",
                type=q["look"].get("type"),
                style=q["look"].get("style"),
                name=name,
                x=xp(x),
                y=y,
                x_rear_view=x,
                z_face=round(ZR, 2),
                **{k: float(v) for k, v in q["size"].items() if isinstance(v, (int, float, Num))},
                **({"label": label} if label else {}),
                **({"sublabel": sublabel} if sublabel else {}),
                src="REARD",
            )
        )


for nm, x in (("booth", 40.45), ("master", 76.46)):
    for s, y, dy in (("L", 37.51, 0.0), ("R", 77.51, 40.0)):
        rear("xlr_male", f"rear.{nm}_{s.lower()}", x, y, f"{nm.title()} Out {s}", f"{nm.title()} Out", s)
        rear(
            "rear_screw_small",
            f"rear.{nm}_{s.lower()}_screw_1",
            round(x - 9.9, 2),
            round(27.58 + dy, 2),
            "",
            control=False,
            rot=20,
        )
        rear(
            "rear_screw_small",
            f"rear.{nm}_{s.lower()}_screw_2",
            round(x + 9.89, 2),
            round(47.4 + dy, 2),
            "",
            control=False,
            rot=50,
        )
for s, x in (("L", 111.5), ("R", 125.46)):
    rear("rca", f"rear.record_{s.lower()}", x, 44.22, f"Record Out {s}", "Record Out", s)
rear("rear_screw_large", "rear.record_screw", 118.48, 35.02, "", control=False)
rear("xlr_female", "rear.mic", 153.48, 36.98, "Mic input")
rear("rear_screw_small", "rear.mic_screw_1", 163.39, 27.07, "", control=False, rot=10)
rear("rear_screw_small", "rear.mic_screw_2", 143.57, 46.89, "", control=False, rot=35)
rear("key_mic", "rear.line_a_to_mic", 147.44, 20.02, "Channel six: Line A to MIC", "Ch Six", "Line A to MIC")
for nm, y, a in (("Mic Trim", 58.95, 215), ("High", 77.0, 215), ("Low", 94.98, 215)):
    rear("mic_knob", f"rear.mic_{nm.split()[-1].lower()}", 150.95, y, nm, nm, rot=a)
    rear("mic_nut", f"rear.mic_{nm.split()[-1].lower()}_nut", 150.95, y, "", control=False)
rear("power_socket", "rear.power", 105.06, 114.04, "Power inlet", "75W MAX")
for ch, x in CH.items():
    for s, dx in (("L", 0.0), ("R", 14.0)):
        for row, y in enumerate((30.0, 44.03)):
            kind = (("RIAA", "line") if ch < 5 else ("line A", "line B"))[row]
            rear(
                "rca",
                f"rear.ch{ch}_{kind.replace(' ', '_').lower()}_{s.lower()}",
                round(x + dx, 2),
                y,
                f"Channel {WORDS[ch - 1]} {kind} {s}",
                WORDS[ch - 1],
                kind,
            )
    rear("rear_screw_large", f"rear.ch{ch}_screw", round(x + 7.0, 2), 36.98, "", control=False, rot=7 * ch)
for i, x in enumerate(GND):
    rear("ground_post", f"rear.ground_{i + 1}", x, 37.01, f"Earth post {i + 1}")
for i, (nm, x) in enumerate(JACKS.items()):
    for j, (s, y) in enumerate((("L", 132.64), ("R", 152.64))):
        lab = {"aux_out": "Aux Out", "aux_return": "Aux Return", "insert": "Master Insert"}.get(nm, "Channel Direct Out")
        rear(
            "jack_rear",
            f"rear.{nm}_{s.lower()}",
            x,
            y,
            f"{lab}{' ' + nm[-1] if 'direct' in nm else ''} {s}",
            lab,
            s,
            rot=(4 * i + 17 * j) % 30 - 12,
        )
rear("type_plate", "rear.type_plate", 283.48, 94.78, "Plate: Assembled by, Serial Number", "Assembled by", "Serial Number")
for i, x in enumerate((251.47, 315.48)):
    rear("plate_screw_rear", f"rear.type_plate_screw_{i + 1}", x, 94.78, "", control=False, z=0.5, rot=(35, 5)[i])
P.place("psu", "supply.europa", est(700, "loose piece, stands anywhere", 500), est(100, "loose piece", 500), 0.0, shown=False)
P.place("psu_cable", "supply.cable", est(700, "loose piece", 500), est(300, "loose piece", 500), 0.0, shown=False)

# ---- printing on the front panel ---------------------------------------------------------------------------------------------------------------------------
WH = "#f2f2f2"
T = lambda t, x0, y0, x1, y1, **kw: P.text(t, [round(v, 2) for v in (x0, y0, x1, y1)], "FRONTD", color=kw.pop("color", WH), **kw)


def ring(x, y, r_out, w, a0, a1, what):
    P.print(
        "printed_arc",
        [round(x - r_out, 2), round(y - r_out, 2), round(x + r_out, 2), round(y + r_out, 2)],
        "FRONTD",
        centre=[x, y],
        r_outer=r_out,
        arcs=[dict(a0=a0, a1=a1, w0=w, w1=w)],
        color=WH,
        what=what,
    )


def dashes(x, y, r_out, w, what, wide):
    P.print(
        "printed_arc",
        [round(x - r_out, 2), round(y - r_out, 2), x, round(y + r_out, 2)],
        "FRONTD",
        centre=[x, y],
        r_outer=r_out,
        arcs=[
            dict(a0=round(-14.4 - 16.3 * i - wide / 2, 1), a1=round(-14.4 - 16.3 * i + wide / 2, 1), w0=w, w1=w) for i in range(9)
        ],
        color=WH,
        what=what,
    )


def dot(x, y, dia, open_=None, what="end dot"):
    if open_:
        P.print(
            "printed_arc",
            [round(x - dia / 2, 2), round(y - dia / 2, 2), round(x + dia / 2, 2), round(y + dia / 2, 2)],
            "FRONTD",
            centre=[x, y],
            r_outer=round(dia / 2, 2),
            arcs=[dict(a0=0, a1=360, w0=open_, w1=open_)],
            color=WH,
            what=what,
        )
    else:
        P.print(
            "printed_dots",
            [round(x - dia / 2, 2), round(y - dia / 2, 2), round(x + dia / 2, 2), round(y + dia / 2, 2)],
            "FRONTD",
            points=[[x, y]],
            dot_mm=dia,
            color=WH,
            what=what,
        )


for n, word in enumerate(WORDS):
    dx, last = 50.0 * n, 0.0
    P.print(
        "printed_icon",
        [58.44 + dx, 4.29, 76.1 + dx, 10.61],
        "FRONTD",
        icon="white block behind the channel number",
        outline=[[58.44 + dx, 4.29], [76.1 + dx, 4.29], [76.1 + dx, 10.61], [58.44 + dx, 10.61]],
        color=WH,
    )
    half = dict(one=5.3, two=5.2, three=6.9, four=5.6, five=5.1, six=3.9)[word]
    T(
        word,
        67.27 - half + dx,
        5.6,
        67.27 + half + dx,
        9.4,
        color="#19191a",
        weight="bold",
        what="dark letters: the bare panel in the white block",
    )
    T("Aux", 62.13 + dx, 20.1, 70.2 + dx, 23.3, weight="bold")
    T("∞", 36.25 + dx, 25.29, 39.86 + dx, 26.99)
    T("+10", 55.88 + dx, 24.73, 61.2 + dx, 27.27)
    T("pre", 32.38 + dx, 32.18, 37.2 + dx, 34.78)
    P.print(
        "printed_path",
        [31.84 + dx, 17.28, 37.7 + dx, 31.1],
        "FRONTD",
        points=[
            [36.4 + dx, 17.5],
            [33.1 + dx, 17.5],
            [32.4 + dx, 17.8],
            [32.05 + dx, 18.5],
            [32.05 + dx, 30.0],
            [32.4 + dx, 30.7],
            [33.1 + dx, 31.05],
            [37.75 + dx, 31.05],
        ],
        line_mm=0.42,
        color=WH,
        what="line from the aux knob to the pre key",
    )
    ring(41.9 + dx, 31.1, 4.35, 0.42, -147, -33, "bow left of the pre key")
    T("Trim", 62.08 + dx, 37.6, 71.23 + dx, 40.88, weight="bold")
    ring(48 + dx, 47.5, 12.4, 0.52, -147, 147, "trim ring")
    for sx in (-6.75, 6.75):
        dot(48 + sx + dx, 57.75, 1.7)
    T("∞", 36.34 + dx, 57.59, 39.95 + dx, 59.28)
    T("+10", 56.15 + dx, 57.1, 61.55 + dx, 59.58)
    if n < 4:
        T("RIAA", 29.8 + dx, 60.75, 37.3 + dx, 63.12)
        T("Line", 29.8 + dx, 64.1, 36.05 + dx, 66.62)
    elif n == 4:
        T("Line A", 245.71, 60.6, 255.08, 63.12)
        T("Line B", 245.71, 64.1, 254.86, 66.62)
    else:
        T("Line A/Mic", 295.96, 60.6, 312.22, 63.12)
        T("Line B", 295.96, 64.1, 305.1, 66.62)
    T("HPF", 62.08 + dx, 70.57, 71.55 + dx, 74.07, weight="bold")
    ring(48 + dx, 87.5, 16.65, 0.52, -147.5, 147.5, "high-pass ring")
    dot(39.95 + dx, 101.65, 2.7)
    dot(56.05 + dx, 101.65, 2.7, 0.5)
    for i, lab in enumerate(("PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25")):
        y = 118.72 + 5.06 * i
        x0, x1 = {0: (33.85, 36.56), 4: (35.3, 36.35), 8: (33.6, 36.8), 9: (33.45, 37.05)}.get(i, (33.97, 36.4))
        T(lab, x0 + dx, y - 1.18, x1 + dx, y + 1.18, weight="condensed")
    T(str(n + 1), 49.35 + dx, 128.6, 51.8 + dx, 132.05, weight="bold")
    T("Cue", 62.2 + dx, 128.6, 71.75 + dx, 132.2, weight="bold")
    P.print(
        "printed_ticks",
        [44.1 + dx, 134.6, 81.9 + dx, 171.4],
        "FRONTD",
        centre=[63 + dx, 153.5],
        r0=17.6,
        r1=18.85,
        marks=[[round((212 + 15.57 * i) % 360, 1), 1.15] for i in range(19)],
        color=WH,
        what="19 small marks round the fader",
    )
    P.print(
        "printed_ticks",
        [71.45 + dx, 168.0, 74.85 + dx, 171.4],
        "FRONTD",
        centre=[63 + dx, 153.5],
        r0=17.9,
        r1=20.4,
        marks=[[147.9, 2.5]],
        color=WH,
        what="large square: end of the fader",
    )
P.brand([3.5, 5.5, 36.0, 13.9], "FRONTD", "model name orbit.6 in the maker's own lettering")
P.brand(
    [456.5, 156.05, 473.7, 168.95],
    "FRONTD",
    "maker's sign in a frame with round corners; on the gold unit a black field with white sign",
)
T("LEFT", 358.85, 3.27, 367.3, 5.98, weight="bold")
T("RIGHT", 419.6, 3.27, 430.7, 5.98, weight="bold")
for word, x1, y0, y1, cy, m in (
    ("High", 346.88, 67.07, 70.69, 82.75, 0.0),
    ("Mid", 344.6, 104.0, 107.65, 119.75, 0.0),
    ("Low", 345.4, 140.92, 144.53, 156.75, 0.0),
):
    T(word, 336.16, y0, x1, y1, weight="bold")
    dashes(363.0, cy, 16.05, 1.15, "isolator ring, cut side", 9.5)
    ring(363.0, cy, 16.05, 1.15, 10.5, 149, "isolator ring, boost side")
    dot(363.14, cy - 15.65, 2.8, 0.5, "centre mark")
    T("∞", 349.03, cy + 15.4, 354.11, cy + 17.75, weight="bold")
    T("+6", 371.27, cy + 15.1, 376.69, cy + 17.8, weight="bold")
for word, x0, y0, x1, y1 in (
    ("Master", 379.97, 67.07, 396.68, 70.75),
    ("Booth", 418.81, 67.07, 432.81, 70.75),
    ("Phones", 399.05, 104.4, 416.33, 108.06),
    ("Add Mix", 399.28, 142.35, 416.1, 145.55),
    ("HF", 427.06, 91.92, 433.27, 95.53),
    ("LF", 427.06, 122.18, 432.25, 125.79),
):
    T(word, x0, y0, x1, y1, weight="bold")
for x, y in ((407.5, 79.5), (443.5, 79.5), (407.5, 122.5), (407.5, 160.0)):
    ring(x, y, 12.4, 0.52, -147, 147, "scale ring")
    for sx in (-6.6, 6.6):
        dot(x + sx, y + 10.3, 1.7)
for y in (106.5, 133.5):
    dashes(443.5, y, 12.85, 0.5, "booth EQ ring, cut side", 10.5)
    ring(443.5, y, 12.85, 0.5, 11, 149, "booth EQ ring, boost side")
    dot(443.65, y - 12.65, 2.4, 0.42, "centre mark")
    P.print(
        "printed_lines",
        [432.48, y + 10.95, 454.72, y + 13.4],
        "FRONTD",
        points=[
            [432.48, y + 12.18, 434.85, y + 12.18],
            [452.35, y + 12.18, 454.72, y + 12.18],
            [453.54, y + 11.0, 453.54, y + 13.37],
        ],
        line_mm=0.68,
        color=WH,
        what="minus and plus",
    )
for x in (388.89, 424.57):
    P.print(
        "printed_line",
        [x - 0.15, 107.4, x + 0.15, 168.9],
        "FRONTD",
        points=[[x, 107.4], [x, 168.9]],
        line_mm=0.4,
        color=WH,
        what="dividing line",
    )
    for y in (106.55, 169.75):
        dot(x, y, 1.75, 0.34, "open end of the dividing line")
P.print(
    "printed_icon",
    [434.5, 169.5, 440.7, 173.9],
    "FRONTD",
    icon="headphones",
    outlines=[
        [[434.51, 172.4], [434.75, 171.6], [435.3, 171.2], [435.9, 171.1], [435.9, 173.89], [435.3, 173.85], [434.75, 173.3]],
        [[440.72, 172.4], [440.48, 171.6], [439.93, 171.2], [439.3, 171.1], [439.3, 173.89], [439.93, 173.85], [440.48, 173.3]],
        [
            [435.5, 171.3],
            [435.7, 170.4],
            [436.4, 169.8],
            [437.2, 169.5],
            [438.0, 169.5],
            [438.85, 169.8],
            [439.5, 170.4],
            [439.7, 171.3],
            [439.4, 171.3],
            [439.15, 170.6],
            [438.65, 170.1],
            [437.95, 169.85],
            [437.25, 169.85],
            [436.55, 170.1],
            [436.05, 170.6],
            [435.8, 171.3],
        ],
    ],
    color=WH,
)
# dials: everything counted from the bearing of the needle
BLK, RED, LV = "#2a3030", "#f03022", round(-FLOOR + 0.33, 2)
UVT = lambda t, x0, y0, x1, y1, **kw: P.text(t, [round(v, 2) for v in (x0, y0, x1, y1)], "UV", level=LV, **kw)
for nm, x, lab in MET:
    py = 36.0 + 17.1
    box_ = [round(x - 17.5, 2), round(py - 34, 2), round(x + 17.5, 2), round(py - 20, 2)]
    P.print(
        "printed_arc",
        box_,
        "UV",
        centre=[x, py],
        r_outer=28.65,
        arcs=[dict(a0=-36.6, a1=-15.4, w0=0.28, w1=0.28), dict(a0=-15.4, a1=14.6, w0=0.28, w1=0.28)],
        color=BLK,
        level=LV,
        what="scale line",
    )
    P.print(
        "printed_arc",
        box_,
        "UV",
        centre=[x, py],
        r_outer=29.3,
        arcs=[dict(a0=14.6, a1=36.4, w0=1.45, w1=1.45)],
        color=RED,
        level=LV,
        what="red band 0 to +3",
    )
    P.print(
        "printed_ticks",
        box_,
        "UV",
        centre=[x, py],
        r0=28.4,
        r1=30.5,
        marks=[[a % 360, 0.5] for a in (-36.6, -33.2, -24.9, -17.7, -11.5, -2.6, 2.5, 8.3)],
        color=BLK,
        level=LV,
        what="long marks: -20 (two), -10, -7, -5, -3, -2, -1",
    )
    P.print(
        "printed_ticks",
        box_,
        "UV",
        centre=[x, py],
        r0=28.4,
        r1=29.8,
        marks=[[a % 360, 0.32] for a in (-15.4, -7.0, 11.8)],
        color=BLK,
        level=LV,
        what="short marks",
    )
    P.print(
        "printed_ticks",
        box_,
        "UV",
        centre=[x, py],
        r0=29.0,
        r1=30.4,
        marks=[[15.4, 0.8], [22.2, 0.7], [28.8, 0.7], [35.6, 0.8]],
        color=RED,
        level=LV,
        what="red marks 0, 1, 2, 3",
    )
    P.print(
        "printed_dots",
        box_,
        "UV",
        points=[
            [round(x + polar(27.0, a)[0], 2), round(py + polar(27.0, a)[1], 2)]
            for a in (-35.7, -28.9, -25.4, -19.8, -14.4, -8.6, -2.9, 3.0, 9.0, 15.1)
        ],
        dot_mm=0.9,
        color=BLK,
        level=LV,
        what="dots of the per cent scale",
    )
    for t, a, r in (
        ("20", -34.0, 32.3),
        ("10", -25.0, 32.5),
        ("7", -18.0, 32.4),
        ("5", -11.3, 32.3),
        ("3", -2.4, 32.3),
        ("2", 3.2, 32.3),
        ("1", 8.6, 32.2),
        ("0", 16.6, 32.2),
        ("1", 22.8, 32.2),
        ("2", 29.3, 32.2),
        ("3", 35.6, 32.3),
    ):
        P.print(
            "printed_arc_text",
            box_,
            "UV",
            text=t,
            centre=[x, py],
            r_mm=r - 1.0,
            from_deg=a - 2,
            to_deg=a + 2,
            size_mm=2.0,
            color=BLK,
            level=LV,
        )
    for t, a in (("0", -34.0), ("20", -28.3), ("40", -19.0), ("60", -7.6), ("80", 3.5), ("100%", 15.6)):
        P.print(
            "printed_arc_text",
            box_,
            "UV",
            text=t,
            centre=[x, py],
            r_mm=24.6,
            from_deg=a - 3,
            to_deg=a + 3,
            size_mm=1.35,
            color=BLK,
            level=LV,
        )
    P.print(
        "printed_line",
        [x - 20.9, 34.4, x - 17.9, 35.05],
        "UV",
        points=[[x - 20.9, 34.7], [x - 17.9, 34.7]],
        line_mm=0.6,
        color=BLK,
        level=LV,
        what="minus",
    )
    P.print(
        "printed_lines",
        [x + 16.6, 33.3, x + 19.5, 36.2],
        "UV",
        points=[[x + 16.6, 34.75, x + 19.5, 34.75], [x + 18.05, 33.3, x + 18.05, 36.2]],
        line_mm=0.65,
        color=RED,
        level=LV,
        what="plus",
    )
    P.brand([round(x - 4.2, 2), 32.5, round(x + 2.9, 2), 36.9], "UV", "maker's sign on the dial", level=LV)

# ---- printing on the rear: read from behind, x from the left, y from the upper edge of the front panel ----------------------------------------------------------
RP = []
Q = 2126 / 1950
qx, qy = lambda p: round((p * Q - 177) / 8.857 + 21.25, 2), lambda p: round((p * Q - 2) / 8.857 + 3.25, 2)


def rp(kind, r, **kw):  # r: x0, y0, x1, y1 from behind
    f = dict(kind=kind, rect=[xp(r[2]), r[1], xp(r[0]), r[3]], rect_rear_view=list(r), src="REARD", color=kw.pop("color", WH))
    for k in ("points", "outline"):
        if k in kw:
            f[k + "_rear_view"] = kw[k]
            kw[k] = [[xp(q[0]), q[1]] if len(q) == 2 else [xp(q[0]), q[1], xp(q[2]), q[3]] for q in kw[k]]
    if "centre" in kw:
        f["centre_rear_view"], kw["centre"] = kw["centre"], [xp(kw["centre"][0]), kw["centre"][1]]
    RP.append(dict(f, **kw))


def rt(t, x0, y0, x1, y1, **kw):  # display pixels of the enlarged drawing
    r = [qx(x0), qy(y0), qx(x1), qy(y1)]
    rp("printed_text", r, text=t, size_mm=round(r[3] - r[1], 2), text_size=round((r[3] - r[1]) / 0.716, 2), **kw)


for t, x0, x1 in (("Booth Out", 219, 432), ("Master Out", 498, 733)):
    rt(t, x0, 134, x1, 166, weight="bold")
for x in (425, 718):
    rt("L", x, 216, x + 20, 248, weight="bold")
    rt("R", x, 545, x + 26, 577, weight="bold")
rt("Record Out", 835, 196, 1070, 228, weight="bold")
rt("L", 889, 254, 909, 285, weight="bold")
rt("R", 996, 254, 1021, 285, weight="bold")
rt("Ch Six", 1233, 116, 1307, 136)
rt("Line A to MIC", 1233, 140, 1384, 160)
for i, t in enumerate(("six", "five", "four", "three", "two", "one")):
    dx = 406.3 * i
    a, b, y0 = dict(
        six=(1440, 1521, 72),
        five=(1834, 1940, 72),
        four=(2234, 2351, 72),
        three=(2624, 2775, 76),
        two=(3051, 3159, 80),
        one=(3458, 3564, 85),
    )[t]
    rt(t, a, y0, b, 119, weight="bold")
    rt("L", 1412 + dx, 137, 1432 + dx, 168, weight="bold")
    rt("R", 1523 + dx, 137, 1548 + dx, 168, weight="bold")
    for t2, y0, y1 in (("line A" if i < 2 else "RIAA", 206, 228), ("line B" if i < 2 else "line", 323, 345)):
        rt(t2, 1590 + dx - (3 if i > 1 else 0), y0, 1590 + dx + {"line A": 71, "line B": 71, "RIAA": 60, "line": 44}[t2], y1)
    for y0 in (197, 310):
        rp("printed_line", [qx(1462 + dx), qy(y0), qx(1500 + dx), qy(y0 + 46)], what="white bar between two sockets", bar=True)
    rt("Channel", 1445 + dx, 891, 1620 + dx, 922, weight="bold")
    rt("Direct Out", 1430 + dx, 946, 1645 + dx, 977, weight="bold")
    rt(str(6 - i), 1529 + dx, 1320, 1554 + dx, 1352, weight="bold")
rp("printed_line", [qx(932), qy(310), qx(974), qy(356)], what="white bar between two sockets", bar=True)
for x in (296, 589):
    rp("printed_line", [qx(x), qy(379), qx(x + 45), qy(508)], what="white bar between two sockets", bar=True)
for nm, x in JACKS.items():
    rp(
        "printed_line",
        [round(x - 2.95, 2), qy(1085), round(x + 2.95, 2), qy(1186)],
        what="white bar between two sockets",
        bar=True,
    )
    rt("L", (x - 21.25) * 8.857 / Q + 177 / Q + 82, 1031, (x - 21.25) * 8.857 / Q + 177 / Q + 102, 1063, weight="bold")
    rt("R", (x - 21.25) * 8.857 / Q + 177 / Q + 82, 1194, (x - 21.25) * 8.857 / Q + 177 / Q + 109, 1226, weight="bold")
for t, x0, y0, x1, y1 in (
    ("Mic", 1317, 425, 1364, 445),
    ("Trim", 1317, 459, 1376, 479),
    ("High", 1317, 588, 1378, 607),
    ("Low", 1317, 735, 1370, 754),
    ("75W MAX", 770, 799, 916, 823),
    ("Aux Out", 271, 942, 439, 974),
    ("Aux Return", 531, 942, 764, 974),
    ("Master", 931, 891, 1078, 922),
    ("Insert", 947, 946, 1071, 977),
):
    rt(t, x0, y0, x1, y1, weight="bold")
for t, x0, y0, x1, y1 in (
    ("-10", 1119, 662, 1160, 682),
    ("+10", 1258, 662, 1303, 682),
    ("-10", 1118, 809, 1158, 829),
    ("+10", 1258, 809, 1303, 829),
    ("+12v", 727, 672, 777, 690),
    ("sgnd", 917, 672, 968, 690),
    ("-16v", 731, 769, 777, 787),
    ("16v", 916, 769, 953, 787),
):
    rt(t, x0, y0, x1, y1)
rp(
    "printed_lines",
    [qx(1134), qy(508), qx(1293), qy(526)],
    points=[
        [qx(1134), qy(517), qx(1147), qy(517)],
        [qx(1275), qy(517), qx(1293), qy(517)],
        [qx(1284), qy(508), qx(1284), qy(526)],
    ],
    line_mm=0.5,
    what="minus and plus of the mic trim",
)
for y in (58.95, 77.0, 94.98):
    b = [142.5, round(y - 8.45, 2), 159.4, round(y + 8.45, 2)]
    rp(
        "printed_arc",
        b,
        centre=[150.95, y],
        r_outer=8.45,
        arcs=[dict(a0=10, a1=147, w0=0.8, w1=0.8)]
        + [dict(a0=-12 - 11.5 * i - 7.5, a1=-12 - 11.5 * i, w0=0.8, w1=0.8) for i in range(12)],
        what="ring round a mic knob, seen from behind; angles clockwise as seen from behind",
        angles="as seen from behind",
        ends="flat: 12 separate dashes of 1.05 mm with gaps of 0.6 mm, no round caps",
    )
    if y > 60:
        rp(
            "printed_arc",
            [149.6, round(y - 9.45, 2), 152.3, round(y - 6.85, 2)],
            centre=[150.95, round(y - 8.12, 2)],
            r_outer=1.33,
            arcs=[dict(a0=0, a1=360, w0=0.28, w1=0.28)],
            what="centre mark",
        )
for r in (8.7, 10.43, 12.5, 15.0, 18.0):
    rp(
        "printed_arc",
        [203.4 - r, 83.42 - r, 203.4 + r, 83.42 + r],
        centre=[203.4, 83.42],
        r_outer=round(r + 0.17, 2),
        arcs=[dict(a0=0, a1=360, w0=0.33, w1=0.33)],
        what="orbit sign: thin circle",
    )
rp("printed_dots", [196.6, 76.6, 210.2, 90.2], points=[[203.4, 83.42]], dot_mm=13.6, what="orbit sign: sun")
for px, py_, dia in ((1621, 509, 2.8), (1676, 591, 1.6), (1526, 690, 1.5), (1732, 703, 2.3), (1646, 738, 1.2)):
    rp(
        "printed_dots",
        [qx(px) - dia / 2, qy(py_) - dia / 2, qx(px) + dia / 2, qy(py_) + dia / 2],
        points=[[qx(px), qy(py_)]],
        dot_mm=dia,
        what="orbit sign: planet",
    )
for x in GND:
    rp(
        "printed_lines",
        [round(x - 3.0, 2), 43.2, round(x + 3.0, 2), 48.6],
        points=[
            [x, 43.2, x, 46.1],
            [x - 3.0, 46.1, x + 3.0, 46.1],
            [x - 1.9, 47.3, x + 1.9, 47.3],
            [x - 0.9, 48.3, x + 0.9, 48.3],
        ],
        line_mm=0.3,
        what="earth sign",
    )
rt("Designed and Manufactured in Cornwall, England by", 1893, 566, 2690, 590, weight="light")
FCC = [
    "This device complies with",
    "part 15 of the fcc rules.",
    "Operation is subject to the",
    "following two conditions:",
    "(1) This device may not",
    "cause harmful interference,",
    "and:",
    "(2) This device must",
    "accept any interference",
    "received, including",
    "interference that may",
    "cause undesired operation.",
    "CAN ICES-3 (B0/",
    "NMB-3 (B)",
]
FW = [233, 209, 240, 229, 205, 252, 39, 181, 216, 172, 197, 246, 150, 94]
for i, t in enumerate(FCC):
    rt(t, 3183, 390 + 24.1 * i, 3183 + FW[i], 406 + 24.1 * i, weight="bold")
for i, (t, w) in enumerate(
    (
        ("Only us the power supply", 229),
        ("shipped with the mixer.", 211),
        ("using any other supply", 206),
        ("could cause poor", 157),
        ("operation or damage.", 195),
    )
):
    rt(t, 3183, 761 + 24.1 * i, 3183 + w, 777 + 24.1 * i, weight="bold", **({"note": "spelled so on the unit"} if i == 0 else {}))
for y0, y1 in ((389, 726), (755, 878)):
    for x in (3178, 3439.5):
        rp(
            "printed_line",
            [qx(x) - 0.15, qy(y0), qx(x) + 0.15, qy(y1)],
            points=[[qx(x), qy(y0)], [qx(x), qy(y1)]],
            line_mm=0.3,
            what="line beside the notice",
        )
for t, x0, y0, x1, y1 in (
    ("crossed-out waste bin with a bar below", 3557, 403, 3615, 477),
    ("UKCA mark", 3560, 505, 3611, 557),
    ("CE mark", 3560, 588, 3612, 621),
    ("RCM mark: tick in a triangle", 3555, 650, 3616, 695),
    ("circle: use below 2000 m", 3561, 724, 3610, 773),
    ("circle: not for tropical climate", 3561, 803, 3610, 852),
):
    rp("printed_icon", [qx(x0), qy(y0), qx(x1), qy(y1)], icon=t)
pinx, piny = lambda v: round((820 + v / 6 - 177) / 8.857 + 21.25, 2), lambda v: round(
    (740 + v / 6 - 2) / 8.857 + 3.25, 2
)  # v = px of a crop of the drawing, six times enlarged


def pins(kind, w, pts, what):
    q = [[pinx(a), piny(b)] for a, b in pts]
    xs, ys = [a for a, _ in q], [b for _, b in q]
    rp(kind, [min(xs), min(ys), max(xs), max(ys)], points=q, line_mm=w, what="pin plan of the power socket: " + what)


def pin_arc(x, y, r, w, arcs, what):
    c, r = [pinx(x), piny(y)], r / 6 / 8.857
    rp(
        "printed_arc",
        [round(c[0] - r, 2), round(c[1] - r, 2), round(c[0] + r, 2), round(c[1] + r, 2)],
        centre=c,
        r_outer=round(r + w / 2, 2),
        arcs=[dict(a0=a, a1=b, w0=w, w1=w) for a, b in arcs],
        what="pin plan of the power socket: " + what,
    )


pin_arc(600, 351, 222, 0.3, [(9.5, 170.5), (189.5, 254), (284.4, 350.5)], "socket outline, open at its three keys")
pin_arc(600, 351, 275, 0.3, [(216.5, 323.5)], "shield, an arc at the left")
pins("printed_path", 0.3, [(563, 130), (563, 183), (637, 183), (637, 130)], "upper key")
pins("printed_path", 0.3, [(560, 570), (560, 514), (641, 514), (641, 570)], "lower key")
pins("printed_path", 0.3, [(382, 295), (461, 295), (461, 413), (384, 413)], "left key")
for x, y in ((549, 268), (667, 286), (549, 425), (667, 410)):
    pin_arc(x, y, 36, 0.27, [(0, 360)], "contact")
for pts, t in (
    ([(183, 38), (306, 38), (516, 244)], "+12v"),
    ([(1048, 38), (926, 38), (702, 263)], "sgnd"),
    ([(183, 656), (304, 656), (516, 446)], "-16v"),
    ([(1048, 658), (926, 658), (702, 433)], "16v"),
):
    pins("printed_path", 0.23, pts, "wire to the word " + t)
pins("printed_path", 0.3, [(325, 350), (188, 350), (188, 420)], "wire to the earth sign")
for y, a, b in ((420, 126, 250), (446, 148, 228), (473, 172, 204)):
    pins(
        "printed_path",
        0.3,
        [(a, y), (b, y)],
        "bar of the earth sign (on the real unit in the photo a filled arrow head stands here instead of the three bars)",
    )
rp(
    "printed_text",
    [263.0, 89.6, 282.0, 91.5],
    text="Assembled by",
    size_mm=1.7,
    text_size=2.4,
    weight="bold",
    on="rear.type_plate",
)
rp(
    "printed_text",
    [289.0, 89.6, 308.0, 91.5],
    text="Serial Number",
    size_mm=1.7,
    text_size=2.4,
    weight="bold",
    on="rear.type_plate",
)
for r, w in (
    ([qx(220), qy(1274), qx(321), qy(1338)], "maker's sign"),
    ([qx(2071), qy(436), qx(2504), qy(530)], "model name orbit.6"),
    ([qx(2009), qy(613), qx(2580), qy(671)], "maker's name"),
    ([254.8, 95.0, 261.0, 100.0], "maker's sign on the type plate"),
):
    RP.append(
        dict(
            kind="brand_mark",
            rect=[xp(r[2]), r[1], xp(r[0]), r[3]],
            rect_rear_view=list(r),
            src="REARD",
            what=w,
            note="leave blank: never draw a maker logo",
        )
    )
P.extra["bottom_panel"] = dict(
    note="The rear of the mixer, with all sockets. In this file the mixer lies on its back, so the rear points down. The studio has no bottom panel: these controls are pieces in assembly.json (face bottom) and are repeated here with their words. x, y are plan places; x_rear_view and *_rear_view count from the left edge of the front panel as seen from behind (x_rear = 482.5 - x); arc angles run clockwise as seen from behind, 0 = up in the rack.",
    face_z=round(ZR, 2),
    controls=BOT,
    prints=RP,
)
P.extra["standing"] = dict(
    note="To stand the mixer up as in a rack or on a table: turn the whole assembly by 90 degrees round x, so that y (toward the player) becomes down and z becomes toward the player. It has no feet: on a table it stands on the lower edge of its front panel and on the vented wall, or it lies in a frame.",
    in_rack=dict(units=4, right="x", down="y", toward_the_player="z"),
)
P.extra["poses"] = dict(
    note="Pointer angles (0 = toward the rear edge, clockwise) as on the maker's photo of the gold unit: everything closed, isolator and booth EQ in the middle; only the HPF of channel six stands at 286. In the assembly that knob is closed (210) like the other five.",
    GOLD={k: POSE[k]["gold"][0] for k in POSE},
)
P.extra["variants"] = [
    dict(
        name="orbit.6 gold 10-year edition",
        sources=["GOLD"],
        same=[
            "every place, knob, key, meter and print: 60 print marks agree with the drawing of the black unit to 0.07 mm (median)"
        ],
        differs=[
            "Front panel gold anodised with a brushed grain along x (#e3ad4a), print dark blue (#24325f), number blocks dark blue with gold letters.",
            "Bright steel screws.",
            "Maker's sign as a black field with white letters.",
        ],
    ),
    dict(
        name="orbit.6 eq.xfader",
        sources=["EQX", "EQG"],
        same=["knobs"],
        differs=["A separate 1 U rack unit with channel EQ and crossfader; not part of this packet."],
    ),
]

# ---- proof and words ----------------------------------------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{WORK}/flat.json"):
    P.flat_file("SONO", "work/flat.json", note="layout of this packet on a straight studio photo of the black unit")
for k, f in (("GOLD", "cam-hero.json"), ("SETUP", "cam-setup.json"), ("LIGHT", "cam-light.json"), ("SONO", "cam-sono.json")):
    if os.path.exists(f"{WORK}/{f}"):
        P.camera_file(
            k,
            f"work/{f}",
            note={
                "GOLD": "The lens bends straight lines (radial term -0.07, centre as in the solve): it was taken out of the picture first (cv2.undistort), so this camera fits the unbent copy, not the file as downloaded: there the edges are off by up to 38 px. Marks: printed words and the discs of the knobs.",
                "SETUP": "Marks: printed words found by comparison with the maker's drawing, and the discs of 32 knobs.",
            }.get(
                k,
                "Nearly straight on: good for places, weak for heights. Its distance and focal length are not the real ones: use it for places only, not to draw a view. Marks: printed words and some knob discs.",
            ),
        )
P.gaps = [
    "No photo of the left end, right end, front (= lower, vented side) or bottom from an angle was found, and none of the inside. The right end, the vented wall and all heights at the rear come from the maker's dimension drawing (guide p.25); the left end is taken as the mirror image of the right one.",
    "Top cover sheet of the case (upper side in the rack): on no picture; taken as plain.",
    "No feet: the unit is a rack mixer. In this file it lies on its back; the 'desk' touches the tips of the three mic knobs 19.66 mm under the case. It floats there on purpose.",
    "Bottom: the rear panel with its sockets points down here. The studio has no bottom panel, so sockets and rear words are not studio controls; they stand in assembly.json (face bottom) and under bottom_panel in dossier.json.",
    "Published 176 mm for the height of the front panel does not agree with the maker's own chain 38.20 + 101.60 + 38.20 = 178.00, nor with the drawing (178.0) or the photo (177.5): 178.0 is used. The 176.00 of the drawing ends at the inner side of the bevel.",
    "Knob heights: the simplified drawing gives 9.9, 12.5 and 14.0 mm, two solved photos give 10.7, 15.05 (isolator 14.1) and 15.1 mm for the discs: the photos are used.",
    "Mounting ears: only in the rear drawing, hidden behind the front panel; the thickness is a guess.",
    "LEDs: no picture shows them lit; the guide names green (0), orange (+3) and red (PK).",
    "Red light under the faders: one dark press photo shows it left and right of the knobs; its holes are hidden, so place and size of the lights are not known.",
    "Meter glass, depth of the dial (3.8 +-0.8 mm below the panel), depth of the LED groove (1.5 +-0.7 mm) and all hidden holes are estimates.",
    "Mic knobs at the rear: drawing (fluted) and photo (smooth, bright ring) do not agree; no side photo.",
    "Pressed height of the pre key and of the Line A to MIC key: on no picture.",
    "Europa power supply: outer sizes from its drawing; its screws, holes, feet and print were not measured one by one. The cable has no published length.",
    "No spare parts, exploded view, service manual or used listing found (searched the shops of the kit, hardoff, marktplaats, audiofanzine, web search). Links kept but refused by the site: Thomann, Juno, Sweetwater, Music Store, Equipboard, Reverb, HiFi Pig, Issuu.",
]
P.brief = dict(
    summary="Six-channel rotary mixer for a 19 inch rack (4 U): a thick black bead-blasted aluminium panel with bevelled edges, 33 glossy black scooped knobs with spun aluminium discs, six milled LED grooves, six ring-lit cue keys and two white VU meters in piano-black frames; behind it a plain black steel box with all sockets at the rear.",
    start_from="packets/mastersounds-two-valve-mk2 (same knob family, cue key, toggle and sockets; other knob heights and skirts).",
    new_shapes=[
        "VU frame with a kidney-shaped window and a hub over the needle bearing.",
        "Front panel with a 2 mm bevel, open rack slots and milled LED grooves.",
        "Case of two folded sheets with a field of 720 staggered vent holes.",
    ],
    assembly=[
        "Front panel first, then the case shell behind it, rear panel and vented wall as one bent sheet, then knobs, keys and meters.",
        "Everything at the rear is placed with face bottom and rot 180: own x runs to the right and own y down as one looks at the rear.",
        "Turn the finished group by 90 degrees round x for a mixer that stands in a rack.",
    ],
    look=[
        "Knobs are very glossy: they need dark surroundings with narrow bright strips to look right.",
        "Aluminium discs: anisotropic, two bright fans.",
        "Front panel: matt with a fine sparkling grain; the print is crisp, warm white.",
        "Meters: cool blue-white glow, darker toward the upper edge.",
    ],
)
P.play = [
    "Aux: send level of the channel; pre: before or after the fader.",
    "Trim: input gain. Toggle: RIAA or Line (channels 1 to 4), Line A or B (5, 6).",
    "HPF: resonant high-pass filter.",
    "Cue: puts the channel on the phones, ring lit red.",
    "Large knob: channel level.",
    "High, Mid, Low: master isolator, off to +6 dB.",
    "Master, Booth (with HF and LF), Phones, Add Mix (master in the phones).",
    "VU meters: level before the master knob; the light turns red above +3 VU.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
