"""Roland DJ-707M packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)
There is no vector drawing of this unit in the open. Every number comes from straight pictures laid flat to the published width (474 mm) and
from ten angled pictures with solved cameras. Place counts from the rear left corner of the 474 x 316 mm case outline."""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "roland-dj-707m"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/39335-DJ707MDJControllerOwnersManual.pdf"
P.source("TOP", "photo/djworx_roland-dj-707m-11.jpg", title="Maker picture, straight from above, 2000 px", tag="photo", tol=0.3)
P.source("REARF", "photo/djworx_roland-dj-707m-9.jpg", title="Maker picture, rear straight on, 2000 px", tag="photo", tol=0.3)
P.source("FRONTF", "photo/djworx_roland-dj-707m-8.jpg", title="Maker picture, front straight on, 2000 px", tag="photo", tol=0.3)
P.source("MIXC", "photo/djworx_roland-dj-707m-1.jpg", title="Maker close-up, mixer at an angle", tag="photo", tol=0.2)
P.source("DISPC", "photo/djworx_roland-dj-707m-2.jpg", title="Maker close-up, display and its keys", tag="photo", tol=0.2)
P.source("FCORN", "photo/djworx_roland-dj-707m-3.jpg", title="Maker close-up, front right corner", tag="photo", tol=0.2)
P.source(
    "RCORN",
    "photo/djworx_roland-dj-707m-4.jpg",
    title="Maker close-up, rear corner with MIC IN, INPUT and MASTER OUT",
    tag="photo",
    tol=0.2,
)
P.source("PADSC", "photo/djworx_roland-dj-707m-5.jpg", title="Maker close-up, pads and tempo slider", tag="photo", tol=0.2)
P.source(
    "USBC",
    "photo/djworx_roland-dj-707m-6.jpg",
    title="Maker close-up, rear corner with MIDI, USB, power and cord hook",
    tag="photo",
    tol=0.2,
)
P.source("MICC", "photo/djworx_roland-dj-707m-7.jpg", title="Maker close-up, microphone section", tag="photo", tol=0.2)
P.source("HERO", "photo/djworx_roland-dj-707m-10.jpg", title="Maker picture, three-quarter view", tag="photo", tol=0.3)
P.source(
    "HERO2",
    "photo/djworx_roland-dj-707m-12.jpg",
    title="Maker picture, three-quarter view from the other side",
    tag="photo",
    tol=0.3,
)
P.source("STEMS", "photo/roland_img_dj-707m_08.jpg", title="Maker picture, mixer without its knobs and caps")
P.source("XFADE", "photo/roland_img_dj-707m_14.jpg", title="Maker picture, crossfader and front switches")
P.source("KNOBC", "photo/roland_img_dj-707m_15.jpg", title="Maker picture, knobs close up")
P.source("BOARD", "photo/roland_img_dj-707m_10.jpg", title="Maker picture, circuit board")
P.source("SCREEN", "photo/pcdn_screen-with-bpm.jpg", title="Real photo, display in use")
P.source(
    "SERA",
    "photo/sera_roland-dj-707-top-down-flat-xl.jpg",
    title="Serato hardware page, straight from above",
    tag="photo",
    tol=0.4,
)
P.source("REALT", "photo/audiofanzine_roland-dj-707m-6535789.jpg", title="Real photo, unit from above")
P.source(
    "REALF",
    "photo/audiofanzine_roland-dj-707m-6531532.jpg",
    title="Real photo, front seen slightly from below",
    tag="photo",
    tol=0.4,
)
P.source("REALR", "photo/audiofanzine_roland-dj-707m-6531531.jpg", title="Real photo, rear")
for k, n, t in (
    ("M4", 4, "deck and display controls"),
    ("M6", 6, "mixer controls"),
    ("M7", 7, "effects and microphone controls"),
    ("M8", 8, "front and rear"),
):
    P.source(k, MAN, page=n, title=f"Owner's manual p.{n}: {t}")
P.source("SPEC", "page/roland_specifications.html", title="Maker specifications page", kind="page")
WT, WR, WF = (
    json.load(open(f"{P.raw}/work/words-{f}.json")) for f in ("top", "rear", "front")
)  # boxes round every printed word on the straight pictures

# ---- helpers ---------------------------------------------------------------------------------------------------------------
t = lambda v, how=None, tol=0.3: photo(v, "TOP", how, tol)


def at(x, y, tol=0.2, how="straight picture laid flat to 474 mm; ring or opening fitted, checked on solved close-ups"):
    return (photo(x, "TOP", how, tol), photo(y, "TOP", how, tol))


CW, RW = "read on the straight picture, corrected for the height with two solved close-ups", 237.0


def rz_(x, z):
    q = (x - 237) / 237
    return z - 0.03 + 0.62 * q * q


def RX(x, z, tol=0.3):
    return (photo(x, "REARF", CW, tol), photo(round(rz_(x, z), 2), "REARF", CW, tol))


def fx_(x):
    q = (x - 237) / 237
    return 237 + (x - 237) * 0.9966 + 0.11 + 1.01 * q**3


def fz_(x, z):
    q = (x - 237) / 237
    return z + 0.35 - 0.07 * q * q - 0.0064 * (50.95 - z)


def FX(x, z, tol=0.3):
    return (photo(round(fx_(x), 2), "FRONTF", CW, tol), photo(round(fz_(x, z), 2), "FRONTF", CW, tol))


KEYT = est(0.4, "usual tact switch under a short-stroke key", 0.3)

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(474, "SPEC"), photo(
    316.0,
    "TOP+HERO",
    "depth of the case itself; the published 331 mm counts the knobs in front and the ground terminal behind",
    0.3,
)
FOOT, H = photo(1.6, "REALF+FRONTF", "feet seen from the front", 0.3), photo(
    51.75, "RCORN+USBC+FCORN", "lower edge to top face 50.15 on solved close-ups (front 50.3, rear 50.0), on 1.6 mm feet", 0.4
)
DX = photo(316.1, "TOP", "both jogs and 30 keys agree", 0.1)
DXF = float(DX)
Wf, Df, Hf = 474.0, 316.0, 51.75
P.identity = dict(
    brand="Roland",
    model="DJ-707M",
    maker="Roland Corporation",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2019, "SPEC", "press pictures and reviews of 2019"),
    naming='Show as "in the style of a compact 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(0.6, "RCORN+USBC", "sharp vertical corners with a very small round", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(331, "SPEC", "with knobs and rear terminal"),
        height_mm=pub(73, "SPEC", "with knobs"),
        weight_kg=pub(3.5, "SPEC", "without the AC adaptor"),
    ),
    measured=dict(
        top_face_edge_to_edge_mm=photo(471.0, "TOP", "top face between its side edges", 0.3),
        side_cheek_lower_edge_mm=W,
        underside_width_mm=photo(415.9, "FRONTF+REARF", "flat underside", 0.6),
        overhang=dict(
            lower_edge_above_desk_mm=photo(21.6, "FRONTF+REARF", "underside of the overhang on both sides", 0.3),
            flat_ledge_mm=photo(16.0, "FRONTF", "flat part of the overhang", 0.4),
            slope_run_mm=photo(13.0, "FRONTF", "from the ledge down to the underside", 0.4),
        ),
        overall_height_mm=photo(71.85, "REARF+MIXC", "pointer of the tall knobs", 0.5),
    ),
    feet=dict(
        count=6,
        size_mm=[29, 10],
        centres_mm=[[71, 12], [237, 12], [404, 12], [71, 304], [237, 304], [404, 304]],
        note="six low strips, three along the front and three along the rear; their depth is an estimate, no picture shows the underside",
    ),
    engine=dict(
        body_color="#1d1d20",
        face_color="#1f1f22",
        top_color="#26262a",
        legend_color="#e6e6e8",
        legend_dim_color="#85868b",
        top_roughness=0.62,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 155.8], finish="fine leather-like texture"),
        dict(id="mixer", x=[156.4, 317.8], finish="smooth satin", color="#1f1f24"),
        dict(id="deck_right", x=[318.5, 474], finish="fine leather-like texture"),
    ],
    seams=[
        dict(x=156.1, y0=3, y1=313),
        dict(x=318.1, y0=3, y1=313),
        dict(y=61.6, x0=1.5, x1=155.8),
        dict(y=61.6, x0=318.5, x1=472.5),
    ],
)
P.materials = [
    dict(part="case and deck panels", material="ABS (est)", finish="fine moulded texture, matt", color="#26262a", src="DISPC"),
    dict(
        part="mixer and crossfader plates",
        material="painted sheet metal (est)",
        finish="smooth satin",
        color="#1f1f24",
        src="MIXC",
    ),
    dict(part="jog rim", material="painted plastic", finish="dark grey metallic with fine sparkle", color="#55565b", src="TOP"),
]
P.specs = dict(
    power="AC adaptor PSB-1U, DC in; standby switch at the rear",
    weight_kg=3.5,
    display="16 characters, 2 lines, yellow-green on dark",
    pads="16, lit in any colour, velocity sensitive (est)",
    software="Serato DJ Pro",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("MIC IN, XLR female", 2),
        ("INPUT, RCA pair", 4),
        ("PHONO GROUND terminal", 1),
        ("MASTER OUT, XLR male", 2),
        ("MASTER OUT, RCA pair", 1),
        ("BOOTH OUT, 6.35 mm TRS", 2),
        ("ZONE OUT, RCA pair", 1),
        ("MIDI OUT, DIN 5", 1),
        ("USB type B", 2),
        ("POWER switch", 1),
        ("DC IN", 1),
        ("security slot", 1),
    )
] + [
    dict(panel="front", what=w, count=n)
    for w, n in (("PHONES 6.35 mm", 1), ("PHONES 3.5 mm", 1), ("AUX IN 6.35 mm", 2), ("AUX IN 3.5 mm stereo", 1))
]
P.check("overall depth: front knobs 6.4 + case 316.0 + ground terminal 10.7", 333.1, 331, "SPEC", 1)
P.check("overall height: foot 1.6 + case 50.15 + tall knob 20.1", 71.85, 73, "SPEC", 2.5)
P.check(
    "width / depth of the unit: maker picture against the Serato picture (one shape on both, no published case depth exists)",
    1.4908,
    1.4906,
    "SERA",
    0.5,
)

# ---- chassis pieces --------------------------------------------------------------------------------------------------------
cx = lambda x: round(float(x) - 237, 2)
Y0, Y1 = -158.0, 158.0


def rcut(x, z, w, h, depth, r=0.4):
    return dict(
        box=[w, h, depth + 2], r=r, at=[cx(x), Y0 + depth, round(rz_(x, z), 2)], axis=[0, -1, 0], cut=True
    )  # a well in the rear wall


def rhole(x, z, dia, depth):
    return dict(cyl=[dia, depth + 2], at=[cx(x), Y0 + depth, round(rz_(x, z), 2)], axis=[0, -1, 0], cut=True)


def fcut(x, z, w, h, depth, r=0.3):
    return dict(box=[w, h, depth + 2], r=r, at=[cx(fx_(x)), Y1 - depth, round(fz_(x, z), 2)], axis=[0, 1, 0], cut=True)


def fhole(x, z, dia, depth):
    return dict(cyl=[dia, depth + 2], at=[cx(fx_(x)), Y1 - depth, round(fz_(x, z), 2)], axis=[0, 1, 0], cut=True)


