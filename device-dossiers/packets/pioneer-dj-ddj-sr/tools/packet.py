"""Pioneer DDJ-SR (2013) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Scale: the drawings of the manual are vectors, drawn to the published width of 553.6 mm. Places and plan sizes come from the deck, mixer and browser
drawings (M9d, M11, M9b), heights and side outlines from the front and rear views (M8f, M7r). The straight studio photo (TOP) laid flat on the panel
agrees with the plan drawings within 0.11 mm (label boxes). The right deck is the left deck moved by 337.40 mm (DX)."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

P = Packet("pioneer-dj-ddj-sr", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-sr"), kit=KIT)
M, Q, SV = "manual/DDJ-SR_DRI1180A_manual.pdf", "manual/DDJ-SR_DRH1233_quickstart_manual.pdf", "service/DDJSR.pdf"
for k, f, p, t, tol in (
    ("M7r", M, 7, "Operating instructions DRI1180A p.7: rear view drawing", 0.15),
    ("M8f", M, 8, "Operating instructions DRI1180A p.8: front view drawing", 0.15),
    ("M9d", M, 9, "Operating instructions DRI1180A p.9: deck from above, drawing", 0.15),
    ("M11", M, 11, "Operating instructions DRI1180A p.11: mixer from above, drawing", 0.15),
):
    P.source(k, f, page=p, title=t, tag="drw", tol=tol)
P.source(
    "M9b",
    M,
    page=9,
    title="Operating instructions DRI1180A p.9: browser section from above, drawing",
    tag="drw",
    tol=0.15,
    note="same page as the deck",
)
P.source("M12", M, page=12, title="Operating instructions DRI1180A p.12: effect section, drawing and what each control does")
P.source(
    "M3",
    M,
    page=3,
    title="Operating instructions DRI1180A p.3: care of the unit, names the metal top panel, the aluminium jog plates and the rubber parts",
)
P.source("Q12", Q, page=12, title="Quick start guide DRH1233 p.12: names of the controls, English")
P.source("Q13", Q, page=13, title="Quick start guide DRH1233 p.13: names of the controls and sockets, English")
P.source("Q15", Q, page=15, title="Quick start guide DRH1233 p.15: specifications")
P.source("SVC1", SV, page=1, title="DDJ-SR spare parts sheet p.1: exploded view, upper half")
P.source("SVC2", SV, page=2, title="DDJ-SR spare parts sheet p.2: exploded view, lower half", tag="drw", tol=4)
P.source("SVC3", SV, page=3, title="DDJ-SR spare parts sheet p.3: parts list")


def pic(key, part, title, tag=None, tol=None):
    P.source(key, next(r["file"] for r in P.saved if part in r["file"]), title=title, tag=tag, tol=tol)


for k, f, t, a, b in (
    ("TOP", "pioneerdj_ddj-sr_1.png", "Maker studio photo, straight from above, 2596 px, lights on", "photo", 0.2),
    (
        "HERO",
        "pioneerdj_ddj-sr_2.webp",
        "Maker studio photo, three-quarter view with the right end, 4207 px, lights on",
        "photo",
        0.3,
    ),
    ("FRONT", "pioneerdj_ddj-sr_3.png", "Maker studio photo, straight from the front, 5334 px", "photo", 0.2),
    ("REAR", "pioneerdj_ddj-sr_4.png", "Maker studio photo, straight from behind, 1887 px", "photo", 0.4),
    ("PADPLUS", "F94BCC3B", "Maker close-up: AUTO, TAP HOLD and PAD PLUS keys", None, None),
    ("JOG", "2E47C9FF", "Maker close-up: jog plate, centre print and rim from above", None, None),
    ("TEMPO", "2BD40F90", "Maker close-up: tempo slider, SLIP and KEY LOCK keys, two FX knobs", None, None),
    ("JOGEDGE", "CBE1472B", "Maker close-up: jog plate and rim at an angle", None, None),
    ("USB", "C6859C10", "Maker close-up: USB socket, MASTER OUT 1 jacks and FX knobs from behind", None, None),
    ("SFLAT", "top-down-flat", "Serato hardware page: studio photo from above, 1800 px, lights off", "photo", 0.3),
    (
        "SANGLE",
        "top-down-angle",
        "Serato hardware page: studio photo, three-quarter view with the left end, 1800 px, lights off",
        "photo",
        0.4,
    ),
    ("SHERO", "hero-shot", "Serato hardware page: studio photo, high front view, 1800 px, lights off", "photo", 0.4),
    ("SFRONT", "ddj-sr-front", "Serato hardware page: studio photo from the front, 1800 px", None, None),
    ("VDJ", "virtualdj", "VirtualDJ manual page: straight view from above, 800 px", None, None),
    ("DJTT", "djtechtools", "Review site: press picture from above, 640 px", None, None),
    ("SPCAP", "100-22-2824", "Spare part photo 100-22-2824: fader cap on its own", None, None),
    (
        "SPPHONES",
        "headphone-pcb",
        "Spare part photo 704-SR-A600: front board with jacks, level pots and reverse switch",
        None,
        None,
    ),
    ("SPXF", "cross-fader-pcb", "Spare part photo 704-DJM250-A032: crossfader", None, None),
    ("SPPLAY", "701-DDJSR-5397", "Spare part photo 701-DDJSR-5397: SYNC, CUE and PLAY keys on their hinges", None, None),
    ("SPMIC", "mic-pcb", "Spare part photo 704-SR-A601: microphone board with level pot and jack", None, None),
    ("SPSCREW", "602-PTP3012-571", "Spare part photo 602-PTP3012-571: screw of the bottom", None, None),
    ("SPMIX", "mixer-pcb", "Spare part photo 704-SR-A597: mixer board", None, None),
    ("SPCUE", "cue-button-10", "Spare part photo 100-CUE-3055: two headphones CUE keys, unlit", None, None),
    ("SPRIGHT", "right-side-control", "Spare part photo 704-SR-A598: right deck board", None, None),
    ("SPJOG", "wheel-assy-1", "Spare part photo 701-SR-5350: whole jog wheel", None, None),
    ("SPLEFT", "panel-l-pcb", "Spare part photo 704-SR-A599: left deck board", None, None),
    ("SPTOPSCREW", "screw-55", "Spare part photo 602-HP1010K-182: screw of the top panel", None, None),
    ("SPPLATE", "front-panel-7", "Spare part photo 300-SR-2086: the bare metal top panel with every opening", "photo", 0.4),
    ("SPPADS", "pad-sensor-sheet", "Spare part photo GXX1374: tray and sensor sheet under the pads", None, None),
    ("SPIO", "i-o-pcb-assy-2", "Spare part photo 704-SR-A596: rear socket board", None, None),
    ("SPBEAT", "numeral-lens-1", "Spare part photo 501-SR-2574: beat window with its figures", None, None),
    ("SPOUT", "300-SR-2089", "Spare part photo 300-SR-2089: metal plate behind the rear sockets", None, None),
    ("SPSLICER", "slice-sampler-button", "Spare part photo 100-SLICER-3055: SLICER and SAMPLER keys, unlit", None, None),
    ("SPROLL", "hot-cue-roll-button", "Spare part photo 100-ROLL-3055: HOT CUE and ROLL keys, unlit", None, None),
    (
        "PRESS",
        "djworx_DDJ-SR_image_high",
        "Maker press picture on black: strong perspective, right end, 2048 px, lights on",
        "photo",
        0.3,
    ),
    ("SIDE", "digitaldjtips_DDJ-SR-side", "Maker press picture from the right end, 1476 px, lights on", "photo", 0.3),
    ("ANGLE", "djworx_DDJ-SR_angle_high", "Maker press picture, three-quarter view, 2048 px", "photo", 0.5),
    (
        "BPLAN",
        "bonedo_Pioneer_DDJ_SR_Draufsicht_2",
        "Review photo of a real unit, high view over the whole top, 2048 px",
        "photo",
        0.3,
    ),
    (
        "MATERIAL",
        "djworx_DDJ-SR_material_high",
        "Maker press close-up: jog plate, tempo slider and grain of the panel",
        None,
        None,
    ),
    (
        "PPWIDE",
        "djworx_DDJ-SR_PAD-PLUS_focus_high",
        "Maker press close-up from straight above: PAD PLUS window, loop and parameter keys",
        "photo",
        0.2,
    ),
):
    pic(k, f, t, a, b)
T, X, B, F, R = (
    P.drawing("work/deck.json", "M9d"),
    P.drawing("work/mixer.json", "M11"),
    P.drawing("work/browse.json", "M9b"),
    P.drawing("work/front.json", "M8f"),
    P.drawing("work/rear.json", "M7r"),
)
zf = lambda v, how, tol=0.15: drw(v, "M8f+M7r", how, tol)  # heights and widths read in the front and rear views
top = lambda v, how, tol=0.15: drw(v, "M9d", how, tol)
mix = lambda v, how, tol=0.15: drw(v, "M11", how, tol)
ph = lambda v, how, tol=0.3, src="TOP": photo(v, src, how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(553.6, "Q15"), T["F3"].h
H, FOOT = drw(44.90, "M8f+M7r", "top face line in both views", 0.15), drw(
    1.90, "M8f+M7r", "underside of the case above the desk, F1066", 0.15
)
DX = drw(337.40, "M8f", "the two jog axes in the front view, 108.08 and 445.48", 0.1)
LR = (0.0, float(DX))
HW, HD = float(W) / 2, float(D) / 2
CORNER = photo(1.1, "TOP", "corners of the case seen from above, 5 px", 0.3)
P.identity = dict(
    brand="Pioneer",
    model="DDJ-SR",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2013, "M9d", "manual DRI1180, 2013"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
half = [
    [28.8, 1.9],
    [27.85, 1.95],
    [26.92, 2.08],
    [26.01, 2.29],
    [25.13, 2.6],
    [24.27, 2.98],
    [23.45, 3.45],
    [2.32, 16.83],
    [1.65, 17.34],
    [1.08, 17.95],
    [0.62, 18.64],
    [0.28, 19.4],
    [0.07, 20.21],
    [0, 21.05],
    [2.0, 43.99],
    [2.11, 44.35],
    [2.33, 44.64],
    [2.63, 44.83],
    [3.0, 44.9],
]  # F1066, left half, mm from the left edge and from the desk
BZ = 1.9  # case pieces count their heights from the underside of the case
own = lambda pts: [[round(x - HW, 2), round(z - BZ, 2)] for x, z in pts]
mirror = lambda pts: pts + [[round(2 * HW - x, 2), z] for x, z in pts[::-1]]
OUT = own(mirror(half))
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=CORNER,
    published=dict(
        width_mm=W,
        depth_mm=pub(319.1, "Q15", "over the knobs at the front and the rear"),
        height_mm=pub(65.3, "Q15", "desk to the pointer of the highest knobs"),
        weight_kg=pub(4.5, "Q15"),
    ),
    measured=dict(
        case_depth_mm=D,
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(65.30, "M7r", "F0: desk to the pointer of the FX knobs", 0.1),
        top_edge_width_mm=T["F3"].w,
        end_shape=dict(
            top_edge_x_mm=drw(3.0, "M8f", "F1066", 0.1),
            widest_at_z_mm=drw(21.05, "M8f", "F1066", 0.15),
            cut_away_from_z_mm=drw(16.83, "M8f", "F1066", 0.15),
            cut_away_to_x_mm=drw(28.8, "M8f", "F1066", 0.2),
            note="seen from the front: the ends lean out by 2 mm from the top edge down to z 21; from z 16.8 the lower corner is cut away at 32 degrees to x 23.5",
        ),
    ),
    feet=dict(
        count=6,
        shape="flat rubber mats with round ends, 25 x 10 mm, 1.9 mm high",
        centres_mm=[[69.3, 15.7], [276.8, 15.7], [484.3, 15.7], [69.3, 283.3], [276.8, 283.3], [484.3, 283.3]],
        note="x from the front view, the two rows read off the exploded view, +-4 mm; the middle ones and a seventh square mat in the centre stand 0.4 mm higher",
    ),
    engine=dict(
        body_color="#161617",
        face_color="#101011",
        top_color="#121213",
        legend_color="#f2f2f4",
        legend_dim_color="#c4c6ca",
        top_roughness=0.28,
        top_metalness=0.35,
    ),
)
P.materials = [
    dict(
        part="top panel",
        material="metal sheet (the manual calls it the metal top panel)",
        finish="black paint with a fine grain, satin to glossy: it mirrors the lamps softly; white, light grey and red print",
        color="#121213",
        src="M3",
    ),
    dict(
        part="upper case (chassis 701-DDJSR-5398)",
        material="ABS (est)",
        finish="fine leather grain on the rim, the ends and round the wall panels; smooth inside the panels",
        color="#161617",
        src="HERO",
    ),
    dict(
        part="bottom tray",
        material="ABS (est)",
        finish="black, fine grain; shows as the cut-away lower corners",
        color="#141415",
        src="SVC2",
    ),
    dict(
        part="jog plate", material="aluminium (the manual names it)", finish="spun, bright silver fan", color="#cfd1d3", src="M3"
    ),
    dict(
        part="keys and pads",
        material="silicone rubber (pads), milky see-through plastic with printed tops (keys)",
        finish="pads satin, keys glossy",
        color="#e9ebee",
        src="SPROLL",
    ),
]
P.specs = dict(
    power="USB bus, DC 5 V 500 mA",
    audio="24 bit / 44.1 kHz",
    weight_kg=pub(4.5, "Q15"),
    jog="touch plate, no display",
    pads="16 velocity sensitive rubber pads, blue light",
    software="Serato DJ",
    output_level="MASTER OUT 1: 4.2 Vrms",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER OUT 1, 6.35 mm TRS jack pair", count=1),
    dict(panel="rear", what="BOOTH OUT / MASTER OUT 2, RCA pair", count=1),
    dict(panel="rear", what="AUX IN, RCA pair", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="HEADPHONES, 6.35 mm and 3.5 mm jack", count=2),
    dict(panel="front", what="MIC, 6.35 mm jack", count=1),
]
P.check("overall height: rear view, desk to the pointer of the FX knobs", 65.30, 65.3, "Q15", 0.3)
P.check(
    "overall depth: case 300.03 + knobs at the front 10.97 + knobs at the rear 8.36", 300.03 + 10.97 + 8.36, 319.1, "Q15", 0.3
)
P.check("width of the front view drawing against the published width", float(F["F1066"].w), 553.6, "Q15", 0.2)
P.check(
    "depth of the case on the straight studio photo, scaled by its width, against the drawing",
    1359 / 2493 * 549.64,
    300.03,
    "TOP",
    0.5,
)
P.check("distance between the two decks: photo against drawing", 337.45, 337.40, "TOP", 0.2)

# ---- shape helpers -------------------------------------------------------------------------------------------------------
RIMRED, TOPRED, LETRED = "#e0202f", "#1c0a0c", "#ff5a4a"
RIMBLUE, TOPBLUE, LETBLUE = "#1f6fe0", "#090712", "#4cd5e9"
WHITE, DARK, LAB, RED = "#f2f2f4", "#2b2b2d", "#c4c6ca", "#cc3436"
BLACK = "#101011"


def solids(*q, src="M9d+M8f+M7r", tol=0.2, base="top face", kind="solids", **k):
    return dict(kind=kind, solids=plain(list(q)), base=base, c="drw", src=src, tol=tol, **plain(k))


def body(w, d, r, colour, h=1.5, edge=0.5, z=-1.5, lean=0.06, at=(0, 0), **k):
    return dict(
        inset=[[0, z], [lean, round(h - edge, 3)], [lean + edge, h]],
        w=w,
        d=d,
        r=max(r, 0.4),
        colour=colour,
        at=[at[0], at[1], 0],
        **k,
    )


def tile(w, d, h, colour, r=0.15, at=(0, 0)):
    return dict(box=[w, d, 0.06], r=r, colour=colour, at=[at[0], at[1], round(h - 0.03, 3)])


def fluted(rz, n, first, cutter, r0, z0, r1, z1, colour="#141415", ends=True, skip=()):
    """turned body with n round grooves: the cutter (diameter) has its axis at radius r0 at height z0 and r1 at z1; ends: round lower end"""
    L = math.hypot(r1 - r0, z1 - z0)
    s = [dict(rz=rz, colour=colour)]
    for i in range(n):
        if i in skip:
            continue
        a = math.radians(first + 360 / n * i)
        u, v = math.sin(a), -math.cos(a)
        s.append(
            dict(
                cut=True,
                cyl=[cutter, round(L + 4, 2)],
                at=[round(r0 * u, 3), round(r0 * v, 3), z0],
                axis=[round((r1 - r0) / L * u, 4), round((r1 - r0) / L * v, 4), round((z1 - z0) / L, 4)],
            )
        )
        if ends:
            s.append(dict(cut=True, ball=cutter, at=[round(r0 * u, 3), round(r0 * v, 3), round(z0 - cutter / 2, 3)]))
    return s


rib = lambda pts, w=1.2, colour="#f4f4f5": dict(
    pts=[[round(-a, 2), b] for a, b in pts], d=w, turn=90, colour=colour
)  # pointer: [distance toward the rear, height]
circ = lambda r, a0, a1, n: [
    [round(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3), round(-r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3)]
    for i in range(n + 1)
]
band = lambda r0, r1, a0, a1, h, z, colour, n=6, **k: dict(
    xy=circ(r0, a0, a1, n) + circ(r1, a1, a0, n), h=h, at=[0, 0, z], colour=colour, **k
)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
SINK, POCKET, WALL = (
    est(0.6, "groove round the wall panels, first look", 0.4),
    est(8.0, "room under the panel, so that the openings look deep", 4),
    est(3.0, "front and rear wall seen from the end", 1.0),
)
wallpts = lambda k: own([[x, z] for x, z in k])
g_out = [
    [26.59, 6.79],
    [27.12, 6.53],
    [27.93, 6.4],
    [525.67, 6.4],
    [526.48, 6.53],
    [527.01, 6.79],
    [547.82, 19.96],
    [548.57, 20.69],
    [548.95, 21.66],
    [548.98, 22.29],
    [547.59, 38.12],
    [547.34, 39.02],
    [546.79, 39.74],
    [546.02, 40.23],
    [545.1, 40.4],
    [8.5, 40.4],
    [7.58, 40.23],
    [6.81, 39.74],
    [6.26, 39.02],
    [6.01, 38.12],
    [4.62, 22.29],
    [4.65, 21.66],
    [5.03, 20.69],
    [5.78, 19.96],
]  # F1424, outer edge of the groove
g_in = [
    [26.9, 7.27],
    [27.93, 6.95],
    [525.67, 6.95],
    [526.7, 7.27],
    [547.52, 20.45],
    [548.09, 21.01],
    [548.39, 21.75],
    [548.41, 22.25],
    [547.05, 38.07],
    [546.73, 38.98],
    [546.03, 39.61],
    [545.1, 39.83],
    [8.5, 39.83],
    [7.57, 39.61],
    [6.87, 38.98],
    [6.55, 38.07],
    [5.19, 22.25],
    [5.21, 21.75],
    [5.51, 21.01],
    [6.08, 20.45],
]  # F1438, F1443, inner edge of the groove
wells = []  # round and flat holes in the walls: (face, x, z, size, depth), filled where the sockets are placed
P.part(
    "foot",
    "Rubber foot mat",
    "foot",
    dict(
        w=drw(25.0, "M8f", "F1066 and F1460, 56.8 to 81.8", 0.15),
        d=drw(10.0, "SVC2", "width of the mat in the exploded view", 1.0),
        h=FOOT,
        corner_r=drw(5.0, "SVC2", "half-round ends", 0.5),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    maker_part="612-S1-445",
    detail=["Six flat mats with half-round ends, long side left to right."],
    refs=[
        ("SVC2", "six mats, number 67"),
        ("M8f", "the row at the front, 25 mm wide and 1.9 mm high"),
        ("FRONT", "feet from the front"),
        ("REAR", "feet from behind"),
    ],
    build=["Flat slab with half-round ends.", "Edge radius 0.4 mm."],
    unknown=["exact rows, +-4 mm"],
)
P.part(
    "centre_pad",
    "Square rubber mat in the middle of the bottom",
    "foot",
    dict(
        w=drw(21.0, "SVC2", "number 69 in the exploded view", 1.5),
        d=drw(21.0, "SVC2", "number 69", 1.5),
        h=drw(1.5, "M8f", "the middle feet end at z 0.4 in the front view", 0.3),
        corner_r=drw(3.0, "SVC2", "round corners", 1.0),
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    maker_part="612-SR-478",
    detail=["Keeps the bottom from bending when somebody leans on the mixer."],
    refs=[
        ("SVC2", "number 69 in the exploded view"),
        ("SVC3", "parts list, 612-SR-478"),
        ("M8f", "middle foot in the front view"),
    ],
    build=["Flat slab with round corners."],
    unknown=["exact size and place, +-4 mm"],
)

HEAD = ph(5.0, "head of the screws, mean of 32", 0.3)


def cross(dia, h, z, colour="#1b1b1c"):
    """raised cross head with its cross recess"""
    r = dia / 2
    return [
        dict(
            rz=[[0, z - 1.0], [r * 0.6, z - 1.0], [r, z + h * 0.45], [r * 0.9, z + h * 0.8], [r * 0.55, z + h], [0, z + h]],
            colour=colour,
            metal=True,
        ),
        dict(cut=True, box=[round(dia * 0.52, 2), round(dia * 0.13, 2), 2], at=[0, 0, round(z + h - 1.0, 2)]),
        dict(cut=True, box=[round(dia * 0.13, 2), round(dia * 0.52, 2), 2], at=[0, 0, round(z + h - 1.0, 2)]),
    ]


P.part(
    "screw_plate",
    "Cross-head screw of the top panel, in a dished hole",
    "screw",
    dict(dia=HEAD, h=est(0.9, "low countersunk head", 0.3)),
    dims=dict(
        opening_dia=ph(6.1, "dished edge of the hole", 0.3),
        hole_dia=photo(4.8, "SPPLATE", "hole in the bare panel, mean of 32", 0.3),
        cross_mm=ph(2.6, "length of the cross", 0.3),
        head_below_top_face=est(0.35, "the head lies in the dish, first look", 0.3),
    ),
    profile=solids(
        dict(rz=[[3.05, 0], [2.45, -0.75], [2.45, -1.5], [3.05, -1.5], [3.05, 0]], colour="#19191a"),
        *cross(5.0, 0.9, -1.25),
        src="TOP",
    ),
    look=dict(type="screw", head="cross"),
    material="steel, black",
    colour="#1b1b1c",
    finish="black, satin; the dish catches a bright arc of light",
    maker_part="602-HP1010K-182",
    detail=[
        "32 pieces hold the metal panel on the moulded chassis.",
        "The panel is pressed in round each hole, so the head ends a little below the surface.",
    ],
    refs=[
        ("SPTOPSCREW", "the screw on its own"),
        ("SPPLATE", "the 32 holes in the bare panel"),
        ("PADPLUS", "two screws close up"),
        ("TEMPO", "screw next to SLIP"),
        ("SVC1", "number 86"),
    ],
    build=["Dish 6.1 mm wide pressed into the panel.", "Countersunk head with a cross recess."],
    unknown=["depth of the dish"],
)
P.part(
    "screw_bottom",
    "Long cross-head screw of the bottom",
    "screw",
    dict(dia=est(6.0, "usual head of a 3 mm tapping screw", 0.7), h=est(2.2, "usual head of a 3 mm tapping screw", 0.5)),
    dims=dict(thread_dia=est(3.0, "type PTP30: 3.0 mm thread", 0.2), length=est(12, "type PTP3012: 12 mm long", 1)),
    profile=solids(*cross(6.0, 2.2, 0), src="SPSCREW", base="floor of the screw hole"),
    look=dict(type="screw", head="cross"),
    material="steel, black",
    colour="#161617",
    finish="black",
    maker_part="602-PTP3012-571",
    detail=["18 pieces hold the bottom tray; the heads sit in deep holes."],
    refs=[("SPSCREW", "the screw on its own"), ("SVC2", "number 92, 18 pieces and their places"), ("SVC3", "parts list")],
    build=["Pan head with a cross recess, deep in its hole."],
    unknown=["depth of the holes"],
)
P.part(
    "screw_wall",
    "Flat cross-head screw in the front and rear wall",
    "screw",
    dict(dia=photo(6.4, "FRONT", "three heads", 0.3), h=est(0.8, "flat head", 0.3)),
    profile=solids(*cross(6.4, 0.8, 0), src="FRONT", base="wall"),
    look=dict(type="screw", head="cross"),
    material="steel, black",
    colour="#1b1b1c",
    finish="black, satin",
    maker_part="602-ST306-728B",
    detail=["Three in the front wall and three in the rear wall."],
    refs=[("FRONT", "three screws in the front wall"), ("REAR", "three screws in the rear wall"), ("SVC2", "number 93")],
    build=["Flat head with a cross recess, let into the wall."],
    unknown=["depth"],
)
P.part(
    "screw_socket",
    "Small cross-head screw of the RCA plates",
    "screw",
    dict(dia=photo(5.0, "REAR", "head between the RCA sockets", 0.4), h=est(1.0, "low head", 0.4)),
    profile=solids(*cross(5.0, 1.0, 0), src="REAR", base="plate"),
    look=dict(type="screw", head="cross"),
    material="steel, nickel",
    colour="#8c8c8e",
    finish="bright",
    maker_part="602-QMX2BPM-322",
    detail=["One in the ear of each RCA plate."],
    refs=[("REAR", "screw above each RCA pair"), ("SPIO", "socket board with the plates"), ("SVC2", "number 87")],
    build=["Pan head with a cross recess."],
    unknown=["exact size"],
)
P.part(
    "screw_usb",
    "Small cross-head screw of the USB socket",
    "screw",
    dict(dia=photo(3.4, "USB", "head above the USB socket", 0.3), h=est(0.8, "low head", 0.3)),
    profile=solids(*cross(3.4, 0.8, 0), src="USB", base="tab of the socket"),
    look=dict(type="screw", head="cross"),
    material="steel, black",
    colour="#2a2a2b",
    finish="black",
    maker_part="602-QMX2BPM-322N",
    detail=["Holds the tab of the USB socket."],
    refs=[("USB", "screw close up"), ("REAR", "screw from behind")],
    build=["Pan head with a cross recess."],
    unknown=["exact size"],
)

# ---- top panel and the mouldings that show through it ---------------------------------------------------------------------
PT = est(1.5, "sheet metal of this size; no section is known", 0.5)
q = T["F1209"]
P.part(
    "top_cover",
    "Top cover: black metal panel with every opening and all printing",
    "plate",
    dict(w=q.w, d=q.h, h=PT, corner_r=q.r),
    dims=dict(gap_to_case=drw(0.36, "M9d", "F1207 to F1209, dark gap all round", 0.1)),
    look=dict(type="plate"),
    material="metal (est steel, painted)",
    colour="#121213",
    finish="black paint with a fine grain, satin to glossy; white, light grey and red print",
    maker_part="300-SR-2086",
    detail=[
        "One flat panel for both decks and the mixer; it lies let into the case, level with the rim.",
        "It mirrors a lamp as a soft grey haze: the grain is fine and shiny, not brushed.",
        "32 screw holes with a pressed-in dish.",
    ],
    refs=[
        ("SPPLATE", "the bare panel with every opening"),
        ("M9d", "outline F1209 in its opening F1207"),
        ("TOP", "panel from above"),
        ("PADPLUS", "grain close up"),
        ("M3", "the manual calls it the metal top panel"),
    ],
    build=[
        "Flat plate with small round corners.",
        "Cut one opening for every piece from assembly.json.",
        "Dish round each screw hole.",
        "Fine leather-like grain, then the print.",
    ],
    unknown=["thickness", "kind of metal"],
)
RD = est(2.2, "depth of the trough under the top face, first look", 0.8)
q = T["F450"]
o = T["F461"]
P.part(
    "recess_frame",
    "Dished frame round the VINYL and SHIFT keys",
    "bezel",
    dict(w=q.w, d=q.h, h=RD, corner_r=q.r),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r,
        lip_inner_w=T["F449"].w,
        lip_inner_d=T["F449"].h,
        key_hole_w=o.w,
        key_hole_d=o.h,
        key_hole_corner_r=o.r,
    ),
    profile=solids(
        dict(inset=[[0, 0], [0.12, float(RD) - 0.25], [0.45, float(RD)]], w=23.5, d=12.5, r=2.3),
        dict(cut=True, inset=[[2.6, 0.55], [1.35, 1.2], [0.55, float(RD) - 0.1], [0.4, float(RD) + 0.3]], w=23.5, d=12.5, r=2.3),
        dict(cut=True, inset=[[0, -1], [0, 1]], w=15.2, d=7.2, r=1.0),
        src="M9d+HERO",
        tol=0.5,
        base="floor of the trough",
    ),
    look=dict(type="bezel"),
    material="ABS (est), part of the chassis under the panel",
    colour="#1a1a1b",
    finish="satin black, smooth",
    detail=[
        "Rounded lip, sloping walls and a flat floor with the key hole in it.",
        "Belongs to the moulding under the metal panel: the panel has one rounded opening here.",
    ],
    refs=[
        ("M9d", "three outlines round VINYL and round SHIFT"),
        ("SPPLATE", "the panel has one large opening here"),
        ("TOP", "both frames from above"),
        ("HERO", "frame at an angle"),
    ],
    build=[
        "Rounded frame with a soft lip level with the panel.",
        "Sloping walls down to a flat floor.",
        "Key hole in the floor.",
    ],
    unknown=["depth, +-0.8 mm"],
)
SBD = est(2.4, "depth of the bowl, first look", 0.8)
q = T["F890"]
P.part(
    "slip_bowl",
    "Round bowl round the SLIP key",
    "bezel",
    dict(dia=q.w, h=SBD),
    dims=dict(opening_dia=q.w, lip_dia=T["F887"].w, key_hole_dia=T["F888"].w),
    profile=dict(
        kind="revolve",
        rz=[
            [4.2, 0],
            [6.75, 0],
            [6.75, float(SBD) - 0.1],
            [6.55, float(SBD)],
            [6.2, float(SBD) - 0.1],
            [5.95, float(SBD) - 0.35],
            [5.0, float(SBD) - 1.2],
            [4.2, float(SBD) - 1.6],
            [4.2, 0],
        ],
        c="drw",
        src="M9d+HERO",
        tol=0.5,
        base="lower edge",
    ),
    look=dict(type="bezel"),
    material="ABS (est), part of the chassis under the panel",
    colour="#1a1a1b",
    finish="satin black, smooth",
    detail=["Shallow bowl with a rounded lip; the red key stands in the middle and lights its walls."],
    refs=[("M9d", "four circles round SLIP"), ("TEMPO", "bowl close up"), ("HERO", "bowl at an angle")],
    build=["Turned bowl with a rounded lip level with the panel.", "Round key hole in the middle."],
    unknown=["depth, +-0.8 mm"],
)
RB = est(3.0, "depth of the black ring, first look", 1.0)
for id, name, a, b, c, refs in (
    ("ring_sync", "Black dished ring round SYNC", "F481", "F476", "F478", "four circles round SYNC"),
    ("ring_transport", "Black dished ring round CUE and PLAY/PAUSE", "F514", "F516", "F517", "four circles round CUE"),
):
    ro, ri = float(T[a].w) / 2, float(T[b].w) / 2
    z = float(RB)
    L = ro - ri
    P.part(
        id,
        name,
        "bezel",
        dict(dia=T[a].w, h=RB),
        dims=dict(opening_dia=T[a].w, inner_dia=T[b].w, key_dia=T[c].w),
        profile=dict(
            kind="revolve",
            rz=[
                [ri, 0],
                [ro - 0.1, 0],
                [ro - 0.1, z - 0.15],
                [ro - 0.3, z],
                [ro - 0.55, z - 0.12],
                [ro - 0.3 * L, z - 0.75],
                [ro - 0.65 * L, z - 1.25],
                [ri + 0.1, z - 1.45],
                [ri, z - 1.7],
                [ri, 0],
            ],
            c="drw",
            src="M9d+HERO",
            tol=0.5,
            base="lower edge",
        ),
        look=dict(type="bezel"),
        material="ABS (est), part of the chassis under the panel",
        colour="#0c0c0d",
        finish="glossy black",
        detail=[
            "A thin rounded lip, then a soft hollow that runs down to the key.",
            (
                "The metal panel has one round opening here; the white ring round CUE and PLAY is printed on the panel."
                if "transport" in id
                else "The metal panel has one round opening here; SYNC has no printed ring."
            ),
        ],
        refs=[
            ("M9d", refs),
            ("SPPLATE", "round openings of the panel"),
            ("TOP", "rings from above"),
            ("HERO", "rings at an angle"),
        ],
        build=["Turned ring with a rounded lip level with the panel.", "Hollow slope down to the key hole."],
        unknown=["depth, +-0.8 mm"],
    )
q = B["F4"]
BR = est(3.5, "depth of the funnel, first look", 1.0)
z = float(BR)
P.part(
    "browse_ring",
    "Funnel ring round the browse knob",
    "bezel",
    dict(dia=q.w, h=BR),
    dims=dict(opening_dia=q.w, lip_dia=B["F2"].w, floor_dia=B["F3"].w),
    profile=dict(
        kind="revolve",
        rz=[
            [9.7, 0],
            [12.75, 0],
            [12.75, z - 0.1],
            [12.4, z],
            [11.9, z - 0.15],
            [11.4, z - 0.6],
            [10.6, z - 2.2],
            [10.15, z - 2.6],
            [9.7, z - 2.6],
            [9.7, 0],
        ],
        c="drw",
        src="M9b+HERO",
        tol=0.6,
        base="lower edge",
    ),
    look=dict(type="bezel"),
    material="ABS (est), part of the chassis under the panel",
    colour="#0c0c0d",
    finish="glossy black",
    detail=["Bright rounded lip, steep black funnel; the knob stands in it."],
    refs=[
        ("M9b", "circles F4, F2 and F3"),
        ("SPPLATE", "round opening of the panel"),
        ("TOP", "ring from above"),
        ("HERO", "ring at an angle"),
    ],
    build=["Turned funnel with a rounded lip level with the panel."],
    unknown=["depth, +-1 mm"],
)
BRG = est(0.7, "the bridge lies a little below the top face, first look", 0.5)
P.part(
    "key_bridge",
    "Black bridge between two small keys",
    "panel",
    dict(w=ph(5.6, "grey field between the two keys", 0.3), d=T["F401"].h, h=est(1.5, "part of the chassis", 0.8)),
    dims=dict(opening_w=T["F401"].w, opening_d=T["F401"].h, opening_corner_r=T["F401"].r, below_top_face=BRG),
    profile=solids(dict(box=[5.6, 7.2, 1.5], at=[0, 0, 0], bevel=0.15), base="lower edge", src="M9d+TOP", tol=0.4),
    look=dict(type="plate"),
    material="ABS (est), part of the chassis under the panel",
    colour="#1c1c1d",
    finish="satin black, smooth",
    detail=["The panel has one opening for both keys; this strip fills the middle."],
    refs=[
        ("TOP", "strip between the FX ASSIGN keys, between 1/2X and 2X and between the PARAMETER keys"),
        ("SPPLATE", "one opening for each pair of keys"),
        ("M9d", "openings F401, F797, F708"),
    ],
    build=["Small strip a little below the panel."],
    unknown=["depth, +-0.5 mm"],
)

# ---- slots ---------------------------------------------------------------------------------------------------------------
FOAM = dict(
    material="black fibre strip (VR cushion)",
    colour="#2b2927",
    finish="rough, hairy; a dark slit in the middle",
    look=dict(type="plate"),
)


def slot(id, name, long, number, refs, src, lying=False):
    a, b = 3.9, round(float(long) / 1 + 6, 2)
    w, d = (b, 8.0) if lying else (8.0, b)
    flap = [b, a - 0.06, 0.5] if lying else [a - 0.06, b, 0.5]
    P.part(
        id,
        name,
        "other",
        dict(
            w=w if lying else est(8.0, "glued under the panel, wider than the slot", 2),
            d=est(8.0, "glued under the panel, wider than the slot", 2) if lying else long + 6,
            h=est(0.5, "thin strip", 0.3),
        ),
        dims=dict(
            slot_long=long,
            slot_wide=drw(3.0, src, "slot in the panel", 0.1),
            slit=est(0.12, "dark line in the middle of the slot", 0.1),
        ),
        profile=solids(
            dict(box=flap, at=[0, -2.0, 0] if lying else [-2.0, 0, 0]),
            dict(box=flap, at=[0, 2.0, 0] if lying else [2.0, 0, 0]),
            src=src + "+TOP",
            tol=0.5,
            base="under the panel",
        ),
        maker_part=number,
        detail=["Two flaps meet in the middle of the slot and close round the lever of the fader."],
        refs=refs,
        build=["Two thin flaps under the panel with a slit between them.", "Rough fibre surface, no shine."],
        unknown=["width under the panel", "thickness"],
        **FOAM,
    )


slot(
    "strip_tempo",
    "Fibre strip under the tempo slot",
    T["F901"].h,
    "612-HDJ7000-056A",
    [("TEMPO", "slot close up"), ("TOP", "slot from above"), ("SVC1", "numbers 76 and 77, VR cushion")],
    "M9d",
)
slot(
    "strip_channel",
    "Fibre strip under a channel fader slot",
    mix(52.13, "y 194.07 to 246.2", 0.3),
    "612-IM-296",
    [("TOP", "slot from above"), ("SVC1", "numbers 76 and 77, VR cushion"), ("SPPLATE", "slot in the bare panel")],
    "M11",
)
slot(
    "strip_cross",
    "Fibre strip under the crossfader slot",
    mix(52.2, "x 250.6 to 302.8", 0.3),
    "612-IM-296",
    [("TOP", "slot from above"), ("SVC1", "numbers 76 and 77, VR cushion"), ("SPPLATE", "slot in the bare panel")],
    "M11",
    True,
)
P.part(
    "fader_stem",
    "Lever of a fader, seen between cap and panel",
    "other",
    dict(
        w=est(1.2, "flat metal lever", 0.4),
        d=est(4.0, "flat metal lever", 1),
        h=drw(1.6, "M8f", "fills the 1.2 mm gap between panel and cap", 0.3),
    ),
    look=dict(type="other"),
    material="steel",
    colour="#3a3a3c",
    finish="plain",
    detail=["Only shows as a dark line under the caps."],
    refs=[("SPXF", "crossfader with its lever"), ("SPMIX", "levers of the channel faders"), ("FRONT", "gap under the caps")],
    build=["Flat lever that goes up into the cap."],
    unknown=["exact size"],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
SKIRT = [[0, 1.2], [8.0, 1.2], [7.97, 2.42]]
TALL = SKIRT + [
    [6.75, 3.0],
    [6.65, 4.14],
    [6.48, 5.22],
    [6.39, 6.41],
    [6.29, 7.6],
    [6.12, 9.95],
    [5.97, 12.3],
    [5.84, 14.64],
    [5.73, 17.0],
    [5.63, 19.38],
    [5.1, 19.9],
    [0, 19.9],
]
SHORT = SKIRT + [
    [6.9, 2.9],
    [6.79, 4.1],
    [6.62, 6.0],
    [6.45, 8.5],
    [6.31, 11.1],
    [6.1, 13.6],
    [5.94, 15.68],
    [5.39, 16.2],
    [0, 16.2],
]
SMALL = [
    [0, 1.5],
    [7.0, 1.5],
    [7.0, 2.31],
    [5.5, 3.0],
    [5.47, 3.57],
    [5.2, 7.5],
    [4.95, 11.5],
    [4.70, 15.73],
    [4.3, 16.1],
    [0, 16.1],
]
FILT = [[0, 0.6], [7.23, 0.6], [7.12, 2.83], [6.76, 9.8], [6.40, 16.75], [6.06, 17.02], [5.71, 17.3], [5.36, 17.7], [0, 17.7]]
BROW = [[0, -2.2], [9.5, -2.2], [9.5, 1.0], [9.38, 1.5], [9.2, 7.0], [9.07, 12.57], [8.8, 13.1], [7.53, 14.1], [0, 14.1]]
SHAFT = dict(cyl=[6.0, 3.2], at=[0, 0, -1.8], colour="#1c1c1d")


def pointer(rz, hi, colour="#f4f4f5", back=0.57, w=1.2, out=0.45):
    """white bar over the top and down the side that faces the scale: follows the outline out mm further out"""
    side = [q for q in rz if q[1] > 2.6 and q[0] > 1][:-1]
    lo = side[0]
    line = (
        [(lo[0] - 1.2, lo[1])]
        + [(r + out, h) for r, h in side]
        + [
            (side[-1][0] + out - 0.25, hi - 0.3),
            (side[-1][0] + out - 0.6, hi),
            (-back, hi),
            (-back, hi - 0.9),
            (side[-1][0] - 1.4, hi - 0.9),
        ]
    )
    return rib(line, w, colour)


KNOB = dict(material="plastic", finish="satin black; the white pointer is raised", mount="push fit on the 6 mm shaft of the pot")
RANGE = dict(kind="rotate", axis="z", range_deg=drw(300, "M9d+M11", "end dashes at 210 and 150 degrees", 3))


def kd(depth, chord, src, **k):
    return dict(
        dict(
            shaft_dia=drw(6.0, "M8f", "shaft between knob and panel", 0.2),
            flute_count=drw(12, src, "counted, one every 30 degrees", 0),
            flute_chord=drw(chord, src, "width of a flute seen from above", 0.15),
            flute_depth=drw(depth, src, "middle of a flute", 0.15),
            pointer_w=drw(1.2, src, "width of the pointer", 0.1),
            pointer_back_of_centre=drw(0.57, src, "round inner end of the pointer", 0.15),
            pointer_rises_above_cap=zf(0.5, "pointer over the flat top", 0.1),
        ),
        **k,
    )


q = X["F616"]
P.part(
    "knob",
    "Tall rotary knob (FX 1 to 3, BEATS, HI, MID, LOW)",
    "knob",
    dict(
        dia=drw(12.78, "M8f+M7r", "body 3 mm above the skirt", 0.15),
        skirt_dia=q.w,
        h=zf(19.9, "flat top, z 64.80"),
        top_dia=zf(10.2, "flat top"),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#3f3e3c", body_color="#2c2b29", ribs=12),
    dims=kd(
        0.45,
        2.08,
        "M11",
        gap_under_skirt=zf(1.2, "underside of the skirt, z 46.10"),
        skirt_edge_h=zf(1.22, "edge of the skirt"),
        body_dia_bottom=zf(13.3, "z 49.04"),
        body_dia_top=zf(11.26, "z 64.28"),
        flute_starts_h=zf(4.47, "round lower end of the flutes, z 49.37", 0.2),
    ),
    profile=solids(
        *fluted(TALL, 12, 0, 3.32, 7.86, 5.6, 6.84, 19.38, skip=(0,)),
        SHAFT,
        pointer(TALL, 20.4),
        src="M8f+M7r+M11",
        what="turned outline, 11 round grooves with round lower ends, white bar in the place of the twelfth",
    ),
    colour="#141415",
    maker_part="100-S1-3006",
    detail=[
        "Round skirt 16.0 mm wide that floats 1.2 mm above the panel; only the shaft shows under it.",
        "Twelve grooves with a round lower end that run out through the top edge, so the flat top has a wavy edge; the pointer stands on the first one.",
        "The pointer is a raised white bar with a round inner end; it runs over the edge and down to the skirt.",
    ],
    motion=RANGE,
    refs=[
        ("M8f", "side outline of the FX and EQ knobs"),
        ("M11", "plan with grooves and pointer"),
        ("USB", "four knobs from behind, close up"),
        ("TEMPO", "two knobs from above"),
        ("HERO", "knobs at an angle"),
        ("SVC3", "parts list, number 31"),
    ],
    build=[
        "Turn the outline.",
        "Cut 11 round grooves that lean with the side.",
        "Add the white bar over the top and down the front.",
    ],
    unknown=["bore"],
    **KNOB,
)
P.part(
    "knob_level",
    "Short rotary knob (MASTER LEVEL, HEADPHONES MIX and the five knobs in the walls)",
    "knob",
    dict(
        dia=drw(13.0, "M8f", "body 3 mm above the skirt", 0.2),
        skirt_dia=X["F1377"].w,
        h=zf(16.2, "flat top, z 61.10"),
        top_dia=zf(10.78, "flat top"),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#3f3e3c", body_color="#2c2b29", ribs=12),
    dims=kd(
        0.45,
        2.08,
        "M11",
        gap_under_skirt=zf(1.2, "underside of the skirt, z 46.10"),
        body_dia_bottom=zf(13.58, "z 49.0"),
        body_dia_top=zf(11.88, "z 60.58"),
    ),
    profile=solids(*fluted(SHORT, 12, 0, 3.32, 8.0, 5.5, 7.15, 15.68, skip=(0,)), SHAFT, pointer(SHORT, 16.7), src="M8f+M11"),
    colour="#141415",
    maker_part="100-S1-3008",
    detail=[
        "As the tall knob, 3.7 mm shorter and a little wider.",
        "In the walls the skirt stands inside a round well, so only the upper part comes out.",
    ],
    motion=RANGE,
    refs=[
        ("M11", "plan of MASTER LEVEL"),
        ("M8f", "side outline; the three front knobs"),
        ("M7r", "the two rear knobs from outside"),
        ("HERO", "knobs at an angle"),
        ("SVC3", "parts list, number 32"),
    ],
    build=["Turn the outline.", "Cut 11 round grooves.", "Add the white bar."],
    unknown=["bore"],
    **KNOB,
)
P.part(
    "knob_sampler",
    "SAMPLER VOLUME knob with a red pointer",
    "knob",
    dict(
        dia=drw(13.0, "M8f", "body 3 mm above the skirt", 0.2),
        skirt_dia=X["F1661"].w,
        h=zf(16.2, "flat top, z 61.10"),
        top_dia=zf(10.78, "flat top"),
    ),
    look=dict(
        type="knob", style="knob_pointer fluted", cap_color="#3f3e3c", body_color="#2c2b29", ribs=12, pointer_color="#e2453f"
    ),
    dims=kd(
        0.45,
        2.08,
        "M11",
        gap_under_skirt=zf(1.2, "underside of the skirt, z 46.10"),
        body_dia_bottom=zf(13.58, "z 49.0"),
        body_dia_top=zf(11.88, "z 60.58"),
    ),
    profile=solids(
        *fluted(SHORT, 12, 0, 3.32, 8.0, 5.5, 7.15, 15.68, skip=(0,)), SHAFT, pointer(SHORT, 16.7, "#e2453f"), src="M8f+M11"
    ),
    colour="#141415",
    maker_part="100-SR-3008",
    detail=["The short knob with a red pointer in place of the white one."],
    motion=RANGE,
    refs=[("M11", "plan"), ("TOP", "red pointer"), ("HERO", "knob at an angle"), ("SVC3", "parts list, number 33")],
    build=["Copy the short knob.", "Red bar."],
    unknown=["bore"],
    **{**KNOB, "finish": "satin black; the red pointer is raised"},
)
P.part(
    "knob_trim",
    "TRIM knob, thin",
    "knob",
    dict(dia=zf(10.6, "body at half height"), skirt_dia=X["F756"].w, h=zf(16.1, "flat top, z 61.0"), top_dia=zf(8.6, "flat top")),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#3f3e3c", body_color="#2c2b29", ribs=12),
    dims=kd(
        0.35,
        1.7,
        "M11",
        gap_under_skirt=zf(1.5, "underside of the skirt, z 46.40"),
        body_dia_bottom=zf(10.94, "z 48.47"),
        body_dia_top=zf(9.4, "z 60.63"),
    ),
    profile=solids(
        *fluted(SMALL, 12, 0, 2.8, 6.52, 4.9, 5.75, 15.73, skip=(0,)),
        dict(cyl=[6.0, 3.5], at=[0, 0, -1.8], colour="#1c1c1d"),
        pointer(SMALL, 16.6, w=1.0, back=0.5),
        src="M8f+M11",
    ),
    colour="#141415",
    maker_part="100-DDJLE-2944",
    detail=["Thinner knob on a 14.0 mm skirt; thin white bar."],
    motion=RANGE,
    refs=[
        ("M11", "plan"),
        ("M8f", "side outline"),
        ("TOP", "knob from above"),
        ("HERO", "knob at an angle"),
        ("SVC3", "parts list, number 27"),
    ],
    build=["Turn the outline.", "Cut 11 round grooves.", "Add the white bar."],
    unknown=["bore"],
    **KNOB,
)
P.part(
    "knob_filter",
    "FILTER knob with a spun metal top",
    "knob",
    dict(
        dia=drw(14.24, "M8f+M11", "widest place 2.8 mm above the panel", 0.15),
        h=zf(17.7, "flat top, z 62.60"),
        top_dia=zf(10.7, "flat top"),
    ),
    look=dict(type="knob", style="knob_pointer fluted metal_top", cap_color="#77787a", body_color="#141415", ribs=12),
    dims=kd(0.45, 2.19, "M11", edge_dia=zf(12.8, "z 61.65"), edge_h=zf(16.75, "z 61.65")),
    profile=solids(
        *fluted(FILT, 12, 15, 3.48, 8.51, 1.2, 7.69, 16.75, ends=False),
        dict(cyl=[10.6, 0.08], at=[0, 0, 17.66], colour="#7d7e81", metal=True),
        dict(cyl=[6.0, 3.0], at=[0, 0, -1.8], colour="#1c1c1d"),
        pointer(FILT, 18.2),
        src="M8f+M11",
        tol=0.3,
    ),
    colour="#141415",
    maker_part="100-S1-3009",
    detail=[
        "No skirt.",
        "Twelve grooves, the pointer stands between two of them.",
        "Dark spun metal disc on top: a bright fan turns with the light.",
    ],
    motion=RANGE,
    refs=[
        ("M11", "plan"),
        ("M8f", "side outline"),
        ("TOP", "spun top"),
        ("HERO", "knob at an angle"),
        ("SVC3", "parts list, number 34"),
    ],
    build=["Turn the outline.", "Cut 12 round grooves open at the top edge.", "Spun disc on top, bar over it."],
    unknown=["bore"],
    **{**KNOB, "finish": "satin black side, spun dark metal top, raised white pointer"},
)
q = B["F5"]
P.part(
    "browse_knob",
    "Browse knob: turn and push",
    "encoder",
    dict(dia=zf(18.4, "body at half height"), skirt_dia=q.w, h=zf(14.1, "flat top, z 59.00"), top_dia=B["F49"].w),
    look=dict(type="encoder", style="encoder fluted metal_top", cap_color="#77787a", body_color="#141415", ribs=12),
    dims=dict(
        edge_dia=zf(18.14, "z 57.47"),
        edge_h=zf(12.57, "z 57.47"),
        flute_count=drw(12, "M9b", "counted, one every 30 degrees", 0),
        flute_chord=drw(2.64, "M9b", "width of a flute seen from above", 0.15),
        flute_depth=drw(0.9, "M9b", "middle of a flute at r 8.3", 0.2),
        goes_below_panel=est(2.2, "down to the floor of the funnel", 1),
    ),
    profile=solids(
        *fluted(BROW, 12, 15, 3.28, 9.94, 1.9, 9.8, 13.2),
        dict(cyl=[14.9, 0.08], at=[0, 0, 14.06], colour="#6f7073", metal=True),
        src="M8f+M9b",
        tol=0.3,
    ),
    colour="#141415",
    finish="satin black side, spun dark metal top",
    material="plastic with a metal disc (est aluminium)",
    maker_part="100-S1-3010",
    motion=dict(kind="rotate", axis="z", range_deg=None, push_mm=est(0.5, "usual push switch", 0.3)),
    mount="push fit on the encoder shaft",
    detail=[
        "Twelve deep round scallops, wide lands between them.",
        "Dark spun metal disc on top.",
        "Stands in the black funnel ring.",
    ],
    refs=[
        ("M9b", "plan"),
        ("M8f", "side outline"),
        ("TOP", "knob from above"),
        ("HERO", "knob at an angle"),
        ("SVC3", "parts list, number 35"),
    ],
    build=["Turn the outline.", "Cut 12 scallops.", "Spun disc on top."],
    unknown=["detents per turn", "how deep it goes into the funnel"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
OFF = "Off, the body is milky white see-through plastic and the printed top is black with light grey letters (single keys on the spare part photos). The colour comes only from the light behind it."
KEYM = dict(material="milky see-through plastic, black printed top", finish="satin body, glossy black print on the top")
TRAVEL = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.2))
KH = zf(1.5, "top line of the key rows, z 46.40", 0.1)


def litkey(
    id,
    name,
    opening,
    key,
    field,
    lit,
    number,
    refs,
    D_=T,
    rim=RIMRED,
    topc=TOPRED,
    letters=LETRED,
    h=KH,
    detail=(),
    type="button",
    openpart=True,
    field_wd=None,
    unknown=(),
):
    o, k = D_[opening], D_[key]
    f = field_wd or (D_[field].w, D_[field].h)
    r = k.r if "corner_r" in k.d else est(0.9, "as the other keys", 0.3)
    P.part(
        id,
        name,
        "button",
        dict(w=k.w, d=k.h, h=h, corner_r=r),
        dims=dict(
            **(dict(opening_w=o.w, opening_d=o.h, opening_corner_r=o.r) if openpart else {}),
            top_bevel=zf(0.5, "corner of the keys, z 45.9 to 46.4", 0.1),
            print_w=f[0],
            print_d=f[1],
        ),
        look=dict(type=type, style="framed", light=letters, hole=dict(w=plain(o.w), d=plain(o.h))),
        profile=solids(
            body(float(k.w), float(k.h), float(r), rim, float(h), glow=0.45),
            tile(float(f[0]), float(f[1]), float(h), topc),
            src=o.src + "+M8f",
        ),
        colour=f"{rim} lit body, black printed top",
        light=dict(
            colour=rim,
            where="the whole body glows, brightest at its rim; the letters shine through the black print",
            letters=letters,
            idle="dim, on when active",
        ),
        motion=TRAVEL,
        maker_part=number,
        refs=refs,
        detail=list(detail) + [OFF],
        build=[
            "Rounded box with a 0.5 mm bevel round the top edge.",
            "Black printed field on the top, letters left clear.",
            "The opening in the panel is 0.45 mm wider on every side.",
        ],
        unknown=list(unknown),
        **KEYM,
    )


litkey(
    "key_fx",
    "FX key: ON (three on each deck) and TAP",
    "F15",
    "F16",
    "F17",
    "red",
    "100-ON-3055, 100-TAP-3055",
    [
        ("M9d", "opening, key and print"),
        ("M8f", "side: 1.5 mm high with a 0.5 mm bevel"),
        ("TEMPO", "ON and TAP lit, from above"),
        ("HERO", "key at an angle"),
        ("SVC3", "parts list, numbers 46 and 49: two keys on one frame"),
    ],
)
litkey(
    "key_load",
    "LOAD key",
    "F57",
    "F58",
    "F59",
    "red",
    "100-LOAD-3055",
    [
        ("M9b", "opening, key and print"),
        ("M8f", "side: 1.5 mm high"),
        ("TOP", "lit key"),
        ("SFLAT", "key on the unlit unit"),
        ("SVC3", "parts list, number 45"),
    ],
    D_=B,
)
litkey(
    "key_cue_phones",
    "Headphones CUE key",
    "F358",
    "F359",
    "F360",
    "red",
    "100-CUE-3055",
    [
        ("M11", "opening, key and print"),
        ("SPCUE", "two keys on one frame, unlit"),
        ("TOP", "lit key"),
        ("HERO", "key at an angle"),
    ],
    D_=X,
)
litkey(
    "key_mode",
    "Pad mode key: HOT CUE, ROLL, SLICER, SAMPLER",
    "F537",
    "F538",
    "F539",
    "blue",
    "100-ROLL-3055, 100-SLICER-3055",
    [
        ("M9d", "opening, key and print"),
        ("SPROLL", "HOT CUE and ROLL on one frame, unlit"),
        ("SPSLICER", "SLICER and SAMPLER on one frame, unlit"),
        ("TOP", "four lit keys"),
        ("HERO", "keys at an angle"),
    ],
    rim=RIMBLUE,
    topc=TOPBLUE,
    letters=LETBLUE,
)
litkey(
    "key_autoloop",
    "AUTO LOOP key",
    "F774",
    "F775",
    "F776",
    "red",
    "100-AUTO-3055",
    [("M9d", "opening, key and print"), ("TOP", "lit key"), ("HERO", "key at an angle"), ("SVC3", "parts list, number 43")],
    topc="#3b0000",
    letters="#d03a30",
)
SMALLKEY = dict(openpart=False)
litkey(
    "key_assign",
    "FX ASSIGN key, 1 or 2",
    "F401",
    "F400",
    "F402",
    "red",
    "100-12-3054",
    [
        ("M9d", "one opening for two keys, key and print"),
        ("TOP", "lit keys"),
        ("HERO", "keys at an angle"),
        ("SVC3", "parts list, number 40"),
    ],
    **SMALLKEY,
)
litkey(
    "key_loop",
    "Loop length key, 1/2X or 2X",
    "F797",
    "F796",
    "F798",
    "red",
    "100-SR-3054",
    [
        ("M9d", "one opening for two keys, key and print"),
        ("TOP", "lit keys"),
        ("HERO", "keys at an angle"),
        ("SVC3", "parts list, number 42"),
    ],
    topc="#2a0002",
    letters="#d8323c",
    **SMALLKEY,
)
litkey(
    "key_param",
    "PARAMETER key, left or right",
    "F708",
    "F707",
    "F709",
    "red",
    "100-DJSR-3054",
    [
        ("M9d", "one opening for two keys, key and print"),
        ("TOP", "lit keys"),
        ("HERO", "keys at an angle"),
        ("SVC3", "parts list, number 41"),
    ],
    topc="#2a0002",
    letters="#d8323c",
    **SMALLKEY,
)
litkey(
    "key_keylock",
    "KEY LOCK key",
    "F843",
    "F844",
    "F845",
    "red",
    "100-SR-3053",
    [
        ("M9d", "opening, key and print"),
        ("TEMPO", "lit key close up"),
        ("HERO", "key at an angle"),
        ("SVC3", "parts list, number 38"),
    ],
)
VH = est(1.0, "the key ends a little above the panel, first look", 0.5)
litkey(
    "key_vinyl",
    "VINYL key in its trough",
    "F461",
    "F462",
    "F463",
    "red",
    "100-VINYL-3053",
    [("M9d", "key, hole and trough"), ("TOP", "lit key"), ("HERO", "key at an angle"), ("SVC3", "parts list, number 39")],
    h=VH,
    openpart=False,
    unknown=["height, +-0.4 mm"],
)
q = T["F446"]
f = T["F447"]
P.part(
    "key_shift",
    "SHIFT key in its trough",
    "button",
    dict(w=q.w, d=q.h, h=VH, corner_r=q.r),
    dims=dict(print_w=f.w, print_d=f.h, top_bevel=ph(0.7, "bright bevel round the white field", 0.2)),
    look=dict(type="button", style="rubber", cap_color="#1a1a1b"),
    profile=solids(
        dict(inset=[[0, -2.0], [0.1, float(VH) - 0.6], [0.7, float(VH)]], w=14.39, d=6.4, r=0.9, colour="#1a1a1b"),
        tile(13.0, 5.0, float(VH), "#e6e7ea", 0.2),
        src="M9d+HERO",
        tol=0.4,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white printed field with black letters",
    motion=TRAVEL,
    maker_part="100-SHIFT-3053",
    detail=["The only key without a light: black body, white field.", "Stands in the same trough as VINYL."],
    refs=[
        ("M9d", "key, hole and trough"),
        ("TOP", "key from above"),
        ("HERO", "key at an angle"),
        ("SVC3", "parts list, number 37"),
    ],
    build=["Rounded box with a wide bevel.", "White field with black letters."],
    unknown=["height, +-0.4 mm"],
)
o, q = B["F221"], B["F222"]
P.part(
    "key_back",
    "BACK and LOAD PREPARE key, dark grey, no light",
    "button",
    dict(w=q.w, d=q.h, h=KH, corner_r=q.r if "corner_r" in q.d else est(0.9, "as the other keys", 0.3)),
    dims=dict(opening_w=o.w, opening_d=o.h, opening_corner_r=o.r, top_w=B["F223"].w, top_d=B["F223"].h),
    look=dict(type="button", style="rubber", cap_color="#424344"),
    profile=solids(
        dict(inset=[[0, -1.5], [0.06, 1.0], [0.7, 1.5]], w=float(q.w), d=float(q.h), r=0.9, colour="#3c3d3e"), src="M9b+M8f"
    ),
    material="plastic",
    colour="#424344",
    finish="satin dark grey, bright bevel",
    motion=TRAVEL,
    maker_part="100-S1-2992S",
    detail=["Plain grey key with a bevel all round."],
    refs=[
        ("M9b", "opening, key and top"),
        ("TOP", "keys from above"),
        ("SHERO", "keys on the unlit unit"),
        ("SVC3", "parts list, number 22"),
    ],
    build=["Rounded box with a 0.5 mm bevel."],
)
for id, name, colour, number, who, let in (
    ("key_deck_red", "DECK key, red (DECK 1 and 2)", "#e0202f", "100-S1-2990, 100-S1A-2990", "DECK 1", "#ff5a4a"),
    ("key_deck_amber", "DECK key, amber (DECK 3 and 4)", "#e0b400", "100-S1B-2990, 100-S1C-2990", "DECK 3", "#e2b20e"),
):
    P.part(
        id,
        name,
        "button",
        dict(dia=ph(10.4, "lit body from edge to edge", 0.3), h=KH),
        dims=dict(opening_dia=T["F431"].w, top_edge_dia=T["F428"].w, print_dia=T["F442"].w),
        look=dict(type="button", style="lit_ring", light=let),
        profile=solids(
            dict(
                rz=[[0, -1.5], [5.2, -1.5], [5.2, 0.45], [5.05, 0.85], [4.5, 1.35], [4.1, 1.5], [0, 1.5]],
                colour=colour,
                glow=0.45,
            ),
            dict(cyl=[7.9, 0.06], at=[0, 0, 1.47], colour="#120606"),
            src="M9d+TOP",
            tol=0.3,
        ),
        colour=f"{colour} lit body, black printed disc",
        light=dict(
            colour=colour,
            where="the body glows as a ring round the black disc; the figure shines through",
            letters=let,
            idle="only the deck in use is lit",
        ),
        motion=TRAVEL,
        maker_part=number,
        detail=["Round key with a rounded shoulder and a flat black disc with the deck figure.", OFF],
        refs=[
            ("M9d", "circles of the key and its opening"),
            ("TOP", "lit keys"),
            ("HERO", "keys at an angle"),
            ("SVC3", "parts list, numbers 23 to 26"),
        ],
        build=["Turned body with a rounded shoulder.", "Black disc with a clear figure."],
        unknown=["height, +-0.3 mm"],
        **KEYM,
    )
P.part(
    "key_slip",
    "SLIP key: red cylinder with a dark top and a glowing dot",
    "button",
    dict(dia=T["F889"].w, h=zf(1.0, "z 45.9, seen between pads and jog in the rear view", 0.3)),
    dims=dict(print_dia=ph(5.9, "dark disc on top", 0.3), dot_dia=T["F895"].w),
    look=dict(type="button", style="lit_ring", light="#ff5a4a"),
    profile=solids(
        dict(rz=[[0, -2.4], [3.51, -2.4], [3.5, 0.55], [3.2, 0.95], [2.95, 1.0], [0, 1.0]], colour="#e0202f", glow=0.45),
        dict(cyl=[5.9, 0.06], at=[0, 0, 0.97], colour="#1b0607"),
        dict(cyl=[2.6, 0.1], at=[0, 0, 0.97], colour="#ff5147", glow=0.9),
        src="M9d+M7r",
        tol=0.3,
    ),
    colour="#e0202f lit body, black printed disc with a clear dot",
    light=dict(colour="#e0202f", where="the body and the dot in the middle", idle="dim, bright when SLIP is on"),
    motion=TRAVEL,
    maker_part="100-S1-2991",
    detail=["Stands in the middle of the round bowl.", OFF],
    refs=[
        ("M9d", "circles of key, dot and bowl"),
        ("TEMPO", "lit key close up"),
        ("HERO", "key at an angle"),
        ("SVC3", "parts list, number 21"),
    ],
    build=["Turned cylinder with a small round edge.", "Black disc with a clear dot in the middle."],
    unknown=["height, +-0.3 mm"],
    **KEYM,
)
for id, name, op, key, field, colour, topc, let, number, close in (
    (
        "key_tap",
        "TAP HOLD key (AUTO) in the PAD PLUS window",
        "F683",
        "F679",
        "F684",
        "#d3122a",
        "#3a0000",
        "#e2202c",
        "100-TAP-3056",
        "TAP HOLD, red",
    ),
    ("key_padplus_on", "PAD PLUS ON key", "F682", "F681", "F697", "#b8d8f4", "#0c0e1e", "#ffffff", "100-ON-3056", "ON, white"),
):
    o, k, f = T[op], T[key], T[field]
    P.part(
        id,
        name,
        "button",
        dict(dia=ph(12.2, "lit body from edge to edge", 0.3), h=KH),
        dims=dict(hole_dia=o.w, top_edge_dia=k.w, print_dia=f.w, print_cut_d=f.h),
        look=dict(type="button", style="lit_ring", light=let),
        profile=solids(
            dict(
                rz=[[0, -1.5], [6.1, -1.5], [6.1, 0.45], [5.95, 0.85], [5.3, 1.4], [4.95, 1.5], [0, 1.5]], colour=colour, glow=0.5
            ),
            dict(cyl=[float(f.w), 0.06], at=[0, 0, 1.47], colour=topc, within=dict(box=[12, float(f.h), 0.2], at=[0, 0, 1.4])),
            src="M9d+PADPLUS",
            tol=0.3,
        ),
        colour=f"{colour} lit body, black print",
        light=dict(
            colour=colour,
            where="the body glows as a ring; the word shines through the print",
            letters=let,
            idle="on when the function is on",
        ),
        motion=TRAVEL,
        maker_part=number,
        detail=["The black print is a disc with its top and bottom cut straight.", OFF],
        refs=[
            ("M9d", "key, print and hole in the window"),
            ("PADPLUS", f"{close}, close up"),
            ("HERO", "key at an angle"),
            ("SVC3", "parts list, numbers 50 and 51"),
        ],
        build=["Turned body with a rounded shoulder.", "Black print with two straight sides."],
        unknown=["height, +-0.3 mm"],
        **KEYM,
    )
SILVER = dict(
    material="plastic with a metal coat, spun face (est)",
    colour="#e4e5e8",
    finish="satin silver, circular hairlines: a bright fan",
    motion=TRAVEL,
)
q = T["F478"]


def transport(r, bev, h, dot, y, colour, bevh=0.9):
    return solids(
        dict(
            rz=[[0, -2.5], [r, -2.5], [r, round(h - bevh, 2)], [r - 0.1, round(h - bevh + 0.12, 2)], [r - bev, h], [0, h]],
            colour="#dcdde0",
            metal=True,
        ),
        dict(cyl=[dot, 0.06], at=[0, y, h - 0.02], colour=colour, glow=1.0),
        src="M9d+M8f",
        tol=0.2,
    )


P.part(
    "key_sync",
    "SYNC key, silver, with a red lamp",
    "button",
    dict(dia=q.w, h=KH),
    dims=dict(
        face_dia=ph(11.9, "flat face inside the bevel", 0.3), lamp_dia=T["F477"].w, lamp_from_centre=T["F477"].y - T["F478"].y
    ),
    look=dict(type="button", style="metal", cap_color="#e4e5e8", light="#ff0603"),
    profile=transport(6.9, 0.95, 1.5, 1.7, -3.85, "#ff0603"),
    light=dict(
        colour="#ff0603", where="small round lens near the rear edge", idle="on when the deck is the sync master or follows"
    ),
    maker_part="100-SR-3057, 701-DDJSR-5397",
    detail=["Bevelled edge, black letters on the face.", "The lamp is a dark lens when it is off."],
    refs=[
        ("M9d", "key, ring and lamp"),
        ("SPPLAY", "the three keys on their hinges, lamps off"),
        ("TOP", "key from above"),
        ("HERO", "key at an angle"),
    ],
    build=["Turned disc with a bevel.", "Circular brushing on the face.", "Round lens near the rear edge.", "Black letters."],
    unknown=["height, +-0.3 mm"],
    **SILVER,
)
for id, name, dot, colour, number in (
    ("key_cue", "CUE key, silver, with an orange lamp", "F479", "#ffa200", "100-SR-3058"),
    ("key_play", "PLAY/PAUSE key, silver, with a green lamp", "F480", "#94f300", "100-SR-3063"),
):
    q, a = T["F517"], T["F518"].y if dot == "F479" else T["F523"].y
    P.part(
        id,
        name,
        "button",
        dict(dia=q.w, h=KH),
        dims=dict(
            face_dia=zf(20.4, "flat face, z 46.40"),
            bevel_h=zf(0.9, "z 45.5 to 46.4", 0.1),
            lamp_dia=T[dot].w,
            lamp_from_centre=T[dot].y - a,
        ),
        look=dict(type="button", style="metal", cap_color="#e4e5e8", light=colour),
        profile=transport(11.2, 1.0, 1.5, 2.4, float(T[dot].y - a), colour),
        light=dict(colour=colour, where="round lens near the rear edge", idle="blinks or stays on with the transport"),
        maker_part=number + ", 701-DDJSR-5397",
        detail=["1 mm wide bevel round a flat spun face, black print.", "The lamp is a dark lens when it is off."],
        refs=[
            ("M9d", "key, ring and lamp"),
            ("M8f", "side: 1.5 mm high, bevel 1.0 x 0.9 mm"),
            ("SPPLAY", "the three keys on their hinges, lamps off"),
            ("TOP", "keys from above"),
            ("HERO", "keys at an angle"),
        ],
        build=["Turned disc with a bevel.", "Circular brushing on the face.", "Round lens near the rear edge.", "Black print."],
        **SILVER,
    )
q = T["F670"]
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=zf(24.12, "F161 and F674: side of the pad at the panel", 0.1),
        d=drw(24.12, "M8f+M9d", "square, as wide as it is deep", 0.2),
        h=zf(2.0, "top line, z 46.90", 0.1),
        corner_r=drw(1.3, "M9d", "corner of the opening less the gap", 0.3),
    ),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r,
        edge_radius=zf(1.0, "rounded top edge", 0.1),
        flat_top_w=zf(22.0, "flat part of the top", 0.1),
    ),
    look=dict(type="performance_pad", style="soft", color="#4a7fe0", light="#74bdec"),
    profile=solids(
        dict(
            inset=[[0, -1.5], [0.06, 1.0], [0.14, 1.38], [0.36, 1.71], [0.68, 1.92], [1.06, 2.0]],
            w=24.12,
            d=24.12,
            r=1.3,
            colour="#5b97ee",
            glow=0.35,
        ),
        src="M8f+M9d",
    ),
    material="silicone rubber",
    colour="#5b97ee lit; milky white when off",
    finish="satin, soft",
    maker_part="604-SR-618",
    light=dict(
        colour="#4b7fe4",
        where="from below: light blue #74bdec in the middle, #4b73ce in the corners",
        idle="dim blue, bright when a cue is set or the pad is hit",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber pad on a pressure sensor", 0.4)),
    detail=[
        "Off, the pads are milky white (Serato photos).",
        "All eight sit on one rubber sheet over a metal tray with a sensor sheet.",
    ],
    refs=[
        ("M9d", "eight openings"),
        ("M8f", "side: 2.0 mm high, 1 mm round edge"),
        ("TOP", "lit pads"),
        ("SFLAT", "pads with the light off"),
        ("HERO", "pads at an angle"),
        ("SPPADS", "tray and sensor sheet below"),
    ],
    build=["Rounded square with a 1 mm round top edge.", "Light from below, brighter in the middle."],
)

# ---- jog wheel -----------------------------------------------------------------------------------------------------------
JX, JY = drw(108.08, "M8f+M9d", "axis of the left jog", 0.1), drw(131.52, "M9d", "axis of the jog", 0.1)
hub = lambda v, how, tol=0.1: photo(v, "TOP", how, tol)
P.part(
    "jog_ring",
    "Chrome ring round the jog",
    "ring",
    dict(dia=drw(148.66, "M8f", "lower edge at the panel, r 74.33", 0.2), h=zf(1.2, "top of the ring, z 46.10", 0.1)),
    dims=dict(
        opening_dia=photo(149.0, "SPPLATE", "jog opening of the bare panel, both decks", 0.4),
        inner_dia=drw(141.0, "M9d", "inner edge, r 70.5", 0.3),
        flat_top_dia_outer=zf(145.0, "end of the flat top, r 72.5", 0.2),
        bevel_dia_low=zf(147.58, "r 73.79 at z 45.18", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [70.5, -3.0],
            [74.33, -3.0],
            [74.33, 0],
            [74.2, 0.12],
            [73.79, 0.28],
            [73.2, 0.75],
            [72.5, 1.2],
            [71.7, 1.2],
            [71.4, 0.9],
            [71.3, 0],
            [70.5, -0.2],
            [70.5, -3.0],
        ],
        c="drw",
        src="M8f+TOP",
        tol=0.2,
        base="top face",
    ),
    look=dict(type="ring", color="#c9cbcc"),
    material="plastic, chrome plated (JW ring)",
    colour="#c9cbcc",
    finish="polished chrome, mirrors the room",
    maker_part="100-SR-3060",
    detail=[
        "Rounded mirror-bright band: flat on top, round to the outside.",
        "Fills the round opening of the panel; a 0.2 mm dark gap runs round it.",
        "A narrow dark step lies on its inner side, then the gap to the wheel.",
    ],
    refs=[
        ("M8f", "side outline"),
        ("M9d", "circles round the jog"),
        ("TOP", "ring from above"),
        ("HERO", "ring at an angle"),
        ("SVC1", "number 52, JW ring"),
    ],
    build=["Turned ring.", "Mirror finish."],
    unknown=["how far it goes down"],
)
WHEEL = [
    [70.4, -2.0],
    [70.4, 1.2],
    [70.36, 2.38],
    [70.32, 3.01],
    [70.16, 3.56],
    [67.83, 7.63],
    [66.38, 10.1],
    [65.13, 12.19],
    [64.55, 13.05],
]
SCOOPS, WEDGES = [], []
# one scoop, fitted to the side edges, the crescent and the lower rim of the front scoop in M8f, all within 0.03 mm: a very flat cone (point r 65.96, z 54.19; axis 26.7
# degrees above the horizon; half opening 85 degrees), ended at the top by a flat face that leans 15.7 degrees and meets the side of the wheel at z 57.08, r 65.07
for k in range(23):
    a = math.radians(180 + k * 360 / 23)
    ux, uy = math.sin(a), -math.cos(a)
    cone = dict(
        rz=[[0, 0], [16.0, 1.4]],
        at=[round(65.96 * ux, 3), round(65.96 * uy, 3), 9.29],
        axis=[round(0.8934 * ux, 4), round(0.8934 * uy, 4), 0.4493],
    )
    SCOOPS.append(dict(cone, cut=True))  # the whole cone is cut first; the wedge behind the flat face is then put back
    WEDGES.append(
        dict(
            cone,
            colour="#77797d",
            metal=True,
            within=[
                dict(rz=[[0, -2.0]] + WHEEL + [[0, 13.05]]),
                dict(
                    box=[30, 24, 10],
                    at=[round(67.32 * ux, 3), round(67.32 * uy, 3), 4.18],
                    axis=[round(-0.9627 * ux, 4), round(-0.9627 * uy, 4), -0.2706],
                ),
            ],
        )
    )
P.part(
    "jog_rim",
    "Jog wheel body with 23 finger scoops",
    "jog",
    dict(
        dia=drw(140.8, "M8f", "widest place, r 70.4", 0.2),
        top_dia=hub(121.4, "edge of the metal plate", 0.3),
        h=zf(14.0, "flat top, z 58.90", 0.1),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="metal",
        top_color="#cfd1d3",
        rim_color="#7d8084",
        hub_color="#2a2729",
        scallops=23,
    ),
    dims=dict(
        scoop_count=drw(23, "M8f", "counted, one every 15.65 degrees, one exactly at the front", 0),
        scoop_half_width_low=drw(7.30, "M8f", "at z 48.46", 0.2),
        scoop_half_width_mid=drw(5.86, "M8f", "at z 54.71", 0.2),
        scoop_half_width_top=drw(4.41, "M8f", "at z 57.12", 0.2),
        scoop_top_h=zf(12.51, "upper edge of the scoops, z 57.41", 0.1),
        scoop_low_h=zf(1.86, "the lower edge dips to z 46.76", 0.1),
        scoop_facet_h=drw(2.05, "M8f", "crescent at the upper end, z 57.08 to 55.03 in the middle", 0.1),
        scoop_facet_lean_deg=drw(15.7, "M8f", "fitted with the cone, from upright", 1),
        scoop_cone_half_opening_deg=drw(85.0, "M8f", "fitted to all lines of the front scoop within 0.03 mm", 0.5),
        scoop_cone_axis_deg=drw(26.7, "M8f", "above the horizon, fitted", 1),
        scoop_cone_point_r=drw(65.96, "M8f", "fitted", 0.1),
        scoop_cone_point_h=drw(9.29, "M8f", "fitted, z 54.19", 0.1),
        scoop_edge_round=drw(0.65, "M8f", "two lines 0.65 mm apart along every edge of a scoop", 0.1),
        ring_dia_outer=hub(128.6, "outer edge of the grey top ring", 0.3),
        ring_dia_inner=hub(122.4, "inner edge of the grey top ring", 0.3),
        gap_to_chrome_ring=drw(0.9, "M9d+TOP", "dark gap", 0.3),
        seam_to_plate=hub(0.5, "dark line between ring and plate", 0.2),
    ),
    profile=solids(
        dict(rz=[[0, -2.0]] + WHEEL + [[0, 13.05]], colour="#77797d", metal=True),
        *SCOOPS,
        *WEDGES,
        dict(rz=[[0, -2.0], [64.9, -2.0], [64.9, 12.3], [64.45, 13.05], [0, 13.05]], colour="#77797d", metal=True),
        dict(
            rz=[
                [61.2, 12.6],
                [64.3, 12.9],
                [64.3, 13.5],
                [63.95, 13.85],
                [63.45, 14.0],
                [61.5, 14.0],
                [61.2, 13.75],
                [61.2, 12.6],
            ],
            colour="#8b8c90",
            metal=True,
        ),
        what="turned body, 23 cuts (a very flat cone, half opening 85 degrees, ended at the top by a flat face), grey ring on top",
        src="M8f+M9d+TOP",
        tol=0.2,
    ),
    material="plastic, painted metallic",
    colour="#77797d",
    finish="satin metallic grey side, matt grey top ring with a bright inner and outer edge",
    maker_part="701-SR-5350",
    motion=dict(kind="rotate", axis="z", range_deg=None, top="touch sensitive plate"),
    detail=[
        "23 is an odd number: one scoop points to the player, a land points to the rear.",
        "Each scoop is a very flat hollow cone; at its upper end a flat face stands steeper and shows as a crescent: straight edge with two corners above, arc below. In studio light the crescent is the darkest place.",
        "A fine dark groove parts the top ring from the side.",
    ],
    refs=[
        ("M8f", "side view with all scoops"),
        ("M9d", "plan with the circles"),
        ("JOGEDGE", "scoops close up"),
        ("SPJOG", "the whole wheel on its own"),
        ("HERO", "wheel at an angle"),
        ("SVC3", "parts list, number 7"),
    ],
    build=[
        "Turn the outline.",
        "Cut 23 flat cones round the side, each ended by the flat face (numbers in dims).",
        "Round the edges of the scoops by 0.65 mm.",
        "Grey ring on top, 3 mm wide.",
        "Drop the metal plate into the ring.",
    ],
    unknown=["what is below the panel"],
)
SILV, DISC = "#e0e1e6", "#2a2729"
PRINT = [
    dict(cyl=[53.14, 0.02], at=[0, 0, 1.0], colour=DISC),
    dict(rz=[[27.36, 1.0], [28.15, 1.0], [28.15, 1.02], [27.36, 1.02], [27.36, 1.0]], colour="#1d1b1d"),
    dict(rz=[[12.40, 1.0], [13.82, 1.0], [13.82, 1.04], [12.40, 1.04], [12.40, 1.0]], colour=SILV, metal=True),
]
PRINT += [band(9.34, 10.85, 15 + 30 * k - 13.2, 15 + 30 * k + 13.2, 0.03, 1.01, SILV, 6, metal=True) for k in range(12)]
PRINT += [band(14.86, 19.86, 10 * k - 3.13, 10 * k + 3.13, 0.03, 1.01, SILV, 2, metal=True) for k in range(36)]
PRINT += [
    band(20.22, 22.15, 10 * k + s * 1.83 - 1.27, 10 * k + s * 1.83 + 1.27, 0.03, 1.01, SILV, 1, metal=True)
    for k in range(36)
    for s in (-1, 1)
]
P.part(
    "jog_plate",
    "Jog wheel plate: spun aluminium with a dark printed centre",
    "platter",
    dict(dia=drw(121.61, "M9d", "circle of the plate", 0.2), h=est(1.0, "sheet let into the wheel", 0.4)),
    look=dict(type="jog_plate"),
    dims=dict(
        centre_disc_dia=hub(53.14, "dark disc"),
        silver_ring_outer=hub(54.72, "fine silver ring round the disc"),
        dark_ring_outer=hub(56.3, "fine dark ring outside it"),
        bar_count=drw(36, "M9d", "counted", 0),
        bar_r_inner=hub(14.86, "bars"),
        bar_r_outer=hub(19.86, "bars"),
        bar_half_angle_deg=hub(3.13, "bars", 0.1),
        block_r_inner=hub(20.22, "two small blocks over each bar"),
        block_r_outer=hub(22.15, "two small blocks over each bar"),
        block_gap=hub(0.41, "dark line between two blocks"),
        ring_r_inner=hub(12.40, "full ring"),
        ring_r_outer=hub(13.82, "full ring"),
        arc_count=drw(12, "M9d", "counted", 0),
        arc_r_inner=hub(9.34, "arcs"),
        arc_r_outer=hub(10.85, "arcs"),
        arc_half_angle_deg=hub(13.2, "arcs", 0.2),
    ),
    profile=solids(
        dict(rz=[[0, 0], [60.8, 0], [60.8, 0.85], [60.6, 1.0], [0, 1.0]], colour="#cfd1d3", metal=True),
        *PRINT,
        src="M9d+TOP",
        tol=0.1,
        base="seat in the wheel",
    ),
    material="aluminium",
    colour="#cfd1d3",
    finish="spun, circular hairlines: bright fan highlights; polished edge",
    motion=dict(kind="rotate", axis="z", with_part="jog_rim"),
    detail=[
        "The centre is printed: dark grey disc with 36 bars, 72 small blocks, one ring and 12 arcs left bare, so the pattern shows the metal and moves with the light.",
        "The bars stand over the gaps between the arcs (5 degrees between the middle of an arc and the next bar).",
        "No display in the middle.",
    ],
    refs=[
        ("JOG", "centre print close up"),
        ("TOP", "both plates from above"),
        ("M9d", "outline of the print"),
        ("SPJOG", "plate on the spare wheel"),
        ("M3", "the manual names the aluminium plate"),
    ],
    build=["Flat disc with a radial anisotropic shader.", "Print the dark disc, leave the pattern bare."],
    unknown=["thickness"],
)

# ---- caps ----------------------------------------------------------------------------------------------------------------
WIDE = [[-10, 1.2], [-9.52, 15.59], [-9.36, 15.95], [-8.83, 16.2], [8.83, 16.2], [9.36, 15.95], [9.52, 15.59], [10, 1.2]]
SLIM = [[-4.5, 1.2], [-2.82, 15.58], [-2.6, 16.0], [-2.13, 16.2], [2.13, 16.2], [2.6, 16.0], [2.82, 15.58], [4.5, 1.2]]
LINE = [
    [-9.8, 1.9],
    [-10.02, 1.9],
    [-9.56, 15.6],
    [-9.4, 15.98],
    [-8.85, 16.23],
    [8.85, 16.23],
    [9.4, 15.98],
    [9.56, 15.6],
    [10.02, 1.9],
    [9.8, 1.9],
    [9.2, 15.6],
    [8.8, 15.9],
    [-8.8, 15.9],
    [-9.2, 15.6],
]  # over the ridge and down both ends
CAPD = dict(
    base_above_panel=zf(1.2, "gap under the cap, z 46.10", 0.1),
    long_side_base=zf(20.0, "F-outline seen from the front", 0.1),
    long_side_top=zf(17.66, "flat top", 0.15),
    short_side_base=zf(9.0, "crossfader cap seen from the front", 0.1),
    short_side_top=zf(4.26, "flat ridge", 0.15),
    line_w=drw(1.0, "M8f+M11", "white line", 0.1),
    edge_r=ph(0.5, "upright edges, ridge and lower rim are softly rounded", 0.15, "HERO"),
)
CAPREF = [
    ("M8f", "wide side (channel caps) and narrow side (crossfader cap)"),
    ("M11", "plan of the three caps"),
    ("SPCAP", "the cap on its own"),
    ("HERO", "caps at an angle"),
    ("SVC3", "parts list, number 20"),
]
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=zf(20.0, "wide side at the base", 0.1),
            d=zf(9.0, "narrow side at the base", 0.1),
            h=zf(16.2, "flat ridge, z 61.10", 0.1),
            color="#1d1d1e",
            finish="satin",
            line=True,
            line_color="#f4f5f6",
        )
    ),
    dims=CAPD,
    look=dict(type="channel_fader"),
    profile=solids(
        dict(pts=WIDE, d=9.0, within=dict(pts=SLIM, d=22, turn=90), round=0.5, colour="#1d1d1e"),
        dict(pts=LINE, d=1.0, colour="#f4f5f6"),
        src="M8f",
        tol=0.15,
    ),
    material="plastic",
    colour="#1d1d1e",
    finish="satin black; white line let into the cap",
    maker_part="100-22-2824",
    motion=dict(kind="slide", axis="y", travel_mm=mix(45.0, "first to last scale line, y 197.57 to 242.57", 0.2)),
    mount="push fit on the lever",
    detail=[
        "Wedge: 9.0 mm deep at the base, 4.3 mm at the ridge; every edge rounded by about 0.5 mm, so a fine bright line of light runs along the ridge.",
        "The white insert runs over the ridge and down both ends; it stops 0.7 mm above the lower rim, where a small notch shows.",
        "The same piece is used three times.",
    ],
    refs=CAPREF,
    build=[
        "Body that both outlines share, edges rounded by 0.5 mm.",
        "White insert 1.0 mm wide over the ridge and down both ends, level with the black.",
    ],
    unknown=["hole for the lever"],
)
turn = lambda pts: [[round(-x, 2), z] for x, z in pts]
P.part(
    "crossfader_cap",
    "Crossfader cap (the channel cap turned by 90 degrees)",
    "fader_cap",
    dict(
        cap=dict(
            w=zf(9.0, "narrow side at the base", 0.1),
            d=zf(20.0, "wide side at the base", 0.1),
            h=zf(16.2, "flat ridge, z 61.10", 0.1),
            color="#1d1d1e",
            finish="satin",
            line=True,
            line_color="#f4f5f6",
        )
    ),
    dims=CAPD,
    look=dict(type="crossfader"),
    profile=solids(
        dict(pts=WIDE, d=9.0, turn=90, within=dict(pts=SLIM, d=22), round=0.5, colour="#1d1d1e"),
        dict(pts=LINE, d=1.0, turn=90, colour="#f4f5f6"),
        src="M8f",
        tol=0.15,
    ),
    material="plastic",
    colour="#1d1d1e",
    finish="satin black; white line let into the cap",
    maker_part="100-22-2824",
    motion=dict(kind="slide", axis="x", travel_mm=mix(43.0, "first to last scale line, x 255.3 to 298.3", 0.2)),
    mount="push fit on the lever",
    same_as="fader_cap",
    detail=["As the channel cap; the white line shows on the end that points to the player."],
    refs=CAPREF,
    build=["Copy the channel cap and turn it by 90 degrees."],
)
o = T["F904"] if "corner_r" in T["F904"].d else T["F905"]
SADDLE = [
    [-10.0, 1.2],
    [-9.95, 1.5],
    [-9.7, 3.0],
    [-9.4, 3.23],
    [-8.94, 3.35],
    [-7.6, 3.9],
    [-6.2, 5.0],
    [-5.1, 6.6],
    [-4.4, 8.4],
    [-3.95, 10.2],
    [-3.75, 11.3],
    [-3.5, 11.75],
    [-2.98, 12.2],
    [2.98, 12.2],
    [3.5, 11.75],
    [3.75, 11.3],
    [3.95, 10.2],
    [4.4, 8.4],
    [5.1, 6.6],
    [6.2, 5.0],
    [7.6, 3.9],
    [8.94, 3.35],
    [9.4, 3.23],
    [9.7, 3.0],
    [9.95, 1.5],
    [10.0, 1.2],
]
TFRONT = [[-8.97, 1.2], [-8.94, 1.6], [-7.95, 11.8], [-7.6, 12.2], [7.6, 12.2], [7.95, 11.8], [8.94, 1.6], [8.97, 1.2]]
P.part(
    "tempo_cap",
    "Tempo slider cap, saddle shape",
    "fader_cap",
    dict(
        cap=dict(
            w=zf(17.93, "at the base", 0.1),
            d=drw(20.0, "M9d", "F904 seen from above", 0.15),
            h=zf(12.2, "flat ridge, z 57.10", 0.1),
            color="#1f1f20",
            finish="satin",
            line=True,
            line_color="#f4f5f6",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=zf(1.2, "gap under the cap, z 46.10", 0.1),
        top_w=zf(15.92, "x 186.90 to 202.82 at the top", 0.1),
        lip_h=zf(3.23, "edge of the lower lip, z 48.13", 0.1),
        ridge_d=drw(5.96, "M9d", "flat ridge, y 49.02 to 54.98", 0.15),
        ridge_edge_d=drw(7.13, "M9d", "edges of the ridge, y 48.42 to 55.55", 0.15),
        lip_line_from_centre=drw(8.94, "M9d", "where the hollow begins", 0.2),
        line_w=drw(15.4, "M9d", "white line, x 187.19 to 202.59", 0.1),
        line_d=drw(0.97, "M9d", "white line, y 51.52 to 52.49", 0.1),
    ),
    profile=solids(
        dict(pts=SADDLE, d=18.0, turn=90, within=dict(pts=TFRONT, d=22), colour="#1f1f20"),
        dict(box=[15.4, 0.97, 0.12], at=[0, 0, 12.12], r=0.45, colour="#f4f5f6"),
        src="M9d+M8f",
        tol=0.4,
    ),
    material="plastic",
    colour="#1f1f20",
    finish="satin black, white line on the ridge",
    maker_part="100-S1-3005",
    motion=dict(kind="slide", axis="y", travel_mm=drw(60.0, "M9d", "first to last scale line, y 22.0 to 82.01", 0.2)),
    mount="push fit on the lever",
    detail=[
        "A flat ridge in the middle; both sides run down in a hollow curve to a thin lip.",
        "The ends are flat and lean in a little.",
    ],
    refs=[
        ("M9d", "plan with all edge lines"),
        ("M8f", "front side with the edge heights"),
        ("TEMPO", "cap from above, close up"),
        ("HERO", "cap at an angle, hollow and end face"),
        ("SVC3", "parts list, number 30"),
    ],
    build=[
        "Pull the saddle outline across the width.",
        "Cut the ends to the front outline.",
        "Round all edges by 0.4 mm.",
        "White line on the ridge.",
    ],
    unknown=["side outline between the measured edges, +-0.4 mm"],
)

# ---- windows -------------------------------------------------------------------------------------------------------------
GLASS = dict(material="clear plastic, dark smoked, printed from behind", colour="#080806")
q, o, k = X["F69"], X["F70"], X["F71"]
FLUSH = est(0.05, "window level with the panel on the three-quarter photo", 0.3)
CELL = [
    dict(
        box=[0.92, 1.02, 0.05],
        r=0.1,
        at=[round(cx + dx, 3), round(196.52 + 7.602 * i - 216.52 + dy, 3), 0.03],
        colour=c,
        glow=0.9,
    )
    for cx in (-4.895, 4.905)
    for i, c in enumerate(("#ff463e", "#f2a030", "#a5c62c", "#a5c62c", "#a5c62c", "#a5c62c"))
    for dx in (-0.56, 0.56)
    for dy in (-0.62, 0.62, 1.86, 3.1)
]
P.part(
    "meter_lens",
    "Level window with the level switch and the CROSS F. REV. light",
    "lens",
    dict(w=q.w, d=q.h, h=FLUSH, corner_r=q.r),
    dims=dict(
        opening_w=o.w,
        opening_d=o.h,
        opening_corner_r=o.r,
        switch_opening_w=k.w,
        switch_opening_d=k.h,
        switch_opening_r=k.r,
        switch_opening_from_centre=k.y - q.y,
        led_w=X["F5"].w,
        led_d=X["F5"].h,
        led_columns_apart=X["F5"].x - X["F6"].x,
        led_pitch=mix(7.602, "F5 to F15, six rows", 0.05),
        leds_below_window_top=est(0.02, "drawn on the window; the real lamps shine from below", 0.5),
        thickness=est(2.0, "moulded lens", 0.8),
    ),
    profile=solids(
        dict(inset=[[0, -2.0], [0, -0.1], [0.15, 0.05]], w=float(q.w), d=float(q.h), r=2.0, colour="#0a0a09"),
        dict(cut=True, box=[10.4, 7.4, 6], r=0.8, at=[0, float(k.y - q.y), -4]),
        *CELL,
        src="M11+HERO",
        tol=0.2,
    ),
    look=dict(type="led_meter", style="window"),
    finish="glossy, level with the panel; white print",
    maker_part="501-SR-2575",
    light=dict(
        colour="red, orange, 4 x green",
        where="two columns of six lamps behind the window, each split into 2 x 4 small fields by a dark grid",
        idle="follows the level",
    ),
    detail=[
        "The window is one piece: words, lamps, switch hole and the red reverse light all lie in it.",
        "Unlit, only the white words show on black.",
        "Each lamp is a grid of eight small fields.",
    ],
    refs=[
        ("M11", "outline, lamps and words"),
        ("TOP", "lit window"),
        ("HERO", "window at an angle: level with the panel"),
        ("SFLAT", "window with the light off"),
        ("SVC3", "parts list, number 75, LM lens"),
    ],
    build=[
        "Rounded slab level with the panel, 0.15 mm gap all round.",
        "Cut the switch hole.",
        "Twelve lamps of 2 x 4 fields under the surface.",
        "White words.",
    ],
    unknown=["thickness"],
    **GLASS,
)
q, o = T["F821"], T["F821"]
P.part(
    "beat_lens",
    "Beat window with eight red figures",
    "lens",
    dict(w=q.w - 0.3, d=q.h - 0.3, h=FLUSH, corner_r=drw(0.7, "M9d", "corner of F821 less the gap", 0.3)),
    dims=dict(
        opening_w=q.w,
        opening_d=q.h,
        opening_corner_r=q.r if "corner_r" in q.d else est(0.8, "small round corner", 0.3),
        figure_h=top(3.07, "1 2 4", 0.1),
        thickness=est(2.0, "moulded lens", 0.8),
    ),
    profile=solids(
        dict(inset=[[0, -2.0], [0, -0.1], [0.15, 0.05]], w=25.0, d=16.0, r=0.7, colour="#0a0a09"), src="M9d+HERO", tol=0.2
    ),
    look=dict(type="display", style="segments", color="#080806", light="#ff3a2c"),
    finish="glossy, level with the panel",
    maker_part="501-SR-2574",
    light=dict(
        colour="#ff3a2c",
        where="the figures shine through; each has its own lamp",
        idle="only the beat length in use is bright, the others dark red",
    ),
    detail=[
        "Two rows: 1/ 1 2 4 and 8 16 32 +; 1/ and a figure together mean a fraction.",
        "The plus sign is dark in a lit square.",
    ],
    refs=[
        ("M9d", "outline and figures"),
        ("SPBEAT", "the window on its own"),
        ("TOP", "lit figures"),
        ("HERO", "window at an angle"),
        ("SVC3", "parts list, number 74, numeral lens"),
    ],
    build=["Rounded slab level with the panel.", "Red figures and a lit square with a dark plus."],
    unknown=["thickness"],
    **GLASS,
)
q = T["F4"]
P.part(
    "padplus_lens",
    "PAD PLUS window with two round keys",
    "lens",
    dict(w=q.w, d=q.h, h=FLUSH, corner_r=q.r),
    dims=dict(
        opening_w=q.w + 0.2,
        opening_d=q.h + 0.2,
        opening_corner_r=q.r + 0.1,
        key_hole_dia=T["F683"].w,
        key_holes_apart=T["F682"].y - T["F683"].y,
        thickness=est(2.0, "moulded lens", 0.8),
    ),
    profile=solids(
        dict(inset=[[0, -2.0], [0, -0.1], [0.15, 0.05]], w=float(q.w), d=float(q.h), r=4.6, colour="#0b0b0c"),
        dict(cut=True, cyl=[12.8, 6], at=[0, -12.0, -4]),
        dict(cut=True, cyl=[12.8, 6], at=[0, 12.0, -4]),
        src="M9d+PADPLUS",
        tol=0.2,
    ),
    look=dict(type="label", style="window"),
    finish="glossy, level with the panel; white words; a red line is printed on the panel round it",
    maker_part="501-SR-2573",
    detail=["Glossy smoked field in the satin panel.", "Holds TAP HOLD and ON."],
    refs=[
        ("M9d", "outline F4 and holes"),
        ("PADPLUS", "window close up"),
        ("TOP", "window from above"),
        ("HERO", "window at an angle"),
        ("SVC3", "parts list, number 79, quant lens"),
    ],
    build=["Rounded slab level with the panel.", "Two round holes for the keys.", "White words between them."],
    unknown=["thickness"],
    **GLASS,
)
q = X["F333"]
P.part(
    "led_bar",
    "CROSS F. REV. light behind the level window",
    "led",
    dict(w=q.w, d=q.h, h=est(0.06, "drawn on the window", 0.3)),
    look=dict(type="led", color="#ff1430"),
    profile=solids(dict(box=[4.98, 1.5, 0.06], r=0.2, colour="#ff1430", glow=1.2), src="M11"),
    material="lamp behind the window",
    colour="#ff1430",
    finish="even",
    light=dict(colour="#ff1430", where="bar in the window", idle="on while the crossfader is reversed"),
    detail=["Dark when the reverse switch on the front is off."],
    refs=[("M11", "place and size"), ("TOP", "lit bar"), ("HERO", "lit bar at an angle")],
    build=["Flat bar flush with the window."],
)
q = X["F72"]
LH = est(2.0, "height of the lever above the window, first look", 0.7)
P.part(
    "level_switch",
    "Level switch: CH 1/2 or MASTER",
    "switch",
    dict(w=q.w, d=q.h, h=LH),
    dims=dict(top_w=mix(4.0, "F75 to F74", 0.15), line_w=X["F76"].w, line_d=X["F76"].h),
    look=dict(type="switch", style="slide"),
    profile=solids(
        dict(pts=[[-2.73, -3], [-2.73, 1.2], [-2.0, 2.0], [2.0, 2.0], [2.73, 1.2], [2.73, -3]], d=6.54, colour="#19191a"),
        dict(box=[1.03, 4.73, 0.06], at=[0, 0, 1.97], colour="#f4f4f5"),
        src="M11+HERO",
        tol=0.4,
    ),
    material="plastic",
    colour="#19191a",
    finish="satin black, white line on the top",
    maker_part="100-S1-3003",
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.2, "TOP", "left place on the photo, right place in the drawing", 0.4)),
    detail=["Small block with bevelled sides in a hole of the window.", "The maker photos show it on the left, at CH 1/2."],
    refs=[
        ("M11", "lever and hole"),
        ("TOP", "lever from above"),
        ("HERO", "lever at an angle"),
        ("SVC3", "parts list, number 28"),
    ],
    build=["Block with bevelled sides.", "White line on the top."],
    unknown=["height, +-0.7 mm"],
)

# ---- sockets and switches in the walls -----------------------------------------------------------------------------------
fr = lambda v, how, tol=0.15: drw(v, "M8f", how, tol)
re_ = lambda v, how, tol=0.15: drw(v, "M7r", how, tol)
S0 = float(SINK)
P.part(
    "jack_635",
    "6.35 mm jack with a bright ring (HEADPHONES, MIC)",
    "socket",
    dict(dia=F["F1093"].w, protrude=fr(1.04, "end of the bush in front of the case", 0.2) + SINK),
    dims=dict(
        wall_hole_dia=F["F1089"].w,
        inner_ring_dia=F["F1092"].w,
        bore=F["F1091"].w,
        bright_ring_outer=photo(9.0, "FRONT", "bright ring", 0.3),
        stands_out_of_case=fr(1.04, "plan view", 0.2),
    ),
    look=dict(type="socket", style="jack_635"),
    profile=solids(
        dict(
            rz=[
                [3.2, -8],
                [5.2, -8],
                [5.2, S0 + 0.5],
                [5.05, S0 + 0.8],
                [4.5, S0 + 0.95],
                [4.5, S0 - 0.2],
                [3.2, S0 - 0.2],
                [3.2, -8],
            ],
            colour="#1c1c1d",
        ),
        dict(
            rz=[
                [3.2, S0 - 0.6],
                [4.5, S0 - 0.6],
                [4.5, S0 + 0.95],
                [4.2, S0 + 1.04],
                [3.7, S0 + 0.95],
                [3.3, S0 + 0.5],
                [3.2, S0],
                [3.2, S0 - 0.6],
            ],
            colour="#cfcfca",
            metal=True,
        ),
        dict(cyl=[6.4, 0.2], at=[0, 0, -7.9], colour="#050505"),
        src="M8f+FRONT",
        tol=0.3,
        base="sunk field of the wall",
    ),
    material="black plastic bush with a nickel plated ring",
    colour="#1c1c1d",
    finish="bush satin black, ring polished",
    detail=["A dark gap runs round the bush.", "The bright ring has a rounded inner edge."],
    refs=[
        ("M8f", "circles"),
        ("FRONT", "both jacks"),
        ("HERO", "jack at an angle"),
        ("SPPHONES", "jacks on the board"),
        ("SPMIC", "microphone jack on its board"),
    ],
    build=["Black tube.", "Bright rounded ring in it.", "Dark bore."],
    standard="6.35 mm (1/4 inch) jack, TRS / TS",
)
P.part(
    "jack_35",
    "3.5 mm headphones jack",
    "socket",
    dict(dia=F["F1096"].w, protrude=fr(0.30, "end of the bush in front of the case", 0.2) + SINK),
    dims=dict(wall_hole_dia=F["F1094"].w, inner_ring_dia=F["F1097"].w, bore=F["F1098"].w),
    look=dict(type="socket", style="jack_35"),
    profile=solids(
        dict(
            rz=[
                [1.8, -8],
                [3.3, -8],
                [3.3, S0 + 0.1],
                [3.1, S0 + 0.3],
                [2.6, S0 + 0.3],
                [2.3, S0 + 0.1],
                [1.8, S0 - 0.6],
                [1.8, -8],
            ],
            colour="#1c1c1d",
        ),
        dict(cyl=[3.7, 0.2], at=[0, 0, -7.9], colour="#050505"),
        src="M8f+FRONT",
        tol=0.3,
        base="sunk field of the wall",
    ),
    material="black plastic",
    colour="#1c1c1d",
    finish="satin black with a bright edge line",
    detail=["All black, no bright ring."],
    refs=[("M8f", "circles"), ("FRONT", "jack from the front"), ("HERO", "jack at an angle"), ("SPPHONES", "jack on the board")],
    build=["Black tube with a rounded mouth."],
    standard="3.5 mm jack, TRS",
)
P.part(
    "jack_trs",
    "MASTER OUT 1 jack, 6.35 mm, black",
    "socket",
    dict(dia=R["F1286"].w, protrude=re_(4.60, "end of the bush behind the case, plan view", 0.2) + SINK),
    dims=dict(
        wall_hole_dia=R["F1287"].w,
        bush_w=re_(10.8, "plan view and F1288", 0.15),
        bush_hgt=re_(11.9, "F1288", 0.15),
        inner_ring_dia=R["F1298"].w,
        bore=R["F1297"].w,
        stands_out_of_case=re_(4.60, "plan view", 0.2),
    ),
    look=dict(type="socket", style="jack_635"),
    profile=solids(
        dict(
            rz=[
                [3.2, -8],
                [6.17, -8],
                [6.17, S0 + 0.3],
                [5.9, S0 + 0.6],
                [5.4, S0 + 0.6],
                [5.4, S0 + 4.1],
                [4.9, S0 + 4.6],
                [3.9, S0 + 4.6],
                [3.6, S0 + 4.3],
                [3.2, S0 + 3.4],
                [3.2, -8],
            ],
            colour="#1a1a1b",
        ),
        dict(cyl=[6.4, 0.2], at=[0, 0, -7.9], colour="#050505"),
        src="M7r+USB",
        tol=0.4,
        base="sunk field of the wall",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black; bright edge lines",
    detail=["The bush stands 4.6 mm out of the wall, with a flange at its foot.", "No metal ring."],
    refs=[("M7r", "circles"), ("USB", "both jacks close up"), ("REAR", "jacks from behind"), ("SPIO", "jacks on the board")],
    build=["Flange and tube in black.", "Rounded mouth."],
    standard="6.35 mm (1/4 inch) TRS jack",
)
q = R["F1200"]
PLD = est(5.0, "the plate lies behind the wall: a phono socket is about 9 mm long and 3.9 mm of it stand out", 1.5)
pd = float(PLD)
for id, name, colour, a in (
    ("rca_white", "Phono socket, white (L)", "#e9e9e6", "F1194"),
    ("rca_red", "Phono socket, red (R)", "#d8453f", "F1184"),
):
    P.part(
        id,
        name,
        "socket",
        dict(dia=R[a].w, protrude=re_(3.90, "end of the barrel behind the case, plan view", 0.2) + SINK),
        dims=dict(
            inner_dia=R["F1196"].w,
            insulator_dia=R["F1197"].w,
            bore=R["F1198"].w,
            bush_stands_out=re_(2.90, "plan view", 0.2),
            plate_behind_wall=PLD,
        ),
        look=dict(type="socket", style="rca", ring_color=colour),
        profile=solids(
            dict(
                rz=[
                    [3.15, -pd],
                    [4.9, -pd],
                    [4.9, -pd + 1.0],
                    [4.15, -pd + 1.0],
                    [4.15, S0 + 3.7],
                    [3.95, S0 + 3.9],
                    [3.35, S0 + 3.9],
                    [3.15, S0 + 3.7],
                    [3.15, -pd],
                ],
                colour="#c9c9c6",
                metal=True,
            ),
            dict(
                rz=[[1.75, -pd], [2.75, -pd], [2.75, S0 + 2.7], [2.55, S0 + 2.9], [1.9, S0 + 2.9], [1.75, S0 + 2.7], [1.75, -pd]],
                colour=colour,
            ),
            dict(cyl=[6.3, 0.2], at=[0, 0, -pd + 0.1], colour="#1b1b1b"),
            dict(cyl=[3.4, 0.1], at=[0, 0, -pd + 2], colour="#050505"),
            src="M7r+REAR",
            tol=0.4,
            base="sunk field of the wall",
        ),
        material="nickel plated barrel, coloured plastic insulator",
        colour=f"#c9c9c6 barrel, {colour} insulator",
        finish="barrel polished, insulator satin",
        detail=["Four small slots in the rim of the barrel.", "Dark bore."],
        refs=[
            ("M7r", "four circles"),
            ("REAR", "sockets from behind"),
            ("SPIO", "sockets on the board"),
            ("SPOUT", "metal plate behind the wall"),
        ],
        build=["Bright tube 8.3 mm wide with a wall of 1 mm.", "Coloured ring inside, dark bore."],
        standard="RCA phono socket",
    )
EAR = [
    [round(6.95 + 6.35 * math.cos(math.radians(a)), 2), round(6.35 * math.sin(math.radians(a)), 2)] for a in range(-130, 131, 13)
]
SHAPE8 = EAR + [[round(-x, 2), round(-y, 2)] for x, y in EAR]
P.part(
    "rca_plate",
    "Bright metal plate round a pair of phono sockets",
    "plate",
    dict(w=q.w, hgt=q.h, h=est(0.8, "sheet metal", 0.3)),
    dims=dict(behind_wall=PLD, hole_edge=photo(1.4, "REAR", "light ring seen round each barrel", 0.4)),
    look=dict(type="label", style="plate"),
    profile=solids(
        dict(xy=[[13.0, -8.3], [13.0, 8.3], [-13.0, 8.3], [-13.0, -8.3]], h=0.8, at=[0, 0, -pd - 0.8]),
        src="M7r+REAR",
        tol=0.6,
        base="sunk field of the wall",
    ),
    material="steel, nickel plated",
    colour="#aebac4",
    finish="satin bright",
    maker_part="300-SR-2089",
    detail=["Lies behind the wall; only seen through the double round opening and its screw ear."],
    refs=[("M7r", "outline F1200"), ("REAR", "plates from behind"), ("SPOUT", "the plate on its own"), ("SPIO", "socket board")],
    build=[
        "Flat sheet behind the opening of the wall.",
        "The wall opening is two circles joined by a bridge, with an ear for the screw.",
    ],
    unknown=["depth behind the wall, +-1.5 mm"],
)
q = R["F1355"]
P.part(
    "usb_b",
    "USB type B socket with its metal plate",
    "socket",
    dict(w=q.w, hgt=q.h, protrude=est(0.3, "plate and shell end near the sunk field of the wall", 0.5)),
    dims=dict(
        shell_w=R["F1352"].w,
        shell_hgt=R["F1352"].h,
        tongue_w=R["F1354"].w,
        tongue_hgt=R["F1354"].h,
        corner_cut=re_(2.25, "upper corners of the shell", 0.15),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=solids(
        dict(
            xy=[
                [-6.75, 6.3],
                [6.75, 6.3],
                [6.75, -6.0],
                [3.4, -6.0],
                [3.0, -8.9],
                [2.0, -11.0],
                [-2.0, -11.0],
                [-3.0, -8.9],
                [-3.4, -6.0],
                [-6.75, -6.0],
            ],
            h=0.6,
            at=[0, 0, -1.4],
            colour="#aebac4",
            metal=True,
        ),
        dict(cut=True, xy=[[-5.0, 4.6], [5.0, 4.6], [5.0, -2.9], [2.9, -5.0], [-2.9, -5.0], [-5.0, -2.9]], h=12, at=[0, 0, -10]),
        dict(
            xy=[[-5.5, 5.07], [5.5, 5.07], [5.5, -2.82], [3.25, -5.07], [-3.25, -5.07], [-5.5, -2.82]],
            holes=[[[-4.9, 4.47], [4.9, 4.47], [4.9, -2.57], [3.0, -4.47], [-3.0, -4.47], [-4.9, -2.57]]],
            h=9.0,
            at=[0, 0, -9.0],
            colour="#d8d3c4",
            metal=True,
        ),
        dict(xy=[[-5, 4.6], [5, 4.6], [5, -4.6], [-5, -4.6]], h=0.3, at=[0, 0, -8.6], colour="#3b3320"),
        dict(box=[7.29, 4.14, 7.6], at=[0, 0, -8.4], r=0.3, colour="#e8e6e0"),
        src="M7r+USB",
        tol=0.4,
        base="sunk field of the wall",
    ),
    material="nickel plated steel, white plastic tongue",
    colour="#d8d3c4",
    finish="bright",
    detail=[
        "Two upper corners cut at 45 degrees.",
        "Grey plate with a tab for the screw above the socket.",
        "White tongue in the middle, contacts in the dark gaps.",
    ],
    refs=[
        ("M7r", "plate, shell and tongue"),
        ("USB", "socket close up"),
        ("REAR", "socket from behind"),
        ("SPIO", "socket on the board"),
    ],
    build=["Plate with a tab and the socket hole.", "Shell as a thin tube with two cut corners.", "White tongue."],
    standard="USB 2.0 type B, 8.5 x 7.8 mm plug",
    unknown=["depth of the plate"],
)
P.part(
    "kensington_slot",
    "Security slot",
    "socket",
    dict(w=R["F1364"].w, hgt=R["F1364"].h, protrude=est(0.05, "level with the wall", 0.2)),
    dims=dict(frame_w=R["F1362"].w, frame_hgt=R["F1362"].h),
    look=dict(type="socket", style="kensington_slot"),
    profile=solids(dict(box=[3.15, 7.15, 4.05], r=1.0, at=[0, 0, -4.0], colour="#030303"), src="M7r"),
    material="hole in the wall with a steel plate behind it",
    colour="#030303",
    finish="dark",
    detail=["Rounded upright slot in a slightly larger dished frame.", "A small lock sign stands beside it."],
    refs=[("M7r", "slot and frame"), ("REAR", "slot from behind")],
    build=["Cut a rounded slot 3.2 x 7.2 mm, 4 mm deep.", "Dished frame 4.7 x 8.7 mm round it."],
    standard="security slot 3 x 7 mm",
)
q, o, k = R["F1338"], R["F1335"], R["F1348"]
RECD = est(1.2, "dished recess of the switch, first look", 0.6)
P.part(
    "power_switch",
    "Slide switch in a dished recess (ON/OFF and BOOTH/MASTER)",
    "switch",
    dict(w=q.w, hgt=q.h, protrude=re_(1.30, "end of the lever behind the case, plan view", 0.2) + SINK),
    dims=dict(
        recess_r=q.r,
        hole_w=o.w,
        hole_hgt=o.h,
        slot_w=R["F1346"].w,
        slot_hgt=R["F1346"].h,
        lever_w=k.w,
        lever_hgt=k.h,
        recess_depth=RECD,
        travel=photo(2.1, "REAR", "lever at one end of its slot", 0.3),
    ),
    look=dict(type="switch", style="slide"),
    profile=solids(
        dict(box=[14.0, 9.6, 0.3], r=1.5, at=[0, 0, -1.6], colour="#242423"),
        dict(cut=True, box=[8.0, 5.0, 3], r=0.5, at=[0, 0, -2.5]),
        dict(box=[8.0, 5.0, 0.3], at=[0, 0, -4.0], colour="#0b0b0b"),
        dict(box=[2.5, 3.93, 5.3 + S0], at=[1.05, 0, -4.0], bevel=0.2, colour="#2c2c2a"),
        *[dict(box=[0.25, 3.93, 0.3], at=[1.05 + dx, 0, S0 + 1.2], colour="#4a4a46") for dx in (-0.8, -0.27, 0.27, 0.8)],
        src="M7r+USB",
        tol=0.5,
        base="sunk field of the wall",
    ),
    material="plastic",
    colour="#242423",
    finish="satin; fine ribs across the lever",
    motion=dict(kind="slide", axis="x", travel_mm=photo(2.1, "REAR", "lever and its slot", 0.3)),
    detail=["Rounded recess with a square hole; the ribbed lever slides in it.", "Seen from behind, ON is on the left."],
    refs=[
        ("M7r", "recess, hole and lever"),
        ("USB", "power switch close up"),
        ("REAR", "both switches"),
        ("SPIO", "switch on the board"),
    ],
    build=["Dished recess.", "Hole, dark floor and a ribbed lever."],
    unknown=["depth of the recess"],
)
q, o, k = F["F1307"], F["F1305"], F["F1308"]
P.part(
    "reverse_switch",
    "REVERSE switch in the front wall",
    "switch",
    dict(w=q.w, hgt=q.h, protrude=est(0.3, "the lever ends about level with the wall on the three-quarter photo", 0.6)),
    dims=dict(
        recess_r=q.r,
        hole_w=o.w,
        hole_hgt=o.h,
        hole_r=o.r,
        lever_w=k.w,
        lever_hgt=k.h,
        line_w=F["F1312"].w,
        line_hgt=F["F1312"].h,
        travel=photo(2.0, "FRONT", "lever at the left end of its hole", 0.5),
    ),
    look=dict(type="switch", style="slide"),
    profile=solids(
        dict(box=[15.3, 11.6, 0.3], r=2.3, at=[0, 0, -1.6], colour="#1b1b1c"),
        dict(cut=True, box=[9.56, 8.86, 3], r=1.4, at=[0, 0, -2.5]),
        dict(box=[9.6, 8.9, 0.3], at=[0, 0, -4.5], colour="#060606"),
        dict(box=[5.53, 6.59, 4.8], at=[-1.0, 0, -4.5], bevel=0.5, colour="#232324"),
        dict(box=[1.03, 4.73, 0.08], at=[-1.0, 0, 0.26], colour="#f4f4f5"),
        src="M8f+FRONT",
        tol=0.5,
        base="sunk field of the wall",
    ),
    material="plastic",
    colour="#232324",
    finish="satin black, fine grain; white line on the lever",
    maker_part="100-S1-3004",
    motion=dict(kind="slide", axis="x", travel_mm=photo(2.0, "FRONT", "lever and its hole", 0.5)),
    detail=["Rounded recess with a rounded hole.", "The maker photo shows it at OFF, on the left."],
    refs=[
        ("M8f", "recess, hole, lever and line"),
        ("FRONT", "switch from the front"),
        ("HERO", "switch at an angle"),
        ("SPPHONES", "switch on the front board"),
        ("SVC3", "parts list, number 29"),
    ],
    build=["Dished recess.", "Rounded hole, dark floor, lever with a white line."],
    unknown=["depth, +-0.6 mm"],
)
P.part(
    "wall_well",
    "Round well of a wall knob",
    "bezel",
    dict(dia=F["F1167"].w, h=est(1.0, "rounded lip", 0.4)),
    dims=dict(
        depth_front=fr(5.82, "the pointer ends 10.88 mm in front of the case; knob 16.7 mm", 0.3),
        depth_rear=re_(8.34, "the pointer ends 8.36 mm behind the case; knob 16.7 mm", 0.3),
        lip_inner_dia=photo(18.3, "FRONT", "inner edge of the lip", 0.3),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="revolve",
        rz=[[9.0, 0], [9.63, 0], [9.63, 0.8], [9.5, 1.0], [9.2, 0.85], [9.0, 0.4], [9.0, 0]],
        c="drw",
        src="M8f+FRONT",
        tol=0.3,
        base="1.0 mm inside the sunk field of the wall, so that the lip ends level with it",
    ),
    material="ABS (est), part of the case",
    colour="#161617",
    finish="satin black, smooth",
    detail=[
        "The knob stands deep in a round well, its skirt is not seen from the side.",
        "A fine rounded lip catches the light.",
    ],
    refs=[
        ("M8f", "circles round the front knobs"),
        ("M7r", "circles round the rear knobs"),
        ("FRONT", "wells from the front"),
        ("REAR", "wells from behind"),
    ],
    build=["Round hole with a rounded lip.", "The knob stands on its floor."],
    unknown=["floor"],
)

# ---- the two halves of the case ------------------------------------------------------------------------------------------
SEAM = est(
    20.5, "the end walls of the chassis end at the widest line; the lower corner belongs to the bottom tray (exploded view)", 1.0
)
SZ = float(SEAM) - BZ
FY, RY = D - SINK, SINK  # level of the sunk fields in the front and rear wall
thin = lambda pts, eps=0.03: [list(q) for q in __import__("kit").simplify([list(p) for p in pts], eps)]


def drill(face, x, z, dia, deep):
    return dict(
        cut=True,
        cyl=[dia, deep + 1],
        at=[round(x - HW, 3), round(HD + 1, 3) if face == "front" else round(-HD - 1, 3), round(z - BZ, 3)],
        axis=[0, -1, 0] if face == "front" else [0, 1, 0],
    )


def mill(face, x, z, w, h, r, deep):
    return dict(
        cut=True,
        box=[w, h, deep + 1],
        r=r,
        at=[round(x - HW, 3), round(HD + 1, 3) if face == "front" else round(-HD - 1, 3), round(z - BZ, 3)],
        axis=[0, -1, 0] if face == "front" else [0, 1, 0],
    )


def punch(face, pts, deep):
    return dict(cut=True, pts=own(thin(pts)), d=round(2 * deep, 2), at=[0, HD if face == "front" else -HD, 0])


HF, HR = 5.82, 8.34  # depth of the knob wells
wells = (
    [drill("front", x, 18.9, 18.6, HF) for x in (108.10, 191.10, 445.50)]
    + [drill("front", x, 18.9, 11.2, 9) for x in (55.30, 478.30)]
    + [
        drill("front", 80.30, 18.9, 7.5, 9),
        mill("front", 156.60, 17.40, 15.47, 11.77, 2.4, S0 + 1.3),
        mill("front", 156.60, 17.40, 9.56, 8.86, 1.44, 8),
    ]
    + [drill("front", x, z, 6.8, S0 + 0.9) for x, z in ((124.8, 16.9), (428.9, 17.1), (493.6, 17.1))]
)
wells += (
    [drill("rear", x, 18.9, 18.6, HR) for x in (294.81, 380.80)]
    + [drill("rear", x, 18.9, 13.5, 9) for x in (140.60, 165.60)]
    + [mill("rear", x, 17.40, 14.17, 9.77, 1.59, S0 + 1.3) for x in (78.10, 256.30)]
    + [mill("rear", x, 17.40, 8.0, 5.0, 0.5, 7) for x in (78.10, 256.30)]
    + [punch("rear", R[i].pts, S0 + pd + 1.0) for i in ("F1200", "F1172")]
    + [punch("rear", R["F1355"].pts, S0 + 9.5)]
)
wells += [mill("rear", 37.80, 24.40, 4.69, 8.69, 1.6, S0 + 0.5), mill("rear", 37.80, 24.40, 3.15, 7.15, 1.0, 5)] + [
    drill("rear", x, z, 6.8, S0 + 0.9) for x, z in ((92.9, 18.5), (276.8, 22.0), (396.9, 18.4))
]
q = T["F1207"]
FIELD = [
    [5.99, 22.18],
    [7.37, 38.0],
    [7.64, 38.63],
    [8.22, 38.99],
    [8.5, 39.03],
    [545.1, 39.03],
    [545.38, 38.99],
    [545.96, 38.63],
    [546.23, 38.0],
    [547.61, 22.18],
    [547.62, 22.08],
    [547.43, 21.45],
    [547.09, 21.12],
    [526.28, 7.95],
    [525.67, 7.77],
    [27.93, 7.77],
    [27.32, 7.95],
    [6.51, 21.12],
    [6.17, 21.45],
    [5.98, 22.08],
]  # F1448, edge of the smooth printed field
P.part(
    "case_frame",
    "Upper case: rim, front wall, rear wall and the upper part of the ends",
    "chassis",
    dict(w=W, d=D, h=H - BZ),
    dims=dict(
        rim_top_w=T["F3"].w,
        pocket_w=q.w,
        pocket_d=q.h,
        pocket_corner_r=photo(0.2, "TOP", "the pocket has square corners, the panel round ones", 0.2),
        pocket_depth=POCKET,
        corner_r=CORNER,
        rim_flat_x=drw(2.44, "M9d", "F3 to F1207, left and right", 0.15),
        rim_flat_y=drw(2.17, "M9d", "F3 to F1207, front and rear", 0.15),
        edge_radius=photo(0.8, "HERO", "bright line along the top edge of the ends", 0.4),
        field_sunk=SINK,
        field_outer_edge_from_top=zf(4.5, "F1424, z 40.40", 0.1),
        field_step_w=zf(0.57, "F1424 to F1438: sloping step", 0.1),
        field_grain_strip_w=zf(0.8, "F1438 to F1448: strip between the step and the smooth field", 0.15),
        end_wall_lower_edge_z=SEAM,
        wall_thickness=WALL,
        pocket_edge="the metal panel lies in the pocket, its cut edge shows as a bright line at the right end",
    ),
    profile=solids(
        dict(pts=OUT, d=float(D), round=0.8),
        dict(cut=True, pts=own(g_out), d=round(S0, 2), at=[0, HD, 0]),
        dict(cut=True, pts=own(g_in), d=round(2 * S0, 2), at=[0, HD, 0]),
        dict(cut=True, pts=own(g_out), d=round(S0, 2), at=[0, -HD, 0]),
        dict(cut=True, pts=own(g_in), d=round(2 * S0, 2), at=[0, -HD, 0]),
        dict(cut=True, box=[float(q.w), float(q.h), 20], r=0.2, at=[0, 0, float(H) - BZ - float(POCKET)]),
        dict(cut=True, box=[570, float(D) - 2 * float(WALL), SZ + 5], at=[0, 0, -5]),
        dict(pts=own(FIELD), d=0.06, at=[0, round(HD - S0 + 0.01, 3), 0], colour="#131314"),
        dict(pts=own(FIELD), d=0.06, at=[0, round(-HD + S0 - 0.01, 3), 0], colour="#131314"),
        *wells,
        src="M8f+M7r+M9d",
        tol=0.2,
        base="underside of the case, x and y from the middle",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#171718",
    finish="fine leather grain on the rim, the ends, the frame round the wall fields and the thin strip inside it; the printed fields in the front and rear wall are smooth, satin",
    maker_part="701-DDJSR-5398",
    detail=[
        "The front and rear wall show the full outline with the two cut-away lower corners; a sunk field follows the outline at a distance of 6.4 mm at the bottom and 4.5 mm at the top.",
        "Round the field runs a sloping step 0.57 mm wide, then a 0.8 mm wide strip with grain, then the smooth printed field.",
        "The ends lean out by 2 mm from the top edge down to z 21; below it the bottom tray begins.",
        "Under the metal panel a deck with troughs and bowls carries the keys; it shows only in the openings (separate pieces here).",
    ],
    refs=[
        ("M8f", "front view: outline, sunk field, openings"),
        ("M7r", "rear view: the same field, sockets"),
        ("M9d", "rim and pocket seen from above"),
        ("HERO", "front wall, right end, rim and corner"),
        ("FRONT", "grain, step and strip close up"),
        ("SANGLE", "left end"),
        ("SVC1", "number 78, the piece on its own"),
    ],
    build=[
        "Pull the front outline through the whole depth; radius 0.8 mm on all long edges.",
        "Cut the pocket for the metal panel; a rim 2.4 mm (ends) and 2.2 mm (front, rear) wide stays.",
        "Sink the fields into the front and rear wall with a sloping step.",
        "Cut the wells, socket holes, switch recesses and screw seats (all in the profile).",
        "Leave the ends open below z 20.5 for the bottom tray.",
        "Leather grain by a height map; smooth fields.",
    ],
    unknown=["wall thickness", "depth of the pocket", "the inside"],
)
LOW = own(mirror(half[:11] + [[0.05, float(SEAM)]]))
slope = math.radians(32.34)


def grip(s):
    return dict(
        cut=True,
        inset=[[9, 0], [5, 1.2], [2.2, 3.5], [0.8, 6], [0, 8], [0, 14]],
        w=102,
        d=24,
        r=11,
        at=[round(s * (HW - 12.9 - 8 * math.sin(slope)), 2), round(152 - HD, 2), round(10.14 - BZ + 8 * math.cos(slope), 2)],
        axis=[round(s * math.sin(slope), 4), 0, round(-math.cos(slope), 4)],
    )


BOTTOM18 = [
    (40.8, 264.6),
    (42, 190.9),
    (42.2, 109),
    (32.7, 36.2),
    (172.8, 286.5),
    (170.8, 191.2),
    (170.3, 108.7),
    (174.3, 22.2),
    (276.2, 259.7),
    (274, 48.9),
    (382, 286.4),
    (381, 189.7),
    (381, 107.6),
    (408.4, 22.9),
    (512, 285.9),
    (511, 190),
    (510, 108.5),
    (519, 34.9),
]
P.part(
    "bottom_case",
    "Bottom tray: floor and the two cut-away lower corners with finger grips",
    "chassis",
    dict(w=drw(553.5, "M8f", "F1066 at z 20.5", 0.3), d=D - 2 * WALL, h=SEAM - BZ),
    dims=dict(
        floor_w=drw(496.0, "M8f", "x 28.8 to 524.8, flat part", 0.2),
        corner_slope_deg=drw(32.3, "M8f", "F1066, from x 23.5 z 3.5 to x 2.3 z 16.8", 0.3),
        grip_y0=drw(101, "SVC2", "finger grip in the corner wing", 4),
        grip_y1=drw(203, "SVC2", "finger grip in the corner wing", 4),
        grip_depth=est(8, "bulge on the inside in the exploded view", 3),
        screw_hole_dia=est(7.5, "room for the screw head", 1.5),
        screw_hole_depth=est(6.0, "posts in the exploded view", 3),
        wall_thickness=est(2.5, "usual for a tray this size", 0.7),
    ),
    profile=solids(
        dict(pts=LOW, d=round(float(D) - 2 * float(WALL) - 0.4, 2)),
        dict(cut=True, box=[494, 280, 30], r=4, at=[0, 0, 2.5]),
        *[grip(s) for s in (-1, 1)],
        *[dict(cut=True, cyl=[7.5, 7], at=[round(x - HW, 2), round(y - HD, 2), -1]) for x, y in BOTTOM18],
        *[
            dict(rz=[[1.7, 1.5], [5.5, 1.5], [5.5, 12], [1.7, 12], [1.7, 1.5]], at=[round(x - HW, 2), round(y - HD, 2), 4.5])
            for x, y in BOTTOM18
        ],
        src="M8f+SVC2",
        tol=3,
        base="underside, x and y from the middle",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#141415",
    finish="black, fine grain",
    maker_part="100-SRA-3052, 100-SRB-3052",
    detail=[
        "Lies between the front and the rear wall, so its seam is only seen from below and at the ends.",
        "Each sloping corner has a rounded finger grip in the middle, 102 mm long.",
        "18 long screws go up into the case; flat ribs cross the floor on the inside.",
        "Six oval seats and one square seat for the rubber mats.",
    ],
    refs=[
        ("SVC2", "the tray from above, number 36, with screws, feet and grips"),
        ("M8f", "outline of the cut-away corners and the underside"),
        ("SVC3", "parts list, two versions of the number"),
        ("HERO", "lower corner at the front right"),
    ],
    build=[
        "Pull the lower outline between the two walls.",
        "Press a rounded grip into each sloping corner.",
        "Sink 18 screw holes.",
        "Stick the mats on.",
    ],
    unknown=[
        "no picture of the underside was found: the pattern of ribs and holes comes from the exploded view, +-4 mm",
        "exact shape of the grips",
        "vents, if any",
    ],
)
P.part(
    "label_code",
    "Bar code label on the underside",
    "label",
    dict(
        w=drw(50, "SVC2", "the label in the exploded view", 5),
        d=drw(26, "SVC2", "the label in the exploded view", 4),
        h=est(0.1, "sticker", 0.05),
    ),
    look=dict(type="label"),
    profile=solids(dict(box=[50, 26, 0.1], r=1.0, colour="#d9d9d6"), src="SVC2", tol=5, base="underside"),
    material="paper or film sticker",
    colour="#d9d9d6",
    finish="matt",
    detail=["Contents not known: leave it blank."],
    refs=[("SVC2", "Bar-code (NSP) with its place under the tray"), ("SVC3", "parts list")],
    build=["Thin blank sticker."],
    unknown=["print", "whether a second type label exists"],
)

# ==== places ==============================================================================================================
P.place("bottom_case", "bottom_case", HW, HD, BZ, note="z is the underside of the case above the desk")
P.place("case_frame", "case_frame", HW, HD, BZ, note="z is the underside of the case above the desk")
P.place(
    "top_cover", "top_cover", T["F1209"].x, T["F1209"].y, H - PT, parent="case_frame", note="its top is the top face, z 44.90"
)
for i, (x, y) in enumerate([(69.35, 15.7), (276.8, 15.7), (484.3, 15.7), (69.35, 283.3), (276.8, 283.3), (484.3, 283.3)]):
    P.place(
        "foot",
        f"foot_{i + 1}",
        drw(x, "M8f", "middle of the mat in the front view", 0.3),
        drw(y, "SVC2", "row of the mats in the exploded view", 4),
        0.4 if i % 3 == 1 else 0.0,
        parent="bottom_case",
    )
P.place("centre_pad", "centre_pad", drw(276, "SVC2", "number 69", 4), drw(147, "SVC2", "number 69", 4), 0.4, parent="bottom_case")
P.place(
    "label_code",
    "label_code",
    drw(216, "SVC2", "end of the leader line", 10),
    drw(96, "SVC2", "end of the leader line", 10),
    BZ,
    face="bottom",
    parent="bottom_case",
)
for i, (x, y) in enumerate(BOTTOM18):
    P.place(
        "screw_bottom",
        f"screw_bottom_{i + 1}",
        drw(x, "SVC2", "exploded view laid flat", 4),
        drw(y, "SVC2", "exploded view laid flat", 4),
        BZ + 4.5,
        face="bottom",
        parent="bottom_case",
        note="z is the seat of the head, 4.5 mm up in the hole (est +-3)",
    )
PLATE32 = [
    (9.21, 6.68),
    (108.01, 6.68),
    (107.91, 52.17),
    (44.89, 74.37),
    (171.45, 75.07),
    (9.21, 97.37),
    (9.21, 194.2),
    (44.99, 190.63),
    (171.15, 191.23),
    (108.01, 229.58),
    (9.21, 293.02),
    (108.02, 293.11),
    (209.8, 6.88),
    (343.4, 7.48),
    (210.2, 150.2),
    (343.1, 150.39),
    (254.89, 251.78),
    (297.71, 251.78),
    (209.7, 293.2),
    (342.9, 293.3),
    (445.48, 7.27),
    (544.19, 6.87),
    (445.18, 52.47),
    (382.05, 74.96),
    (508.31, 74.86),
    (543.8, 131.55),
    (381.75, 191.32),
    (507.92, 190.92),
    (543.7, 203.9),
    (444.79, 229.37),
    (444.79, 293.0),
    (543.8, 293.1),
]
for i, (x, y) in enumerate(PLATE32):
    P.place(
        "screw_plate",
        f"screw_plate_{i + 1}",
        photo(x, "TOP", "middle of the head", 0.3),
        photo(y, "TOP", "middle of the head", 0.3),
        H,
        face="top",
        parent="top_cover",
        note="z is the top face; the head ends a little below it",
    )
for f, L in (("front", [(124.8, 16.9), (428.9, 17.1), (493.6, 17.1)]), ("rear", [(92.9, 18.5), (276.8, 22.0), (396.9, 18.4)])):
    for i, (x, z) in enumerate(L):
        P.place(
            "screw_wall",
            f"screw_{f}_{i + 1}",
            photo(x, f.upper(), "middle of the head", 0.4),
            float(D) - S0 - 0.7 if f == "front" else S0 + 0.7,
            photo(z, f.upper(), "middle of the head", 0.4),
            face=f,
            parent="case_frame",
            note="y is the seat of the head in its dish",
        )
for i, (x, z) in enumerate([(215.6, 26.2), (338.1, 26.3)]):
    P.place(
        "screw_socket",
        f"screw_socket_{i + 1}",
        photo(x, "REAR", "middle of the head", 0.4),
        S0 + pd,
        photo(z, "REAR", "middle of the head", 0.4),
        face="rear",
        parent="case_frame",
        note="on the metal plate behind the wall",
    )
P.place(
    "screw_usb",
    "screw_usb",
    photo(108.1, "USB", "middle of the head", 0.4),
    S0 + 0.8,
    photo(27.1, "USB", "middle of the head", 0.4),
    face="rear",
    parent="case_frame",
)

# ---- the two decks -------------------------------------------------------------------------------------------------------
KTOP = 1.5
for s, dx, n, who in (("left", LR[0], 1, "left deck"), ("right", LR[1], 2, "right deck")):

    def at(D_, id, dy=0):
        q = D_[id]
        return (q.x + dx, q.y + dy)

    def xy(x, y, src="M9d", how=None, tol=0.15):
        return (
            drw(x + dx, src, how or "shape in the deck drawing" + (", moved by 337.40" if dx else ""), tol),
            drw(y, src, how, tol),
        )

    deck, fx = f"{s} deck", f"effects {n}"
    # pieces of the case that show through the panel
    for i, id, k in (("ring", "jog_ring", None),):
        P.place("jog_ring", f"{s}.jog_ring", *xy(108.08, 131.52, how="axis of the jog"), H, parent="top_cover")
    P.put(
        "jog_rim",
        f"{s}.jog",
        xy(108.08, 131.52, how="axis of the jog"),
        deck,
        "JOG wheel",
        manual_ref="deck 2",
        style="jog_compact scalloped metal",
    )
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        *xy(108.08, 131.52, how="axis of the jog"),
        H + 13.0,
        parent=f"{s}.jog",
        note="its top lies level with the grey ring",
    )
    for i, (cx, cy) in (("vinyl", (22.38, 80.91)), ("shift", (22.38, 182.12))):
        P.place("recess_frame", f"{s}.frame_{i}", *xy(cx, cy), H - RD, parent="case_frame")
    P.place("slip_bowl", f"{s}.slip_bowl", *xy(164.79, 64.21), H - SBD, parent="case_frame")
    P.place("ring_sync", f"{s}.ring_sync", *xy(24.08, 210.52), H - RB, parent="case_frame")
    for i, y in (("cue", 242.83), ("play", 279.44)):
        P.place("ring_transport", f"{s}.ring_{i}", *xy(24.08, y), H - RB, parent="case_frame")
    for i, (cx, cy) in (("assign", (26.88, 23.0)), ("loop", (191.09, 239.22)), ("param", (191.09, 281.03))):
        P.place("key_bridge", f"{s}.bridge_{i}", *xy(cx, cy), H - BRG - 1.5, parent="case_frame")
    P.place("strip_tempo", f"{s}.strip_tempo", *xy(194.89, 52.01), H - PT - 0.5, parent="case_frame")
    P.place("fader_stem", f"{s}.stem_tempo", *xy(194.89, 52.01), H - 0.4, parent=f"{s}.tempo")
    # effects
    for i, id, word_, m in ((1, "F400", "1", "effects 1"), (2, "F403", "2", "effects 2")):
        P.put(
            "key_assign",
            f"{s}.fx_assign_{i}",
            at(T, id),
            fx,
            f"FX{n} ASSIGN {i}",
            cap_text=word_,
            sublabel=str(i + 2),
            group_label=f"FX{n} ASSIGN",
            manual_ref=m,
        )
    for i, (id, lab, name) in enumerate(
        (("F21", "1", "FX knob 1"), ("F303", "2", "FX knob 2"), ("F112", "3", "FX knob 3"), ("F225", "BEATS", "FX BEATS knob"))
    ):
        P.put(
            "knob",
            f'{s}.fx_{"beats" if i == 3 else "knob_" + str(i + 1)}',
            at(T, id),
            fx,
            name,
            label=lab,
            manual_ref=f"effects {3 + i}",
        )
    for i, (id, lab, sub, name) in enumerate(
        (
            ("F16", "ON", "FX SELECT", "FX key 1"),
            ("F298", "ON", "FX SELECT", "FX key 2"),
            ("F107", "ON", "FX SELECT", "FX key 3"),
            ("F202", "TAP", "FX MODE", "FX TAP key"),
        )
    ):
        P.put(
            "key_fx",
            f'{s}.fx_{"tap" if i == 3 else "on_" + str(i + 1)}',
            at(T, id),
            fx,
            name,
            cap_text=lab,
            sublabel=sub,
            manual_ref="effects " + "789a"[i],
        )
    # tempo, slip, key lock
    q = T["F904"]
    k = T["F901"]
    l = T["F902"]
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at(T, "F904"),
        deck,
        "TEMPO slider",
        label="TEMPO",
        travel_mm=60.0,
        manual_ref="deck n",
        slot=dict(x=q.x + dx, y0=k.y0, y1=l.y1, w=k.w),
        scale=dict(
            ticks=13,
            major_every=6,
            x0=round(184.90 + dx, 2),
            x1=round(204.90 + dx, 2),
            y0=22.0,
            y1=82.01,
            line_mm=0.5,
            major_line_mm=1.0,
            marks="- 0 +",
        ),
    )
    P.put("key_slip", f"{s}.slip", xy(164.79, 64.21), deck, "SLIP key", label="SLIP", manual_ref="deck m", opening_dia=None)
    P.put(
        "key_keylock",
        f"{s}.key_lock",
        at(T, "F844"),
        deck,
        "KEY LOCK key",
        label="KEY LOCK",
        sublabel="TEMPO RANGE",
        manual_ref="deck l",
    )
    # keys at the outer edge
    P.put(
        "key_vinyl",
        f"{s}.vinyl",
        at(T, "F462"),
        deck,
        "VINYL key",
        cap_text="VINYL",
        group_label="JOG MODE",
        z_base=H,
        manual_ref="deck 1",
    )
    P.put(
        "key_deck_red",
        f"{s}.deck_{n}",
        xy(20.08, 119.51),
        deck,
        f"DECK {n} key",
        cap_text=str(n),
        group_label="DECK",
        manual_ref="deck 3",
    )
    P.put(
        "key_deck_amber",
        f"{s}.deck_{n + 2}",
        xy(20.08, 143.51),
        deck,
        f"DECK {n + 2} key",
        cap_text=str(n + 2),
        group_label="DECK",
        manual_ref="deck 4",
    )
    P.put("key_shift", f"{s}.shift", at(T, "F446"), deck, "SHIFT key", cap_text="SHIFT", manual_ref="deck 5")
    P.put("key_sync", f"{s}.sync", xy(24.08, 210.52), deck, "SYNC key", cap_text="SYNC", sublabel="SYNC OFF", manual_ref="deck 6")
    P.put("key_cue", f"{s}.cue", xy(24.08, 242.83), deck, "CUE key", cap_text="CUE", manual_ref="deck 7")
    P.put(
        "key_play",
        f"{s}.play",
        xy(24.08, 279.44),
        deck,
        "PLAY/PAUSE key",
        cap_text="▶/❚❚",
        label="PLAY/PAUSE",
        sublabel="STUTTER",
        manual_ref="deck 8",
    )
    # pads
    for i, (id, lab, over, num) in enumerate(
        (
            ("F538", "HOT CUE", "HOT CUE ROLL", "1"),
            ("F541", "ROLL", "TRANS", "2"),
            ("F544", "SLICER", "COMBO FX", "3"),
            ("F547", "SAMPLER", "SAMPLER ROLL", "4"),
        )
    ):
        P.put(
            "key_mode",
            f'{s}.mode_{lab.lower().replace(" ", "_")}',
            at(T, id),
            deck,
            f"{lab} key",
            cap_text=lab,
            label=over,
            sublabel=num,
            manual_ref="deck " + "9abc"[i],
        )
    for i, id in enumerate(("F670", "F610", "F650", "F660", "F600", "F620", "F630", "F640")):
        P.put("pad", f"{s}.pad_{i + 1}", at(T, id), deck, f"Performance pad {i + 1}", manual_ref="deck d")
    # pad plus, loop, parameter
    P.place(
        "padplus_lens",
        f"{s}.padplus_window",
        *xy(194.89, 182.12),
        H,
        parent="case_frame",
        note="z is the top face; the window is level with it",
    )
    P.put(
        "key_tap",
        f"{s}.padplus_tap",
        xy(194.89, 170.12),
        deck,
        "PAD PLUS TAP HOLD key (AUTO)",
        cap_text="TAP HOLD",
        label="AUTO",
        group_label="PAD PLUS",
        manual_ref="deck k",
    )
    P.put(
        "key_padplus_on",
        f"{s}.padplus_on",
        xy(194.89, 194.12),
        deck,
        "PAD PLUS ON key",
        cap_text="ON",
        group_label="PAD PLUS",
        manual_ref="deck j",
    )
    P.put(
        "key_autoloop",
        f"{s}.auto_loop",
        at(T, "F775"),
        deck,
        "AUTO LOOP key",
        cap_text="AUTO LOOP",
        sublabel="LOOP ACTIVE",
        manual_ref="deck i",
    )
    P.put(
        "key_loop",
        f"{s}.loop_half",
        at(T, "F796"),
        deck,
        "Loop 1/2X key",
        cap_text="-",
        label="1/2X",
        sublabel="IN",
        manual_ref="deck g",
    )
    P.put(
        "key_loop",
        f"{s}.loop_double",
        at(T, "F799"),
        deck,
        "Loop 2X key",
        cap_text="-",
        label="2X",
        sublabel="OUT",
        manual_ref="deck h",
    )
    P.put("beat_lens", f"{s}.beat_window", at(T, "F821"), deck, "Beat indicator", manual_ref="deck f")
    P.put(
        "key_param",
        f"{s}.param_left",
        at(T, "F707"),
        deck,
        "PARAMETER key left",
        cap_text="◀",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        manual_ref="deck e",
    )
    P.put(
        "key_param",
        f"{s}.param_right",
        at(T, "F710"),
        deck,
        "PARAMETER key right",
        cap_text="▶",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        manual_ref="deck e",
    )
    for i, (cx, cy, w, d, r, name) in enumerate(
        (
            (26.88, 23.0, T["F401"].w, T["F401"].h, T["F401"].r, "assign"),
            (191.09, 239.22, T["F797"].w, T["F797"].h, T["F797"].r, "loop"),
            (191.09, 281.03, T["F708"].w, T["F708"].h, T["F708"].r, "param"),
        )
    ):
        pass

# ---- mixer ---------------------------------------------------------------------------------------------------------------
P.place(
    "browse_ring",
    "browse_ring",
    drw(276.80, "M9b", "axis of the browse knob", 0.15),
    drw(18.30, "M9b", "axis of the browse knob", 0.15),
    H - BR,
    parent="case_frame",
)
P.put("browse_knob", "mixer.browse", B["F5"], "browser", "Browse knob, turn and push", manual_ref="browser 2")
P.put("key_back", "mixer.back", B["F222"], "browser", "BACK key", label="BACK", sublabel="VIEW", manual_ref="browser 3")
P.put(
    "key_back",
    "mixer.load_prepare",
    B["F236"],
    "browser",
    "LOAD PREPARE key",
    label="LOAD PREPARE",
    sublabel="AREA",
    manual_ref="browser 4",
)
P.put("knob_level", "mixer.master_level", X["F1377"], "mixer", "MASTER LEVEL knob", label="MASTER LEVEL", manual_ref="mixer a")
P.put(
    "knob_level", "mixer.headphones_mix", X["F1254"], "mixer", "HEADPHONES MIX knob", label="HEADPHONES MIX", manual_ref="mixer b"
)
P.put(
    "knob_sampler",
    "mixer.sampler_volume",
    X["F1661"],
    "mixer",
    "SAMPLER VOLUME knob",
    label="SAMPLER VOLUME",
    manual_ref="mixer c",
)
for ch, load, trim, eq, filt, cue, cap, x, sub in (
    (1, B["F58"], X["F756"], ("F616", "F685", "F545"), X["F3"], X["F359"], X["F407"], 235.80, "BPM"),
    (2, B["F140"], X["F1095"], ("F955", "F1024", "F884"), X["F4"], X["F21"], X["F472"], 317.81, "ARTIST"),
):
    c = f"mixer channel {ch}"
    P.put(
        "key_load",
        f"mixer.load_{ch}",
        load,
        "browser",
        f"LOAD key, deck {ch}",
        cap_text="LOAD",
        label="INST. DOUBLES",
        sublabel=sub,
        manual_ref="browser 1",
    )
    P.put("knob_trim", f"ch{ch}.trim", trim, c, "TRIM knob", label="TRIM", manual_ref="mixer 1")
    for id, lab in zip(eq, ("HI", "MID", "LOW")):
        P.put("knob", f"ch{ch}.{lab.lower()}", X[id], c, f"{lab} knob", label=lab, manual_ref="mixer 2")
    P.put("knob_filter", f"ch{ch}.filter", filt, c, "FILTER knob", label="FILTER", manual_ref="mixer 3")
    P.put("key_cue_phones", f"ch{ch}.cue", cue, c, "Headphones CUE key", cap_text="CUE", sublabel="TAP", manual_ref="mixer 4")
    P.put(
        "fader_cap",
        f"ch{ch}.fader",
        (
            cap.x,
            photo(
                220.1, "TOP", "where the caps stand in the maker photo; the drawing shows them at the lower end, y 242.57", 0.4
            ),
        ),
        c,
        f"Channel {ch} fader",
        sublabel="CH FADER START",
        travel_mm=45.0,
        manual_ref="mixer 5",
        slot=dict(
            x=mix(x, "middle of the slot"),
            y0=mix(194.07, "upper end of the slot", 0.15),
            y1=mix(246.2, "lower end of the slot", 0.3),
            w=mix(3.0, "slot", 0.1),
        ),
        scale=dict(
            ticks=11,
            major_every=10,
            x0=round(x - 12.9, 2),
            x1=round(x + 12.9, 2),
            y0=197.57,
            y1=242.57,
            line_mm=0.5,
            major_line_mm=1.0,
        ),
    )
    P.place(
        "strip_channel",
        f"ch{ch}.strip",
        mix(x, "middle of the slot"),
        mix(220.1, "middle of the slot", 0.3),
        H - PT - 0.5,
        parent="case_frame",
    )
    P.place(
        "fader_stem",
        f"ch{ch}.stem",
        mix(x, "middle of the slot"),
        photo(220.1, "TOP", "as the cap", 0.4),
        H - 0.4,
        parent=f"ch{ch}.fader",
    )
q = X["F69"]
P.put(
    "meter_lens",
    "mixer.level_window",
    q,
    "mixer",
    "Level meter window",
    label="LEVEL",
    manual_ref="mixer 7",
    leds=dict(
        count=6,
        columns=[round(float(X["F6"].x), 2), round(float(X["F5"].x), 2)],
        pitch=7.602,
        y0=round(float(X["F5"].y), 2),
        w=2.33,
        d=5.0,
        colors=["#ff463e", "#f2a030", "#a5c62c", "#a5c62c", "#a5c62c", "#a5c62c"],
        shape="rect",
    ),
)
P.put(
    "level_switch",
    "mixer.level_switch",
    (photo(274.6, "TOP", "the lever stands at CH 1/2 on the maker photos; the drawing shows it at x 278.80", 0.3), X["F72"].y),
    "mixer",
    "Level meter switch",
    label="CH 1/2",
    sublabel="MASTER",
    manual_ref="mixer 6",
)
P.put(
    "led_bar", "mixer.xfader_reverse_light", X["F333"], "mixer", "CROSS F. REV. light", label="CROSS F.REV.", manual_ref="mixer 8"
)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (photo(276.8, "TOP", "middle of the cap, middle of the slot", 0.4), X["F35"].y),
    "mixer",
    "Crossfader",
    travel_mm=43.0,
    type="crossfader",
    manual_ref="mixer 9",
    slot=dict(
        y=mix(280.53, "middle of the slot"),
        x0=mix(250.6, "left end of the slot", 0.3),
        x1=mix(302.8, "right end of the slot", 0.3),
        w=mix(3.0, "slot", 0.1),
    ),
)
P.place(
    "strip_cross",
    "mixer.strip_cross",
    mix(276.7, "middle of the slot", 0.3),
    mix(280.53, "middle of the slot"),
    H - PT - 0.5,
    parent="case_frame",
)
P.place(
    "fader_stem",
    "mixer.stem_cross",
    photo(276.8, "TOP", "as the cap", 0.4),
    mix(280.53, "middle of the slot"),
    H - 0.4,
    rot=90,
    parent="mixer.crossfader",
)

# ---- front and rear wall -------------------------------------------------------------------------------------------------
front, rear = dict(face="front", face_y=FY), dict(face="rear", face_y=RY)
P.put(
    "jack_635",
    "front.headphones_635",
    F["F1093"],
    "front",
    "HEADPHONES jack 6.35 mm",
    label="HEADPHONES",
    manual_ref="front 1",
    **front,
)
P.put(
    "jack_35",
    "front.headphones_35",
    F["F1096"],
    "front",
    "HEADPHONES jack 3.5 mm",
    label="HEADPHONES",
    manual_ref="front 1",
    **front,
)
for id, sh, name, lab, m in (
    ("front.headphones_level", F["F1106"], "HEADPHONES LEVEL knob", "LEVEL", "front 2"),
    ("front.crossfader_curve", F["F1219"], "CROSS FADER CURVE knob", "CURVE", "front 4"),
    ("front.mic_level", F["F1333"], "MIC LEVEL knob", "LEVEL", "front 5"),
):
    P.put("knob_level", id, sh, "front", name, label=lab, manual_ref=m, face="front", face_y=D - HF)
    P.place(
        "wall_well",
        id + ".well",
        sh.x,
        FY - 1.0,
        sh.y,
        face="front",
        parent="case_frame",
        note="y is the foot of the lip, 1 mm inside the sunk field",
    )
P.put(
    "reverse_switch",
    "front.crossfader_reverse",
    F["F1307"],
    "front",
    "CROSS FADER REVERSE switch",
    label="REVERSE",
    manual_ref="front 3",
    **front,
)
P.put("jack_635", "front.mic", F["F1099"], "front", "MIC jack", label="MIC", manual_ref="front 6", **front)
P.put("kensington_slot", "rear.kensington", R["F1364"], "rear", "Security slot", manual_ref="rear 9", **rear)
P.put("power_switch", "rear.power", R["F1338"], "rear", "Power switch", label="ON", sublabel="OFF", manual_ref="rear 8", **rear)
P.put("usb_b", "rear.usb", (R["F1352"].x, R["F1352"].y), "rear", "USB socket", label="USB", manual_ref="rear 7", **rear)
for id, sh, lab in (("rear.master1_l", R["F1286"], "L"), ("rear.master1_r", R["F1274"], "R")):
    P.put(
        "jack_trs",
        id,
        (sh.x, sh.y),
        "rear",
        f"MASTER OUT 1 jack {lab}",
        label=lab,
        group_label="MASTER OUT1",
        manual_ref="rear 6",
        **rear,
    )
for id, part, sh, lab, grp, m in (
    ("rear.master2_l", "rca_white", R["F1194"], "L", "BOOTH OUT/ MASTER OUT2", "rear 5"),
    ("rear.master2_r", "rca_red", R["F1184"], "R", "BOOTH OUT/ MASTER OUT2", "rear 5"),
    ("rear.aux_l", "rca_white", R["F1166"], "L", "AUX IN", "rear 2"),
    ("rear.aux_r", "rca_red", R["F1156"], "R", "AUX IN", "rear 2"),
):
    P.put(
        part,
        id,
        (sh.x, sh.y),
        "rear",
        f'{"AUX IN" if "aux" in id else "BOOTH OUT / MASTER OUT 2"} socket {lab}',
        label=lab,
        group_label=grp,
        manual_ref=m,
        **rear,
    )
for id, sh in (("rear.plate_master2", R["F1200"]), ("rear.plate_aux", R["F1172"])):
    P.place(
        "rca_plate",
        id,
        sh.x,
        S0,
        sh.y,
        face="rear",
        parent="case_frame",
        note="y is the sunk field of the wall; the sheet lies 5 mm behind it",
    )
P.put(
    "power_switch",
    "rear.booth_master",
    R["F1219"],
    "rear",
    "BOOTH / MASTER switch",
    label="BOOTH",
    sublabel="MASTER",
    manual_ref="rear 4",
    **rear,
)
for id, sh, name, lab, m in (
    ("rear.booth_level", R["F1068"], "BOOTH LEVEL knob", "BOOTH LEVEL", "rear 3"),
    ("rear.aux_level", R["F984"], "AUX IN LEVEL knob", "LEVEL", "rear 1"),
):
    P.put("knob_level", id, sh, "rear", name, label=lab, manual_ref=m, face="rear", face_y=HR)
    P.place(
        "wall_well",
        id + ".well",
        sh.x,
        RY + 1.0,
        sh.y,
        face="rear",
        parent="case_frame",
        note="y is the foot of the lip, 1 mm inside the sunk field",
    )

# ==== printing ============================================================================================================
INK = "#1d1d1f"


def At(rect, src):
    """a place read off a drawing or a picture, as a shape of the kit: the letter height is the height of the rectangle"""
    x0, y0, x1, y1 = (round(float(v), 2) for v in rect)
    q = P.src[src.split("+")[0]]
    return Shape(
        dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=round(y1 - y0, 2)),
        src,
        q.get("tag", "drw"),
        q.get("tol", 0.15),
        "text",
    )


def word(D_, text, x0, y0, x1, y1, dx=0.0, face="top", m=0.15, color=WHITE, skip=(), **kw):
    """a printed word: the rectangle is read again round its letters in the drawing, then moved to the right deck"""
    q = D_.box(x0 - m, y0 - m, x1 + m, y1 + m, skip=skip)
    r = [round(float(v), 2) for v in q.rect]
    P.text(text, At([round(r[0] + dx, 2), r[1], round(r[2] + dx, 2), r[3]], q.src), face=face, color=color, **kw)


def label(D_, id, text, dx=0.0, face="top", inner=None, src=None, **kw):
    """light grey field with thin dark letters"""
    q = D_[id]
    r = [round(float(v), 2) for v in q.rect]
    m = 0.22
    j = inner or [r[0] + m, r[1] + m, r[2] - m, r[3] - m]
    P.print(
        "printed_box", [round(r[0] + dx, 2), r[1], round(r[2] + dx, 2), r[3]], src or q.src, face=face, color=LAB, corner_r=0.15
    )
    for t, box in (text if isinstance(text, list) else [(text, j)]):
        z = D_.box(*box, skip=(id,))
        v = [round(float(a), 2) for a in z.rect]
        P.text(t, At([round(v[0] + dx, 2), v[1], round(v[2] + dx, 2), v[3]], z.src), face=face, color=INK, weight="thin", **kw)


def stroke(x0, y0, x1, y1, src="M9d", dx=0.0, color=WHITE, face="top", **kw):
    P.print(
        "printed_line",
        [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1],
        src,
        face=face,
        color=color,
        line_mm=round(min(x1 - x0, y1 - y0), 2),
        **kw,
    )


def way(points, wide, src="M9d", dx=0.0, color=WHITE, face="top", **kw):
    pts = [[round(x + dx, 2), round(y, 2)] for x, y in points]
    X_, Y_ = [p[0] for p in pts], [p[1] for p in pts]
    P.print("printed_line", [min(X_), min(Y_), max(X_), max(Y_)], src, face=face, color=color, points=pts, line_mm=wide, **kw)


def bend(pts, r, n=5):
    """polyline with its corners rounded by radius r"""
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        u, v = [(a[i] - b[i]) / math.dist(a, b) for i in (0, 1)], [(c[i] - b[i]) / math.dist(c, b) for i in (0, 1)]
        half_ = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        t = r / math.tan(half_)
        p, q = [b[i] + u[i] * t for i in (0, 1)], [b[i] + v[i] * t for i in (0, 1)]
        out += [
            [round((1 - k) ** 2 * p[i] + 2 * k * (1 - k) * b[i] + k * k * q[i], 2) for i in (0, 1)]
            for k in [j / n for j in range(n + 1)]
        ]
    return out + [pts[-1]]


def ticks(
    cx,
    cy,
    r,
    angles,
    dashes=(8.1, 10.55),
    dot=1.0,
    face="top",
    src="M9d+M11",
    color=WHITE,
    dash_color=None,
    zero=None,
    da=150,
    dw=0.5,
):
    """round dots on a circle and the two dashes at the ends of the scale; zero: a dash (r0, r1) in the place of the first dot"""
    box = [round(cx - r - 1, 2), round(cy - r - 1, 2), round(cx + r + 1, 2), round(cy + r + 1, 2)]
    end = dict(angles_deg=[-da, da], r0=dashes[0], r1=dashes[1], w=dw)
    P.print(
        "printed_dots",
        box,
        src,
        face=face,
        color=color,
        centre=[round(cx, 2), round(cy, 2)],
        r_mm=r,
        dot_mm=dot,
        angles_deg=list(angles),
        **({} if dash_color else dict(end_dashes=end)),
    )
    if dash_color:
        P.print(
            "printed_dots",
            box,
            src,
            face=face,
            color=dash_color,
            centre=[round(cx, 2), round(cy, 2)],
            r_mm=r,
            dot_mm=dot,
            angles_deg=[],
            end_dashes=end,
        )
    if zero:
        stroke(
            round(cx - dw / 2, 2),
            round(cy - zero[1], 2),
            round(cx + dw / 2, 2),
            round(cy - zero[0], 2),
            src,
            color=color,
            face=face,
        )


NINE = [0, 30, 60, 90, 120, -30, -60, -90, -120]

for dx, n in ((0.0, 1), (float(DX), 2)):
    top_, SK = lambda *a, **k: word(T, *a, dx=dx, **k), 0.02
    lit = dict(level=KTOP)
    # effects
    P.print(
        "printed_frame", [round(11.24 + dx, 2), 11.62, round(42.52 + dx, 2), 33.5], "M9d", color=WHITE, line_mm=0.65, corner_r=1.2
    )
    word(T, f"FX{n}", 17.92, 14.45, 22.99, 16.87, dx)
    word(T, "ASSIGN", 24.32, 14.45, 36.16, 16.87, dx)
    label(T, "F389", "3", dx)
    label(T, "F393", "4", dx)
    word(T, "1", 18.46, 21.60, 19.72, 24.55, dx, color=LETRED, **lit)
    word(T, "2", 33.46, 21.60, 35.49, 24.55, dx, color=LETRED, **lit)
    way([(13.72, 38.2), (34.5, 38.2), (37.72, 41.5), (34.5, 44.8), (13.72, 44.8), (13.72, 38.2)], 0.4, dx=dx, color=RED)
    word(T, f"FX{n}", 22.62, 39.78, 30.28, 43.26, dx)
    for (cx, cy), t, b in zip(
        ((63.08, 20.65), (93.08, 20.75), (123.09, 20.75), (153.10, 20.76)),
        (
            ("1", 62.30, 6.42, 63.33, 8.85),
            ("2", 92.25, 6.56, 93.91, 9.04),
            ("3", 122.23, 6.56, 123.95, 9.04),
            ("BEATS", 147.81, 6.48, 158.64, 9.09),
        ),
        ("F6", "F288", "F97", "F187"),
    ):
        ticks(cx + dx, cy, 9.8, NINE)
        word(T, *t, dx, m=0.25)
        stroke(cx - 0.25, 30.36, cx + 0.25, 36.68, dx=dx, color=LAB)
        label(T, b, "FX MODE" if b == "F187" else "FX SELECT", dx)
    for x0, x1 in ((60.68, 65.49), (90.68, 95.49), (120.68, 125.49)):
        word(T, "ON", x0, 40.18, x1, 42.92, dx, color=LETRED, **lit)
    word(T, "TAP", 149.95, 40.25, 156.32, 42.76, dx, color=LETRED, **lit)
    # tempo
    for y, a, b, wide in [(22.0 + 5.0008 * i, 184.90, 193.40, 1.0 if i in (0, 6, 12) else 0.5) for i in range(13)]:
        for x0, x1 in ((a, b), (196.40, 204.90)):
            stroke(x0, round(y - wide / 2, 2), x1, round(y + wide / 2, 2), dx=dx, round_ends=True)
    word(T, "TEMPO", 188.79, 14.40, 200.90, 17.02, dx)
    word(T, "0", 181.59, 50.74, 183.28, 53.27, dx)
    word(T, "+", 179.90, 80.76, 182.39, 83.26, dx)
    stroke(179.9, 21.75, 182.39, 22.25, dx=dx)
    word(T, "SLIP", 161.09, 53.39, 168.38, 56.00, dx)
    # key lock
    word(T, "KEY", 183.03, 94.84, 189.82, 97.30, dx)
    word(T, "LOCK", 181.97, 98.28, 191.17, 100.88, dx)
    word(T, "/", 192.60, 95.77, 194.72, 99.95, dx)
    word(T, "TEMPO", 196.36, 94.84, 208.34, 97.30, dx, m=0.25)
    word(T, "RESET", 197.08, 98.28, 207.79, 100.88, dx, m=0.25)
    stroke(200.69, 92.69, 203.69, 93.39, dx=dx)
    stroke(185.96, 92.69, 186.66, 93.39, dx=dx)
    stroke(192.51, 105.31, 197.52, 106.31, dx=dx, color=LETRED, level=KTOP, note="clear dash on the key")
    q = T["F846"].rect
    mid = (float(q[1]) + float(q[3])) / 2
    label(
        T,
        "F846",
        [
            ("TEMPO", [float(q[0]) + 0.2, float(q[1]) + 0.2, float(q[2]) - 0.2, mid + 0.15]),
            ("RANGE", [float(q[0]) + 0.2, mid - 0.15, float(q[2]) - 0.2, float(q[3]) - 0.2]),
        ],
        dx,
    )
    # outer edge
    word(T, "JOG", 12.99, 70.56, 19.88, 73.18, dx)
    word(T, "MODE", 21.30, 70.56, 31.36, 73.18, dx)
    word(T, "VINYL", 17.51, 79.57, 27.55, 82.16, dx, color=LETRED, level=float(VH))
    P.print(
        "printed_frame",
        [round(11.48 + dx, 2), 108.41, round(28.68 + dx, 2), 154.61],
        "M9d",
        color=WHITE,
        line_mm=0.4,
        corner_r=3.4,
    )
    word(T, "DECK", 15.97, 130.31, 24.42, 132.72, dx, m=0.25)
    for k, c, b in (
        ((1, "#ff5a4a", (18.99, 117.54, 20.63, 121.44)), (3, "#e2b20e", (18.69, 141.53, 21.44, 145.57)))
        if n == 1
        else ((2, "#ff5a4a", (355.95, 117.4, 358.75, 121.45)), (4, "#e2b20e", (355.6, 141.5, 358.65, 145.6)))
    ):
        P.text(str(k), At(list(b), "M9d" if n == 1 else "TOP"), color=c, level=KTOP)
    word(T, "SHIFT", 17.99, 180.92, 26.76, 183.31, dx, color=INK, level=float(VH))
    word(T, "SYNC", 19.47, 209.29, 28.81, 211.91, dx, color="#151517", level=KTOP)
    label(T, "F505", "SYNC OFF", dx)
    word(T, "CUE", 20.01, 241.28, 27.80, 244.19, dx, color="#151517", level=KTOP)
    P.print(
        "printed_box",
        [round(21.49 + dx, 2), 246.75, round(26.93 + dx, 2), 249.47],
        "M9d",
        color="#1d1d1f",
        corner_r=0.2,
        level=KTOP,
    )
    stroke(22.87, 247.21, 23.22, 249.02, dx=dx, color="#dfe0e3", level=KTOP)
    P.text(
        "◀",
        At([round(23.3 + dx, 2), 247.21, round(25.56 + dx, 2), 249.02], "M9d"),
        color="#dfe0e3",
        level=KTOP,
        note="triangle pointing to the bar: back to the cue point",
    )
    P.text("▶", At([round(19.20 + dx, 2), 277.97, round(22.85 + dx, 2), 280.90], "M9d"), color="#151517", level=KTOP)
    way([(23.4, 280.83), (24.82, 278.04)], 0.3, dx=dx, color="#151517", level=KTOP, note="slash")
    for x0, x1 in ((25.90, 27.05), (27.68, 28.83)):
        stroke(x0, 277.97, x1, 280.90, dx=dx, color="#151517", level=KTOP)
    for y in (242.83, 279.44):
        P.print(
            "printed_arc",
            [round(24.08 - 15.35 + dx, 2), round(y - 15.35, 2), round(24.08 + 15.35 + dx, 2), round(y + 15.35, 2)],
            "TOP+M9d",
            color=WHITE,
            centre=[round(24.08 + dx, 2), y],
            r_outer=15.35,
            arcs=[dict(a0=0, a1=360, w0=0.5, w1=0.5)],
            note="full ring, 0.5 mm wide",
        )
    word(T, "PLAY/PAUSE", 8.74, 260.56, 28.59, 263.17, dx, m=0.25)
    label(T, "F496", "STUTTER", dx)
    # pads
    for t in (
        ("HOT CUE ROLL", 50.80, 74.99),
        ("TRANS", 87.83, 98.19),
        ("COMBO FX", 114.28, 131.64),
        ("SAMPLER ROLL", 140.42, 165.83),
    ):
        word(T, t[0], t[1], 210.58, t[2], 213.17, dx, m=0.2)
    for x0, x1 in ((76.08, 86.75), (99.81, 112.89), (132.73, 139.38)):
        stroke(x0, 211.67, x1, 212.07, dx=dx, color=RED)
    for t, x0, x1 in (
        ("HOT CUE", 55.66, 70.58),
        ("ROLL", 89.19, 97.98),
        ("SLICER", 116.90, 129.09),
        ("· SAMPLER", 145.54, 161.92),
    ):
        word(T, t, x0, 217.20, x1, 219.85, dx, color=LETBLUE, **lit)
    for id, t in (("F582", "1"), ("F580", "2"), ("F584", "3"), ("F586", "4")):
        label(T, id, t, dx)
    word(T, "-VELOCITY", 144.64, 228.07, 161.34, 230.16, dx, m=0.25)
    # pad plus: red outline round the window and its lead line from SAMPLER ROLL
    q = [186.0, 158.73, 203.78, 205.51]
    way(
        bend([(194.89, q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3]), (q[0], q[1]), (194.89, q[1])], 4.9),
        0.4,
        dx=dx,
        color=RED,
        note="red line round the PAD PLUS window",
    )
    way([(166.18, 211.87), (175.0, 211.87), (186.7, 203.7)], 0.4, dx=dx, color=RED)
    word(T, "-AUTO", 189.04, 160.72, 200.08, 163.02, dx, m=0.25, level=SK)
    word(T, "PAD", 192.19, 179.38, 198.10, 181.64, dx, m=0.25, level=SK)
    word(T, "PLUS", 191.00, 182.46, 198.82, 184.91, dx, m=0.25, level=SK)
    word(T, "TAP", 191.99, 167.35, 198.03, 169.79, dx, color="#e2202c", **lit)
    P.print(
        "printed_box",
        [round(191.56 + dx, 2), 170.64, round(198.29 + dx, 2), 172.60],
        "M9d",
        color="#e2202c",
        corner_r=0.15,
        **lit,
    )
    word(T, "HOLD", 192.15, 170.82, 197.79, 172.4, dx, m=0.03, color="#2a0000", **lit)
    word(T, "ON", 192.27, 192.79, 197.31, 195.48, dx, color="#ffffff", **lit)
    # loop
    word(T, "AUTO LOOP", 180.98, 217.20, 201.21, 219.85, dx, color="#d03a30", **lit)
    label(T, "F759", "LOOP ACTIVE", dx)
    word(T, "1/2X", 179.84, 231.58, 187.15, 234.19, dx, m=0.25)
    word(T, "2X", 196.57, 231.58, 200.82, 234.19, dx, m=0.25)
    label(T, "F756", "IN", dx)
    label(T, "F751", "OUT", dx)
    for i in ("F808", "F807"):
        q = [float(v) for v in T[i].rect]
        stroke(*q, dx=dx, color="#d8323c", level=KTOP, note="clear dash on the key")
    way(bend([(178.49, 218.52), (175.89, 218.52), (175.89, 245.83), (178.49, 245.83)], 0.9), 0.4, dx=dx, color=RED)
    way(bend([(203.69, 218.52), (206.3, 218.52), (206.3, 245.83), (203.69, 245.83)], 0.9), 0.4, dx=dx, color=RED)
    stroke(188.79, 245.62, 193.40, 246.03, dx=dx, color=RED)
    for t, b in (
        ("1/", (180.64, 256.36, 183.51, 259.43)),
        ("1", (187.43, 256.36, 188.71, 259.43)),
        ("2", (193.10, 256.36, 195.16, 259.43)),
        ("4", (198.93, 256.36, 201.07, 259.43)),
        ("8", (181.02, 262.33, 183.14, 265.49)),
        ("16", (186.52, 262.33, 189.66, 265.49)),
        ("32", (192.32, 262.33, 195.88, 265.49)),
    ):
        word(T, t, *b, dx, m=0.2, color="#ff3a2c", level=0.05)
    P.print(
        "printed_box",
        [round(198.33 + dx, 2), 262.15, round(201.83 + dx, 2), 265.65],
        "M9d",
        color="#ff3a2c",
        corner_r=0.2,
        level=0.05,
    )
    way([(199.0, 263.9), (201.16, 263.9)], 0.4, dx=dx, color="#0a0a09", level=0.05)
    way([(200.08, 262.82), (200.08, 264.98)], 0.4, dx=dx, color="#0a0a09", level=0.05)
    word(T, "PARAMETER1", 179.80, 273.45, 202.19, 275.93, dx, m=0.25)
    label(T, "F728", "PARAMETER2", dx)
    stroke(167.99, 280.78, 176.49, 281.28, dx=dx)
    for i, t in (("F745", "◀"), ("F744", "▶")):
        q = T[i]
        P.text(
            t,
            At([round(float(q.x0) + dx, 2), round(float(q.y0), 2), round(float(q.x1) + dx, 2), round(float(q.y1), 2)], "M9d"),
            color="#d8323c",
            level=KTOP,
        )
    # round the jog
    C = (108.08, 131.52)
    J = lambda r, a: (C[0] + r * math.sin(math.radians(a)), C[1] - r * math.cos(math.radians(a)))
    arc = lambda r, a0, a1, n=12: [J(r, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    for a0, a1, heads in (
        (309.4, 331.2, ((309.4, 305.77), (331.2, 334.80))),
        (214.44, 225.01, ((214.44, 210.71),)),
        (134.98, 145.56, ((145.56, 149.28),)),
    ):
        way(arc(76.76, a0, a1), 0.5, dx=dx)
        for foot_, tip in heads:
            way(
                [J(76.05, foot_), J(77.85, foot_), J(76.3, tip), J(76.05, foot_)],
                0.15,
                dx=dx,
                note="outline of the solid arrow head",
            )
            way([J(76.9, foot_), J(76.5, foot_ + (tip - foot_) * 0.45)], 1.3, dx=dx)
            way([J(76.6, foot_ + (tip - foot_) * 0.3), J(76.4, foot_ + (tip - foot_) * 0.75)], 0.55, dx=dx)
    way(arc(78.56, 312.9, 327.6), 3.12, dx=dx, color=LAB, note="curved field r 77.0 to 80.12, outer corners round, radius 1")
    P.print(
        "printed_arc_text",
        [
            round(min(p[0] for p in arc(80.1, 312.9, 327.6)) + dx, 2),
            round(min(p[1] for p in arc(80.1, 312.9, 327.6)), 2),
            round(max(p[0] for p in arc(77, 312.9, 327.6)) + dx, 2),
            round(max(p[1] for p in arc(77, 312.9, 327.6)), 2),
        ],
        "M9d+TOP",
        text="- SKIP +",
        color=INK,
        centre=[round(C[0] + dx, 2), C[1]],
        r_mm=77.65,
        from_deg=314.6,
        to_deg=325.9,
        size_mm=1.85,
        weight="thin",
    )
    stroke(55.32, 193.41, 57.26, 193.79, dx=dx)
    word(T, "REV", 53.09, 195.80, 59.38, 198.19, dx, m=0.25)
    word(T, "+", 158.52, 192.53, 160.50, 194.53, dx, m=0.25)
    word(T, "FWD", 156.21, 195.77, 163.42, 198.17, dx, m=0.25)
# only on the left deck
P.brand([10.42, 51.09, 43.67, 59.01], "M9d", "software partner logo, left deck only")
word(T, "OFF", 67.13, 3.9, 73.46, 6.75, m=0.3)
word(T, "ON", 82.75, 3.9, 87.36, 6.75, m=0.3)
way([(74.76, 6.4), (77.2, 6.4), (77.2, 3.0)], 0.5)
way([(79.05, 3.0), (79.05, 6.4), (81.46, 6.4)], 0.5)

# ---- mixer printing ------------------------------------------------------------------------------------------------------
for x in (214.9, 338.5):
    stroke(round(x - 0.5, 2), 6.6, round(x + 0.5, 2), 293.2, "M11", color="#b7bdc5")
for x in (255.3, 298.3):
    stroke(round(x - 0.35, 2), 6.80, round(x + 0.35, 2), 161.57, "M11", color="#b7bdc5")
for dx, sub, box in ((0.0, "BPM", "F50"), (82.01, "ARTIST", "F138")):
    grey = "#c9cbd0"
    word(B, "LOAD", 231.43, 14.96, 240.52, 17.60, dx, color=LETRED, level=KTOP)
    word(B, "INST. DOUBLES", 229.6, 9.26, 247.50, 11.35, dx, m=0.25, color=grey)
    P.print(
        "printed_dots",
        [round(227.01 + dx, 2), 9.9, round(229.4 + dx, 2), 10.7],
        "M9b",
        color=grey,
        points=[[round(227.36 + dx, 2), 10.29], [round(228.86 + dx, 2), 10.29]],
        dot_mm=0.7,
    )
    label(B, box, sub)
    word(X, "TRIM", 231.67, 27.05, 239.94, 29.53, dx, m=0.25)
    ticks(235.80 + dx, 40.0, 8.78, NINE, (6.9, 9.0), 0.95, src="M11")
    for t, x0, x1, y, yk in (
        ("HI", 234.33, 237.27, 52.62, 66.81),
        ("MID", 232.75, 238.84, 80.31, 94.61),
        ("LOW", 232.02, 239.54, 108.36, 122.41),
    ):
        word(X, t, x0, y, x1, y + 2.6, dx, m=0.2)
        ticks(235.80 + dx, yk, 9.8, NINE[1:], (7.9, 10.0), 1.0, src="M11", zero=(7.9, 10.43))
    for y0, y1, a, b in (
        (48.28, 50.28, (226.02, 230.67), (240.93, 246.98)),
        (76.36, 78.36, (225.26, 229.91), (241.67, 247.73)),
        (104.16, 106.16, (225.26, 229.91), (241.67, 247.73)),
        (131.96, 133.97, (225.26, 229.91), (241.67, 247.73)),
    ):
        word(X, "MIN", a[0], y0, a[1], y1, dx, m=0.25)
        word(X, "MAX", b[0], y0, b[1], y1, dx, m=0.25)
    word(X, "FILTER", 230.45, 136.33, 241.79, 138.82, dx, m=0.25)
    word(X, "LPF", 224.09, 159.64, 228.89, 161.63, dx, m=0.25)
    word(X, "HPF", 242.32, 159.64, 247.54, 161.63, dx, m=0.25)
    for sg in (-1, 1):
        for i in range(8):
            a0, a1 = 2.5 + 18.3 * i, 2.5 + 18.3 * (i + 1)
            wd = lambda a: 0.55 + (1.55 - 0.55) * (a - 2.5) / 146.5
            P.print(
                "printed_arc",
                [round(235.8 + dx - 10.4, 2), 139.5, round(235.8 + dx + 10.4, 2), 160.4],
                "M11",
                color=RED,
                centre=[round(235.8 + dx, 2), 149.96],
                r_inner=round(8.45 + 0.35 * (1 - i / 7), 2),
                arcs=[
                    dict(
                        a0=round(min(sg * a0, sg * a1), 2),
                        a1=round(max(sg * a0, sg * a1), 2),
                        w0=round(wd(a0 if sg > 0 else a1), 2),
                        w1=round(wd(a1 if sg > 0 else a0), 2),
                    )
                ],
                **(
                    {}
                    if i or sg < 0
                    else dict(
                        note="FILTER scale: a red band on each side, 0.6 mm wide at the top (2.5 degrees), 1.5 mm at the end (148 to 150 degrees); given here in eight steps for each side"
                    )
                ),
            )
    word(X, "CUE", 232.30, 171.09, 239.28, 173.74, dx, color=LETRED, level=KTOP)
    label(X, "F494" if not dx else "F25", "TAP")
    word(X, "1" if not dx else "2", 234.0 + dx, 184.3, 237.8 + dx, 189.0, m=0.0) if False else None
    for y, wide in [(197.57 + 4.5 * i, 1.0 if i in (0, 10) else 0.5) for i in range(11)]:
        for x0, x1 in ((222.90, 234.30), (237.30, 248.70)):
            stroke(x0, round(y - wide / 2, 2), x1, round(y + wide / 2, 2), "M11", dx=dx, round_ends=True)
    label(X, "F378" if not dx else "F443", "CH FADER START")
for i in ("F492", "F493", "F23", "F24"):
    stroke(*[round(float(v), 2) for v in X[i].rect], "M11")
for i, t in (("F491", "1"), ("F19", "2")):
    q = X[i]
    P.text(t, At([round(float(v), 2) for v in q.rect], "M11"), color=WHITE)
word(X, "BACK", 262.15, 35.32, 271.53, 37.93, m=0.25)
word(X, "LOAD PREPARE", 275.76, 35.32, 295.60, 37.93, m=0.25)
label(X, "F1207", "VIEW")
label(X, "F1232", "AREA")
P.print("printed_box", [286.59, 28.24, 295.67, 33.34], "M9b", color=LAB, corner_r=0.15)
word(B, "PUSH", 289.40, 28.80, 294.74, 30.37, color=INK, weight="thin")
word(B, "PANEL", 287.26, 30.98, 295.14, 32.84, color=INK, weight="thin")
P.print(
    "printed_arc",
    [287.2, 28.8, 288.7, 30.4],
    "TOP",
    color=INK,
    centre=[287.97, 29.58],
    r_outer=0.78,
    arcs=[dict(a0=0, a1=360, w0=0.15, w1=0.15)],
    note="small ring: press the knob",
)
# the field of dots round MASTER LEVEL and HEADPHONES MIX: 1 mm grid, left out under letters and signs
FREE = [
    (264.2, 59.3, 290.2, 62.4),
    (261.4, 94.5, 292.6, 97.6),
    (266.9, 83.0, 272.3, 85.5),
    (282.5, 83.0, 284.3, 85.5),
    (265.0, 117.9, 271.1, 120.4),
    (279.8, 117.9, 291.4, 120.4),
]
GRID = [[round(259.8 + i, 2), round(56.5 + j, 2)] for j in range(71) for i in range(35)]
hit = lambda x, y: any(a - 0.3 < x < c + 0.3 and b - 0.3 < y < d + 0.3 for a, b, c, d in FREE) or any(
    math.hypot(x - 276.8, y - cy) < 7.6 for cy in (73.61, 108.51)
)
P.print(
    "printed_dots",
    [259.55, 56.25, 294.05, 126.75],
    "TOP",
    color="#c3c5c9",
    dot_mm=0.45,
    grid=dict(columns=35, rows=71, pitch_mm=1.0, first=[259.8, 56.5], left_out_under=[list(q) for q in FREE]),
    points=[q for q in GRID if not hit(*q)],
    note="fine grid of grey dots, 35 x 71, 1 mm apart; free under the letters",
)
word(X, "MASTER LEVEL", 264.42, 59.57, 289.99, 62.18, m=0.2)
ticks(276.8, 73.61, 9.8, [0, 30, -30, -60, -90, -120], (8.1, 10.5), src="M11")
P.print(
    "printed_arc",
    [285.0, 68.0, 287.7, 79.2],
    "M11",
    color=WHITE,
    centre=[276.8, 73.61],
    r_outer=10.1,
    arcs=[dict(a0=59.3, a1=121.3, w0=0.8, w1=0.8)],
    note="bracket: the upper range",
)
for a in (59.9, 90.0, 120.7):
    way(
        [
            (276.8 + 9.7 * math.sin(math.radians(a)), 73.61 - 9.7 * math.cos(math.radians(a))),
            (276.8 + 10.75 * math.sin(math.radians(a)), 73.61 - 10.75 * math.cos(math.radians(a))),
        ],
        0.45,
        "M11",
    )
word(X, "-∞", 267.10, 83.28, 272.10, 85.28, m=0.2)
word(X, "0", 282.73, 83.28, 284.08, 85.28, m=0.2)
word(X, "HEADPHONES MIX", 261.67, 94.72, 292.33, 97.33, m=0.2)
ticks(276.8, 108.51, 9.8, NINE[1:], (8.1, 10.5), src="M11", zero=(8.1, 10.55))
word(X, "CUE", 265.28, 118.11, 270.84, 120.20, m=0.2)
word(X, "MASTER", 279.99, 118.11, 291.18, 120.20, m=0.2)
word(X, "SAMPLER VOLUME", 260.76, 132.01, 292.60, 134.62, m=0.2)
ticks(276.8, 150.01, 9.8, NINE, (8.1, 10.5), src="M11+TOP", color="#e8404a", dash_color=WHITE)
word(X, "MIN", 266.27, 159.56, 270.92, 161.57, m=0.2)
word(X, "MAX", 282.68, 159.56, 288.73, 161.57, m=0.2)
P.brand([254.7, 166.2, 300.5, 172.8], "M11", "maker logo over the level window")
word(X, "LEVEL", 272.20, 179.32, 282.03, 181.72, m=0.1, level=SK)
word(X, "CH 1/2", 262.10, 185.54, 270.49, 187.79, m=0.1, level=SK)
word(X, "MASTER", 282.75, 185.54, 291.50, 187.79, m=0.1, level=SK)
word(X, "CROSS F.REV.", 267.16, 245.21, 286.3, 247.36, m=0.1, level=SK)
for x, wide in ((255.3, 1.0), (266.05, 0.5), (276.8, 1.0), (287.55, 0.5), (298.3, 1.0)):
    for y0, y1 in ((267.63, 279.03), (282.03, 293.43)):
        stroke(round(x - wide / 2, 2), y0, round(x + wide / 2, 2), y1, "M11", round_ends=True)
word(X, "PERFORMANCE", 220.53, 286.78, 246.79, 289.39, m=0.2, weight="thin")
word(X, "DJ CONTROLLER", 219.30, 290.90, 247.87, 293.52, m=0.2, weight="thin")
word(X, "DDJ-SR", 313.27, 289.40, 333.63, 293.47, m=0.25, weight="thin")

# ---- front printing (x, height above the desk) ---------------------------------------------------------------------------
fw = lambda *a, **k: word(F, *a, face="front", m=0.2, **k)
fw("HEADPHONES", 72.49, 33.63, 97.47, 36.21)
fw("CROSS", 162.96, 33.63, 174.78, 36.21)
fw("FADER", 176.14, 33.63, 187.28, 36.21)
fw("MIC", 457.48, 33.63, 463.68, 36.21)
fw("LEVEL", 89.20, 29.14, 98.31, 31.14)
fw("LEVEL", 454.90, 29.14, 464.01, 31.14)
fw("REVERSE", 149.46, 28.33, 163.17, 30.44)
fw("CURVE", 171.04, 28.33, 180.93, 30.44)
fw("OFF", 147.58, 8.66, 153.22, 10.83)
fw("ON", 159.93, 8.66, 163.97, 10.83)
for x in (95.63, 433.03):
    fw("-∞", x, 8.25, x + 5.0, 10.29)
for x in (116.17, 453.58):
    fw("0", x, 8.25, x + 1.36, 10.29)
for x in (108.10, 191.10, 445.50):
    ticks(x, 18.9, 10.78, NINE, (9.95, 11.2), 1.0, "front", "M8f")
for x0, x1, z in (
    (51.9, 69.8, 34.9),
    (100.2, 119.1, 34.9),
    (148.9, 160.8, 34.9),
    (189.8, 201.8, 34.9),
    (435.0, 454.8, 34.9),
    (466.4, 484.6, 34.9),
    (63.1, 74.2, 18.9),
):
    stroke(x0, z - 0.3, x1, z + 0.3, "FRONT", face="front", round_ends=True)
way(
    [
        (67.2, 22.3),
        (67.0, 23.4),
        (67.4, 24.7),
        (68.2, 25.5),
        (69.05, 25.75),
        (69.9, 25.5),
        (70.7, 24.7),
        (71.1, 23.4),
        (70.9, 22.3),
    ],
    0.5,
    "FRONT",
    face="front",
    note="headphones sign: bow",
)
way([(67.55, 21.2), (67.3, 22.4)], 1.1, "FRONT", face="front", note="headphones sign: left cup")
way([(70.55, 21.2), (70.8, 22.4)], 1.1, "FRONT", face="front", note="headphones sign: right cup")
for i, (x0, x1) in enumerate(((180.25, 183.65), (198.46, 201.88))):
    way(
        (
            [(x0 + 0.1, 8.36), (x0 + 0.1, 10.16), (x1 - 0.1, 10.16), (x1 - 0.1, 8.36), (x0 + 0.1, 8.36)]
            if False
            else ([(x0, 8.4), (x1, 8.4), (x1, 10.2)])
        ),
        0.3,
        "M8f",
        face="front",
        note="sign for the curve: soft" if i == 0 else "sign for the curve: steep",
    )
P.brand([226.2, 14.8, 328.7, 29.3], "FRONT", "large maker logo in the middle of the front wall", face="front")

# ---- rear printing (x as on the top, height above the desk) ---------------------------------------------------------------
rw = lambda *a, **k: word(R, *a, face="rear", m=0.2, **k)
BANDC = "#c4cad3"
for x0, x1, a, b in ((121.6, 184.35, 122.1, 184.1), (184.35, 311.1, 184.6, 310.6), (318.1, 403.3, 318.6, 402.8)):
    P.print("printed_box", [x0, 33.68, x1, 38.18], "M7r", face="rear", color=BANDC, corner_r=1.6)
    P.print(
        "printed_box",
        [x0 if x0 != 184.35 else a, 33.68, x1 if x1 != 184.35 else b, 35.8],
        "M7r",
        face="rear",
        color=BANDC,
        corner_r=0.1,
    )
for pts in (
    [(121.85, 34), (121.85, 8.68), (310.85, 8.68), (310.85, 34)],
    [(318.35, 34), (318.35, 8.68), (403.05, 8.68), (403.05, 34)],
    [(184.35, 34), (184.35, 8.68)],
):
    way(pts, 0.5, "M7r", face="rear", color=BANDC)
for t, x0, x1 in (("MASTER OUT1", 140.93, 165.13), ("BOOTH OUT/ MASTER OUT2", 225.47, 273.33), ("AUX IN", 354.93, 366.47)):
    rw(t, x0, 34.6, x1, 37.27, color=INK, weight="thin")
rw("LEVEL", 376.65, 30.78, 384.91, 32.89)
rw("LEVEL", 285.35, 30.78, 293.60, 32.89)
rw("BOOTH", 294.81, 30.78, 304.35, 32.89)
rw("BOOTH", 259.12, 23.69, 268.65, 25.80)
rw("MASTER", 242.25, 23.69, 253.58, 25.80)
P.print(
    "printed_dots",
    [254.8, 24.1, 257.8, 25.4],
    "M7r",
    face="rear",
    color=WHITE,
    points=[[255.4, 24.75], [257.2, 24.75]],
    dot_mm=1.1,
)
for t, x0, x1 in (
    ("L", 139.85, 141.21),
    ("R", 164.85, 166.53),
    ("L", 207.68, 209.03),
    ("R", 221.56, 223.23),
    ("L", 330.28, 331.63),
    ("R", 344.16, 345.83),
):
    rw(t, x0, 27.91, x1, 29.90)
P.text(
    "TRS", At([150.9, 27.75, 156.3, 29.7], "USB"), face="rear", color=WHITE, note="only on the photos, not in the manual drawing"
)
for x in (294.81, 380.80):
    ticks(x, 18.9, 10.78, NINE, (9.95, 11.2), 1.0, "rear", "M7r")
stroke(354.51, 18.73, 365.84, 19.13, "M7r", face="rear", round_ends=True)
rw("USB", 104.70, 31.07, 111.51, 33.68)
way([(110.3, 36.62), (105.8, 36.62)], 0.35, "M7r", face="rear", note="USB trident: shaft")
way([(109.2, 36.62), (108.2, 37.5), (107.2, 37.5)], 0.3, "M7r", face="rear", note="USB trident: upper arm")
way([(108.4, 36.62), (107.5, 35.75), (106.6, 35.75)], 0.3, "M7r", face="rear", note="USB trident: lower arm")
P.print(
    "printed_dots",
    [105.17, 35.4, 110.64, 37.84],
    "M7r",
    face="rear",
    color=WHITE,
    points=[[110.05, 36.62], [106.95, 37.5]],
    dot_mm=0.95,
)
way([(105.17, 36.62), (106.1, 36.62)], 0.8, "M7r", face="rear", note="USB trident: arrow head")
rw("OFF", 69.17, 9.34, 74.8, 11.48)
rw("ON", 81.35, 9.34, 85.26, 11.48)
P.print("printed_dots", [76.6, 9.8, 79.6, 11.0], "M7r", face="rear", color=WHITE, points=[[77.2, 10.4], [79.0, 10.4]], dot_mm=1.1)
P.brand([43.3, 27.3, 95.3, 34.9], "M7r", "maker logo", face="rear")
P.brand([450.4, 15.9, 516.5, 31.6], "M7r", "software partner logo", face="rear")

# ==== proof on pictures =====================================================================================================
P.flat_file(
    "TOP",
    "work/flat.json",
    note="maker photo from above, laid straight on the top face first; round knobs lean outward by perspective, so their edges do not count",
)
for key, name in (
    ("PRESS", "image"),
    ("SIDE", "side"),
    ("BPLAN", "bonedo"),
    ("SANGLE", "angle"),
    ("HERO", "hero"),
    ("ANGLE", "djangle"),
):
    P.camera_file(key, f"work/cam-{name}.json")

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