OUT = [[-237, 21.6], [-235.5, 51.75], [235.5, 51.75], [237, 21.6], [221, 21.6], [208, 1.6], [-208, 1.6], [-221, 21.6]]
XF, XM = ((424, 26), (398, 26)), ((286.8, 26), (260.7, 26))
RCAX = dict(ch4=372.3, ch2=358.3, ch1=332.0, ch3=318.2, master=234.2, zone=175.9)
WELL = [rhole(x, z, 25, 6) for x, z in XF + XM] + [rhole(x + s * 10.2, z + s * 10.2, 7.2, 3) for x, z in XF + XM for s in (1, -1)]
WELL += (
    [rhole(x, z, 13, 3.5) for x in RCAX.values() for z in (34, 20)]
    + [rcut(x, 27, 6, 12, 3.4) for x in RCAX.values()]
    + [rcut(x, 27.3, 9, 6, 3.4) for x in (364.8, 324.8, 230, 172)]
    + [rhole(x, 27.3, 6.6, 3.4) for x in (364.8, 324.8, 227, 168.7)]
)
WELL += (
    [rhole(x, 20.2, 11.8, 6) for x in (214.5, 196.5)]
    + [rhole(129.9, 16, 16.4, 8)]
    + [
        dict(
            rz=[[0, 0], [8.2, 0], [10.1, 4], [10.1, 6], [0, 6]],
            at=[cx(129.9), Y0 + 4, round(rz_(129.9, 16), 2)],
            axis=[0, -1, 0],
            cut=True,
        )
    ]
    + [rcut(x, 19.8, 13.2, 12.2, 6) for x in (107.5, 89.2)]
    + [rcut(65.8, 19.8, 9.6, 14, 5, 0.8), rcut(45.2, 19.6, 10.2, 12, 6, 0.3), rcut(462.5, 34.2, 3.4, 7.6, 5, 1.6)]
)
WELL += [rhole(x, z, 7, 1.6) for x, z in ((443, 27), (345.2, 20), (306, 27), (186.2, 27.2))]
back = lambda x: x - (fx_(x) - x)
KF = dict(level=(back(109.05), 22.6), mixing=(back(132.05), 22.6), curve=(back(237.05), 22.6), aux=(back(341.85), 22.8))
SF = dict(split=157.0, ch3=191.1, ch1=213.0, ch2=261.0, ch4=283.0, aux=318.5)
WELL += (
    [fhole(x, z, 12.8, 3) for x, z in KF.values()]
    + [fcut(x, 21.3, 18, 10.8, 1.8) for x in SF.values()]
    + [fcut(x, 21.3, 11.2, 6.5, 5) for x in SF.values()]
    + [fhole(x, 22.7, 11.8, 6) for x in (84.7, 366.5, 383.5)]
    + [fhole(x, 23, 8.4, 6) for x in (66.4, 401.5)]
    + [fhole(x, 20.7, 7, 1.2) for x in (51.8, 416.6)]
)
RIM, PKT = est(
    0.8, "the edge of the top shows no plate joint; kept as a thin rim so that the panels can be separate pieces", 0.5
), est(5.0, "room under the openings: the LCD glass lies 4 mm down", 2)
P.part(
    "case",
    "Case with sloping lower ends",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        pocket_w=photo(469.4, "TOP", "inside of the rim", 1),
        pocket_d=photo(314.4, "TOP", "inside of the rim", 1),
        pocket_depth=PKT,
        rim_w=RIM,
        front_wall_lean_deg=photo(0.7, "FCORN+HERO+HERO2", "plane of the front print solved over five pictures", 0.3),
        wall_draft_mm=photo(1.5, "FRONTF+REARF", "each side leans in from its lower edge to the top", 0.3),
        ledge_w=photo(16.0, "FRONTF", "flat underside of the overhang", 0.4),
        slope_run=photo(13.0, "FRONTF", "plan width of the slope", 0.4),
        slope_rise=photo(20.0, "FRONTF", "height of the slope", 0.3),
        edge_round=photo(0.4, "RCORN", "thin bright line along the top edge", 0.2),
    ),
    profile=dict(
        what="front outline pulled along the depth; heights from the desk; the pocket for the panels and every well of the two walls are cut",
        c="photo",
        src="FRONTF",
        tol=0.3,
        solids=[dict(pts=OUT, d=316), dict(box=[469.4, 314.4, 20], at=[0, 0, 46.75], cut=True)] + WELL,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1f1f22",
    finish="fine moulded texture, matt",
    detail=[
        "The rear wall stands upright, the ends lean in 1.5 mm. The front wall leans in too, by about 0.7 degrees: its lower edge lies some 0.6 mm further back than its upper edge. The outline in this packet leaves that out and keeps the front upright.",
        "Below 21.6 mm both ends are cut away: a flat ledge 16 mm wide, then a straight slope to the underside, so the unit seems to float.",
        "The microphone and display panels, the rear strip and the walls look like one moulding; the two deck panels are separate and leave a 0.7 mm dark gap.",
        "All sockets stand in round or shaped openings of the wall.",
    ],
    refs=[
        ("FRONTF", "front outline"),
        ("REARF", "rear outline and every opening"),
        ("RCORN", "left rear corner as seen from behind, end wall"),
        ("USBC", "other rear corner"),
        ("REALF", "underside at a flat angle"),
    ],
    build=[
        "Pull the front outline along 316 mm.",
        "Cut the pocket for the top panels.",
        "Cut the wells of both walls.",
        "Round all outer edges 0.4 mm.",
    ],
    unknown=["wall thickness", "the underside: screws, vents, rating plate", "split line between upper and lower half"],
)
PLH = est(2.0, "usual wall of a moulded panel", 0.7)
P.part(
    "corner_panel",
    "Rear corner panel (microphone left, display right)",
    "plate",
    dict(
        w=photo(153.5, "TOP", "from the rim to the mixer groove", 0.4),
        d=photo(60.4, "TOP", "from the rim to the deck groove", 0.3),
        h=PLH,
    ),
    dims=dict(groove_w=photo(0.7, "TOP+DISPC", "dark gap to the deck panel", 0.2)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#26262a",
    finish="fine leather-like texture, matt",
    detail=["Flush with the walls round it."],
    refs=[("DISPC", "right panel, texture and gap"), ("MICC", "left panel"), ("TOP", "outline")],
    build=["Flat plate, sharp edges.", "Openings from assembly.json."],
    unknown=["thickness"],
)
P.part(
    "deck_panel",
    "Deck panel",
    "plate",
    dict(
        w=photo(153.5, "TOP", "from the rim to the mixer groove", 0.4),
        d=photo(253.2, "TOP", "from the groove at the rear to the front edge", 0.4),
        h=PLH,
    ),
    dims=dict(edge_chamfer=photo(0.6, "TOP+MICC", "fine second line beside the groove", 0.2)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#26262a",
    finish="fine leather-like texture, matt",
    detail=["A fine bevel 0.6 mm wide runs along its rear edge."],
    refs=[("TOP", "outline and openings"), ("FCORN", "texture and edge at the mixer"), ("PADSC", "left panel")],
    build=["Flat plate with a 0.6 mm bevel at the rear.", "Openings from assembly.json."],
    unknown=["thickness"],
)
P.part(
    "mixer_plate",
    "Mixer plate",
    "plate",
    dict(w=photo(161.3, "TOP", "between the grooves", 0.3), d=photo(271.2, "TOP", "between the grooves", 0.3), h=PLH),
    dims=dict(
        groove_w=photo(0.6, "TOP+FCORN", "dark gap all round", 0.2), corner_r=photo(0.5, "TOP", "nearly square corners", 0.3)
    ),
    look=dict(type="plate"),
    material="painted sheet metal (est)",
    colour="#1f1f24",
    finish="smooth satin",
    detail=["Held by eleven visible cross-head screws; its smooth face looks darker and glossier than the decks."],
    refs=[("MIXC", "surface, screws and openings"), ("TOP", "outline"), ("STEMS", "openings without the knobs")],
    build=["Flat plate with square corners.", "Openings from assembly.json.", "Sunk screw holes 6 mm."],
    unknown=["thickness and metal"],
)
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(w=photo(161.3, "TOP", "between the grooves", 0.3), d=photo(34.8, "TOP", "between the grooves", 0.3), h=PLH),
    dims=dict(bevel=photo(0.4, "TOP", "bright line along the rear edge", 0.2)),
    look=dict(type="plate"),
    material="painted sheet metal (est)",
    colour="#1f1f24",
    finish="smooth satin",
    detail=["Two screws only, so that the crossfader can be changed."],
    refs=[("XFADE", "plate and cap"), ("TOP", "outline"), ("FCORN", "corner, gap and rib to the mixer plate")],
    build=["Flat plate.", "Slot and two sunk screw holes."],
    unknown=["thickness"],
)
P.part(
    "strip",
    "Strip of the case behind, between and before the mixer plates",
    "panel",
    dict(w=photo(162.1, "TOP", "from deck to deck", 0.3), d=photo(1.2, "TOP+FCORN", "rib between the two plates", 0.2), h=PLH),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#26262a",
    finish="fine texture",
    refs=[("FCORN", "rib between the plates"), ("TOP", "three strips")],
    build=["Long thin bar, flush with the plates."],
    unknown=[],
)
P.part(
    "foot",
    "Foot strip",
    "foot",
    dict(
        w=photo(29.2, "FRONTF+REARF", "six strips seen from the front and rear", 0.4),
        d=est(10, "not visible; a strip is usually a third as deep as wide", 5),
        h=FOOT,
    ),
    look=dict(type="foot"),
    dims=dict(end_round=photo(0.6, "FRONTF", "lower corners", 0.3)),
    material="rubber (est)",
    colour="#1a1a1c",
    finish="matt",
    refs=[("FRONTF", "three strips"), ("REARF", "three strips"), ("REALF", "front strips from below")],
    build=["Low block, lower edges rounded 0.6 mm."],
    unknown=["depth, and whether there are more feet in the middle"],
)
cross = lambda w, z, c="#050505": [
    dict(box=[w, w * 0.27, 0.6], at=[0, 0, z], cut=True),
    dict(box=[w * 0.27, w, 0.6], at=[0, 0, z], cut=True),
]
P.part(
    "plate_screw",
    "Screw of the mixer plates",
    "screw",
    dict(dia=t(5.2, "head", 0.2), h=est(1.0, "flat head", 0.4)),
    dims=dict(
        opening_dia=t(6.0, "chamfered hole", 0.2),
        cross_w=t(2.3, "cross recess", 0.3),
        head_below_plate=photo(0.7, "MIXC", "dark ring round the head", 0.3),
    ),
    profile=dict(
        what="flat head with a cross recess",
        c="photo",
        src="MIXC",
        tol=0.2,
        solids=[dict(cyl=[5.2, 1.0], bevel=0.3)] + cross(2.6, 0.5),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2b2b2f",
    finish="black, slightly glossy",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("MIXC", "screws beside the switches"), ("FCORN", "screw in the corner"), ("TOP", "all fourteen")],
    build=["Flat head, cross recess, 0.7 mm below the plate."],
    unknown=["thread"],
)
P.part(
    "wall_screw",
    "Screw of the rear and front walls",
    "screw",
    dict(dia=photo(5.4, "REARF+FRONTF", "head", 0.3), h=est(1.6, "low round head", 0.5)),
    dims=dict(recess_dia=photo(7.0, "REARF", "sunk ring round it", 0.4), cross_w=photo(2.8, "REARF", "cross recess", 0.3)),
    profile=dict(
        what="low round head, cross recess; 0 = the floor of its ring",
        c="photo",
        src="REARF",
        tol=0.3,
        solids=[dict(rz=[[2.7, 0], [2.7, 0.6], [2.2, 1.3], [1.2, 1.6], [0, 1.6]])] + cross(2.8, 1.1),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#4a4a4e",
    finish="dark, half glossy",
    standard="screw_pan_phillips_iso7045",
    refs=[("REARF", "four screws"), ("FRONTF", "two screws"), ("RCORN", "screw beside MIC IN")],
    build=["Pan head in a round ring 7 mm wide."],
    unknown=["thread"],
)

# ---- knobs and encoders ----------------------------------------------------------------------------------------------------
n12 = [math.radians(15 + 30 * i) for i in range(12)]
BIG = [[8.05, 0.5], [8.05, 1.6], [7.3, 4], [6.1, 6], [5.3, 19.0], [4.95, 19.7], [0, 19.7], [0, 0.5]]
fl = [
    dict(
        cyl=[1.9, 19],
        at=[round(6.65 * math.sin(a), 3), round(-6.65 * math.cos(a), 3), 6.0],
        axis=[round(-0.062 * math.sin(a), 4), round(0.062 * math.cos(a), 4), 1],
        cut=True,
    )
    for a in n12
]
P.part(
    "knob_large",
    "Tall knob (HI, MID, LOW, FILTER, FX LEVEL)",
    "knob",
    dict(
        dia=photo(16.1, "TOP+MIXC", "foot of the skirt", 0.3),
        h=photo(20.1, "MIXC+REARF", "with the pointer; the cap itself is 19.7", 0.4),
        top_dia=photo(10.6, "MIXC", "upper edge", 0.3),
    ),
    dims=dict(
        opening_dia=est(14, "hole under the skirt; smaller on the picture without knobs", 2),
        body_top_h=photo(19.7, "MIXC+REARF", "flat top", 0.3),
        pointer_w=photo(1.3, "MIXC+KNOBC", "white rib", 0.15),
        pointer_len=photo(5.2, "MIXC", "from the middle to the edge", 0.3),
        flutes=photo(12, "MIXC+KNOBC", "counted from the visible half", 2),
        flute_depth=est(0.35, "read by eye", 0.2),
        shaft_dia=photo(6, "STEMS", "D-shaped metal shaft", 0.4),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#34343a", body_color="#1a1a1d", ribs=12),
    profile=dict(
        what="turned body with a wide skirt, 12 shallow flutes and a white rib over the top and down the side",
        c="photo",
        src="MIXC+REARF",
        tol=0.25,
        solids=[dict(rz=BIG)]
        + fl
        + [
            dict(box=[1.3, 5.3, 0.75], r=0.3, at=[0, -2.6, 19.35], colour="#e9e6df"),
            dict(
                side=[[-4.9, 20.1], [-5.45, 19.85], [-5.75, 19.3], [-6.7, 6.4], [-6.0, 6.2], [-4.6, 19.0]],
                w=1.3,
                colour="#e9e6df",
            ),
        ],
    ),
    material="plastic",
    colour="#1a1a1d",
    finish="satin; the flat top looks grey and slightly rough",
    motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "end dots at 150 degrees each way", 3)),
    mount="push fit on a 6 mm D-shaped metal shaft with nut and washer below",
    detail=[
        "The skirt spreads to 16.1 mm at the panel.",
        "White rib from the middle of the top, over the edge and down to 6 mm above the panel.",
        "The top is flat with a small bevel.",
    ],
    refs=[
        ("MIXC", "six knobs close up"),
        ("KNOBC", "close-up"),
        ("STEMS", "the shaft and nut below it"),
        ("REARF", "side outline"),
    ],
    build=["Turn the outline.", "Cut 12 flutes from 6 mm up.", "Add the white rib."],
    unknown=["exact number of flutes"],
)


def small(r, body, top, k0, k1, n, wide, mark, h):
    s = [dict(rz=body + top + [[0, body[0][1]]])]
    rr = body[-1][0]
    s += [
        dict(
            box=[wide, 0.5, k1 - k0],
            at=[round((rr - 0.02) * math.sin(a), 3), round(-(rr - 0.02) * math.cos(a), 3), k0],
            turn=round(math.degrees(a), 2),
        )
        for a in [2 * math.pi * (i + 0.5) / n for i in range(n)]
    ]
    return s + mark


SB = [[5.9, 0.5], [5.0, 7.8], [4.7, 12.2], [4.65, 14.0]]
mark = [
    dict(box=[1.05, 1.85, 0.55], r=0.15, at=[0, -3.55, 14.3], colour="#ecebe7"),
    dict(
        side=[[-4.4, 14.6], [-4.8, 14.1], [-4.88, 12.2], [-5.12, 7.8], [-6.0, 0.9], [-5.6, 0.9], [-4.3, 13.5]],
        w=1.05,
        colour="#ecebe7",
    ),
]
P.part(
    "knob_small",
    "Small knob (microphones, TRIM, MASTER, BOOTH, ZONE, SAMPLER)",
    "knob",
    dict(
        dia=photo(11.8, "TOP+MICC", "foot of the knob inside its hole", 0.3),
        h=photo(15.5, "MICC+REARF", "highest point of the dome", 0.3),
        top_dia=photo(9.3, "MICC", "upper edge", 0.3),
    ),
    dims=dict(
        opening_dia=t(13.4, "hole in the panel", 0.2),
        knurl_h0=photo(12.2, "MICC+MIXC", "lower end of the knurl", 0.3),
        knurl_h1=photo(14.0, "MICC+MIXC", "upper end of the knurl", 0.3),
        knurl_count=est(40, "pitch 0.65 to 0.75 mm on the close-ups", 6),
        pointer_w=photo(1.05, "MICC+REARF", "white line", 0.15),
        dome_h=photo(1.2, "MICC", "rise of the top", 0.3),
    ),
    look=dict(type="knob", style="smooth pointer", cap_color="#3c3c43", body_color="#17171a"),
    profile=dict(
        what="slim cone with a ring of fine teeth under a low dome; white line on the edge of the top and down the rear side",
        c="photo",
        src="MICC+REARF",
        tol=0.25,
        solids=small(0, SB, [[4.3, 14.5], [3.0, 15.2], [1.5, 15.45], [0, 15.5]], 12.2, 14.0, 40, 0.36, mark, 15.5),
    ),
    material="plastic",
    colour="#17171a",
    finish="satin body, grey half-gloss top",
    motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "end dots at 150 degrees each way", 3)),
    mount="push fit on a split plastic shaft",
    detail=[
        "Body without flutes.",
        "Only a ring 1.8 mm high right under the top is toothed.",
        "It comes out of a round hole with a dark gap all round.",
    ],
    refs=[
        ("MICC", "ten knobs close up"),
        ("MIXC", "BOOTH knob"),
        ("REARF", "side outline and white line"),
        ("STEMS", "split shafts of the centre column"),
    ],
    build=["Turn the outline.", "Forty small teeth.", "White line 1.05 mm."],
    unknown=["exact number of teeth"],
)
EB = [[7.1, 0], [7.0, 3], [6.5, 12.6], [6.4, 14.6]]
P.part(
    "encoder",
    "SELECT encoder knob",
    "encoder",
    dict(
        dia=photo(14.2, "TOP+DISPC", "foot of the knob inside its hole", 0.3),
        h=photo(16.6, "DISPC", "highest point of the dome", 0.3),
        top_dia=photo(12.8, "DISPC", "upper edge", 0.3),
    ),
    dims=dict(
        opening_dia=t(16.0, "hole in the panel", 0.2),
        knurl_h0=photo(12.6, "DISPC", "lower end", 0.3),
        knurl_h1=photo(14.6, "DISPC", "upper end", 0.3),
        knurl_count=est(40, "pitch about 1.0 mm on the close-up", 5),
    ),
    look=dict(type="encoder", style="large", cap_color="#3c3c43"),
    profile=dict(
        what="as the small knob, but wider and without a line",
        c="photo",
        src="DISPC",
        tol=0.25,
        solids=small(0, EB, [[6.0, 15.2], [4.2, 16.1], [2.0, 16.5], [0, 16.6]], 12.6, 14.6, 40, 0.5, [], 16.6),
    ),
    material="plastic",
    colour="#17171a",
    finish="satin body, grey half-gloss top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual push encoder", 0.3)),
    detail=["No white line.", "Toothed ring 2 mm high under the domed top."],
    refs=[("DISPC", "menu knob close up"), ("TOP", "three knobs"), ("MICC", "left browse knob")],
    build=["Turn the outline.", "Forty small teeth."],
    unknown=["clicks per turn"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
OFFK = "Off, the lettering looks light grey; the colour comes only from the light behind it."


def key(
    id,
    name,
    ow,
    od,
    w,
    d,
    h,
    tw,
    td,
    light,
    refs,
    colour="#2a2a2f",
    finish="satin, fine grain",
    crown=0.35,
    r=0.7,
    src="MIXC",
    **kw,
):
    b = max(0.15, (w - tw) / 2)
    P.part(
        id,
        name,
        kw.pop("kind", "button"),
        dict(
            w=t(w, "outer edge of the key", 0.3),
            d=t(d, "outer edge of the key", 0.3),
            h=photo(h, src, "top edge matched on solved close-ups", 0.2),
            corner_r=t(r, "corner", 0.3),
        ),
        dims=dict(
            opening_w=t(ow, "dark gap round the key", 0.2),
            opening_d=t(od, "dark gap round the key", 0.2),
            top_w=t(tw, "upper face", 0.3),
            top_d=t(td, "upper face", 0.3),
            top_bevel=photo(crown, src, "rounded upper edge", 0.2),
        ),
        look=dict(
            dict(type="button", style="framed_icon"),
            hole=dict(w=ow, d=od),
            **({"light": light} if light else {}),
            **kw.pop("look", {}),
        ),
        profile=dict(
            what="rounded box with a soft upper edge; 0 = the top face, the sides go down into the opening",
            c="photo",
            src=src,
            tol=0.25,
            solids=[
                dict(
                    inset=[[0, -1.5], [0, max(0.1, h - crown - 0.1)], [round(b * 0.5, 2), h - 0.12], [round(b, 2), h]],
                    w=w,
                    d=d,
                    r=r,
                )
            ],
        ),
        material=kw.pop("material", "dark plastic with clear lettering (est)"),
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=kw.pop("where", "the lettering only")) if light else None,
        motion=dict(kind="press", axis="z", travel_mm=KEYT),
        refs=refs,
        detail=kw.pop("detail", []) + [OFFK],
        build=kw.pop(
            "build",
            ["Rounded box with a small bevel.", "Opening 0.15 to 0.4 mm wider all round.", "Glowing letters flush with the top."],
        ),
        unknown=["stroke"],
        **kw,
    )


G, R_, O, WHT = "#6fe0c0", "#ff5a74", "#ffb070", "#e6e6e8"
key(
    "key_small",
    "Small key (ON, DUCK, FX, CH1, CH2)",
    12.0,
    7.7,
    11.7,
    7.4,
    1.75,
    11.0,
    6.9,
    G,
    [("MICC", "four keys"), ("PADSC", "effect keys"), ("TOP", "plan")],
    src="MICC",
)
key(
    "key_medium",
    "Medium key (BACK, PREP, FX 1 to 3, MENU, EXIT)",
    14.5,
    7.8,
    14.2,
    7.5,
    1.55,
    13.9,
    6.9,
    G,
    [("DISPC", "MENU and EXIT"), ("TOP", "plan"), ("SCREEN", "keys beside the display on a real unit")],
    src="DISPC",
)
key(
    "key_mode",
    "Mode key (SYNC, HOT CUE, AUTO, MANUAL, SLICER, SAMPLER)",
    16.5,
    7.7,
    16.2,
    7.4,
    1.6,
    15.7,
    6.9,
    G,
    [("PADSC", "five mode keys"), ("FCORN", "right deck"), ("TOP", "plan")],
    src="PADSC",
)
key(
    "key_range",
    "Short key (RANGE, minus, plus)",
    11.5,
    7.7,
    11.2,
    7.4,
    1.6,
    10.6,
    6.9,
    G,
    [("PADSC", "keys beside the jog"), ("TOP", "plan")],
    src="PADSC",
)
key(
    "key_cue_ch",
    "Channel CUE key",
    17.1,
    8.1,
    16.8,
    7.8,
    1.9,
    16.1,
    7.1,
    G,
    [("MIXC", "CUE of channel 1 and 2"), ("TOP", "plan"), ("REALT", "four keys on a real unit")],
)
key(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    21.0,
    15.8,
    20.7,
    15.5,
    2.2,
    20.2,
    14.9,
    G,
    [("FCORN", "both keys of the right deck"), ("PADSC", "left deck"), ("TOP", "plan")],
    colour="#4c4d52",
    finish="dark grey paint with fine metallic flecks",
    src="FCORN",
    look=dict(cap_color="#4c4d52"),
    detail=["The letters are cut 0.4 mm deep and lit from below."],
    build=["Rounded box with a small bevel.", "Cut the letters 0.4 mm deep, glowing floor."],
    material="painted plastic",
)


def shape(w, d, h, tw, td, r, below=-1.5):
    b, c = (w - tw) / 2, (d - td) / 2
    return dict(inset=[[0, below], [0, h - 0.55], [round(b * 0.45, 2), h - 0.15], [round(b, 2), h]], w=w, d=d, r=r)


P.part(
    "key_shift",
    "SHIFT key with a lit window",
    "button",
    dict(
        w=t(16.2, "outer edge", 0.3),
        d=t(7.4, "outer edge", 0.3),
        h=photo(1.6, "PADSC", "top edge", 0.2),
        corner_r=t(0.7, "corner", 0.3),
    ),
    dims=dict(
        opening_w=t(16.5, "dark gap", 0.2),
        opening_d=t(7.7, "dark gap", 0.2),
        window_w=t(12.4, "lit field", 0.3),
        window_d=t(4.4, "lit field", 0.3),
    ),
    look=dict(type="button", style="framed_icon", light="#ffb58c", hole=dict(w=16.5, d=7.7)),
    profile=dict(
        what="mode key with a lit window in its top",
        c="photo",
        src="PADSC",
        tol=0.25,
        solids=[
            shape(16.2, 7.4, 1.6, 15.7, 6.9, 0.7),
            dict(box=[12.4, 4.4, 0.06], r=0.3, at=[0, 0, 1.58], colour="#ffb58c", glow=0.8),
        ],
    ),
    material="dark plastic with a clear window (est)",
    colour="#2a2a2f",
    finish="satin, fine grain",
    light=dict(colour="#ffb58c", where="the whole window; the letters stay dark"),
    motion=dict(kind="press", axis="z", travel_mm=KEYT),
    refs=[("PADSC", "left SHIFT"), ("FCORN", "right SHIFT"), ("TOP", "plan")],
    detail=["The only key whose field is lit and whose letters are dark."],
    build=["As the mode key.", "Window 12.4 x 4.4 mm, dark letters on it."],
    unknown=["colour when off"],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=t(21.6, "outer edge", 0.3),
        d=t(17.6, "outer edge", 0.3),
        h=photo(2.4, "PADSC+FCORN", "top edge", 0.2),
        corner_r=t(1.5, "corner", 0.3),
    ),
    dims=dict(
        opening_w=t(21.9, "dark gap", 0.2),
        opening_d=t(17.9, "dark gap", 0.2),
        top_w=t(21.1, "upper face", 0.3),
        top_d=t(17.1, "upper face", 0.3),
        top_bevel=photo(0.5, "PADSC", "soft upper edge", 0.2),
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#dcdce0"),
    profile=dict(
        what="rounded box with a soft upper edge; 0 = the top face, the sides go down into the opening",
        c="photo",
        src="PADSC",
        tol=0.25,
        solids=[dict(inset=[[0, -1.5], [0, 1.8], [0.12, 2.2], [0.3, 2.4]], w=21.6, d=17.6, r=1.5, glow=0.25)],
    ),
    material="clear white silicone rubber (est)",
    colour="#dcdce0",
    finish="soft matt, lets the light through",
    light=dict(
        colour="any colour: red, orange, blue, yellow, green, magenta, cyan, violet in the maker picture",
        where="the whole pad, brightest in the middle",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "rubber pad", 0.4)),
    refs=[("PADSC", "lit pads close up"), ("FCORN", "side of the pads"), ("TOP", "eight colours")],
    detail=["Off, the pad is milky white.", "Corner radius 1.5 mm, edges soft."],
    build=["Rounded box, soft upper edge.", "Light that falls off from the middle to the edge."],
    unknown=["stroke"],
)


def rkey(id, name, hole, dia, h, light, refs, detail):
    P.part(
        id,
        name,
        "button",
        dict(dia=t(dia, "key", 0.3), h=photo(h, "DISPC+PADSC", "top edge", 0.2)),
        dims=dict(opening_dia=t(hole, "dark hole", 0.2)),
        look=dict(type="button", style="round_icon", hole_dia=hole, light=light),
        profile=dict(
            what="low cylinder; 0 = the top face",
            c="photo",
            src="DISPC+PADSC",
            tol=0.2,
            solids=[dict(rz=[[0, -1.5], [dia / 2, -1.5], [dia / 2, max(0.02, h - 0.25)], [dia / 2 - 0.25, h], [0, h]])],
        ),
        material="dark plastic with clear lettering (est)",
        colour="#2a2a2f",
        finish="satin",
        light=dict(colour=light, where="the lettering only"),
        motion=dict(kind="press", axis="z", travel_mm=KEYT),
        refs=refs,
        detail=detail + [OFFK],
        build=["Low cylinder in a round hole."],
        unknown=["stroke"],
    )


rkey(
    "key_pc",
    "PC A / PC B key",
    11.0,
    8.4,
    0.1,
    O,
    [("TOP", "plan"), ("MICC", "left pair beside the microphone panel"), ("DISPC", "right pair")],
    ["It lies level with the panel in a wide dark ring."],
)
rkey(
    "key_deck",
    "DECK key",
    10.8,
    10.4,
    1.4,
    G,
    [("TOP", "plan"), ("REALT", "real unit"), ("HERO", "at an angle")],
    ["Green for deck 1 or 2, red for deck 3 or 4."],
)

# ---- jog -------------------------------------------------------------------------------------------------------------------
RIMZ = [
    [46, -2.5],
    [56.9, -2.5],
    [56.9, -1.0],
    [51.35, 9.4],
    [51.9, 9.4],
    [51.85, 9.8],
    [51.5, 10.2],
    [48.1, 10.2],
    [48.1, 8.8],
    [46, 8.8],
    [46, -2.5],
]
RIB = [[54.5, -2.4], [57.5, -2.4], [57.5, -1.0], [51.95, 9.4], [49.5, 9.4]]
P.part(
    "jog_rim",
    "Jog wheel, ribbed rim",
    "jog",
    dict(
        dia=t(114.0, "widest visible part, just below the panel", 0.4),
        top_dia=t(103.0, "edge of the flat ring", 0.3),
        h=photo(10.2, "MIXC+PADSC+HERO", "flat ring above the panel", 0.25),
        recess_dia=t(120.0, "hole in the panel; the same on four solved pictures", 0.2),
        hub_dia=t(39.2, "printed centre", 0.2),
    ),
    dims=dict(
        opening_dia=t(120.0, "hole in the panel", 0.2),
        ribs=photo(60, "TOP", "counted by Fourier analysis of the ring", 0),
        rib_pitch_deg=photo(6, "TOP", "360 / 60", 0.02),
        rib_w=photo(2.5, "TOP+PADSC", "the grooves take 55 % of the pitch", 0.4),
        groove_depth=photo(0.6, "PADSC+HERO", "step beside a rib", 0.3),
        wall_lean_deg=photo(25, "PADSC+HERO", "the side leans in from r 57.0 to r 51.9", 1.5),
        flat_ring_inner_dia=t(96.2, "inner edge of the grey ring", 0.3),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact metal",
        top_finish="satin",
        top_color="#17171a",
        rim_color="#55565b",
        hub_color="#17171a",
        rim_ribs=60,
    ),
    profile=dict(
        what="turned rim with 60 ribs on its leaning side; 0 = the top face, the rim goes on below the panel",
        c="photo",
        src="PADSC+HERO",
        tol=0.3,
        solids=[dict(rz=RIMZ)]
        + [dict(pts=RIB, d=2.5, turn=6 * i) for i in range(60)]
        + [dict(rz=[[0, -4.4], [59.9, -4.4], [59.9, -4.0], [0, -4.0], [0, -4.4]], colour="#0b0b0c")],
    ),
    material="painted plastic (est)",
    colour="#55565b",
    finish="dark grey metallic paint with fine sparkle",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.2, "touch plate, no stroke seen", 0.2)),
    detail=[
        "The side leans in 25 degrees and is cut by 60 straight grooves, each ending in a small ledge 0.8 mm below the top.",
        "Flat grey ring 3.4 mm wide round the black plate.",
        "It stands in a plain 120 mm hole with a dark gap 3 mm wide.",
    ],
    refs=[("PADSC", "side of the left jog"), ("HERO", "whole jog at an angle"), ("TOP", "plan"), ("HERO2", "right jog")],
    build=["Turn the outline.", "Sixty ribs, 6 degrees apart.", "Dark floor under the gap."],
    unknown=["the shape below the panel"],
)
P.part(
    "jog_plate",
    "Jog wheel, touch plate",
    "jog",
    dict(dia=t(96.2, "inside the grey ring", 0.3), h=est(0.6, "thin metal plate", 0.3)),
    dims=dict(
        top_above_panel=photo(9.1, "MIXC+HERO", "about 1 mm lower than the grey ring", 0.25),
        bars=photo(36, "TOP", "counted", 0),
        bar_r0=t(14.0, "inner end of the bars", 0.15),
        bar_r1=t(19.6, "outer end of the bars", 0.15),
        centre_disc_dia=t(6.1, "silver disc", 0.2),
    ),
    look=dict(type="jog_plate"),
    profile=dict(rz=[[0, 0], [48.05, 0], [48.05, 0.5], [47.95, 0.6], [0, 0.6]], c="photo", src="TOP", tol=0.3),
    material="spun metal, coated black (est)",
    colour="#2b2b30",
    finish="spun metal: fine circles, bright fans of light",
    refs=[("TOP", "plate and silver print"), ("HERO", "at an angle"), ("HERO2", "right jog")],
    detail=["Silver print in the middle: 36 bars, three rings of six arcs and a disc."],
    build=["Flat disc with a circular brushed finish.", "Silver print from the packet."],
    unknown=["thickness"],
)

# ---- caps, switches, display, meters -----------------------------------------------------------------------------------------
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t(19.8, "foot", 0.3),
            d=t(9.2, "foot", 0.3),
            h=photo(15.5, "MIXC+FCORN", "upper edge", 0.4),
            color="#1a1a1d",
            finish="satin",
            line=True,
            line_color="#eceef0",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=photo(1.05, "MIXC", "gap under the cap", 0.3),
        top_w=photo(18.6, "MIXC+FCORN", "upper face", 0.3),
        top_d=photo(5.7, "MIXC+FCORN", "upper face", 0.3),
        line_w=t(1.6, "white line", 0.15),
        notch_depth=photo(0.3, "MIXC", "the line lies in a shallow groove", 0.2),
    ),
    profile=dict(
        what="wedge with straight sides; white line over the top and down both short ends",
        c="photo",
        src="MIXC+FCORN",
        tol=0.3,
        solids=[
            dict(
                pts=[[-9.9, 1.05], [-9.3, 15.1], [-8.9, 15.5], [8.9, 15.5], [9.3, 15.1], [9.9, 1.05]],
                d=9.2,
                within=dict(side=[[-4.6, 1.05], [-2.95, 15.2], [-2.6, 15.5], [2.6, 15.5], [2.95, 15.2], [4.6, 1.05]], w=30),
            ),
            dict(
                pts=[[-9.95, 1.05], [-9.35, 15.12], [-8.9, 15.53], [8.9, 15.53], [9.35, 15.12], [9.95, 1.05]],
                d=1.6,
                colour="#eceef0",
            ),
            dict(box=[1.2, 3.0, 5.0], at=[0, 0, -3.5], colour="#77787c", metal=True),
        ],
    ),
    material="plastic",
    colour="#1a1a1d",
    finish="satin; the top looks brushed grey",
    motion=dict(kind="slide", travel_mm=t(45, "scale from end to end", 0.3)),
    refs=[
        ("MIXC", "cap of channel 1 close up"),
        ("FCORN", "crossfader cap from the side"),
        ("XFADE", "crossfader from above"),
        ("STEMS", "the flat metal levers below"),
    ],
    detail=[
        "Long faces are smooth and slightly glossy.",
        "The white line runs over the top and down both short ends.",
        "It sits on a flat metal lever.",
    ],
    build=["Shared body of the front and side outline.", "White line 1.6 mm."],
    unknown=["depth of the groove of the line"],
)
TS = [
    [-9.9, 1.0],
    [-9.9, 2.5],
    [-8.2, 3.1],
    [-5.6, 6.2],
    [-3.8, 11.0],
    [-3.3, 11.5],
    [3.3, 11.5],
    [3.8, 11.0],
    [5.6, 6.2],
    [8.2, 3.1],
    [9.9, 2.5],
    [9.9, 1.0],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t(17.8, "foot", 0.3),
            d=t(19.8, "foot", 0.3),
            h=photo(11.5, "PADSC+HERO", "ridge", 0.3),
            color="#1d1d21",
            finish="satin",
            line=True,
            line_color="#eceef0",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=photo(1.0, "PADSC", "gap", 0.3),
        lip_h=photo(2.5, "PADSC", "thin front and rear lip", 0.3),
        top_w=photo(16.7, "PADSC", "ridge", 0.3),
        ridge_d=photo(6.8, "PADSC+TOP", "flat ridge", 0.3),
        line_w=t(1.0, "white line", 0.15),
    ),
    profile=dict(
        what="saddle: thin lips in front and behind, hollow slopes up to a flat ridge",
        c="photo",
        src="PADSC+HERO",
        tol=0.35,
        solids=[
            dict(
                side=TS,
                w=17.8,
                within=dict(pts=[[-8.9, 1.0], [-8.4, 11.2], [-8.1, 11.5], [8.1, 11.5], [8.4, 11.2], [8.9, 1.0]], d=30),
            ),
            dict(
                pts=[[-8.95, 2.0], [-8.45, 11.2], [-8.1, 11.55], [8.1, 11.55], [8.45, 11.2], [8.95, 2.0]], d=1.0, colour="#eceef0"
            ),
            dict(box=[1.2, 3.0, 5.0], at=[0, 0, -3.5], colour="#77787c", metal=True),
        ],
    ),
    material="plastic",
    colour="#1d1d21",
    finish="satin",
    motion=dict(kind="slide", axis="y", travel_mm=t(60, "scale from end to end", 0.3)),
    refs=[("PADSC", "left slider"), ("TOP", "both sliders from above"), ("HERO2", "at an angle")],
    detail=["Both slopes are hollowed for the finger."],
    build=["Shared body of the side and front outline.", "White line on the ridge."],
    unknown=["the curve of the hollow to better than 0.4 mm"],
)
P.part(
    "input_switch",
    "Input switch with its frame, three steps",
    "switch",
    dict(
        w=t(20.6, "frame", 0.2),
        d=t(13.6, "frame", 0.2),
        h=photo(0.2, "MIXC", "the frame and lever end about level with the plate", 0.2),
        corner_r=t(2.3, "corner", 0.3),
    ),
    dims=dict(
        opening_w=t(20.8, "opening of the plate", 0.2),
        opening_d=t(13.8, "opening of the plate", 0.2),
        opening_corner_r=t(2.4, "corner", 0.3),
        well_w=t(18.0, "inside", 0.3),
        well_d=t(11.2, "inside", 0.3),
        well_depth=photo(3.0, "MIXC", "floor below the plate", 0.5),
        slot_w=t(10.6, "slit of the lever", 0.4),
        slot_d=t(6.6, "slit of the lever", 0.4),
        lever_w=t(4.9, "lever", 0.3),
        lever_d=t(5.2, "lever", 0.3),
        step_mm=t(3.8, "three dots", 0.1),
    ),
    look=dict(type="switch", style="slide", shape="slide"),
    profile=dict(
        what="sunk frame with a flat lever in its middle position",
        c="photo",
        src="MIXC",
        tol=0.4,
        solids=[
            dict(box=[20.6, 13.6, 3.8], r=2.3, bevel=0.3, at=[0, 0, -3.8], colour="#2f2f35"),
            dict(box=[18.0, 11.2, 5], r=1.0, at=[0, 0, -3.0], cut=True),
            dict(box=[10.6, 6.6, 0.06], at=[0, 0, -3.0], colour="#060607"),
            dict(inset=[[0, 0], [0, 2.4], [0.35, 3.2]], w=4.9, d=5.6, r=0.3, at=[0, 0, -3.0], colour="#3a3a40"),
            dict(box=[1.0, 4.0, 0.08], at=[0, 0, 0.16], colour="#eceef0"),
        ],
    ),
    material="plastic",
    colour="#2a2a2f",
    finish="satin",
    motion=dict(kind="slide", axis="x", steps=3, travel_mm=t(7.6, "outer dots", 0.15)),
    refs=[("MIXC", "switch of channel 2"), ("TOP", "four switches"), ("KNOBC", "close-up")],
    detail=["The lever has a white line across it and stands on a dark slit.", "A raised frame 1.3 mm wide lines the opening."],
    build=["Frame with a sunk floor.", "Lever 4.9 x 5.6 mm with a white line."],
    unknown=["exact depth of the slit"],
)
CH = lambda n: [round(-26.65 + 3.55 * i, 2) for i in range(16)]
P.part(
    "lcd",
    "Character display, 16 x 2",
    "display",
    dict(
        w=photo(59.5, "DISPC+TOP", "window", 0.2),
        d=photo(14.6, "DISPC+TOP", "window", 0.2),
        h=est(0.1, "nothing stands above the panel", 0.1),
    ),
    dims=dict(
        opening_w=photo(59.5, "DISPC+TOP", "window", 0.2),
        opening_d=photo(14.6, "DISPC+TOP", "window", 0.2),
        opening_corner_r=photo(0.8, "DISPC", "corner", 0.2),
        cover_depth=photo(1.0, "DISPC", "clear cover below the panel", 0.4),
        glass_depth=photo(4.0, "DISPC", "dots seen in two directions", 0.6),
        char_w=t(2.9, "5 dots", 0.1),
        char_h=t(5.0, "7 dots", 0.1),
        char_pitch=t(3.55, "measured over eight letters", 0.03),
        row_pitch=t(6.0, "two rows", 0.1),
    ),
    look=dict(type="display", style="lcd", accent="#e2ec5a"),
    profile=dict(
        what="sunk display: dark floor with 32 character fields under a clear cover",
        c="photo",
        src="DISPC",
        tol=0.4,
        solids=[dict(box=[59.4, 14.5, 0.3], at=[0, 0, -4.3], colour="#2c2d24")]
        + [dict(box=[2.95, 5.1, 0.05], at=[x, y, -4.0], colour="#34362a") for x in CH(0) for y in (-3.05, 2.9)]
        + [dict(box=[59.4, 14.5, 0.3], r=0.7, at=[0, 0, -1.3], colour="#8a8f8c", alpha=0.12)],
    ),
    material="glass and clear plastic",
    colour="#2c2d24",
    finish="glossy cover, dark olive field",
    light=dict(colour="#e2ec5a", where="the dots of the letters; the field stays dark"),
    refs=[("DISPC", "close-up with lit text"), ("SCREEN", "in use on a real unit"), ("TOP", "place and size")],
    detail=[
        "Lit dots are yellow-green; dark dots stay faintly visible.",
        "Two rows of 16 characters, each 5 x 7 dots.",
        "The cover lies about 1 mm below the panel, the dots 4 mm: they shift against the frame when seen from the side.",
    ],
    build=[
        "Window in the panel, clear cover 1 mm down.",
        "Dark olive floor 4 mm down with 32 fields.",
        "Draw our own words, never the maker screen.",
    ],
    unknown=["exact depth of the glass"],
)
P.part(
    "meter",
    "Level meter window",
    "lens",
    dict(w=t(4.7, "window", 0.2), d=t(48.5, "window", 0.2), h=est(0.05, "does not stand out", 0.05)),
    dims=dict(
        opening_w=t(4.8, "opening", 0.2),
        opening_d=t(48.6, "opening", 0.2),
        leds_below_window_top=photo(1.45, "MIXC", "bars moved until they met the solved close-up", 0.4),
        led_w=t(1.7, "bar", 0.15),
        led_d=t(4.6, "bar", 0.15),
        led_pitch=t(6.5, "seven bars", 0.05),
        lens_depth=photo(0.6, "MIXC", "clear window below the plate", 0.3),
    ),
    look=dict(type="led_meter", style="smoked window"),
    profile=dict(
        what="sunk smoked strip",
        c="photo",
        src="MIXC",
        tol=0.3,
        solids=[
            dict(box=[4.7, 48.5, 0.6], r=0.4, at=[0, 0, -2.1], colour="#141417"),
            dict(box=[4.7, 48.5, 0.3], r=0.4, at=[0, 0, -0.9], colour="#2a2a2e", alpha=0.15),
        ],
    ),
    light=dict(colour="red, orange, orange, then four green", count=7),
    material="smoked clear plastic (est)",
    colour="#141417",
    finish="half gloss",
    refs=[("MIXC", "two meters close up"), ("TOP", "six meters"), ("REALT", "real unit, off")],
    detail=["Off, the bars look grey."],
    build=["Clear window 0.6 mm below the plate.", "Seven glowing bars 1.45 mm below the plate, 6.5 mm apart, on a dark floor."],
    unknown=["depth to better than 0.3 mm"],
)

# ---- rear pieces (0 = the wall; own y counts down) ----------------------------------------------------------------------------
GREY = "#aeb1b4"


def lobes(z, th):
    return [dict(rz=[[10.9, z], [12.3, z], [12.3, z + th], [10.9, z + th], [10.9, z]], colour="#1b1b1e")] + [
        dict(cyl=[7.0, th], at=[s * -10.2, s * -10.2, z], colour=GREY) for s in (1, -1)
    ]


scr = lambda x, y, z, d=5.6: [
    dict(rz=[[d / 2, 0], [d / 2, 0.6], [d / 2 - 0.6, 1.3], [0, 1.6], [0, 0]], at=[x, y, z], colour="#55565a", metal=True),
    dict(box=[2.6, 0.7, 0.1], at=[x, y, z + 1.55], colour="#0c0c0d", turn=30),
    dict(box=[0.7, 2.6, 0.1], at=[x, y, z + 1.55], colour="#0c0c0d", turn=30),
]
P.part(
    "xlr_female",
    "XLR microphone socket",
    "socket",
    dict(dia=photo(22.0, "REARF", "ring of the socket", 0.3), protrude=est(0.1, "it stays level with or below the wall", 0.2)),
    dims=dict(
        recess_dia=photo(25.0, "REARF+RCORN", "hole in the wall", 0.3),
        face_below_wall=photo(1.2, "RCORN", "ring below the wall", 0.4),
        screw_offset=photo(10.2, "REARF", "across and up", 0.2),
        insert_dia=photo(17.0, "REARF", "grey insert", 0.4),
        hole_dia=photo(2.8, "REARF", "three pin holes", 0.3),
    ),
    look=dict(type="socket", style="xlr_female"),
    profile=dict(
        what="round socket sunk in the wall, two screw lobes",
        c="photo",
        src="REARF+RCORN",
        tol=0.4,
        solids=lobes(-3.0, 1.0)
        + [
            dict(
                rz=[[11, -2.5], [11, -1.4], [10.8, -1.2], [9.7, -1.2], [9.5, -1.5], [9.5, -5.5], [11, -5.5], [11, -2.5]],
                colour="#26262a",
            ),
            dict(cyl=[17, 3.2], at=[0, 0, -5.6], colour="#3a3a3f"),
        ]
        + [dict(cyl=[2.8, 0.06], at=[x, y, -2.4], colour="#040404") for x, y in ((-4, -0.4), (4, -0.4), (0, 3.6))]
        + [dict(box=[5.2, 1.6, 1.2], at=[0, -9.0, -3.2], colour="#111113")]
        + scr(-10.2, -10.2, -2.0)
        + scr(10.2, 10.2, -2.0),
    ),
    material="black plastic, grey metal lobes",
    colour="#26262a",
    finish="satin",
    standard="xlr_female_pcb_neutrik_a",
    refs=[("REARF", "both sockets"), ("RCORN", "close-up"), ("M8", "names")],
    detail=["Upper left and lower right screw, silver cross heads.", "No push latch."],
    build=["Hole 25 mm with two screw lobes.", "Ring, grey insert, three pin holes, key slot at the top."],
    unknown=["depth of the insert"],
)
P.part(
    "xlr_male",
    "XLR master output",
    "socket",
    dict(dia=photo(22.4, "REARF", "ring of the socket", 0.3), protrude=est(0.1, "it stays level with or below the wall", 0.2)),
    dims=dict(
        recess_dia=photo(25.0, "REARF+RCORN", "hole in the wall", 0.3),
        cup_dia=photo(16.6, "REARF", "black cup", 0.4),
        pin_dia=photo(2.3, "REARF", "gold pins", 0.3),
        screw_offset=photo(10.2, "REARF", "across and up", 0.2),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        what="round cup with three pins, two screw lobes",
        c="photo",
        src="REARF+RCORN",
        tol=0.4,
        solids=lobes(-3.0, 1.0)
        + [
            dict(
                rz=[[11.2, -2.5], [11.2, -1.3], [11.0, -1.1], [8.5, -1.1], [8.3, -1.4], [8.3, -5.6], [11.2, -5.6], [11.2, -2.5]],
                colour="#26262a",
            ),
            dict(cyl=[16.6, 0.1], at=[0, 0, -5.7], colour="#070708"),
        ]
        + [
            dict(cyl=[2.3, 3.6], bevel=0.5, at=[x, y, -5.6], colour="#d8b468", metal=True)
            for x, y in ((-4, -0.4), (4, -0.4), (0, 3.6))
        ]
        + scr(-10.2, -10.2, -2.0)
        + scr(10.2, 10.2, -2.0),
    ),
    material="black plastic, gold pins",
    colour="#26262a",
    finish="satin",
    standard="xlr_male_pcb_neutrik_a",
    refs=[("REARF", "both sockets"), ("RCORN", "close-up"), ("M8", "names")],
    detail=["Black cup, three gold pins."],
    build=["Hole 25 mm with two screw lobes.", "Ring, deep black cup, three pins."],
    unknown=["depth of the cup"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=photo(8.35, "REARF", "outer ring", 0.2), protrude=photo(4.1, "RCORN", "end of the socket before the wall", 0.4)),
    dims=dict(
        black_ring_dia=photo(11.0, "REARF", "black collar", 0.3),
        hole_dia=photo(3.1, "REARF", "pin hole", 0.3),
        pitch=photo(14.0, "REARF", "white to red", 0.15),
    ),
    look=dict(type="socket", style="rca_white"),
    profile=dict(
        what="coloured insert in a metal sleeve on a black collar",
        c="photo",
        src="REARF+RCORN",
        tol=0.35,
        solids=[
            dict(cyl=[6.6, 6.9], at=[0, 0, -3.0], bevel=0.2),
            dict(
                rz=[[3.25, -3], [4.17, -3], [4.17, 3.9], [4.0, 4.1], [3.4, 4.1], [3.25, 3.9], [3.25, -3]],
                colour="#c9cbcd",
                metal=True,
            ),
            dict(cyl=[11.0, 0.8], at=[0, 0, -3.0], colour="#0b0b0c"),
            dict(cyl=[3.1, 0.05], at=[0, 0, 3.9], colour="#050505"),
        ],
    ),
    material="nickel sleeve, coloured plastic",
    colour="#e8e8e4",
    finish="bright",
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    refs=[("REARF", "twelve sockets"), ("RCORN", "close-up of the INPUT block"), ("REALR", "real unit")],
    detail=["White for left, red for right."],
    build=["Sleeve 8.35 mm, insert, pin hole, black collar."],
    unknown=[],
)


def ringplate(cols):
    return dict(xy=None)


P.part(
    "rca_plate",
    "Light grey plate under the RCA sockets, one pair",
    "panel",
    dict(
        w=photo(12.8, "REARF", "ring of plate round one socket", 0.3),
        d=photo(27.0, "REARF", "ring of plate round both sockets", 0.3),
        h=est(1.0, "sheet", 0.4),
    ),
    dims=dict(below_wall=photo(2.4, "RCORN", "plate below the wall", 0.5)),
    look=dict(type="plate"),
    profile=dict(
        what="two discs joined by a neck",
        c="photo",
        src="REARF",
        tol=0.3,
        solids=[
            dict(cyl=[12.9, 1.0], at=[0, -7, 0]),
            dict(cyl=[12.9, 1.0], at=[0, 7, 0]),
            dict(box=[5.8, 11, 1.0], at=[0, 0, 0]),
        ],
    ),
    material="metal (est)",
    colour=GREY,
    finish="satin light grey",
    refs=[("REARF", "plates seen through the openings"), ("RCORN", "plate below the wall")],
    detail=["The wall is cut in the shape of a clover leaf; the plate shows as a light ring round every socket."],
    build=["Flat plate 2.4 mm below the wall."],
    unknown=["whether it is metal"],
)
P.part(
    "rca_neck",
    "Light grey plate between two pairs, or beside one",
    "panel",
    dict(
        w=photo(8.8, "REARF", "bridge with the screw", 0.5),
        d=photo(5.8, "REARF", "bridge with the screw", 0.4),
        h=est(1.0, "sheet", 0.4),
    ),
    look=dict(type="plate"),
    material="metal (est)",
    colour=GREY,
    finish="satin light grey",
    refs=[("REARF", "bridge under the screw"), ("RCORN", "close-up")],
    build=["Small bridge, same level as the rings."],
    unknown=[],
)
P.part(
    "rca_screw",
    "Screw of an RCA block",
    "screw",
    dict(dia=photo(5.8, "REARF", "head", 0.3), h=est(1.8, "round head", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.8, "REARF", "cross recess", 0.3)),
    profile=dict(
        what="round head with a cross recess",
        c="photo",
        src="REARF",
        tol=0.3,
        solids=[dict(rz=[[2.9, 0], [2.9, 0.8], [2.3, 1.5], [1.2, 1.8], [0, 1.8]])] + cross(2.8, 1.3),
    ),
    material="steel",
    colour="#3a3a3e",
    finish="black, half glossy",
    standard="screw_pan_phillips_iso7045",
    refs=[("REARF", "four screws"), ("RCORN", "close-up")],
    build=["Pan head on the grey plate."],
    unknown=["thread"],
)
P.part(
    "ground",
    "PHONO GROUND terminal",
    "terminal",
    dict(dia=photo(9.8, "REARF", "knurled cap", 0.3), protrude=photo(10.7, "RCORN", "tip", 0.4)),
    dims=dict(
        rim_out=photo(9.6, "RCORN", "front edge of the knurl", 0.4),
        knurl_len=photo(3.8, "RCORN", "toothed part", 0.5),
        collar_dia=photo(6.6, "RCORN", "neck", 0.5),
    ),
    look=dict(type="terminal", style="ground"),
    profile=dict(
        rz=[
            [0, 0],
            [4.6, 0],
            [4.6, 1.0],
            [3.3, 1.2],
            [3.3, 5.6],
            [4.7, 5.8],
            [4.9, 6.1],
            [4.9, 9.3],
            [4.6, 9.6],
            [2.0, 10.3],
            [0.9, 10.7],
            [0, 10.7],
        ],
        c="photo",
        src="RCORN",
        tol=0.4,
    ),
    material="nickel-plated metal",
    colour="#d5d6d8",
    finish="bright, fine teeth round the cap",
    standard="ground_terminal_knurled_din464_m4",
    refs=[("RCORN", "side view"), ("REARF", "from behind"), ("M8", "name")],
    detail=["Slightly pointed face with circular marks.", "It sticks out furthest at the rear."],
    build=["Turn the outline.", "Fine teeth on the cap."],
    unknown=["number of teeth"],
)
P.part(
    "jack_trs",
    "6.35 mm jack in a sunk collar",
    "socket",
    dict(dia=photo(10.6, "FCORN+FRONTF", "black bush", 0.3), protrude=est(0.1, "level with the wall", 0.2)),
    dims=dict(recess_dia=photo(11.8, "FCORN+REARF", "hole in the wall", 0.3), hole_dia=photo(6.4, "FRONTF", "plug hole", 0.2)),
    look=dict(type="socket", style="jack_6_35 black"),
    profile=dict(
        what="black bush sunk in the wall",
        c="photo",
        src="FCORN",
        tol=0.35,
        solids=[
            dict(rz=[[3.2, -5.8], [5.3, -5.8], [5.3, -0.5], [5.0, -0.1], [4.2, -0.1], [3.2, -1.0], [3.2, -5.8]]),
            dict(cyl=[6.4, 0.1], at=[0, 0, -5.9], colour="#020202"),
        ],
    ),
    material="black plastic",
    colour="#19191c",
    finish="satin",
    standard="jack-6.35-panel",
    refs=[("FCORN", "AUX IN close up"), ("FRONTF", "three jacks"), ("REARF", "BOOTH OUT")],
    build=["Hole 11.8 mm, bush 10.6 mm, plug hole 6.4 mm."],
    unknown=[],
)
P.part(
    "jack_mini",
    "3.5 mm jack in a sunk collar",
    "socket",
    dict(dia=photo(6.8, "FCORN+FRONTF", "black bush", 0.3), protrude=est(0.1, "level with the wall", 0.2)),
    dims=dict(recess_dia=photo(8.4, "FCORN+FRONTF", "hole in the wall", 0.3), hole_dia=photo(3.6, "FRONTF", "plug hole", 0.2)),
    look=dict(type="socket", style="jack_3_5 black"),
    profile=dict(
        what="black bush sunk in the wall",
        c="photo",
        src="FCORN",
        tol=0.35,
        solids=[
            dict(rz=[[1.8, -5.8], [3.4, -5.8], [3.4, -0.5], [3.1, -0.1], [2.6, -0.1], [1.8, -0.8], [1.8, -5.8]]),
            dict(cyl=[3.6, 0.1], at=[0, 0, -5.9], colour="#020202"),
        ],
    ),
    material="black plastic",
    colour="#19191c",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("FCORN", "AUX IN STEREO close up"), ("FRONTF", "two jacks")],
    build=["Hole 8.4 mm, bush 6.8 mm, plug hole 3.6 mm."],
    unknown=[],
)
P.part(
    "midi",
    "MIDI OUT socket",
    "socket",
    dict(dia=photo(13.2, "REARF", "black insert", 0.3), protrude=est(0.1, "below the wall", 0.2)),
    dims=dict(
        funnel_dia=photo(20.2, "REARF+USBC", "outer edge of the funnel", 0.3),
        funnel_depth=photo(4.0, "USBC", "depth of the slope", 0.7),
        funnel_dia_inside=photo(16.4, "REARF", "inner edge of the funnel", 0.4),
    ),
    look=dict(type="socket", style="din"),
    profile=dict(
        what="five-pin socket at the bottom of a funnel in the wall",
        c="photo",
        src="REARF+USBC",
        tol=0.5,
        solids=[
            dict(cyl=[16.3, 0.6], at=[0, 0, -7.4], colour="#0d0d0f"),
            dict(cyl=[13.2, 3.0], at=[0, 0, -7.0], colour="#2a2a2e"),
        ]
        + [
            dict(
                cyl=[1.6, 0.05],
                at=[round(4.4 * math.sin(math.radians(a)), 2), round(-4.4 * math.cos(math.radians(a)), 2), -4.0],
                colour="#020202",
            )
            for a in (-90, -45, 0, 45, 90)
        ]
        + [
            dict(box=[2.6, 1.4, 0.05], at=[0, 6.0, -4.0], colour="#020202"),
            dict(box=[8.6, 1.4, 1.4], at=[0, -7.4, -6.0], colour="#c2c4c6", metal=True),
        ],
    ),
    material="black plastic, plated shield",
    colour="#2a2a2e",
    finish="satin",
    standard="din_5_pcb_lumberg_0105_05",
    refs=[("REARF", "straight on"), ("USBC", "funnel at an angle"), ("M8", "name")],
    build=["Round funnel in the wall.", "Insert with five holes in a half circle and a key slot below; shield strip above."],
    unknown=["depth of the insert"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.0, "REARF", "shell", 0.2),
        hgt=photo(10.7, "REARF", "shell", 0.2),
        protrude=est(0.1, "level with the wall", 0.2),
    ),
    dims=dict(
        opening_in_wall_w=photo(13.2, "REARF", "dark gap", 0.3),
        opening_in_wall_h=photo(12.2, "REARF", "dark gap", 0.3),
        tongue_w=photo(5.6, "REARF", "tongue", 0.3),
        tongue_h=photo(3.2, "REARF", "tongue", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        what="metal shell with bevelled lower corners inside and a tongue",
        c="photo",
        src="REARF",
        tol=0.3,
        solids=[
            dict(box=[12.0, 10.7, 5.6], r=0.4, at=[0, 0, -5.7]),
            dict(
                xy=[[-4.3, -4.0], [4.3, -4.0], [4.3, 1.9], [2.4, 4.0], [-2.4, 4.0], [-4.3, 1.9]], h=9, at=[0, 0, -5.0], cut=True
            ),
            dict(box=[12, 10.7, 0.1], at=[0, 0, -5.4], colour="#050505"),
            dict(box=[5.6, 3.2, 4.4], at=[0, 0, -5.4], colour="#18181a"),
        ],
    ),
    material="plated steel shell",
    colour="#c9cbce",
    finish="bright",
    standard="usb-b-receptacle",
    refs=[("REARF", "both sockets"), ("USBC", "close-up"), ("M8", "names")],
    detail=["The two slanted corners point down."],
    build=["Shell, dark inside, tongue."],
    unknown=[],
)
P.part(
    "power",
    "POWER switch, push key",
    "switch",
    dict(
        w=photo(6.5, "REARF", "key", 0.2),
        hgt=photo(12.0, "REARF", "key", 0.3),
        protrude=photo(5.0, "USBC", "end of the key before the wall, standby position", 0.5),
    ),
    dims=dict(well_w=photo(9.6, "REARF", "dark opening", 0.3), well_h=photo(14.0, "REARF", "dark opening", 0.3)),
    look=dict(type="switch", style="push"),
    profile=dict(
        what="rectangular push key",
        c="photo",
        src="USBC",
        tol=0.4,
        solids=[dict(box=[6.5, 12.0, 9.5], r=0.5, bevel=0.4, at=[0, 0, -4.5])],
    ),
    material="black plastic",
    colour="#2b2b2f",
    finish="satin",
    motion=dict(kind="press, stays in", axis="y", travel_mm=est(3, "the ON sign shows the key lower than the STANDBY sign", 1)),
    refs=[("USBC", "key at an angle"), ("REARF", "straight on"), ("M8", "name")],
    build=["Key in a dark opening."],
    unknown=["stroke"],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(w=photo(9.4, "REARF", "body", 0.3), hgt=photo(11.2, "REARF", "body", 0.3), protrude=est(0.1, "below the wall", 0.2)),
    dims=dict(
        opening_in_wall_w=photo(10.2, "REARF", "opening", 0.3),
        opening_in_wall_h=photo(12.0, "REARF", "opening", 0.3),
        hole_dia=photo(6.4, "REARF", "plug hole", 0.3),
        hole_above_middle=photo(-1.5, "REARF", "the hole lies low", 0.4),
        pin_dia=est(2.1, "usual 5.5 x 2.1 mm plug", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    profile=dict(
        what="square body with a low round hole and a centre pin",
        c="photo",
        src="REARF",
        tol=0.4,
        solids=[
            dict(box=[9.4, 11.2, 5.0], r=0.3, at=[0, 0, -5.8]),
            dict(cyl=[6.4, 9], at=[0, 1.5, -5.0], cut=True),
            dict(cyl=[6.4, 0.1], at=[0, 1.5, -5.4], colour="#030303"),
            dict(cyl=[2.1, 3.6], at=[0, 1.5, -5.4], bevel=0.4, colour="#c9cbce", metal=True),
        ],
    ),
    material="black plastic",
    colour="#36363b",
    finish="satin",
    standard="dc_jack_pcb_5_5x2_1",
    refs=[("REARF", "straight on"), ("USBC", "at an angle"), ("M8", "name")],
    build=["Body, plug hole, bright pin."],
    unknown=["plug size"],
)
P.part(
    "lock",
    "Security slot",
    "socket",
    dict(w=photo(3.4, "REARF", "slot", 0.2), hgt=photo(7.6, "REARF", "slot", 0.2), recess=est(5, "dark, no floor visible", 2)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        what="dark floor of the slot",
        c="photo",
        src="REARF",
        tol=0.3,
        solids=[dict(box=[3.4, 7.6, 0.1], r=1.6, at=[0, 0, -4.9], colour="#030303")],
    ),
    material="opening in the case",
    colour="#030303",
    finish="dark",
    standard="kensington-slot",
    refs=[("REARF", "slot"), ("RCORN", "slot near the corner")],
    build=["Slot with round ends cut into the wall."],
    unknown=["depth"],
)
P.part(
    "cord_hook",
    "Cord hook",
    "panel",
    dict(
        w=photo(24.0, "REARF+USBC", "front bar", 0.3),
        hgt=photo(9.5, "REARF+USBC", "front bar", 0.3),
        protrude=photo(8.0, "USBC", "outer face of the bar", 0.6),
    ),
    dims=dict(
        hole_dia=photo(7.0, "REARF", "screw hole", 0.3),
        bar_thickness=photo(2.6, "USBC", "edge of the bar", 0.5),
        stem_w=photo(9, "USBC", "foot in the middle", 1.5),
        prong_w=photo(2.6, "REARF", "small prong above", 0.3),
        prong_top_above_bar=photo(3.8, "REARF", "prong above the bar", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        what="bar that stands on a short foot, so that the cord goes round behind it",
        c="photo",
        src="USBC+REARF",
        tol=0.6,
        solids=[
            dict(box=[24, 9.5, 2.6], r=0.6, bevel=0.4, at=[0, 0, 5.4]),
            dict(box=[9, 9, 5.6], r=0.6, at=[0, 0, 0]),
            dict(cyl=[7.0, 12], at=[-0.2, 0.2, 2.4], cut=True),
            dict(cyl=[6.9, 0.1], at=[-0.2, 0.2, 2.3], colour="#0c0c0d"),
            dict(box=[2.6, 5.0, 2.4], r=0.3, at=[-1.2, -6.2, 5.4]),
            dict(box=[1.2, 3.5, 5.6], at=[-11.2, 0, 0]),
            dict(box=[1.2, 3.5, 5.6], at=[11.2, 0, 0]),
        ]
        + scr(-0.2, 0.2, 2.4),
    ),
    material="ABS (est)",
    colour="#2b2b30",
    finish="fine texture",
    refs=[("USBC", "hook at an angle"), ("REARF", "straight on"), ("REALR", "real unit")],
    detail=[
        "A round hole in the bar gives access to its screw.",
        "Two small tabs at the ends and a prong above keep the cord in.",
    ],
    build=["Bar, foot, screw hole, prong, two tabs."],
    unknown=["exact shape behind the bar"],
)

# ---- front pieces ----------------------------------------------------------------------------------------------------------
P.part(
    "front_knob",
    "Low front knob (LEVEL, MIXING, CURVE)",
    "knob",
    dict(dia=photo(10.6, "FCORN+FRONTF", "foot in its hole", 0.3), protrude=photo(6.4, "FCORN", "face before the wall", 0.4)),
    dims=dict(
        recess_dia=photo(12.8, "FRONTF+FCORN", "hole in the wall", 0.2),
        cap_dia=photo(10.0, "FCORN", "face", 0.3),
        knurl_count=est(40, "as on the small top knobs", 8),
    ),
    look=dict(type="knob", style="smooth", body_color="#1a1a1d", cap_color="#3c3c43"),
    profile=dict(
        what="low knob with a toothed edge and a slightly domed face; white line on the edge",
        c="photo",
        src="FCORN",
        tol=0.4,
        solids=[dict(rz=[[0, -2.5], [5.3, -2.5], [5.05, 4.2], [4.95, 5.7], [4.4, 6.2], [0, 6.4], [0, -2.5]])]
        + [
            dict(
                box=[0.4, 0.5, 1.8],
                at=[round(4.98 * math.sin(a), 3), round(-4.98 * math.cos(a), 3), 3.9],
                turn=round(math.degrees(a), 2),
            )
            for a in [2 * math.pi * (i + 0.5) / 40 for i in range(40)]
        ]
        + [
            dict(box=[1.0, 1.9, 0.5], r=0.2, at=[0, -4.05, 5.95], colour="#ecebe7"),
            dict(box=[1.0, 0.5, 5.8], at=[0, -5.05, 0.2], colour="#ecebe7"),
        ],
    ),
    material="plastic",
    colour="#1a1a1d",
    finish="satin, grey half-gloss face",
    motion=dict(kind="rotate", axis="y", range_deg=photo(300, "FRONTF", "end dots", 5)),
    refs=[("FCORN", "AUX LEVEL at an angle"), ("FRONTF", "four knobs")],
    build=["Turn the outline.", "Forty teeth.", "White line on the edge."],
    unknown=["how far it goes into the case"],
)
P.part(
    "front_switch",
    "Front slide switch in a sunk field",
    "switch",
    dict(
        w=photo(17.8, "FRONTF+FCORN", "sunk field", 0.3),
        hgt=photo(10.6, "FRONTF+FCORN", "sunk field", 0.3),
        protrude=est(0.1, "nothing stands before the wall", 0.2),
    ),
    dims=dict(
        field_depth=photo(1.8, "FCORN+XFADE", "floor of the field", 0.4),
        slot_w=photo(11.2, "FRONTF", "dark slit", 0.3),
        slot_h=photo(6.5, "FRONTF", "dark slit", 0.3),
        lever_w=photo(4.4, "FRONTF", "lever", 0.3),
        lever_h=photo(5.8, "FRONTF", "lever", 0.3),
        step_mm=photo(3.8, "FRONTF", "dots above", 0.15),
    ),
    look=dict(type="switch", style="slide", shape="slide"),
    profile=dict(
        what="lever with a white line in a dark slit; middle position",
        c="photo",
        src="FCORN",
        tol=0.4,
        solids=[
            dict(box=[11.1, 6.4, 0.1], at=[0, 0, -4.9], colour="#060607"),
            dict(box=[4.4, 5.8, 4.7], r=0.3, bevel=0.3, at=[0, 0, -4.8]),
            dict(box=[1.0, 4.2, 0.08], at=[0, 0, -0.12], colour="#eceef0"),
        ],
    ),
    material="plastic",
    colour="#4a4a50",
    finish="satin",
    motion=dict(kind="slide", axis="x", steps="3 (SPLIT/STEREO: 2)", travel_mm=photo(7.6, "FRONTF", "outer dots", 0.3)),
    refs=[("FCORN", "AUX IN switch"), ("XFADE", "CROSS FADER switches"), ("FRONTF", "six switches")],
    build=["Field 18 x 10.8 mm sunk 1.8 mm, slit, lever with a white line."],
    unknown=["depth of the slit"],
)

# ---- places: chassis --------------------------------------------------------------------------------------------------------
Z2 = H - 2.0
mid = lambda a, b, s="TOP", tol=0.3: photo(round((a + b) / 2, 2), s, "middle of the panel", tol)
P.place("case", "body", mid(0, 474), mid(0, 316), 0)
for s, x in (("left", (2.3, 155.8)), ("right", (318.5, 472.0))):
    P.place("corner_panel", f"corner_{s}", mid(*x), mid(0.8, 61.2), Z2, parent="body")
    P.place("deck_panel", f"deck_{s}", mid(*x), mid(62.0, 315.2), Z2, parent="body")
P.place("mixer_plate", "mixer_plate", t(237.1, "middle between the grooves", 0.2), mid(3.6, 274.8), Z2, parent="body")
P.place("crossfader_plate", "crossfader_plate", t(237.1, "middle between the grooves", 0.2), mid(277.5, 312.3), Z2, parent="body")
P.place(
    "strip", "strip_rear", t(237.1, "middle", 0.2), t(1.7, "strip behind the mixer plate, 2.4 mm wide", 0.4), Z2, parent="body"
)
P.place("strip", "strip_middle", t(237.1, "middle", 0.2), t(276.1, "rib between the plates", 0.2), Z2, parent="body")
P.place("strip", "strip_front", t(237.1, "middle", 0.2), t(314.0, "strip before the crossfader plate", 0.4), Z2, parent="body")
for i, x in enumerate((71.1, 237.2, 404.4)):
    for q, y in (("front", 304), ("rear", 12)):
        P.place(
            "foot",
            f"foot_{q}_{i + 1}",
            photo(x, "FRONTF+REARF", "middle of the strip", 0.5),
            est(y, "the strips stand 4 to 8 mm in from the edge on the photo from below", 4),
            0,
            parent="body",
        )
SN = {f["id"]: f for f in json.load(open(f"{P.raw}/work/snap-top.json"))["features"]}
for i in range(1, 15):
    f = SN.get(f"screw{i}")
    if f:
        P.place(
            "plate_screw",
            f"plate_screw_{i}",
            t(round(f["x"] + 1.5, 2), "ring of the screw hole", 0.2),
            t(round(f["y"] + 0.1, 2), "ring of the screw hole", 0.2),
            H - 1.7,
            face="top",
            parent="mixer_plate",
        )
for i, (x, z) in enumerate(((443, 27), (345.2, 20), (306, 27), (186.2, 27.2))):
    a, b = RX(x, z)
    P.place("wall_screw", f"rear_screw_{i + 1}", a, est(1.5, "in its sunk ring", 0.5), b, face="rear", parent="body")
for i, (x, z) in enumerate(((51.8, 20.7), (416.6, 20.7))):
    a, b = FX(x, z)
    P.place("wall_screw", f"front_screw_{i + 1}", a, D - 1.2, b, face="front", parent="body")
for n, x in RCAX.items():
    a, b = RX(x, 27)
    P.place("rca_plate", f"rear.plate_{n}", a, est(3.4, "below the wall", 0.5), b, face="rear", parent="body")
for n, x, s in (("input_a", 365.3, 364.8), ("input_b", 325.1, 324.8), ("master", 230.0, 227.0), ("zone", 172.0, 168.7)):
    a, b = RX(x, 27.3)
    P.place("rca_neck", f"rear.neck_{n}", a, est(3.4, "below the wall", 0.5), b, face="rear", parent="body")
    a, b = RX(s, 27.3)
    P.place("rca_screw", f"rear.block_screw_{n}", a, est(2.3, "on the grey plate", 0.5), b, face="rear", parent="body")

# ---- places: decks (the right deck repeats the left one, 316.1 mm further) ------------------------------------------------------
LEG = lambda s, w, light: dict(cap_text=w, light=light)
MODE = (
    ("hot_cue", "HOT CUE", "CUE LOOP", "#f7ebf6", 53.4),
    ("auto", "AUTO", "ROLL", "#a9defc", 73.95),
    ("manual", "MANUAL", "SAVED LOOP", "#cfe9a8", 94.55),
    ("slicer", "SLICER", "SLICER LOOP", "#ff5a6e", 115.2),
    ("sampler", "SAMPLER", "PITCH PLAY", "#f28cf0", 135.8),
)
PADC = ("#fe6a70", "#ff9b57", "#7f9cff", "#f3f0a0", "#90f0ac", "#f28cf5", "#6fe0f5", "#cf9bff")
PADL = {4: "IN", 5: "OUT", 6: "EXIT", 7: "ON/OFF"}
for s, dx, a, b in (("deck_left", 0.0, 1, 3), ("deck_right", DXF, 2, 4)):
    q = lambda x, y, tol=0.2: at(round(x + dx, 2), y, tol)
    m = dict(manual_ref="deck section")
    L = dx == 0
    P.put("key_pc", f"{s}.pc_a", q(20.25, 75.1), s, "Computer A", cap_text="A", group_label="PC", **m)
    P.put("key_pc", f"{s}.pc_b", q(50.35, 75.1), s, "Computer B", cap_text="B", group_label="PC", **m)
    P.put("encoder", f"{s}.select", q(35.3, 88.2), s, "Select, push to load", label="SELECT", sublabel="PUSH LOAD", **m)
    P.put("key_medium", f"{s}.back", q(22.14, 105.37), s, "Back", cap_text="BACK", sublabel="VIEW" if L else "AREA", **m)
    P.put("key_medium", f"{s}.prep", q(48.4, 105.37), s, "Prepare list", cap_text="A.PREP", sublabel="OPEN. PREP", **m)
    for i, x in enumerate((73.5, 93.6, 113.7)):
        P.put(
            "key_medium",
            f"{s}.fx{i + 1}",
            q(x, 105.37),
            s,
            f"Effect {i + 1}",
            cap_text=str(i + 1),
            light=R_,
            sublabel="FX SELECT",
            group_label=f"FX {a}",
            manual_ref="effects section",
        )
    P.put(
        "key_small",
        f"{s}.fx_ch1",
        q(73.48, 75.15),
        s,
        "Effect on channel 1",
        cap_text="CH1",
        sublabel="CH3",
        manual_ref="effects section",
    )
    P.put(
        "key_small",
        f"{s}.fx_ch2",
        q(113.6, 75.15),
        s,
        "Effect on channel 2",
        cap_text="CH2",
        sublabel="CH4",
        manual_ref="effects section",
    )
    P.put(
        "knob_large",
        f"{s}.fx_level",
        q(93.55, 88.5),
        s,
        "Effect level",
        label="LEVEL",
        sublabel="BEATS",
        manual_ref="effects section",
    )
    P.put("key_deck", f"{s}.deck", q(22.2, 124.4), s, f"Deck {a} / {b}", cap_text=f"{a}/{b}", label="DECK", sublabel="VINYL", **m)
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        q(139.7, 103.2),
        s,
        "Tempo slider",
        slot=dict(x=t(139.7 + dx, "slit", 0.2), y0=t(69.0, "slit", 0.3), y1=t(137.5, "slit", 0.3), w=t(3.0, "slit", 0.3)),
        **m,
    )
    P.put("jog_rim", f"{s}.jog", q(76.55, 176.33, 0.1), s, "Jog wheel", **m)
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        t(round(76.55 + dx, 2), "middle of the jog", 0.1),
        t(176.33, "middle of the jog", 0.1),
        H + photo(8.5, "MIXC+HERO", "its face is 9.1 mm above the panel", 0.25),
        parent=f"{s}.jog",
    )
    P.put("key_shift", f"{s}.shift", q(25.25, 232.65), s, "Shift", cap_text="SHIFT", **m)
    P.put("key_mode", f"{s}.sync", q(25.2, 247.75), s, "Sync", cap_text="SYNC", sublabel="OFF", **m)
    for i, w, u, c, x in MODE:
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            q(x, 247.77),
            s,
            f"{w.title()} mode",
            cap_text=w,
            sublabel=u,
            light=c,
            manual_ref="performance pad section",
            **(dict(group_label="LOOP") if i in ("auto", "manual") else {}),
        )
    P.put("key_range", f"{s}.range", q(138.78, 214.65), s, "Tempo range", cap_text="RANGE", sublabel="KEY", **m)
    P.put("key_range", f"{s}.param_down", q(121.65, 232.7), s, "Parameter down", cap_text="−", group_label="PARAMETER", **m)
    P.put("key_range", f"{s}.param_up", q(138.8, 232.7), s, "Parameter up", cap_text="+", group_label="PARAMETER", **m)
    P.put("key_transport", f"{s}.cue", q(25.3, 269.9), s, "Cue", cap_text="CUE", light="#ffbf55", **m)
    P.put("key_transport", f"{s}.play", q(25.3, 293.1), s, "Play / pause", cap_icon="play_pause", sublabel="STUTTER", **m)
    for i in range(8):
        P.put(
            "pad",
            f"{s}.pad{i + 1}",
            q((55.45, 81.55, 107.65, 133.8)[i % 4], (269.67, 292.73)[i // 4]),
            s,
            f"Pad {i + 1}",
            photo_color=PADC[i],
            label=PADL.get(i),
            manual_ref="performance pad section",
        )
# ---- places: mixer, microphones, display ---------------------------------------------------------------------------------------
COL = {3: 177.0, 1: 209.1, 2: 265.2, 4: 297.3}
MET = {3: 163.85, 1: 195.75, 2: 278.45, 4: 309.9}


def meter(id, x, name, **k):
    P.put(
        "meter",
        id,
        at(x, 84.0),
        "mixer",
        name,
        leds=dict(
            count=7,
            pitch=6.5,
            y0=65.2,
            columns=[x],
            w=1.7,
            d=4.6,
            colors=["#ff5058", "#ffab3c", "#ffab3c"] + ["#5ff0d0"] * 4,
            shape="rect",
        ),
        manual_ref="mixer section",
        **k,
    )


for c, x in COL.items():
    m = dict(manual_ref="mixer section")
    P.put(
        "input_switch",
        f"mixer.input_{c}",
        at(x - 0.05, 41.0),
        "mixer",
        f"Input switch, channel {c}",
        label=str(c),
        sublabel="LINE",
        **m,
    )
    P.put("knob_small", f"mixer.trim_{c}", at(x, 61.2), "mixer", f"Trim, channel {c}", label="TRIM", **m)
    for i, w, y in (("hi", "HI", 87.3), ("mid", "MID", 114.4), ("low", "LOW", 141.45), ("filter", "FILTER/FX", 170.5)):
        P.put("knob_large", f"mixer.{i}_{c}", at(x, y), "mixer", f"{w}, channel {c}", label=w, **m)
    P.put(
        "key_cue_ch",
        f"mixer.cue_{c}",
        at(x, 189.45),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_text="CUE",
        sublabel="VOCAL FX KEY",
        **m,
    )
    meter(f"mixer.meter_{c}", MET[c], f"Level, channel {c}")
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        at(x + 0.2, 212.2),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=t(x + 0.2, "slit", 0.2), y0=t(206.0, "slit", 0.3), y1=t(262.5, "slit", 0.3), w=t(3.2, "slit", 0.4)),
        **m,
    )
for i, w, y in (("master", "MASTER", 41.06), ("booth", "BOOTH", 127.2), ("zone", "ZONE", 155.28), ("sampler", "SAMPLER", 186.35)):
    P.put("knob_small", f"mixer.{i}", at(237.15, y), "mixer", f"{w.title()} level", label=w, manual_ref="mixer section")
meter("mixer.meter_l", 230.9, "Master level, left", label="L")
meter("mixer.meter_r", 243.0, "Master level, right", label="R")
P.put(
    "fader_cap",
    "mixer.crossfader",
    at(237.2, 294.9),
    "mixer",
    "Crossfader",
    cap=dict(
        w=t(9.2, "foot", 0.3),
        d=t(19.8, "foot", 0.3),
        h=photo(15.5, "FCORN", "upper edge", 0.4),
        color="#1a1a1d",
        finish="satin",
        line=True,
        line_color="#eceef0",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=t(294.9, "slit", 0.2), x0=t(212.3, "slit", 0.3), x1=t(262.4, "slit", 0.3), w=t(2.9, "slit", 0.3)),
    manual_ref="mixer section",
)
for r, y in ((1, 27.97), (2, 50.06)):
    P.put(
        "key_small",
        f"mic.on_{r}",
        at(20.35, y + 1.9),
        "mic",
        f"Microphone {r} on",
        cap_text="ON",
        label=str(r),
        manual_ref="mic section",
    )
    for i, w, x in (
        ("level", "LEVEL", 56.5),
        ("low", "LOW", 78.5),
        ("mid", "MID", 100.64),
        ("hi", "HI", 122.7),
        ("vocal_fx", "VOCAL FX", 144.85),
    ):
        P.put("knob_small", f"mic.{i}_{r}", at(x, y), "mic", f"Microphone {r}: {w.lower()}", label=w, manual_ref="mic section")
P.put(
    "key_small",
    "mic.duck",
    at(36.3, 29.95),
    "mic",
    "Duck: music gives way to the voice",
    cap_text="DUCK",
    manual_ref="mic section",
)
P.put("key_small", "mic.fx", at(36.3, 52.05), "mic", "Vocal effect on", cap_text="FX", manual_ref="mic section")
P.put(
    "lcd",
    "menu.display",
    (photo(367.3, "DISPC+TOP", "middle of the window", 0.15), photo(43.7, "DISPC+TOP", "middle of the window", 0.15)),
    "menu",
    "Display, two lines of 16 characters",
    screen=dict(x=367.3, y=43.7, w=56.5, d=11.2),
    manual_ref="display",
)
P.put("key_medium", "menu.menu", at(412.7, 43.1), "menu", "Menu", cap_text="MENU", manual_ref="display")
P.put("key_medium", "menu.exit", at(432.8, 43.1), "menu", "Exit", cap_text="EXIT", manual_ref="display")
P.put(
    "encoder",
    "menu.select",
    at(455.6, 43.6),
    "menu",
    "Select, push to enter",
    label="SELECT",
    sublabel="PUSH ENTER",
    manual_ref="display",
)
# ---- places: rear and front ----------------------------------------------------------------------------------------------------
r8 = dict(face="rear", manual_ref="rear panel")
f8 = dict(face="front", manual_ref="front panel")
P.put("lock", "rear.lock", RX(462.5, 34.2), "rear", "Security slot", **r8)
for i, (x, z), n in ((2, XF[0], "2"), (1, XF[1], "1")):
    P.put("xlr_female", f"rear.mic_{i}", RX(x, z), "rear", f"Microphone {i} in", label=n, group_label="MIC IN", **r8)
for n, u in (("ch4", "CH 4"), ("ch2", "CH 2"), ("ch1", "CH 1"), ("ch3", "CH 3")):
    for z, l, st in ((34, "L", "rca_white"), (20, "R", "rca_red")):
        P.put(
            "rca",
            f"rear.{n}_{l.lower()}",
            RX(RCAX[n], z),
            "rear",
            f'Input {u}, {"left" if l == "L" else "right"}',
            style=st,
            label=l,
            group_label="INPUT",
            **r8,
        )
P.put("ground", "rear.ground", RX(345.8, 34), "rear", "Phono ground", label="PHONO GROUND", **r8)
for (x, z), l in zip(XM, "RL"):
    P.put(
        "xlr_male", f"rear.master_xlr_{l.lower()}", RX(x, z), "rear", f"Master out, {l}", label=l, group_label="MASTER OUT", **r8
    )
for n, g in (("master", "MASTER OUT"), ("zone", "ZONE OUT")):
    for z, l, st in ((34, "L", "rca_white"), (20, "R", "rca_red")):
        P.put("rca", f"rear.{n}_{l.lower()}", RX(RCAX[n], z), "rear", f"{g.title()}, {l}", style=st, label=l, group_label=g, **r8)
for x, l in ((214.5, "R"), (196.5, "L")):
    P.put("jack_trs", f"rear.booth_{l.lower()}", RX(x, 20.2), "rear", f"Booth out, {l}", label=l, group_label="BOOTH OUT", **r8)
P.put("midi", "rear.midi", RX(129.9, 16), "rear", "MIDI out", label="MIDI OUT", **r8)
P.put("usb_b", "rear.usb_b", RX(107.5, 19.8), "rear", "USB, computer B", label="B", group_label="PC", **r8)
P.put("usb_b", "rear.usb_a", RX(89.2, 19.8), "rear", "USB, computer A", label="A", group_label="PC", **r8)
P.put("power", "rear.power", RX(65.8, 19.8), "rear", "Power, standby / on", label="POWER", **r8)
P.put("dc_in", "rear.dc", RX(45.2, 19.6), "rear", "DC in", label="DC IN", **r8)
a, b = RX(15.0, 35.7)
P.place("cord_hook", "rear.cord_hook", a, 0, b, face="rear", parent="body")
P.put("jack_mini", "front.phones_mini", FX(66.4, 23), "front", "Headphones, 3.5 mm", group_label="PHONES", **f8)
P.put("jack_trs", "front.phones", FX(84.7, 22.7), "front", "Headphones, 6.35 mm", group_label="PHONES", **f8)
for i, n, w in (
    ("level", "Headphones level", "LEVEL"),
    ("mixing", "Headphones mix, cue to master", "MIXING"),
    ("curve", "Crossfader curve", "CURVE"),
    ("aux", "Aux level", "LEVEL"),
):
    P.put("front_knob", f"front.{i}", FX(*KF[i]), "front", n, label=w, **f8)
for i, n, w in (
    ("split", "Headphones split or stereo", "STEREO"),
    ("ch3", "Crossfader side of channel 3", "CH 3"),
    ("ch1", "Crossfader side of channel 1", "CH 1"),
    ("ch2", "Crossfader side of channel 2", "CH 2"),
    ("ch4", "Crossfader side of channel 4", "CH 4"),
    ("aux", "Aux input: mic, mono, stereo", "MONO"),
):
    P.put("front_switch", f"front.switch_{i}", FX(SF[i], 21.3), "front", n, label=w, **f8)
P.put("jack_trs", "front.aux_l", FX(366.5, 22.7), "front", "Aux in, left", label="L", group_label="AUX IN", **f8)
P.put("jack_trs", "front.aux_r", FX(383.5, 22.7), "front", "Aux in, right", label="R", group_label="AUX IN", **f8)
P.put(
    "jack_mini", "front.aux_stereo", FX(401.5, 23), "front", "Aux in, 3.5 mm stereo", label="STEREO", group_label="AUX IN", **f8
)

# ---- printing on the top --------------------------------------------------------------------------------------------------------
INK, DIM, BOX, BOXT = "#e8e8ea", "#85868b", "#7b7c81", "#1c1c20"
r2 = lambda v: [round(float(x), 2) for x in v]


def word(s, b, dx=0.0, color=INK, **k):
    P.text(s, r2([b[0] + dx, b[1], b[2] + dx, b[3]]), k.pop("src", "TOP"), color=color, **k)


W_ = lambda s, i, **k: word(s, WT[i], **k)


def bar(x0, y0, x1, y1, mm, dx=0.0, color=INK, **k):
    P.print(
        "printed_line",
        r2([min(x0, x1) + dx, min(y0, y1), max(x0, x1) + dx, max(y0, y1)]),
        k.pop("src", "TOP"),
        points=[r2([x0 + dx, y0]), r2([x1 + dx, y1])],
        line_mm=mm,
        color=color,
        **k,
    )


def tag(s, b, dx=0.0, **k):
    r = r2([b[0] + dx, b[1], b[2] + dx, b[3]])
    P.print(
        "printed_box", r, "TOP", color=BOX, corner_r=0.1, note="grey field with dark letters: second use of the key with SHIFT"
    )
    h, c = r[3] - r[1], (r[0] + r[2]) / 2
    w = min(0.86 * (r[2] - r[0]), 0.58 * len(s) * 0.8 * h * 1.05)
    P.text(s, r2([c - w / 2, r[1] + 0.19 * h, c + w / 2, r[3] - 0.19 * h]), "TOP", color=BOXT)


def lit(s, i, on, color, dx=0.0):
    b = WT[i]
    word(s, b, dx, color, on=on, note="lettering of the key, lit")


def tri(x, y, s=1.55, face="top", src="TOP", up=-1):
    p = (
        [[x - s / 2, y - s / 2 * -up * -1], [x + s / 2, y - s / 2 * -up * -1], [x, y + s / 2 * -up * -1]]
        if face == "top"
        else [[x - s / 2, y + s / 2], [x + s / 2, y + s / 2], [x, y - s / 2]]
    )
    if face == "top":
        p = [[x - s / 2, y - s / 2], [x + s / 2, y - s / 2], [x, y + s / 2]]
    P.print(
        "printed_icon",
        r2([x - s / 2, y - s / 2, x + s / 2, y + s / 2]),
        src,
        face=face,
        icon="small triangle, point toward the knob",
        outline=[r2(q) for q in p],
        color=INK,
    )


def dots(pts, mm=0.95, face="top", src="TOP"):
    P.print(
        "printed_dots",
        r2(
            [
                min(p[0] for p in pts) - mm / 2,
                min(p[1] for p in pts) - mm / 2,
                max(p[0] for p in pts) + mm / 2,
                max(p[1] for p in pts) + mm / 2,
            ]
        ),
        src,
        face=face,
        points=[r2(p) for p in pts],
        dot_mm=mm,
        color=INK,
    )


pol = lambda x, y, r, a: [x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))]


def ring(x, y, r, gap, w, color, ticks=False, dot=True):
    P.print(
        "printed_arc",
        r2([x - r, y - r, x + r, y + r]),
        "TOP",
        centre=r2([x, y]),
        r_outer=round(r + w / 2, 2),
        color=color,
        arcs=[dict(a0=30 * i + gap, a1=30 * i + 30 - gap, w0=w, w1=w) for i in range(-5, 5)],
        note="ten arcs, degrees from the rear, clockwise",
    )
    if ticks:
        P.print(
            "printed_ticks",
            r2([x - r, y - r, x + r, y + r]),
            "TOP",
            centre=r2([x, y]),
            r0=round(r - 1.35, 2),
            r1=r,
            marks=[[30 * i + (gap if i >= 0 else 30 - gap - 30), w] for i in range(-4, 5)],
            color=color,
        )
    if dot:
        dots([pol(x, y, r + 0.05, -150), pol(x, y, r + 0.05, 150)], 1.0)


# microphone panel
P.brand(r2(WT[25]), "TOP", "maker logo")
P.print(
    "printed_icon",
    r2([77.3, 2.1, 80.0, 5.0]),
    "TOP",
    icon="power sign: open ring with a stroke",
    outline=[pol(78.65, 3.6, 1.2, a) for a in range(40, 321, 20)] + [pol(78.65, 3.6, 0.8, a) for a in range(320, 39, -20)],
    color=INK,
)
bar(78.65, 2.1, 78.65, 3.5, 0.4)
P.print(
    "printed_path",
    [65.0, 0.9, 76.4, 3.6],
    "TOP",
    points=[[65.0, 0.9], [65.0, 3.45], [76.4, 3.45]],
    line_mm=0.25,
    color=DIM,
    note="leads from the power switch at the rear to its sign",
)
W_("A", 18)
W_("B", 20)
P.print("printed_icon", r2(WT[19]), "TOP", icon="laptop", color=INK)
bar(91.6, 3.55, 96.6, 3.55, 0.25, color=DIM)
bar(101.2, 3.55, 106.7, 3.55, 0.25, color=DIM)
bar(8.12, 23.9, 8.12, 38.6, 0.5)
bar(8.12, 43.0, 8.12, 57.6, 0.5)
W_("MIC", 118)
W_("1", 55)
W_("2", 162)
P.print(
    "printed_box",
    [28.7, 23.8, 44.5, 57.3],
    "TOP",
    color="#57585e",
    corner_r=0.4,
    note="light field behind the two shared keys; two keys stand on it",
)
P.print("printed_box", [32.0, 38.9, 41.1, 42.5], "TOP", color="#26262a", corner_r=0.4)
W_("1&2", 119)
for r, y in ((0, 0.0), (1, 22.1)):
    for i in (32, 33, 34):
        b = WT[i]
        tri((b[0] + b[2]) / 2, b[1] + 0.8 + y)
    for a in (95, 97, 99, 101):
        dots([[WT[a][0] + 0.5, WT[a][1] + 0.5 + y], [WT[a + 1][0] + 0.5, WT[a + 1][1] + 0.5 + y]], 0.95)
    ring(144.85, 27.97 + 22.09 * r, 8.66, 3.4, 0.3, INK, True)
for s, i in (("LEVEL", 104), ("LOW", 109), ("MID", 110), ("HI", 111), ("VOCAL", 112), ("FX", 113)):
    W_(s, i)
bar(83.3, 38.2, 97.3, 38.2, 0.3, color=DIM)
bar(104.8, 38.2, 120.8, 38.2, 0.3, color=DIM)
for s, i, o in (
    ("ON", 56, "mic.on_1"),
    ("ON", 163, "mic.on_2"),
    ("DUCK", 57, "mic.duck"),
    ("FX", 164, "mic.fx"),
    ("MENU", 137, "menu.menu"),
    ("EXIT", 138, "menu.exit"),
):
    lit(s, i, o, G)
# display panel
P.brand([421.8, 6.7, 464.4, 17.1], "TOP", "software partner logo")
for s, a, b in (("3", 320.8, 322.0), ("1", 331.2, 332.3), ("INPUT", 341.7, 350.0), ("2", 359.1, 360.6), ("4", 369.9, 371.5)):
    word(s, [a, 2.7, b, 5.0])
for a, b in ((322.6, 330.6), (332.9, 341.0), (350.6, 358.5), (361.2, 369.3)):
    bar(a, 3.75, b, 3.75, 0.3, color=DIM)
for s, a, b in (("1", 398.4, 399.5), ("MIC", 409.3, 414.7), ("2", 424.2, 425.8)):
    word(s, [a, 3.05, b, 5.3])
for a, b in ((400.1, 408.5), (415.2, 423.5)):
    bar(a, 3.95, b, 3.95, 0.3, color=DIM)
W_("SELECT", 177)
W_("PUSH", 196)
W_("ENTER", 197)
FONT = {
    "S": "01110100011000001110000011000101110",
    "E": "11111100001000011110100001000011111",
    "T": "11111001000010000100001000010000100",
    "U": "10001100011000110001100011000101110",
    "P": "11110100011000111110100001000010000",
    "M": "10001110111010110101100011000110001",
    "A": "01110100011000110001111111000110001",
    "I": "01110001000010000100001000010001110",
    "N": "10001100011100110101100111000110001",
    "O": "01110100011000110001100011000101110",
    "L": "10000100001000010000100001000011111",
    "D": "11100100101000110001100011001011100",
}
for row, wtxt in ((40.65, "    MAIN    "), (46.6, "   SET UP   ")):
    pts = [
        [338.35 + 3.55 * (i + 2) + 0.3 + 0.58 * (k % 5), row - 2.15 + 0.715 * (k // 5)]
        for i, ch in enumerate(wtxt)
        if ch in FONT
        for k, v in enumerate(FONT[ch])
        if v == "1"
    ]
    P.print(
        "printed_dots",
        r2([min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)]),
        "DISPC",
        points=[r2(p) for p in pts],
        dot_mm=0.56,
        color="#e2ec5a",
        level=-3.9,
        on="menu.display",
        note="example words of our own in the 5 x 7 dot letters of the display; the dots are square, 0.52 mm",
    )
# decks
for dx, n, s in ((0.0, 1, "deck_left"), (DXF, 2, "deck_right")):
    L, wd = dx == 0, lambda q, i, **k: word(q, WT[i], dx, **k)
    P.print(
        "printed_path",
        r2([24.1 + dx, 67.8, 30.0 + dx, 69.7]),
        "TOP",
        points=[r2(p) for p in ([24.3 + dx, 69.5], [26.0 + dx, 68.05], [30.0 + dx, 68.05])],
        line_mm=0.4,
        color=INK,
    )
    P.print(
        "printed_path",
        r2([40.9 + dx, 67.8, 46.9 + dx, 69.7]),
        "TOP",
        points=[r2(p) for p in ([41.0 + dx, 68.05], [45.1 + dx, 68.05], [46.7 + dx, 69.5])],
        line_mm=0.4,
        color=INK,
    )
    P.print("printed_icon", r2([30.6 + dx, 66.3, 34.8 + dx, 69.8]), "TOP", icon="laptop", color=INK)
    wd("PC", 210)
    word(f"FX {n}", [89.8, 66.7, 97.5, 69.5], dx)
    bar(67.7, 68.15, 88.9, 68.15, 0.45, dx)
    bar(98.3, 68.15, 119.9, 68.15, 0.45, dx)
    wd("LEVEL", 233)
    wd("SELECT", 337)
    word("PUSH LOAD", WT[344], dx)
    for q, i in (
        ("BEATS", 257),
        ("CH3", 293),
        ("CH4", 295),
        ("VIEW" if L else "AREA", 466),
        ("OPEN. PREP", 467),
        ("FX SELECT", 468),
        ("FX SELECT", 469),
        ("FX SELECT", 470),
        ("VINYL", 561),
        ("KEY", 922),
        ("<PARAMETER 2>", 967),
        ("OFF", 1021),
        ("CUE LOOP", 1022),
        ("ROLL", 1023),
        ("SAVED LOOP", 1024),
        ("SLICER LOOP", 1007),
        ("PITCH PLAY", 1008),
        ("STUTTER", 1141),
    ):
        tag(q, WT[i], dx)
    b = WT[325]
    P.print("printed_box", r2([b[0] + dx, b[1], b[2] + dx, b[3]]), "TOP", color=INK, corner_r=0.7)
    P.print(
        "printed_box", r2([b[0] + 0.55 + dx, b[1] + 0.55, b[2] - 0.55 + dx, b[3] - 0.55]), "TOP", color="#26262a", corner_r=0.4
    )
    word("AUX", [110.9, 85.6, 116.9, 87.8], dx)
    ring(93.55 + dx, 87.95, 10.2, 3.4, 0.3, INK, True)
    wd("DECK", 519)
    word(f"{n}:", WT[541], dx, DIM)
    wd("GREEN", 542, color=DIM)
    word(f"{n + 2}:", WT[564], dx, DIM)
    wd("RED", 565, color=DIM)
    # tempo scale: 20 steps of 3.0 mm
    bar(125.1, 73.05, 127.2, 73.05, 0.45, dx)
    word("+", [125.0, 132.3, 127.2, 134.5], dx)
    dots([[126.15 + dx, 103.15]], 1.2)
    for i in range(21):
        y, mj = 73.05 + i * 3.008, i in (0, 10, 20)
        bar(128.3 if mj else 129.4, y, 137.5, y, 0.75 if mj else 0.45, dx, INK if mj else "#c4c5c9")
        bar(142.4 if mj else 142.8, y, 151.6 if mj else 150.9, y, 0.75 if mj else 0.45, dx, INK if mj else "#c4c5c9")
    # skip arrow beside the jog
    J = (76.55 + dx, 176.33)
    P.print(
        "printed_arc",
        r2([18 + dx, 200, 35.5 + dx, 223]),
        "TOP",
        centre=r2(J),
        r_outer=62.85,
        color=INK,
        arcs=[dict(a0=-138.0, a1=-112.6, w0=0.45, w1=0.45)],
        note="thin arrow that follows the jog, heads at both ends",
    )
    for a, d in ((-112.2, 1), (-138.4, -1)):
        tip, o, i = pol(*J, 62.62, a), pol(*J, 63.3, a - d * 2.6), pol(*J, 61.9, a - d * 2.6)
        P.print(
            "printed_icon",
            r2([min(tip[0], o[0], i[0]), min(tip[1], o[1], i[1]), max(tip[0], o[0], i[0]), max(tip[1], o[1], i[1])]),
            "TOP",
            icon="arrow head",
            outline=[r2(tip), r2(o), r2(i)],
            color=INK,
        )
    P.print(
        "printed_arc_text",
        r2([21 + dx, 210, 27 + dx, 217]),
        "TOP",
        text="SKIP",
        centre=r2(J),
        r_mm=65.4,
        from_deg=-122.3,
        to_deg=-128.4,
        size_mm=2.2,
        reads="from outside",
        color=INK,
    )
    word("+", [18.1, 204.0, 19.8, 205.7], dx)
    P.print(
        "printed_lines",
        r2([29.9 + dx, 220.3, 31.4 + dx, 221.8]),
        "TOP",
        points=[r2([30.0 + dx, 220.5, 31.3 + dx, 221.7])],
        line_mm=0.45,
        color=INK,
    )
    word("PARAMETER", [120.7, 224.8, 139.8, 227.1], dx)
    bar(115.6, 226.0, 119.8, 226.0, 0.45, dx)
    bar(140.6, 226.0, 144.8, 226.0, 0.45, dx)
    word("LOOP", [80.1, 239.7, 88.4, 242.1], dx)
    bar(65.5, 240.95, 79.3, 240.95, 0.45, dx)
    bar(89.2, 240.95, 103.1, 240.95, 0.45, dx)
    b = WT[1081]
    P.print("printed_box", r2([b[0] + dx, b[1], b[2] + dx, b[3]]), "TOP", color=BOX, corner_r=0.1)
    P.print(
        "printed_icon",
        r2([25.0 + dx, 280.3, 27.5 + dx, 282.2]),
        "TOP",
        icon="triangle to the left",
        outline=[r2(p) for p in ([25.0 + dx, 281.25], [27.5 + dx, 280.3], [27.5 + dx, 282.2])],
        color=BOXT,
    )
    bar(23.7, 280.3, 23.7, 282.2, 0.4, dx, BOXT)
    for q, i in (("IN", 1142), ("OUT", 1143), ("EXIT", 1144), ("ON/OFF", 1145)):
        wd(q, i)
    for q, i, o, c in (
        ("A", 253, "pc_a", O),
        ("B", 255, "pc_b", O),
        ("CH1", 256, "fx_ch1", G),
        ("CH2", 258, "fx_ch2", G),
        ("BACK", 431, "back", G),
        ("A.PREP", 432, "prep", G),
        ("1", 433, "fx1", R_),
        ("2", 434, "fx2", R_),
        ("3", 435, "fx3", R_),
        (f"{n}/{n + 2}", 562, "deck", G),
        ("SYNC", 992, "sync", G),
        ("HOT CUE", 993, "mode_hot_cue", "#f7ebf6"),
        ("AUTO", 994, "mode_auto", "#a9defc"),
        ("SLICER", 996, "mode_slicer", "#ff5a6e"),
        ("−", 952, "param_down", G),
        ("+", 953, "param_up", G),
        ("CUE", 1054, "cue", "#ffbf55"),
    ):
        lit(q, i, f"{s}.{o}", c, dx)
    for q, b, o, c in (
        ("MANUAL", [88.0, 246.6, 101.5, 249.1], "mode_manual", "#cfe9a8"),
        ("SAMPLER", [129.1, 246.6, 143.0, 249.1], "mode_sampler", "#f28cf0"),
        ("RANGE", [134.4, 213.4, 143.7, 215.9], "range", G),
        ("SHIFT", [20.7, 231.4, 29.8, 233.9], "shift", "#3a2018"),
    ):
        word(q, b, dx, c, on=f"{s}.{o}", note="lettering of the key")
    P.print(
        "printed_icon",
        r2([18.6 + dx, 291.1, 31.9 + dx, 295.1]),
        "TOP",
        on=f"{s}.play",
        icon="play and pause",
        outlines=[
            [r2(p) for p in q]
            for q in (
                [[18.6 + dx, 291.2], [23.4 + dx, 293.1], [18.6 + dx, 295.0]],
                [[23.6 + dx, 295.1], [24.5 + dx, 295.1], [26.9 + dx, 291.1], [26.0 + dx, 291.1]],
                [[28.1 + dx, 291.2], [29.5 + dx, 291.2], [29.5 + dx, 295.0], [28.1 + dx, 295.0]],
                [[30.4 + dx, 291.2], [31.8 + dx, 291.2], [31.8 + dx, 295.0], [30.4 + dx, 295.0]],
            )
        ],
        color=G,
    )
    # silver print on the touch plate
    arc = lambda r0, r1, a0, a1: [r2(pol(*J, r1, a0 + (a1 - a0) * i / 8)) for i in range(9)] + [
        r2(pol(*J, r0, a1 - (a1 - a0) * i / 8)) for i in range(9)
    ]
    out = (
        [arc(14.0, 19.6, 10 * i - 3.15, 10 * i + 3.15) for i in range(36)]
        + [arc(12.6, 12.95, 60 * i + 1.4, 60 * i + 58.6) for i in range(6)]
        + [arc(10.55, 12.9, 60 * i + s_, 60 * i + s_ + 1.6) for i in range(6) for s_ in (1.4, 57.0)]
        + [arc(8.0, 9.35, 60 * i + 2.5, 60 * i + 57.5) for i in range(6)]
        + [arc(3.5, 4.15, 60 * i + 6, 60 * i + 54) for i in range(6)]
        + [[r2(pol(*J, 3.05, a)) for a in range(0, 360, 10)]]
    )
    P.print(
        "printed_icon",
        r2([J[0] - 19.6, J[1] - 19.6, J[0] + 19.6, J[1] + 19.6]),
        "TOP",
        icon="silver centre print of the jog: 36 bars, three rings of six arcs, a disc",
        outlines=out,
        color="#d5d6da",
        level=9.12,
        note="metallic silver; lies on the touch plate",
    )
# mixer
for c, x, i in (
    (3, 177.0, (40, 168, 235, 221, 246, 412, 600, 712, 823, 824, 855, 875)),
    (1, 209.1, (41, 169, 393, 224, 247, 413, 592, 713, 825, 826, 856, 877)),
    (2, 265.2, (42, 171, 239, 227, 248, 414, 594, 717, 830, 831, 858, 881)),
    (4, 297.3, (43, 172, 241, 230, 249, 415, 595, 718, 832, 833, 859, 882)),
):
    W_(str(c), i[0], color="#a0a1ac")
    W_("TRIM", i[1])
    b = WT[i[2]]
    w0 = b[2] - b[0]
    word("-∞", [x - 9.1, 69.25, x - 4.5, 70.7])
    W_("+9", i[3])
    dots([[x - 4.1, 68.45], [x + 4.05, 68.45]], 0.95)
    for q, k in (("HI", 4), ("MID", 5), ("LOW", 6), ("FILTER/FX", 7), ("LOW", 8)):
        W_(q, i[k])
    word("HI", [x + 6.15, 180.65, x + 8.5, 182.4])
    lit("CUE", i[10], f"mixer.cue_{c}", G)
    tag("VOCAL FX KEY", WT[i[11]])
    for y in (87.13, 114.18, 141.26):
        ring(x, y, 9.79, 6.0, 0.42, "#9b9ca1")
        tri(x, y - 9.4, 1.7)
        word("-∞", [x - 9.3, y + 9.7, x - 4.6, y + 11.2])
        word("+6", [x + 5.3, y + 9.4, x + 8.2, y + 11.5])
    P.print(
        "printed_box",
        r2([x - 14.55, 162.4, x + 14.55, 178.4]),
        "TOP",
        color="#5b5f67",
        corner_r=0.1,
        note="grey field left and right of the filter ring",
    )
    dots([[x, 170.3]], 23.4)
    P.prints["top"][-1]["color"] = "#1f1f24"
    ring(x, 170.3, 10.55, 3.4, 0.32, INK, True)
    tri(x, 159.95, 1.7)
    for y in (212.1 + 4.5 * k for k in range(11)):
        mj = round((y - 212.1) / 4.5) in (0, 5, 10)
        bar(x - (11.65 if mj else 11.3), y, x - (1.95 if mj else 2.5), y, 0.85 if mj else 0.45, 0, INK if mj else "#8f9096")
        bar(x + (2.75 if mj else 2.75), y, x + (12.5 if mj else 11.5), y, 0.85 if mj else 0.45, 0, INK if mj else "#8f9096")
SW = {3: ("TR", 61, 62, 63), 1: ("PHONO", 64, 65, 66), 2: ("PHONO", 68, 69, 70), 4: ("OSC", 71, 72, 73)}
for c, (s0, a, b, d) in SW.items():
    x = COL[c] - 0.1
    W_(s0, a)
    W_("LINE", b)
    W_("PC", d)
    dots([[x - 3.85, 32.4], [x, 32.4], [x + 3.8, 32.4]], 0.9)
    l, r = (WT[a][0] + WT[a][2]) / 2, (WT[d][0] + WT[d][2]) / 2
    P.print(
        "printed_path",
        r2([l, 31.2, x - 4.4, 32.6]),
        "TOP",
        points=[r2([l, 31.2]), r2([l, 32.4]), r2([x - 4.4, 32.4])],
        line_mm=0.25,
        color=DIM,
    )
    P.print(
        "printed_path",
        r2([x + 4.4, 31.2, r, 32.6]),
        "TOP",
        points=[r2([x + 4.4, 32.4]), r2([r, 32.4]), r2([r, 31.2])],
        line_mm=0.25,
        color=DIM,
    )
for i in (35, 36):
    bar((WT[i][0] + WT[i][2]) / 2, 18.8, (WT[i][0] + WT[i][2]) / 2, 272.0, 0.4, color="#8f9096")
for x in (249.45, 281.65):
    bar(x, 18.6, x, 271.9, 0.4, color="#8f9096")
W_("MASTER", 67)
W_("L", 188)
W_("R", 189)
W_("OVER", 207)
W_("BOOTH", 503)
W_("ZONE", 669)
W_("SAMPLER", 799)
for y in (41.06, 127.2, 155.28, 186.35):
    ring(237.15, y, 8.24, 5.0, 0.4, "#9b9ca1")
    word("-∞", [228.2, y + 8.3, 232.8, y + 9.7])
    word("0", [242.0, y + 7.95, 243.5, y + 9.85])
for k in range(11):
    x, mj = 216.9 + 4.11 * k, k in (0, 5, 10)
    bar(x, 282.5 if mj else 282.95, x, 292.2, 0.8 if mj else 0.5)
    bar(x, 297.1, x, 306.8 if mj else 306.4, 0.8 if mj else 0.5)
W_("A", 1115)
W_("B", 1116)
P.brand(r2(WT[1151]), "TOP", "model name")

# ---- the boxes of the rear print were read with the top face at 51.35; it lies 0.4 higher
_T, _I, _B = P.text, P.print, P.brand


def up4(v):
    return [round(float(v[0]), 2), round(float(v[1]) + 0.4, 2)]


def box4(b):
    return [b[0], round(b[1] + 0.4, 2), b[2], round(b[3] + 0.4, 2)]


def lift(k):
    for n in ("points", "outline"):
        if n in k:
            k[n] = [up4(v) for v in k[n]]
    if "outlines" in k:
        k["outlines"] = [[up4(v) for v in o] for o in k["outlines"]]
    return k


def lifted(f):
    return lambda a, b, *c, **k: f(a, box4(b), *c, **lift(k)) if k.get("face") == "rear" else f(a, b, *c, **k)


P.text, P.print = lifted(_T), lifted(_I)
P.brand = lambda b, *c, **k: _B(box4(b), *c, **k) if k.get("face") == "rear" else _B(b, *c, **k)


# ---- printing on the rear and front ------------------------------------------------------------------------------------------------
def rw(s, i, **k):
    P.text(s, r2(WR[i]), "REARF", face="rear", color=INK, **k)


def rb(s, *b, **k):
    P.text(s, r2(b), "REARF", face="rear", color=k.pop("color", INK), **k)


def rl(p, mm=0.4, **k):
    P.print(
        "printed_path" if len(p) > 2 else "printed_line",
        r2([min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p)]),
        "REARF",
        face="rear",
        points=[r2(q) for q in p],
        line_mm=mm,
        color=INK,
        **k,
    )


for i in (5, 31, 48, 83, 90, 97, 104, 115, 125):
    b = WR[i]
    y = (b[1] + b[3]) / 2
    rl([[b[0], y], [b[2], y]], 0.5)
for s, i in (
    ("MIC IN", 15),
    ("2", 11),
    ("1", 24),
    ("INPUT", 40),
    ("CH 4", 34),
    ("CH 2", 38),
    ("CH 1", 44),
    ("CH 3", 45),
    ("LINE", 35),
    ("LINE", 46),
    ("MASTER OUT", 65),
    ("R", 55),
    ("L", 71),
    ("R", 80),
    ("BOOTH OUT", 86),
    ("R", 85),
    ("L", 88),
    ("ZONE OUT", 91),
    ("L", 94),
    ("R", 93),
    ("MIDI OUT", 100),
    ("B", 108),
    ("A", 113),
    ("POWER", 116),
    ("STANDBY", 114),
    ("ON", 119),
    ("DC IN", 126),
    ("PSB-1U", 127),
):
    rw(s, i)
rb("PHONO", 340.4, 41.6, 349.8, 43.6)
rb("GROUND", 339.6, 39.3, 350.6, 41.3)
for i in (36, 43):
    b = WR[i]
    rb("LINE/", b[0] + 1.0, b[1] + 2.25, b[2] - 1.0, b[3])
    rb("PHONO", b[0], b[1], b[2], b[1] + 1.95)
for x in (365.0, 325.1):
    rb("L", x - 0.55, 38.1, x + 0.55, 40.0)
    rb("R", x - 0.75, 13.8, x + 0.75, 15.7)
rb("L", 226.8, 37.75, 227.9, 39.65)
rb("2: HOT", 416.1, 7.0, 422.9, 8.65)
rb("1: GND", 396.3, 7.0, 403.3, 8.65)
rb("3: COLD", 395.3, 5.05, 403.3, 6.7)
rb("1: GND", 279.3, 6.65, 286.2, 8.25)
rb("2: HOT", 259.3, 6.65, 266.4, 8.25)
rb("3: COLD", 258.2, 4.65, 266.4, 6.3)
for x, z, male in ((410.3, 7.75, 0), (273.2, 7.35, 1)):
    c = lambda r, n=36: [r2([x + r * math.sin(2 * math.pi * i / n), z + r * math.cos(2 * math.pi * i / n)]) for i in range(n)]
    P.print(
        "printed_icon",
        r2([x - 4.1, z - 4.1, x + 4.1, z + 4.1]),
        "REARF",
        face="rear",
        icon="pin sign of the plug: two rings",
        outlines=[c(3.95), c(3.15)],
        line_mm=0.35,
        color=INK,
    )
    dots([[x - 1.8, z + 0.1], [x + 1.8, z + 0.1], [x, z - 1.85]], 1.4, "rear", "REARF")
    rl([[x + 2.2, z + 0.1], [x + 5.7, z + 0.1]], 0.3)
    rl([[x - 2.2, z + 0.1], [x - 6.4, z + 0.1]], 0.3)
    rl([[x - 0.4, z - 1.85], [x - 6.4, z - 1.85]], 0.3)
rb("TIP: HOT", 185.7, 7.0, 194.7, 8.55)
rb("RING: COLD", 184.8, 3.85, 197.2, 5.45)
rb("SLEEVE: GND", 213.2, 3.85, 226.6, 5.45)
P.print(
    "printed_icon",
    [198.4, 5.7, 213.2, 9.9],
    "REARF",
    face="rear",
    icon="jack plug seen from the side",
    outlines=[
        [[213.0, 6.6], [211.7, 6.6], [211.7, 9.0], [213.0, 9.0]],
        [[211.7, 5.8], [207.3, 5.8], [207.3, 9.8], [211.7, 9.8]],
        [[207.3, 6.9], [203.3, 6.9], [203.3, 8.9], [207.3, 8.9]],
        [[202.9, 6.7], [201.5, 6.7], [201.5, 9.1], [202.9, 9.1]],
        [[201.0, 6.8], [198.6, 7.9], [201.0, 9.0]],
    ],
    line_mm=0.35,
    color=INK,
)
rl([[198.4, 7.9], [195.2, 7.9]], 0.3)
rl([[202.2, 6.4], [202.2, 4.75], [197.6, 4.75]], 0.3)
rl([[205.0, 6.4], [205.0, 4.75], [212.8, 4.75]], 0.3)
P.print("printed_icon", [99.2, 31.2, 103.0, 34.35], "REARF", face="rear", icon="laptop", color=INK)
rb("PC", 94.25, 31.7, 97.9, 34.2)
for x in (107.8, 89.75):
    rl([[x - 3.3, 9.95], [x + 2.6, 9.95]], 0.35)
    dots([[x + 2.6, 9.95]], 1.3, "rear", "REARF")
    rl([[x + 1.6, 9.95], [x + 0.4, 11.1], [x - 1.0, 11.1]], 0.3)
    rl([[x + 0.6, 9.95], [x - 0.6, 8.8], [x - 1.8, 8.8]], 0.3)
    dots([[x - 1.2, 11.1], [x - 2.0, 8.8]], 0.9, "rear", "REARF")
P.print(
    "printed_icon",
    r2(WR[3]),
    "REARF",
    face="rear",
    icon="plain padlock",
    outlines=[
        [[449.5, 24.9], [453.1, 24.9], [453.1, 28.3], [449.5, 28.3]],
        [
            [452.3, 28.3],
            [452.3, 29.3],
            [451.8, 30.0],
            [450.8, 30.0],
            [450.3, 29.3],
            [450.3, 28.3],
            [450.8, 28.3],
            [450.8, 29.1],
            [451.8, 29.1],
            [451.8, 28.3],
        ],
    ],
    color=INK,
)
for b, up in ((WR[117], 0.8), (WR[118], 0.3)):
    P.print(
        "printed_icon",
        r2(b),
        "REARF",
        face="rear",
        icon="key sign: raised (standby) or pressed (on)",
        outline=[
            r2(p)
            for p in (
                [b[0], b[1]],
                [b[2], b[1]],
                [b[2], b[1] + 0.45],
                [b[2] - 0.8, b[1] + 0.45],
                [b[2] - 0.8, b[3]],
                [b[0] + 0.8, b[3]],
                [b[0] + 0.8, b[1] + 0.45],
                [b[0], b[1] + 0.45],
            )
        ],
        color=INK,
    )
P.brand(r2(WR[124]), "REARF", "line with the maker name: use only the maker adaptor", face="rear")
rb("ADAPTOR ONLY", *WR[123])
P.brand(r2(WR[96]), "REARF", "maker logo", face="rear")
P.brand([38.9, 39.3, 91.0, 42.8], "REARF", "model name", face="rear")


def fb(s, *b, **k):
    P.text(s, r2(b), "FRONTF", face="front", color=INK, **k)


def fl_(p, mm=0.4):
    P.print(
        "printed_path" if len(p) > 2 else "printed_line",
        r2([min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p)]),
        "FRONTF",
        face="front",
        points=[r2(q) for q in p],
        line_mm=mm,
        color=INK,
    )


for i in (3, 26, 60):
    b = WF[i]
    y = (b[1] + b[3]) / 2
    fl_([[b[0], y], [b[2], y]], 0.6)
for s, i in (
    ("PHONES", 14),
    ("LEVEL", 10),
    ("MIXING", 16),
    ("CUE", 15),
    ("CROSS FADER", 39),
    ("CH 3", 30),
    ("CH 1", 36),
    ("CURVE", 41),
    ("CH 2", 48),
    ("CH 4", 55),
    ("AUX IN", 69),
    ("LEVEL", 65),
    ("L", 70),
    ("R", 72),
    ("STEREO", 75),
    ("-∞", 8),
    ("-∞", 64),
):
    fb(s, *WF[i])
fb("0", 113.7, 13.0, 115.1, 14.9)
fb("0", 346.7, 13.2, 348.1, 15.0)
fb("MASTER", 136.8, 13.0, 147.7, 14.9)
fb("SPLIT", 148.9, 29.6, 156.1, 31.7)
fb("STEREO", 158.1, 29.6, 168.6, 31.7)
fb("MIC", 307.6, 29.7, 312.5, 31.75)
fb("MONO", 314.7, 29.7, 322.0, 31.75)
fb("STEREO", 323.1, 29.7, 333.6, 31.75)
for i in (27, 33, 46, 53):
    x = WF[i][0]
    fb("A", x, 29.6, x + 1.8, 31.7)
    fb("THRU", x + 3.55, 29.6, x + 10.6, 31.7)
    fb("B", x + 12.65, 29.6, x + 14.25, 31.7)
    fl_([[x + 0.8, 29.3], [x + 0.8, 28.1], [x + 2.8, 28.1]], 0.35)
    fl_([[x + 11.6, 28.1], [x + 13.5, 28.1], [x + 13.5, 29.3]], 0.35)
    dots([[x + 3.35, 28.1], [x + 7.15, 28.1], [x + 10.95, 28.1]], 0.95, "front", "FRONTF")
fl_([[152.3, 29.3], [152.3, 28.1], [154.6, 28.1]], 0.35)
dots([[155.2, 28.1], [158.85, 28.1]], 0.95, "front", "FRONTF")
fl_([[159.4, 28.1], [163.4, 28.1], [163.4, 29.3]], 0.35)
fl_([[309.8, 29.4], [309.8, 28.2], [313.4, 28.2]], 0.35)
dots([[314.05, 28.2], [317.9, 28.2], [321.65, 28.2]], 0.95, "front", "FRONTF")
fl_([[322.3, 28.2], [328.3, 28.2], [328.3, 29.4]], 0.35)
for i in ("level", "mixing", "curve", "aux"):
    x, z = fx_(KF[i][0]), fz_(*KF[i])
    dots([[x - 4.05, z - 7.15], [x + 4.05, z - 7.15]], 0.95, "front", "FRONTF")
tri(132.15, 30.95, 1.7, "front", "FRONTF")
P.print(
    "printed_lines",
    r2(WF[40]),
    "FRONTF",
    face="front",
    points=[r2([229.5, 12.9, 233.5, 14.6]), r2([229.5, 14.6, 233.5, 12.9])],
    line_mm=0.35,
    color=INK,
    note="sign for the soft curve",
)
fl_([[240.5, 12.8], [241.4, 14.6], [243.6, 14.6], [244.5, 12.8]], 0.35)

# ---- proof and words -----------------------------------------------------------------------------------------------------------
P.gaps = [
    "Bottom: no picture of the underside was found (looked for pictures on Reverb, eBay and Yahoo Auctions picture hosts, Audiofanzine, shops, reviews and the maker pages). Its screws, vents, rating plate and the depth of the six foot strips are open; one real photo shows a flat plate at a grazing angle.",
    "Left and right end: no straight picture was found; both ends show on the two rear corner close-ups and the two three-quarter views as plain textured walls without sockets or print.",
    "Inside: only a maker picture of a circuit board and one of the mixer without knobs; no service manual, exploded view or spare part page was found in the open.",
    "The maker keeps its press pictures, outline data and its own copy of the manual behind licence terms; these were not used. The manual was read on the copy that a shop publishes.",
    "Overall height comes out at 71.9 mm, published 73; overall depth at 333, published 331. The published sizes are rounded and the feet or a terminal may be counted in another way.",
    "Number of flutes and teeth on the knobs, depth of the LCD glass, of the fader slits and of the sockets behind the wall are read by eye.",
    "The top is built from separate panels; whether the rear corner panels and the walls are one moulding is judged from the missing joint.",
]
P.brief = dict(
    summary="Compact four-channel, two-deck controller in matt black with grey ribbed jogs, a satin mixer plate, a microphone section, a small character display and a very full rear wall.",
    start_from="Same maker family as the DJ-505 and DJ-202: the small knob (11.8 mm, top 9.3) and the flat keys (7.4 mm deep, 1.6 high) come close to the DJ-505; jogs, pads and tall knobs are those of this unit only. The DDJ-SX3 has a similar layout.",
    new_shapes=[
        "Jog with 60 straight ribs on a leaning side and a spun black plate with silver centre print.",
        "Small knobs with a toothed ring only under the domed top.",
        "Tall fluted knobs with a wide skirt and a white rib over the edge.",
        "Case with a flat ledge and a slope at both ends.",
        "RCA blocks on a light grey plate behind clover-shaped openings.",
        "Sunk 16 x 2 character display.",
        "Cord hook at the rear.",
    ],
)
P.play = [
    "DECK: switches a side between deck 1 and 3, or 2 and 4; green or red.",
    "PC A / PC B: which computer plays on this side.",
    "SELECT: turns through the library, press to load. BACK and A.PREP: library and prepare list.",
    "FX 1 to 3 with CH1, CH2 and LEVEL: effects per channel; with SHIFT channel 3, 4 and the beats.",
    "Jog: scratch on the plate, nudge on the rim, with SHIFT skip.",
    "RANGE, tempo slider and SYNC: speed. CUE and PLAY/PAUSE: transport.",
    "HOT CUE, AUTO, MANUAL, SLICER, SAMPLER choose what the eight pads do; PARAMETER changes a value of that mode.",
    "Input switch, TRIM, HI, MID, LOW, FILTER/FX, CUE and fader for each of four channels; order from the left 3, 1, 2, 4.",
    "MASTER, BOOTH, ZONE and SAMPLER: output levels.",
    "Two microphones with ON, LEVEL, LOW, MID, HI and VOCAL FX; DUCK lowers the music while someone speaks.",
    "Display with MENU, EXIT and SELECT: settings of the unit.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="Knob rings and key bevels have several close edges.")
for k, f in (
    ("MIXC", "mixer"),
    ("DISPC", "display"),
    ("FCORN", "frontcorner"),
    ("RCORN", "rearcorner"),
    ("PADSC", "pads"),
    ("USBC", "usb"),
    ("MICC", "mic"),
    ("HERO", "hero"),
    ("HERO2", "hero2"),
):
    if os.path.exists(f"{P.raw}/work/pcam-{f}.json"):
        P.camera_file(k, f"work/pcam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
