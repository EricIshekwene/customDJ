"""Rodec MX Modular, measured as the "Hybrid Performance" build. Run it from the packet folder:
     python3 tools/packet.py
It needs the private raw folder (pictures, work/*.json with the measured shapes). What is special here: the unit has two working faces,
the control deck (9.3 degrees) and the module bay (60.1 degrees). Every control carries its place on its own plate (on, uv), its true
place in the unit (x, y, z_base) and its tilt. All of that is made by pin(), set_() and words() below from the plate coordinates.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
import kit as K_
from kit import *

ID = "rodec-mx-modular"
RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID)
J = lambda n: json.load(open(f"{RAW}/work/{n}.json"))
FT = lambda n: {f["id"]: f for f in J(n)["features"]}


# ---- 0. a packet whose pieces may stand on tilted plates --------------------------------------------------------------------------
class Sloped(Packet):
    """x, y, z stay true unit coordinates; axis (where the height of the piece runs) and tilt_deg say the same turn in two ways"""

    tilts = {}

    def place(s, part, id, x, y, z=0.0, rot=None, parent=None, note=None, face=None, axis=None, shown=None, tilt=None, **more):
        if tilt:
            axis, face = axis_of(tilt), None
        super().place(part, id, x, y, z, rot, parent, note, face, axis, shown)
        s.tilts[id] = dict({"tilt_deg": tilt} if tilt else {}, **more)

    def write(s, out):
        import check_packet

        run, check_packet.run = check_packet.run, lambda d: True
        try:
            super().write(out)
        finally:
            check_packet.run = run
        load, save = (lambda n: json.load(open(f"{out}/{n}"))), (lambda n, v: open(f"{out}/{n}", "w").write(K_.compact(v) + "\n"))
        A, D_ = load("assembly.json"), load("dossier.json")
        known = {c["id"]: c for c in D_["top_panel"]["controls"]}
        for i in A["instances"]:
            c = known.get(i["id"]) or {}
            i.update({k: c[k] for k in ("on", "uv", "slot_uv", "lit", "shows") if k in c})
            i.update(plain(s.tilts.get(i["id"], {})))
            if c.get("tilt_deg"):
                i["axis"] = axis_of(c["tilt_deg"])
        A["faces"] = FACES
        A["tilt"] = TILT_WORDS
        A["anchor"] = (
            "x, y, z = the point the piece stands on (centre of its underside), true place in the unit; z is above the desk. Pieces with axis stand on a tilted plate: "
            "their height runs along axis. on + uv give the same point on the plate itself (faces). "
            "Case sheets (chassis pieces) are drawn in unit coordinates: they stand on y = 0, z = 0 and x is the middle of the sheet"
        )
        A["openings"] = (
            "the holes of every plate and panel are in its own profile (solids with cut); slot is a fader slot seen from above, slot_uv the same slot on its plate in true size"
        )
        save("assembly.json", A)
        D_["coordinate_system"].update(
            top="plan view of the whole unit from straight above: origin at the rear-left corner, x right, y toward the player (y = 0 is the rearmost point of the case)",
            heights="h is above the plate the control stands on; z_base is the height of the plate there above the desk, base_z = z_base minus top_face_above_desk_mm; z is above the desk",
            faces="this unit has no flat top: the controls stand on two tilted plates (body.plates: deck and bay). uv is the place on the plate itself (u from the left edge, v down the plate toward the player), d and dia are true sizes on the plate",
            tilt=TILT_WORDS,
        )
        save("dossier.json", D_)
        t = open(f"{out}/MODEL-BRIEF.md").read().split("\n")
        k = next(i for i, q in enumerate(t) if q.startswith("Body "))
        t[k] = BODY_WORDS
        open(f"{out}/MODEL-BRIEF.md", "w").write("\n".join(t))
        return run(out)


def axis_of(tilt):
    """the direction square to a plate that is turned by tilt about the left-right axis: x right, y toward the player, z up"""
    a = math.radians(tilt)
    return [0.0, round(math.sin(a), 5), round(math.cos(a), 5)]


P = Sloped(ID, raw=RAW, kit=KIT)
p2 = lambda v: round(float(v), 2)

# ---- 1. SOURCES -------------------------------------------------------------------------------------------------------------------
S = P.source
S(
    "HYB",
    "hybrid-performance_474337_1.jpg",
    title="Hybrid Performance, both faces from straight above (maker's render, 1500 px): the build measured here",
    tag="photo",
    tol=0.4,
)
S(
    "BASE",
    "kmr-recovery-e1fa9623d9424c69825d3da93425c9a0.jpg",
    title="Base Console, both faces from straight above, bays open (maker's render, 2000 px)",
    tag="photo",
    tol=0.3,
)
S("REAR", "rodec-mx-tracking-kmr2.jpg", title="Rear, almost straight on (maker's render, 2000 px)", tag="photo", tol=0.3)
S("SIDE", "MXModularHybridside-Photoroom.png", title="Right side in perspective (1280 px)", tag="photo", tol=0.6)
S(
    "REAL",
    "kmr-recovery-3c6436ed75054d2f93f08f7610412400.jpg",
    title="Real Hybrid Performance from the front right (studio photo, 1280 px)",
    tag="photo",
    tol=0.7,
)
S("REAR15", "modular-base_473813_2.jpg", title="Rear from slightly above (maker's render, 1500 px)")
S("BASE15", "modular-base_473813_1.jpg", title="Base Console, both faces (1500 px)")
S("FT", "full-tracking_474338_1.jpg", title="Full Tracking build, both faces")
S("QUAD", "quad-djplus_474336_1.jpg", title="Quad DJplus build, both faces")
S("EXP", "rodec-mx-expander-kmr.jpg", title="Expander, both faces (2000 px)")
S("EXPR", "rodec-mx-expander-kmr2.jpg", title="Expander, rear with the niche brightly lit")
S("EXPL", "rodec-mx-expander-kmr3.jpg", title="Expander beside the console: the left cheek")
S("M501K", "kmr-recovery-f547560482794a849029d6056d4d6aa6.jpg", title="M-501, three quarter view (1889 px)")
S("M501", "rodec-m-501_474339_1.jpg", title="M-501 front panel, straight on (1500 px)", tag="photo", tol=0.2)
S("M501B", "rodec-m-501_474339_2.jpg", title="M-501, three quarter view")
S("M501C", "rodec-m-501_474339_3.jpg", title="M-501 from the side: boards, transformers, edge connector")
S("F101", "rodec-mx-f-101_474347_1.jpg", title="MX-F-101 strip, straight on (1500 px)", tag="photo", tol=0.25)
S("F101B", "rodec-mx-f-101_474347_2.jpg", title="MX-F-101 strip at an angle")
S("F102", "rodec-mx-f-102_473814_1.jpg", title="MX-F-102 strip, straight on (1500 px)", tag="photo", tol=0.25)
S("M108A", "rodec-m108_474341_1.jpg", title="M-108, straight on (1010 px)", tag="photo", tol=0.25)
S("M108B", "rodec-m108_474341_2.jpg", title="M-108 at an angle with its board")
S("M104A", "rodec-m104_474343_1.jpg", title="M-104, straight on (older lettering)")
S("M104B", "rodec-m104_474343_2.jpg", title="M-104 at an angle with its two boards")
S("M102A", "rodec-m102_474342_1.jpg", title="M-102, straight on (1500 px)", tag="photo", tol=0.25)
S("M102B", "rodec-m102_474342_2.jpg", title="M-102 at an angle: knobs with nuts and washers")
S("M102K", "rodec-m102-kmr.jpg", title="M-102, straight on (1000 px)")
S("M101A", "rodec-m101_474344_1.jpg", title="M-101, straight on (1000 px)", tag="photo", tol=0.25)
S("M101B", "rodec-m101_474344_2.jpg", title="M-101 at an angle with its board")
S("K7", "rodec-k7_474340_1.jpg", title="K7 adapter, straight on (1700 px)", tag="photo", tol=0.25)
S("K7K", "rodec-k7-kmr.jpg", title="K7 adapter, straight on (600 px)")
S("K7T", "static-thomann_19850314_800.jpg", title="K7 adapter, studio photo")
S("T101", "static-thomann_19850349_800.jpg", title="M-101, studio photo straight on")
S("T101B", "static-thomann_19850344_800.jpg", title="M-101, studio photo at an angle")
S("T102", "static-thomann_21044383_800.jpg", title="M-102, studio photo straight on")
S(
    "T102S",
    "static-thomann_21044402_800.jpg",
    title="M-102, edge view, solder side: three knobs in true profile",
    tag="photo",
    tol=0.25,
)
S(
    "T102T",
    "static-thomann_21044403_800.jpg",
    title="M-102, edge view, component side: lens button in true profile",
    tag="photo",
    tol=0.25,
)
S("T102C", "static-thomann_21044385_800.jpg", title="M-102 with ribbon cable and four socket cap screws")
S(
    "T104",
    "static-thomann_21398142_800.jpg",
    title="M-104, studio photo straight on: the lettering now sold",
    tag="photo",
    tol=0.25,
)
S("T104S", "static-thomann_21398152_800.jpg", title="M-104, true side view", tag="photo", tol=0.25)
S("T104T", "static-thomann_21398157_800.jpg", title="M-104, true side view from the other end", tag="photo", tol=0.25)
S("T104C", "static-thomann_21398137_800.jpg", title="M-104 with ribbon cable and four socket cap screws")
S("T108", "static-thomann_21044233_800.jpg", title="M-108, studio photo straight on", tag="photo", tol=0.25)
S(
    "T108S",
    "static-thomann_21044251_800.jpg",
    title="M-108, edge view, solder side: brass knob, +30dB button and knob in true profile",
    tag="photo",
    tol=0.25,
)
S("T108T", "static-thomann_21044253_800.jpg", title="M-108, edge view, component side", tag="photo", tol=0.25)
S("T108C", "static-thomann_21044254_800.jpg", title="M-108 with ribbon cable and four socket cap screws")
S("T501", "static-thomann_19978131_800.jpg", title="M-501, studio photo straight on")
S("T501S", "static-thomann_19978160_800.jpg", title="M-501, true side view, board side", tag="photo", tol=0.25)
S("T501T", "static-thomann_19978165_800.jpg", title="M-501, true side view, screen side", tag="photo", tol=0.25)
S("T501A", "static-thomann_19978141_800.jpg", title="M-501 from the right front, two lamps lit")
S("T501B", "static-thomann_19978146_800.jpg", title="M-501 from the left front")
WEB = "https://documentation.rodec.com/"
S(
    "DIM",
    url=WEB + "rodec-mx-modular/appendix-a-dimensions",
    title="Maker's documentation: dimensions and weights of every build",
    kind="page",
)
S("PERF", url=WEB + "rodec-mx-modular/appendix-b-performance", title="Maker's documentation: performance", kind="page")
S(
    "D_STRIP",
    url=WEB + "rodec-mx-f-101-102-channel-control/data-dimensions",
    title="Maker's documentation: MX-F-101 and MX-F-102 dimensions",
    kind="page",
)
S("D_501", url=WEB + "rodec-m-501-micline-pre/data-dimensions", title="Maker's documentation: M-501 dimensions", kind="page")
S(
    "D_K7",
    url=WEB + "rodec-k7-100-to-500-series-adapter",
    title="Maker's documentation: K7 adapter, sizes and layouts",
    kind="page",
)
S(
    "D_100",
    url=WEB + "rodec-100-series",
    title="Maker's documentation: 100 series panel format (2 mm aluminium, 75.85 mm wide, 1 HP = 5.08 mm)",
    kind="page",
)
S("D_104", url=WEB + "rodec-m-104/data-dimensions", title="Maker's documentation: M-104 dimensions", kind="page")
S("D_101", url=WEB + "rodec-m-101/data-dimesions", title="Maker's documentation: M-101 dimensions", kind="page")
S("D_102", url=WEB + "rodec-m-102/data-dimemsions", title="Maker's documentation: M-102 dimensions", kind="page")
S("D_108", url=WEB + "rodec-m-108/data-dimensions", title="Maker's documentation: M-108 dimensions", kind="page")
S(
    "F500",
    url="https://en.wikipedia.org/wiki/500-series_format",
    title="500 series format: 1.5 in (38.1 mm) for each slot, 5.25 in (133.35 mm) high, 15-pin edge connector",
    kind="page",
)
S(
    "DSUB",
    url="https://spectrumcontrol.com/asset/d-sub-board-panel-cutouts.pdf",
    title="D-sub panel cutouts: 47.04 mm between the screws of a 25-way, 33.32 mm of a 15-way",
    kind="page",
)
S("SHOP", url="https://www.thomann.co.uk/rodec_mx_modular_base_console.htm", title="Shop page of the Base Console", kind="page")
S(
    "SHOPH",
    url="https://www.thomann.co.uk/rodec_mx_modular_hybrid_performance.htm",
    title="Shop page of the Hybrid Performance",
    kind="page",
)
S(
    "EARS",
    url="https://reverb.com/item/103806843-rodec-mx-modular-rackmount-set",
    title="Rack ears for the MX Modular: 3 mm steel, bolted to the frame",
    kind="page",
)
S(
    "KIT_H",
    url="https://awave.com.au/?p=45100",
    title="Dealer page with the exact contents of the Hybrid Performance",
    kind="page",
)
S("TEST", url="https://www.bonedo.de/artikel/rodec-mx-modular-test/", title="Review with detail photos", kind="page")
S(
    "FRONTW",
    url="https://www.rodec.com/web/image/10662-26af47f6/mx_modular_front_16mm_v1.webp",
    title="Maker's front view (link only, host is closed from here)",
    kind="page",
)

# ---- 2. BODY: the case in the packet frame: x from the left edge, y from the rearmost point toward the player, z above the desk ----
W = photo(449.4, "BASE+REAR", "width of the plates, scale from slot pitch, D-sub pitch and strip length", 0.5)
D = photo(616.2, "SIDE+REAL", "rearmost point of the wall to the top front edge, two solved cameras", 1.5)
SHELL = photo(
    275.8,
    "REAL+SIDE+REAR",
    "base plate to the upper end of the roof, the highest point: mean of 274.7 (side picture) and 276.8 (maker's rear render)",
    1.3,
)
FOOT = est(9.2, "published height 285 less the measured case (275.8); no picture shows the feet", 1.6)
F = float(FOOT)
H = photo(172.3 + F, "SIDE+REAL+REAR", "top edge of the rear wall (172.3 above the base plate) plus the feet", 1.8)
TD, TB, TR = 9.32, 60.1, -30.47


class Plate:
    """a tilted plate: v runs down the plate toward the player, h stands on it"""

    def __init__(s, y0, z0, tilt):
        s.y0, s.z0, s.tilt = y0, z0 + F, tilt
        s.c, s.s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))

    def yz(s, v, h=0.0):
        return s.y0 + v * s.c + h * s.s, s.z0 - v * s.s + h * s.c


DECK, BAY, ROOF = Plate(286.643, 95.019, TD), Plate(179.9, 275.05, TB), Plate(0.0, 172.3, TR)
PL = dict(deck=DECK, bay=BAY, roof=ROOF)
frame = lambda n, p, size, what: dict(
    what=what,
    origin_mm=[0.0, p2(p.y0), p2(p.z0)],
    u_axis=[1, 0, 0],
    v_axis=[0, round(p.c, 5), round(-p.s, 5)],
    normal=[0, round(p.s, 5), round(p.c, 5)],
    tilt_deg=p.tilt,
    size_uv_mm=size,
)
FACES = dict(
    note="all in the unit frame: x right, y toward the player, z up from the desk. Point on a plate = origin + u*u_axis + v*v_axis + h*normal. Blender: X = x - W/2, Y = D/2 - y, Z = z",
    deck=frame("deck", DECK, [449.4, 329.1], "control deck: strips, master section, FX section, crossfader"),
    bay=frame("bay", BAY, [449.4, 203.9], "module bay: ten 500 series slots and the meter"),
    roof=frame(
        "roof",
        ROOF,
        [449.4, 204.1],
        "rear roof with the vent slots; v counts from the bend above the rear wall up to its end behind the bay plate",
    ),
)
TILT_WORDS = "tilt_deg turns a piece about the left-right axis after it was stood upright on its point; positive = its rear edge goes up. Deck +9.32, bay +60.1, roof -30.47. axis is the same turn as a direction: where the height of the piece runs. Use one of the two, not both. In Blender: matrix = Translation(point) @ Rotation(radians(tilt_deg), 4, 'X') @ Rotation(-radians(rot_deg), 4, 'Z')"
BODY_WORDS = (
    "Case 449.4 x 616.2 mm, 285 mm high (feet included). It has no flat top: the control deck slopes 9.3 degrees toward the player, the module bay above it stands at 60.1 degrees, "
    "a vented roof falls 30.5 degrees to an upright rear wall. `assembly.json` holds both plates as frames (`faces`), and every piece with its true point, its place on the plate (`on`, `uv`) and its `tilt_deg`. "
    "Read `parts.json` for every piece, `images.json` for reference pictures."
)
# the case outline in y and z above the desk; base values are above the base plate
o = lambda L: [[p2(y), p2(z + F)] for y, z in L]
CASE = [(607.7, 0), (616.2, 40.8), (283.1, 95.6), (179.9, 275.05), (175.9, 275.8), (0, 172.3), (2.0, 42.3), (27.4, 0)]
INNER = [
    (607.7, 0),
    (615.43, 37.09),
    (280.7, 91.9),
    (177.0, 272.2),
    (176.9, 274.1),
    (175.9, 275.8),
    (0, 172.3),
    (2.0, 42.3),
    (27.4, 0),
]

P.identity = dict(
    brand="Rodec",
    model="Rodec MX Modular (Hybrid Performance)",
    maker="Beneluxus, Belgium",
    category="mixer",
    sold_as=["Base Console", "Producer", "Hybrid Performance", "Full Tracking", "Quad DJplus", "Expander"],
    measured_build="Hybrid Performance (ROD-100125): 4x M-501, 2x K7 with M-101, M-108, 2x M-102, 2x M-104, 4x MX-F-101, 2x MX-F-102",
    decks=0,
    mixer_channels=16,
    status="current",
    colours=["charcoal black with acid orange strips and modules"],
    made_in="Belgium",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.5, "the plates have square corners on every picture", 0.5),
    published=dict(
        width_mm=pub(451, "DIM"),
        depth_mm=pub(625, "DIM"),
        height_mm=pub(285, "DIM"),
        weight_kg=pub(14.56, "DIM", "Hybrid Performance"),
        weights_of_other_builds_kg=dict(
            base_console=pub(10.0, "DIM"),
            expander=pub(8.5, "DIM"),
            producer=pub(11.5, "DIM"),
            quad_djplus=pub(13.01, "DIM"),
            full_tracking=pub(16.2, "DIM"),
        ),
    ),
    measured=dict(
        what_top_face_above_desk_means="the unit has no flat top face; this is the top edge of the rear wall, the level the rear sockets are counted against",
        case_height_mm=photo(
            float(SHELL) + F,
            "REAL+SIDE+REAR",
            "upper end of the roof above the desk, the highest point of the unit; the feet are an estimate, so that the sum is the published 285",
            2.0,
        ),
        deck_slope_deg=photo(9.32, "SIDE+REAL", "deck face against the base line", 0.15),
        bay_slope_deg=photo(60.1, "SIDE+REAL", "bay face against the desk", 0.3),
        roof_slope_deg=photo(30.47, "SIDE+REAL+REAR", "roof against the desk", 0.4),
        lower_rear_slope_deg=photo(59.0, "SIDE", "lower rear corner against the desk", 1.0),
        front_wall_lean_deg=photo(11.8, "SIDE+REAL", "front wall leans out toward the player at the top", 1.0),
    ),
    feet=dict(
        count=4,
        dia_mm=20,
        centres_mm=[[30, 75], [419.4, 75], [30, 575], [419.4, 575]],
        note="estimate: no picture shows the underside",
    ),
    engine=dict(
        body_color="#1c1d20",
        face_color="#1c1d20",
        top_color="#242326",
        legend_color="#e9e9e7",
        top_roughness=0.55,
        top_metalness=0.1,
        profile_yz=o(CASE),
        edge_round_mm=0.5,
        top_tilt=dict(rear_z=p2(DECK.z0 + DECK.y0 * math.tan(math.radians(TD))), front_z=p2(40.8 + F)),
        note="top_tilt is the deck plane carried on to y = 0 and y = D; the bay plane has its own frame in body.plates",
    ),
    plates=FACES,
    outline_yz=dict(
        note="side outline over the plates, y from the rear, z above the desk: the most important profile of this unit; the same at both ends",
        points=o(CASE),
        names=[
            "front bottom",
            "front top",
            "fold between deck and bay (both faces produced)",
            "top edge of the bay plate",
            "upper end of the roof",
            "rear bend",
            "foot of the rear wall",
            "rear bottom",
        ],
        radii_mm=dict(front_bottom=4, front_top=3, rear_bend=3.8, others=0.5),
        tol_mm=1.0,
        src="SIDE+REAL+REAR",
        without_plates=o(INNER),
    ),
    joints=dict(
        fold="the two plates do not meet: 5.1 mm in y and 3.3 mm in z stay open between the lower edge of the bay plate and the rear edge of the deck plate. The bent frame corner shows in it, about 3 mm below the deck face, light grey on the real photo",
        apex="the roof sheet is cut square and ends 3 mm behind the bay face, 0.75 mm higher than the top edge of the bay plate: seen square to the bay its end shows as a narrow band over the plate (2.0 to 2.3 mm on the maker's renders, 0.6 to 0.9 mm on the real photo). The side picture shows a V about 2 mm wide between plate and roof. The place is the mean of the side picture (274.7) and the rear render (276.8), tolerance 1.1",
        front="the front wall is bent back at the top (radius 3 mm) and ends 3.8 mm lower than the deck face; the front edge of the deck plate stands 4.9 mm behind the front wall, a dark line on the real photo",
        cheeks="end cheeks are flat 2 mm plates; along both sides of the roof a slit of 1.7 to 2.2 mm stays open between cheek and roof",
        side_picture_note="the place of the bay plate down its slope reads 1.3 mm differently on the two angled pictures; the real photo was followed, because its camera then also puts all corners of the cheek on their edges within 1.5 px",
    ),
)
P.materials = [
    dict(
        part="case sheets",
        material="painted sheet metal, 2 mm (steel or aluminium is not stated)",
        finish="fine satin powder coat",
        color="#1c1d20",
        src="REAL",
    ),
    dict(part="plates", material="metal plate, 3.8 mm", finish="satin charcoal", color="#242326", src="REAL"),
    dict(
        part="MX-F-102, M-108", material="aluminium panel", finish="satin acid orange, white print", color="#ff7000", src="REAL"
    ),
    dict(part="M-104", material="aluminium 2 mm", finish="satin light grey, black print", color="#e0e0de", src="T104"),
]
P.specs = dict(
    inputs="16 input mixer: 8 module slots + 8 (9-16) returns, USB-C 18 in / 18 out",
    channel_thd="< 0.03 %",
    max_input="+26 dBu",
    bandwidth="10 Hz to 45 kHz",
    master_max_output="+28 dBu",
    sends="+14 dB, 50 ohm",
    returns="+10 dB, 24 kohm",
    headphones="40 ohm, +22 dBu",
    converters="0 dBFS = 20 dBu, dynamic range 116 / 115 dB",
    mains="100-240 V, 47-63 Hz",
    weight_kg=14.56,
    src="PERF",
)
P.io = [
    dict(
        panel="rear",
        what="6.35 mm jack: monitor, master insert, AUX 1/2 and BUS 1/2 send and return, external in and out (pairs)",
        count=26,
    ),
    dict(panel="rear", what="XLR male: master out L and R", count=2),
    dict(panel="rear", what="D-sub 25: expander in, 1-8 insert send and return, 1-8 out, 9-16 out, 1-8 in, 9-16 in", count=7),
    dict(panel="rear", what="D-sub 15: control link in and out", count=2),
    dict(panel="rear", what="3.5 mm jack CV in", count=4),
    dict(panel="rear", what="RCA in, 4 stereo pairs", count=8),
    dict(panel="rear", what="ground post", count=1),
    dict(panel="rear niche", what="mains inlet IEC C14 with rocker switch, USB-C", count=2),
    dict(panel="deck", what="6.35 mm headphone jack", count=1),
]
C = P.check
C("width of the plates", 449.4, 451, "DIM", 1.0)
C("depth of the case (published size includes the sockets behind)", 616.2, 625, "DIM", 1.5)
C("strip length MX-F-101", 230.0, 230, "D_STRIP", 0.5)
C("M-501 panel width against the 500 series slot", 37.88, 38.1, "F500", 1.0)
C("height of two rows of 100 series holes: M-104 panel", 50.6, 50.5, "D_100", 1.0)
C("D-sub 25 screw distance on the rear", 47.0, 47.04, "DSUB", 0.5)
C("D-sub 15 screw distance on the rear", 33.07, 33.32, "DSUB", 1.0)
C("MX-F-102 panel width", 76.1, 76, "D_STRIP", 0.5)

# ---- 3. HELPERS: everything on a plate is given in plate millimetres (u, v) ----------------------------------------------------------
MAP = dict(  # picture px = a + k * mm
    BASE=dict(bay=(167.5, 3.7027, 10.2, 3.6918), deck=(167.5, 3.7027, 779.4, 3.7055)),
    HYB=dict(bay=(132.11, 2.7448, 15.58, 2.7365), deck=(132.17, 2.7448, 585.77, 2.7467)),
    F101=dict(p=(630.44, 6.414, 12.84, 6.414)),
)


def crop(src, face, u0, v0, u1, v1, pad=3):
    a, k, b, q = MAP[src][face]
    return [a + k * (u0 - pad), b + q * (v0 - pad), a + k * (u1 + pad), b + q * (v1 + pad)]


def rear_crop(x0, z0, x1, z1, pad=3):
    return [1978.8 - 4.357 * (x1 + pad), 1497.5 - 4.353 * (z1 + pad), 1978.8 - 4.357 * (x0 - pad), 1497.5 - 4.353 * (z0 - pad)]


def pin(part, id, face, u, v, section, name, src="BASE", tol=0.3, h=0.0, how=None, **kw):
    """a control on a plate"""
    q = PL[face]
    y, z = q.yz(v, h)
    if "slot_uv" in kw:
        s = kw["slot_uv"]
        ys = lambda t: p2(q.yz(t)[0])
        kw["slot"] = (
            dict(x=s["u"], y0=ys(s["v0"]), y1=ys(s["v1"]), w=s["w"])
            if "v0" in s
            else dict(y=ys(s["v"]), x0=s["u0"], x1=s["u1"], w=s["w"])
        )
    P.put(
        part,
        id,
        (photo(u, src, how, tol), photo(y, src, how, tol)),
        section,
        name,
        z_base=p2(z),
        base_z=p2(z - float(H)),
        tilt_deg=q.tilt,
        on=face,
        uv=[p2(u), p2(v)],
        **({"h_seat": h} if h else {}),
        **kw,
    )
    return id


def set_(part, id, face, u, v, src="BASE", tol=0.3, h=0.0, parent=None, note=None, tag=photo, **more):
    """a piece that is not a control, standing on a plate at height h over the plate face"""
    q = PL[face]
    y, z = q.yz(v, h)
    n = (lambda t: est(t, note or "see the note", tol)) if tag is est else (lambda t: photo(t, src, None, tol))
    P.place(
        part,
        id,
        n(u),
        n(y),
        p2(z),
        parent=parent,
        note=note,
        face="top",
        tilt=q.tilt,
        on=face,
        uv=[p2(u), p2(v)],
        **({"h_seat": h} if h else {}),
        **more,
    )


def ink(kind, face, u0, v0, u1, v1, src, **kw):
    """a print on a plate: rect is its plan view, uv its true place on the plate"""
    q = PL[face]
    P.print(kind, [p2(u0), p2(q.yz(v0)[0]), p2(u1), p2(q.yz(v1)[0])], src, on=face, uv=[p2(u0), p2(v0), p2(u1), p2(v1)], **kw)


WHITE, DARK = "#e9e9e7", "#1c1c1e"


def words(items, face, u, v, src, col=WHITE, on_box=DARK, box=None, group=None):
    """printed words: items as in work/text-*.json (x0, y0, x1, y1, optional box); a label box is drawn first, its letters in the ground colour"""
    for t in items:
        if t.get("note"):
            continue  # letters on a keycap belong to the key
        b = t.get("box")
        kw = dict(module=group) if group else {}
        if b:
            ink("printed_box", face, u + b[0], v + b[1], u + b[2], v + b[3], src, color=box or col, corner_r=0, **kw)
        ink(
            "printed_text",
            face,
            u + t["x0"],
            v + t["y0"],
            u + t["x1"],
            v + t["y1"],
            src,
            text=t["text"],
            size_mm=p2(t["h"]),
            color=on_box if b else col,
            **kw,
        )


RING = [(-150, 0), (-120, 0), (-90, 1), (-60, 0), (-30, 0), (0, 1), (30, 0), (60, 0), (90, 1), (120, 0), (150, 0)]


def ring(face, u, v, src, col=WHITE, wide=0.84, thin=0.38, marks=RING, group=None):
    """scale marks round a dial, angles clockwise from the rear edge"""
    y = PL[face].yz(v)[0]
    P.print(
        "printed_ticks",
        [p2(u - 8.05), p2(PL[face].yz(v - 8.05)[0]), p2(u + 8.05), p2(PL[face].yz(v + 8.05)[0])],
        src,
        on=face,
        uv=[p2(u - 8.05), p2(v - 8.05), p2(u + 8.05), p2(v + 8.05)],
        centre=[p2(u), p2(y)],
        centre_uv=[p2(u), p2(v)],
        r0=5.2,
        r1=8.05,
        marks=[[a, wide if k else thin] for a, k in marks],
        color=col,
        **(dict(module=group) if group else {}),
    )


def local(items, prec=2):
    """lettering of a module in its own frame, for the piece itself"""
    return [
        {
            k: q
            for k, q in dict(
                text=t["text"],
                rect=[round(t[c], prec) for c in ("x0", "y0", "x1", "y1")],
                letter_mm=round(t["h"], 2),
                box=[round(c, prec) for c in t["box"]] if t.get("box") else None,
            ).items()
            if q is not None
        }
        for t in items
        if not t.get("note")
    ]


# ---- 4. SHAPES: small helpers for `solids` (words as in SHAPES.md; piece's own axes: x right, y toward the player, z up) ---------------
CASEC, PLATEC, BLACK = "#1c1d20", "#242326", "#050506"
L2 = lambda L: [[p2(a), p2(b)] for a, b in L]


def cyl(dia, h, x=0.0, y=0.0, z=0.0, **k):
    return dict(cyl=[p2(dia), p2(h)], at=[p2(x), p2(y), p2(z)], **k)


def block(w, d, h, x=0.0, y=0.0, z=0.0, **k):
    return dict(box=[p2(w), p2(d), p2(h)], at=[p2(x), p2(y), p2(z)], **k)


def lathe(rz, x=0.0, y=0.0, z=0.0, **k):
    return dict(rz=L2(rz), at=[p2(x), p2(y), p2(z)], **k)


def bore(dia, x, y, h=4.0, below=1.0):
    """a round hole through a plate of thickness h that stands on z = 0"""
    return cyl(dia, h + below + 1.0, x, y, -below, cut=True)


def window(w, d, x, y, r=0.3, h=4.0):
    return block(w, d, h + 2.0, x, y, -1.0, r=p2(r), cut=True)


def sheet(yz, wide, x=0.0, **k):
    """a bent sheet: its outline in y (from the rearmost point) and z (above the desk), pulled along x"""
    return dict(pts=L2(yz), d=p2(wide), turn=90, at=[p2(x), 0, 0], **k)


def round_off(P, radii, n=5):
    """a closed outline with some of its corners rounded: {corner number: radius}"""
    out = []
    for i, p in enumerate(P):
        r = radii.get(i)
        if not r:
            out.append(tuple(p))
            continue
        a, b = P[i - 1], P[(i + 1) % len(P)]
        unit = lambda q: (lambda m: ((q[0] - p[0]) / m, (q[1] - p[1]) / m))(math.dist(q, p))
        ua, ub = unit(a), unit(b)
        half = math.acos(max(-1, min(1, ua[0] * ub[0] + ua[1] * ub[1]))) / 2
        t, way = r / math.tan(half), (ua[0] + ub[0], ua[1] + ub[1])
        m = math.hypot(*way)
        c = (p[0] + way[0] / m * r / math.sin(half), p[1] + way[1] / m * r / math.sin(half))
        a0 = math.atan2(p[1] + ua[1] * t - c[1], p[0] + ua[0] * t - c[0])
        a1 = math.atan2(p[1] + ub[1] * t - c[1], p[0] + ub[0] * t - c[0])
        turn = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [(c[0] + r * math.cos(a0 + turn * k / n), c[1] + r * math.sin(a0 + turn * k / n)) for k in range(n + 1)]
    return out


def ngon(af, n=6, first=0.0):
    """a regular polygon by its size across flats"""
    r = af / 2 / math.cos(math.pi / n)
    return L2(
        [
            (r * math.cos(math.radians(first) + 2 * math.pi * k / n), r * math.sin(math.radians(first) + 2 * math.pi * k / n))
            for k in range(n)
        ]
    )


def star(across):
    """a six-lobed recess by its size across the points"""
    return L2(
        [
            (
                (across / 2 if k % 2 == 0 else 0.36 * across) * math.cos(math.pi * k / 6 + 0.0),
                (across / 2 if k % 2 == 0 else 0.36 * across) * math.sin(math.pi * k / 6),
            )
            for k in range(12)
        ]
    )


def solid(*parts, src, tol, c="photo", base="the plate it stands on", kind="built from solids", **k):
    """a profile made of solids"""
    flat = []
    for q in parts:
        flat += q if isinstance(q, list) else [q]
    return dict(kind=kind, solids=flat, base=base, c=c, src=src, tol=tol, **k)


UNIT = "unit coordinates: pts = [y from the rearmost point, z above the desk], pulled along x (turn 90); at x = distance from the middle of the unit"

# ---- 5. PIECES: the case ----------------------------------------------------------------------------------------------------------
CH, CH2 = (
    "#1c1d20 charcoal, almost black in shade, #2b2c2f in light",
    "#242326 charcoal, #3b3a3f to #5b5c60 on the maker's render",
)
SHEET = est(2.0, "cheek and slit widths on the rear picture point to 2 mm sheet", 0.4)
A = P.part
MID = float(W) / 2
WALL_Y = lambda z: p2(
    2.0 * (172.3 - z) / 130.0
)  # the rear wall leans in by 2 mm from its top edge to its foot; z above the base plate
NICHE_Y = 28.0
CS = {f["id"]: f for f in J("cheek-screws")["features"]}
NI = {f["id"]: f for f in J("niche")}

tray = round_off(
    [(NICHE_Y, 0), (607.7, 0), (615.43, 37.09), (607.5, 38.39), (607.18, 36.42), (613.05, 35.46), (606.08, 2.0), (NICHE_Y, 2.0)],
    {1: 4, 2: 3, 5: 1, 6: 2},
)
back = round_off([(NICHE_Y, 0), (NICHE_Y + 2, 0), (NICHE_Y + 2, 43.0), (NICHE_Y, 43.0)], {0: 1.9})
A(
    "base_tray",
    "Base tray: bottom plate, front wall and back of the rear niche in one bent sheet",
    "chassis",
    dict(
        w=photo(445.4, "REAR", "between the cheeks", 0.8),
        d=photo(588.0, "SIDE+REAL", "niche back to the front bend", 3),
        h=photo(43.0, "REAR", "height of the niche", 0.8),
    ),
    dims=dict(
        sheet=SHEET,
        front_wall_height=photo(37.1, "SIDE+REAL", "base to the lip under the deck plate", 0.8),
        front_wall_lean_deg=photo(11.8, "SIDE+REAL", None, 1.0),
        front_top_radius=photo(3.0, "REAL", "bright bend", 0.8),
        front_bottom_radius=photo(4.0, "SIDE", "rounded corner", 1.0),
        lip_depth=est(8.0, "the lip runs back under the deck plate; only its first 4.9 mm show", 3),
        niche_back_width=photo(393.8, "REAR", "x 27.7 to 421.5", 0.5),
        niche_back_y=est(
            NICHE_Y,
            "the niche back rises from the rear edge of the base plate; the parallax in the rear picture allows 25 to 31 mm",
            3,
        ),
        niche_bottom_bend_radius=photo(2.0, "EXPR", "bright round edge along the foot of the niche", 0.7),
        mains_opening_w=est(49.4, "hidden under the flange of the mains block; as large as its raised frame", 1.0),
        mains_opening_h=est(28.8, "as the raised frame of the mains block", 1.0),
        usb_opening_w=est(9.4, "shell and a fine gap", 0.3),
        usb_opening_h=est(3.8, "shell and a fine gap", 0.3),
    ),
    profile=solid(
        sheet(o(tray), 445.4, colour=CASEC),
        sheet(o(back), 393.8, x=224.6 - MID, colour=CASEC),
        block(9.4, 12, 3.8, 212.5 - MID, NICHE_Y, 10.25 + F - 1.9, cut=True),
        block(49.4, 12, 28.8, 382.54 - MID, NICHE_Y, 21.6 + F - 14.4, cut=True),
        src="SIDE+REAL+REAR",
        tol=1.0,
        base=UNIT,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal",
    colour=CH,
    finish="fine satin powder coat, the front bend shows a sharp light line",
    detail=[
        "The front wall is plain: no print, no screw, no socket.",
        "The upright corner between front wall and cheek is rounded, about 3 mm.",
        "At the rear the bottom plate is bent up and forms the back of the niche with mains block, USB-C and the maker's label.",
    ],
    refs=[
        ("REAL", "front wall, bent top edge and base line", [160, 520, 760, 680]),
        ("SIDE", "front corner in profile", [430, 930, 560, 1040]),
        ("EXPR", "back of the niche and its round lower edge", [130, 1250, 1800, 1445]),
        ("BASE", "tray floor seen through the open deck", crop("BASE", "deck", 11, 60, 316, 290)),
    ],
    build=[
        "Pull the outline along x between the two cheeks.",
        "Round the front top bend 3 mm and the front bottom bend 4 mm.",
        "Leave the lip 3.8 mm lower than the deck face: the deck plate lies on it and ends 4.9 mm behind the front.",
        "Bend the rear 43 mm up between x 27.7 and 421.5; cut the openings for the mains block and USB-C.",
    ],
    unknown=["folds and holes underneath: no picture of the underside was found"],
)

cheek_out = round_off(INNER, {0: 4, 1: 3, 6: 3.8})
A(
    "cheek",
    "End cheek",
    "chassis",
    dict(
        w=photo(2.0, "REAR", "roof slit begins 1.98 mm from the outside", 0.3),
        d=photo(615.4, "SIDE+REAL", None, 1.5),
        h=photo(275.8, "SIDE+REAL+REAR", "highest point of the case, see body.joints.apex", 1.3),
    ),
    dims=dict(
        front_top_radius=photo(3.0, "SIDE", None, 0.8),
        front_bottom_radius=photo(4.0, "SIDE", None, 1.0),
        rear_bend_radius=photo(3.8, "SIDE", None, 1.0),
        screw_holes_yz=[[p2(f["x"]), p2(f["y"] + F)] for k, f in CS.items() if k.startswith("cheek-screw")],
        small_threaded_holes_yz=[[p2(f["x"]), p2(f["y"] + F)] for k, f in CS.items() if k.startswith("cheek-small")],
        rack_ear_holes_yz_real_photo_only=[[p2(f["x"]), p2(f["y"] + F)] for k, f in CS.items() if k.startswith("cheek-real")],
        small_hole_dia=photo(5.3, "SIDE+REAL", None, 0.6),
        screw_hole_dia=photo(9.1, "BASE", "head and its fine dark rim, as on the plates", 0.3),
    ),
    profile=solid(
        sheet(o(cheek_out), 2.0, colour=CASEC),
        [cyl(9.1 if "screw" in k else 5.3, 8, -4, f["x"], f["y"] + F, axis=[1, 0, 0], cut=True) for k, f in CS.items()],
        src="SIDE+REAL+REAR",
        tol=1.0,
        base=UNIT,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal, 2 mm",
    colour=CH,
    finish="fine satin powder coat",
    detail=[
        "Eleven flush Torx screws along the edges.",
        "Two open threaded holes in the rear half on every picture, three more small shiny ones on the real photo only: they hold the rack ears.",
    ],
    refs=[
        ("SIDE", "right cheek, whole outline"),
        ("REAL", "right cheek in light", [730, 90, 1150, 680]),
        ("EXPL", "left cheek of the expander"),
        ("EARS", "the ears that bolt to it"),
    ],
    build=[
        "Cut the outline from 2 mm sheet, round the corners.",
        "Drill the eleven screw holes and the small holes at the listed places.",
        "The left cheek is the same plate turned over.",
    ],
    unknown=["the left cheek of the console itself is on no picture; it is taken as the mirror image, as on the expander"],
)

VENT = FT("roof")
vx = sorted({p2(v["x"]) for k, v in VENT.items() if k.startswith("vent")})
vs = sorted({p2(v["y"]) for k, v in VENT.items() if k.startswith("vent")})
UP = axis_of(TR)


def roof_cut(w, d, x, v, r):
    y, z = ROOF.yz(v, -5.0)
    return block(w, d, 10, x - MID, y, z, r=p2(r), axis=UP, cut=True)


shell_out = round_off(
    [(175.9, 275.8), (0, 172.3), (2.0, 42.3), (27.0, 43.1), (27.0, 45.1), (4.0, 44.4), (2.03, 171.2), (176.9, 274.1)],
    {1: 3.8, 6: 1.9},
)
slope = [(2.0, 42.3), (27.4, 0), (29.11, 1.03), (3.7, 43.4)]
flange = [(2.0, 42.3), (27.4, 0), (NICHE_Y, 0), (NICHE_Y, 43.1)]
edge = [(5.0, 41.2), (27.7, 3.4)]
JH = FT("rear-feat")
A(
    "rear_shell",
    "Roof, rear wall and lower rear corners in one bent sheet",
    "chassis",
    dict(
        w=photo(445.4, "REAR", None, 0.8),
        d=photo(176.9, "SIDE+REAL+REAR", "roof seen from above", 2.0),
        h=photo(275.8, "SIDE+REAL+REAR", "from the base line to the roof end, see body.joints.apex", 1.3),
    ),
    dims=dict(
        sheet=SHEET,
        roof_length=photo(204.1, "SIDE+REAL+REAR", "bend to the end behind the bay plate", 1.5),
        roof_slope_deg=photo(30.47, "SIDE+REAL+REAR", None, 0.4),
        wall_height=photo(130.0, "REAR", None, 1.0),
        bend_radius=photo(3.8, "SIDE", None, 1.0),
        vent_w=photo(31.7, "REAR", "84 slots", 0.3),
        vent_h=photo(2.9, "REAR", None, 0.3),
        vents=dict(columns_x=vx, rows_v=vs, shape="slot with round ends", rows=12, columns=7, on="roof"),
        side_slits=dict(
            x=[[1.98, 3.65], [444.8, 447.0]],
            v=[18.3, 192.0],
            note="the upper ends flare inward to about 4.9 mm from the side",
            on="roof",
        ),
        niche_opening_x=[27.7, 421.5],
        niche_top_z=p2(43.1 + F),
        lower_corner_width=photo(27.7, "REAR", "case edge to the niche", 0.4),
        lower_corner_slope_deg=photo(59.0, "SIDE", "against the desk", 1.0),
        niche_edge_radius=photo(2.0, "EXPR", "bright round upright edges beside the niche", 0.6),
        relief_hole_dia=photo(4.0, "EXPR", "dark hole in both upper corners of the niche", 0.8),
        recessed_hole_dia=photo(3.8, "REAR", "three holes with sunk 3.5 mm sockets", 0.15),
    ),
    profile=solid(
        sheet(o(shell_out), 445.4, colour=CASEC),
        [roof_cut(31.7, 2.9, x, v, 1.44) for v in vs for x in vx],
        roof_cut(2.2, 173.7, 2.55, 105.15, 0.8),
        roof_cut(2.7, 173.7, 446.15, 105.15, 0.8),
        [
            cyl(3.8, 12, JH[k]["x"] - MID, -4, JH[k]["y"] + F, axis=[0, 1, 0], cut=True)
            for k in ("hole-pfl", "hole-sidechain", "hole-extracv")
        ],
        [sheet(o(slope), 25.7, x=q - MID, colour=CASEC) for q in (14.85, 434.45)],
        [sheet(o(flange), 1.5, x=q - MID, colour=CASEC) for q in (26.95, 422.25)],
        [dict(path=[[p2(q - MID), y, p2(z + F)] for y, z in edge], dia=4.0, colour=CASEC) for q in (25.7, 423.5)],
        src="SIDE+REAL+REAR",
        tol=1.0,
        base=UNIT,
    ),
    look=dict(type="chassis"),
    material="painted sheet metal",
    colour=CH,
    finish="fine satin powder coat, white print on the wall",
    detail=[
        "84 vent slots in 12 rows of 7.",
        "Four cylinder head screws stand on the roof between the vent rows and the wall, six on the wall, one on each lower corner.",
        "The wall carries all sockets except mains and USB.",
        "Under the wall the sheet is cut back at 59 degrees at both ends; between them lies the niche with round upright edges and a small relief hole in each upper corner.",
    ],
    refs=[
        ("REAR", "wall, roof and vents"),
        ("EXPR", "expander: same sheet brightly lit, other sockets"),
        ("REAR15", "the same at 1500 px"),
        ("SIDE", "bend and lower corner in profile", [1100, 600, 1200, 900]),
    ],
    build=[
        "Pull the outline along x.",
        "Cut the 84 slots and the two side slits through the roof.",
        "Drill the wall for the sockets.",
        "Add the two lower corners and the round upright edges of the niche.",
    ],
)

frame_holes = lambda n: [f for k, f in sorted(FT(n).items()) if k.startswith("screw-") or k.startswith("xf-screw")]
SCREW_BAY = [[u, v] for v in (10.35, 193.55) for u in (14.6, 119.75, 224.8, 329.85, 434.9)]
SCREW_DECK = (
    [[u, 8.12] for u in (14.6, 119.64, 224.7, 309.88)]
    + [[u, 322.2] for u in (14.6, 119.74, 224.83, 329.93, 435.05)]
    + [[131.65, 306.5], [196.73, 306.5]]
)
LAMP_BAY = [[u + 38.07 * i, 24.55] for i in range(8) for u in (24.4, 36.45)] + [[322.8, 24.4]]
LAMP_DECK = [[30.46 + 38.13 * i, 41.8] for i in range(8)]
XF = dict(v=306.05, u0=137.07, u1=191.1, w=1.87)


def plate_solids(w, d, h, colour, openings=(), holes=()):
    """a flat plate: openings = [u0, v0, u1, v1, corner radius], holes = [u, v, dia], both from its rear left corner"""
    q = lambda u, v: (u - w / 2, v - d / 2)
    return (
        [block(w, d, h, colour=colour)]
        + [window(u1 - u0, v1 - v0, *q((u0 + u1) / 2, (v0 + v1) / 2), r=r, h=h) for u0, v0, u1, v1, r in openings]
        + [bore(dia, *q(u, v), h=h) for u, v, dia in holes]
    )


A(
    "bay_plate",
    "Bay plate",
    "plate",
    dict(w=W, d=photo(203.9, "BASE", "length down the slope", 0.6), h=photo(3.8, "SIDE", "edge band above the cheek", 0.5)),
    dims=dict(
        bay_opening_w=photo(426.7, "BASE+HYB", "u 11.3 to 438.0, outer edges of the dark seam", 0.3),
        bay_opening_d=photo(133.8, "BASE+HYB", "v 48.1 to 181.9, outer edges of the dark seam", 0.3),
        lens_hole_dia=photo(9.0, "BASE", "holes of the 17 lamps", 0.3),
        screw_hole_dia=photo(9.1, "BASE", "head and its fine dark rim", 0.3),
        slope_deg=photo(60.1, "SIDE+REAL", None, 0.3),
    ),
    profile=solid(
        plate_solids(
            449.4,
            203.9,
            3.8,
            PLATEC,
            [(11.3, 48.1, 438.0, 181.9, 0.5)],
            [(u, v, 9.1) for u, v in SCREW_BAY] + [(u, v, 9.0) for u, v in LAMP_BAY],
        ),
        src="BASE+SIDE",
        tol=0.4,
        base="underside of the plate; at x, y = distance from its middle, y down the slope",
    ),
    look=dict(type="plate"),
    material="metal plate",
    colour=CH2,
    finish="satin, white print",
    detail=["Ten flush Torx screws in two rows.", "All modules lie in the opening flush with this plate."],
    refs=[
        ("BASE", "whole plate and opening", crop("BASE", "bay", 0, 0, 449, 204, 0)),
        ("HYB", "the same with modules"),
        ("SIDE", "edge in profile", [890, 480, 1030, 800]),
    ],
    build=[
        "Flat plate at 60.1 degrees; place by the frame `bay`.",
        "Cut the opening, the 17 lamp holes and ten countersunk screw holes.",
    ],
)
A(
    "deck_plate",
    "Deck plate",
    "plate",
    dict(w=W, d=photo(329.1, "BASE+HYB", "length down the slope", 0.6), h=photo(3.8, "SIDE", "edge band above the cheek", 0.5)),
    dims=dict(
        strip_opening_w=photo(426.85, "BASE+HYB", "u 11.3 to 438.15, outer edges of the dark seam", 0.3),
        strip_opening_d=photo(230.75, "BASE+HYB", "v 59.7 to 290.45, outer edges of the dark seam", 0.3),
        fx_opening_w=photo(121.55, "BASE+HYB", "u 316.45 to 438.0, outer edges of the dark seam", 0.3),
        fx_opening_d=photo(44.9, "BASE+HYB", "v 7.18 to 52.08, outer edges of the dark seam", 0.4),
        crossfader_slot_w=photo(54.03, "BASE", "u 137.07 to 191.1", 0.2),
        crossfader_slot_d=photo(1.87, "BASE", None, 0.1),
        lens_hole_dia=photo(9.0, "BASE", "holes of the 8 INSERT lamps", 0.3),
        screw_hole_dia=photo(9.1, "BASE", "head and its fine dark rim", 0.3),
        slope_deg=photo(9.32, "SIDE+REAL", None, 0.15),
    ),
    profile=solid(
        plate_solids(
            449.4,
            329.1,
            3.8,
            PLATEC,
            [
                (11.3, 59.7, 438.15, 290.45, 0.8),
                (316.45, 7.18, 438.0, 52.08, 0.8),
                (XF["u0"], XF["v"] - XF["w"] / 2, XF["u1"], XF["v"] + XF["w"] / 2, 0.3),
            ],
            [(u, v, 9.1) for u, v in SCREW_DECK] + [(u, v, 9.0) for u, v in LAMP_DECK],
        ),
        src="BASE+SIDE",
        tol=0.4,
        base="underside of the plate; at x, y = distance from its middle, y down the slope",
    ),
    look=dict(type="plate"),
    material="metal plate",
    colour=CH2,
    finish="satin, white print",
    detail=[
        "Nine flush Torx screws; two more of the same hold the crossfader.",
        "The FX panel and the strips lie flush in the two openings.",
    ],
    refs=[
        ("BASE", "whole plate and openings", crop("BASE", "deck", 0, 0, 449, 329, 0)),
        ("HYB", "the same with strips"),
        ("REAL", "front edge with the dark gap", [540, 555, 740, 625]),
    ],
    build=[
        "Flat plate at 9.32 degrees; place by the frame `deck`.",
        "Cut both openings, eight lamp holes, the crossfader slot and the countersunk screw holes.",
    ],
)
fold = [(290.77, 90.38), (280.7, 91.9), (275.72, 100.6), (274.85, 100.1), (280.0, 91.0), (290.6, 89.39)]
A(
    "fold_strip",
    "Frame corner that shows in the joint between the two plates",
    "chassis",
    dict(
        w=photo(445.4, "REAL", "full width", 1.0),
        d=est(15.7, "reaches under both plates", 3),
        h=est(11.3, "reaches under both plates", 3),
    ),
    dims=dict(
        visible_gap_y=photo(5.1, "SIDE+REAL", None, 1.0),
        visible_gap_z=photo(3.3, "SIDE+REAL", None, 1.2),
        below_deck_face=photo(3.0, "SIDE", "floor of the notch", 0.8),
    ),
    profile=solid(sheet(o(fold), 445.4, colour="#6f808a"), src="SIDE+REAL", tol=1.0, base=UNIT),
    look=dict(type="panel"),
    material="bare or light painted metal",
    colour="#6f808a as lit on the real photo; the renders show the gap black",
    finish="smooth",
    refs=[
        ("REAL", "light strip under the bay plate", [440, 280, 980, 395]),
        ("SIDE", "notch in profile", [870, 770, 915, 805]),
        ("BASE", "dark band between both faces", [160, 755, 1840, 785]),
    ],
    build=["Bent strip behind the open joint."],
)
A(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=est(20, "usual size for a 15 kg console; no picture shows the feet", 8), h=FOOT),
    dims=dict(places="est: 30 mm from the sides, 75 mm from the rear, 575 mm from the rear"),
    profile=solid(lathe([(0, 0), (9.4, 0), (10, 0.6), (10, F), (0, F)], colour="#0c0c0d"), src=None, c="est", tol=8, base="desk"),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="black (est)",
    finish="matt (est)",
    refs=[
        ("REAL", "the case stands clear of the ground; the feet stay hidden", [160, 520, 760, 690]),
        ("FRONTW", "maker's front view, would settle size and place"),
    ],
    build=["Plain disc until a picture of the underside turns up."],
    unknown=["size, number and place"],
)
A(
    "module_rail",
    "Rail behind the plates that holds the modules",
    "other",
    dict(
        w=photo(426.2, "BASE", None, 1.0),
        d=photo(9.5, "BASE", "widest visible part", 0.8),
        h=est(3, "sheet or bar behind the plate", 1.5),
    ),
    dims=dict(
        thread_hole_dia=photo(3.0, "BASE", "one at every slot centre, light rim 3.8", 0.4),
        hole_pitch=photo(38.1, "BASE", None, 0.1),
        below_plate_face=est(3.8, "directly behind the plate", 1.0),
    ),
    profile=solid(
        block(426.2, 9.5, 3, colour="#8b8b8a", metal=True),
        [bore(3.0, 30.3 + 38.1 * k - MID, 0, h=3) for k in range(11)],
        src="BASE",
        tol=1.0,
        base="underside of the rail",
    ),
    look=dict(type="panel"),
    material="bare aluminium or zinc plated steel",
    colour="#8b8b8a light metal",
    finish="bare metal, fine scratches",
    detail=["Hidden by the modules in this build; visible in the Base Console."],
    refs=[
        ("BASE", "deck rail with threaded holes", crop("BASE", "deck", 11, 60, 316, 70, 1)),
        ("BASE15", "the same at 1500 px"),
        ("EXP", "expander with open bays"),
    ],
    build=["Four equal bars: two behind the bay opening, two behind the deck opening."],
)
A(
    "edge_connector",
    "Card edge connector for one 500 series module",
    "other",
    dict(
        w=photo(9.8, "BASE", None, 0.5),
        d=photo(81.6, "BASE", "scale from 15 contacts at 0.156 in", 0.6),
        h=est(14, "usual height of a 0.156 in card edge connector", 3),
    ),
    dims=dict(
        housing=photo(66.8, "BASE", "contact housing 66.8 x 8.3", 0.6),
        hole_distance=photo(74.2, "BASE", None, 0.6),
        contacts=15,
        contact_pitch=pub(3.96, "F500", "0.156 in, 15-pin edge connector", 0.05),
    ),
    profile=solid(
        block(9.8, 81.6, 4, colour="#2458a8", r=1.5),
        block(8.3, 66.8, 14, colour="#2458a8"),
        block(1.8, 62, 12, z=5, cut=True),
        cyl(3.2, 8, 0, 37.1, -1, cut=True),
        cyl(3.2, 8, 0, -37.1, -1, cut=True),
        src="BASE",
        tol=1.0,
        base="back board",
    ),
    look=dict(type="socket", style="edge connector"),
    material="blue plastic, tin contacts",
    colour="#2458a8 blue (est from the render)",
    finish="moulded",
    detail=["Eleven stand on the green back board: ten slots and one behind the meter panel. Hidden in this build."],
    refs=[
        ("BASE", "open bay with the eleven connectors", crop("BASE", "bay", 11, 48, 438, 182, 0)),
        ("EXP", "expander with open bays"),
        ("F500", "15-pin edge connector of the format"),
    ],
    build=["Only needed for the Base Console look with open bays."],
    unknown=["distance behind the plate: about 155 mm, from the length of the M-501 (170 mm with knobs)"],
)
A(
    "back_board",
    "Green back board of the module bay",
    "other",
    dict(w=est(427, "as wide as the row of connectors", 6), d=photo(110, "BASE", None, 3), h=est(1.6, "usual board", 0.2)),
    profile=solid(block(427, 110, 1.6, colour="#0a7a4c"), src="BASE", tol=5, base="underside of the board"),
    look=dict(type="panel"),
    material="circuit board",
    colour="#0a7a4c green",
    finish="satin solder mask, white flat cable headers along the lower edge",
    refs=[("BASE", "open bay", crop("BASE", "bay", 11, 48, 438, 182, 0)), ("BASE15", "the same at 1500 px")],
    build=["Only needed for the Base Console look with open bays."],
)

# ---- 6. PIECES: screws -------------------------------------------------------------------------------------------------------------
SCREWC = "#2a2b2d"


def flush(d, k, h, recess, colour):
    """countersunk head: a cone with a flat top; the top lies level with the plate, so the piece stands h below the face"""
    return solid(
        lathe([(0, 0), (k, 0), (d / 2, h - 0.25), (d / 2, h), (0, h)], colour=colour),
        dict(xy=recess, h=3, at=[0, 0, p2(h - 1.5)], cut=True),
        src="BASE",
        tol=0.3,
        base="lower end of the head cone; the flat top is level with the plate",
    )


A(
    "screw_frame",
    "Flush Torx screw of the case",
    "screw",
    dict(dia=photo(8.8, "BASE", "8.62 to 8.97 on 19 heads", 0.2), h=est(2.4, "cone of an M4 or M5 countersunk head", 0.4)),
    dims=dict(
        star=photo(3.8, "BASE", "across the points: size T20", 0.3),
        proud=photo(0.0, "REAL+SIDE", "heads lie level: none stands out in the rear outline or on the deck", 0.3),
        rim_gap=photo(0.15, "BASE", "fine dark line round the head", 0.1),
    ),
    profile=flush(8.8, 2.0, 2.4, star(3.8), SCREWC),
    look=dict(type="screw", style="countersunk torx"),
    material="steel, blackened",
    colour="#2a2b2d, catches the light like the plate",
    finish="black oxide, satin",
    detail=[
        "Star recess T20, about 1.5 mm deep.",
        "10 on the bay plate, 9 on the deck plate, 2 at the crossfader, 11 on each cheek.",
    ],
    standard="screw_countersunk_torx_iso14581",
    refs=[
        ("BASE", "deck screw from straight above, star and rim line", [195, 785, 250, 835]),
        ("SIDE", "cheek screws", [440, 940, 560, 1040]),
        ("REAL", "front row on the deck", [540, 555, 740, 625]),
    ],
    build=["Set the head level with the face in its 9.1 mm hole.", "Cut the six-point star."],
    unknown=["thread size: M4 fits the head and the star"],
)
A(
    "screw_head",
    "Cylinder head Torx screw of the rear wall, the roof and the lower corners",
    "screw",
    dict(
        dia=photo(7.05, "REAR", "6 heads on the wall 6.92 to 7.16; 6.6 at the foot of the four on the roof", 0.3),
        h=photo(3.25, "REAR", "roof screws, from the parallax between foot and top", 0.5),
    ),
    dims=dict(top_dia=photo(6.4, "REAR", "6.1 on the roof", 0.4), star=photo(3.1, "REAR", "dark recess", 0.4)),
    profile=solid(
        lathe([(0, 0), (3.52, 0), (3.5, 2.8), (3.2, 3.25), (0, 3.25)], colour="#1a1a1c"),
        dict(xy=star(3.6), h=3, at=[0, 0, 1.6], cut=True),
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="screw", style="cylinder head torx"),
    material="steel, blackened",
    colour="#1a1a1c",
    finish="black oxide, narrow light rim",
    detail=["Stands proud of the sheet and throws a shadow: six on the wall, four on the roof, one on each lower corner."],
    refs=[
        ("REAR", "wall, upper row", rear_crop(395, 158, 405, 168)),
        ("EXPR", "wall, brightly lit: head and shadow", [200, 725, 260, 785]),
        ("EXPR", "lower corner", [60, 1390, 120, 1450]),
        ("REAR15", "the same at 1500 px"),
    ],
    build=["Short cylinder with a small edge radius and a six-point star."],
)
A(
    "screw_module",
    "Flush M3 Torx screw of modules, strips and panels",
    "screw",
    dict(dia=photo(5.4, "BASE+F101", "heads 5.36 to 5.61", 0.15), h=est(1.6, "cone of an M3 countersunk head", 0.3)),
    dims=dict(
        hole_dia=photo(3.15, "M501+F101", "through holes", 0.1),
        countersink_dia=photo(5.5, "M501+F101", "5.9 on the K7 end bars", 0.2),
        star=photo(2.75, "F101+K7", "across the points: size T10", 0.3),
    ),
    profile=flush(5.35, 1.5, 1.6, star(2.75), "#1a1a1c"),
    look=dict(type="screw", style="countersunk torx"),
    material="steel, blackened",
    colour="#1a1a1c, looks light grey where the lamp hits it",
    finish="black oxide, satin",
    detail=["Holds M-501, strips, FX panel, master panel, meter panel and the K7 end bars; two more hold every fader."],
    standard="screw_countersunk_torx_iso14581",
    refs=[
        ("F101", "fader screw from straight above", [700, 795, 760, 840]),
        ("F101B", "the same at an angle: lobes of the star", [595, 780, 632, 820]),
        ("K7", "end bar with two screws", [575, 35, 655, 120]),
        ("HYB", "module screws in both rows", crop("HYB", "bay", 11, 48, 240, 56)),
    ],
    build=["Countersink 5.5 mm, set the head level with the panel, six-point star about 1 mm deep."],
)
A(
    "screw_blank",
    "Black button head screw of the blank panels",
    "screw",
    dict(dia=photo(5.6, "REAL+HYB", "5.4 on the render", 0.4), h=est(1.65, "M3 button head", 0.4)),
    dims=dict(recess=photo(2.2, "REAL", "dark middle, shape not readable", 0.5)),
    profile=solid(
        lathe([(0, 0), (2.8, 0), (2.75, 0.5), (2.2, 1.25), (1.3, 1.65), (0, 1.65)], colour="#0f1012"),
        dict(xy=star(2.6), h=3, at=[0, 0, 0.6], cut=True),
        c="est",
        src=None,
        tol=0.4,
    ),
    look=dict(type="screw", style="button torx"),
    material="steel, blackened",
    colour="#0f1012",
    finish="black oxide, small sharp highlight",
    detail=["Darker and rounder than the flush screws beside it on the real photo: four in slots 9 and 10."],
    refs=[
        ("REAL", "slots 9 and 10, upper row", [870, 145, 940, 165]),
        ("REAL", "lower row", [825, 312, 895, 335]),
        ("HYB", "slots 9 and 10", crop("HYB", "bay", 317, 48, 393, 60)),
    ],
    build=["Low dome with a small star recess."],
)
A(
    "screw_cap",
    "M3 socket cap screw of the 100 series modules",
    "screw",
    dict(
        dia=photo(5.5, "T102C+HYB", "heads in the hole corners", 0.3),
        h=est(3.0, "M3 socket cap head: height equals the thread", 0.3),
    ),
    dims=dict(hexagon=est(2.5, "M3 socket cap", 0.1)),
    profile=solid(
        lathe([(0, 0), (2.75, 0), (2.75, 2.7), (2.5, 3.0), (0, 3.0)], colour="#121214"),
        dict(xy=ngon(2.5), h=3, at=[0, 0, 1.3], cut=True),
        c="est",
        src=None,
        tol=0.3,
    ),
    look=dict(type="screw", style="socket cap"),
    material="steel, blackened",
    colour="#121214, blue white rim light on the real photo",
    finish="black oxide",
    standard="screw_socket_cap_iso4762",
    refs=[
        ("T102C", "the four screws beside the module"),
        ("T104C", "the same with the M-104"),
        ("REAL", "on the M-108", [835, 160, 850, 195]),
    ],
    build=["Cylinder with a deep hexagon socket, four at each 100 series module."],
)
cross = [dict(box=[0.8, 2.6, 2], at=[0, 0, 0.8], cut=True), dict(box=[2.6, 0.8, 2], at=[0, 0, 0.8], cut=True)]
A(
    "screw_small",
    "Small black screw between the rear sockets",
    "screw",
    dict(dia=photo(4.8, "REAR", "five heads, 4.6 to 5.0", 0.2), h=est(1.6, "domed head", 0.5)),
    profile=solid(
        lathe([(0, 0), (2.4, 0), (2.3, 0.6), (1.6, 1.35), (0, 1.6)], colour="#151517"), cross, c="est", src=None, tol=0.5
    ),
    look=dict(type="screw", style="pan"),
    material="steel, blackened",
    colour="#151517",
    finish="shiny black",
    refs=[
        ("EXPR", "between the RCA sockets, brightly lit", [1610, 860, 1650, 895]),
        ("REAR", "between the RCA and CV sockets", rear_crop(26, 130, 32, 138)),
    ],
    build=["Low dome with a cross recess."],
)
A(
    "screw_xlr",
    "Screw beside the XLR sockets",
    "screw",
    dict(dia=photo(5.3, "REAR", "four heads", 0.2), h=est(1.6, "domed head", 0.5)),
    profile=solid(
        lathe([(0, 0), (2.65, 0), (2.5, 0.6), (1.7, 1.35), (0, 1.6)], colour="#151517"), cross, c="est", src=None, tol=0.5
    ),
    look=dict(type="screw", style="pan"),
    material="steel, blackened",
    colour="#151517",
    finish="shiny black",
    refs=[("REAR", "upper XLR", rear_crop(405, 112, 435, 142)), ("REAR15", "the same at 1500 px")],
    build=["Low dome, two at each XLR, diagonal."],
)
A(
    "dsub_post",
    "Hexagon post of the D-sub sockets",
    "screw",
    dict(dia=photo(5.3, "REAR", "across the corners", 0.4), h=est(5.0, "usual 4-40 screw lock", 1.0)),
    dims=dict(across_flats=photo(4.75, "REAR", None, 0.3), thread_hole=photo(2.4, "EXPR", "dark middle", 0.4)),
    profile=solid(
        dict(xy=ngon(4.75), h=5.0, at=[0, 0, 0], colour="#b4b5b8", metal=True),
        cyl(2.4, 4, z=2, cut=True),
        c="est",
        src=None,
        tol=1.0,
    ),
    look=dict(type="screw", style="hex post"),
    material="steel, nickel plated",
    colour="#b4b5b8 silver",
    finish="satin nickel",
    refs=[
        ("EXPR", "both sides of every D-sub, brightly lit", [895, 1000, 1320, 1210]),
        ("REAR", "both sides of every D-sub", rear_crop(140, 90, 195, 101)),
        ("DSUB", "distance 47.04 and 33.32 mm"),
    ],
    build=["Hexagonal post with a threaded hole."],
)
A(
    "screw_mains",
    "Silver screw of the mains block",
    "screw",
    dict(dia=photo(5.8, "EXPR", None, 0.5), h=est(2.0, "button head", 0.5)),
    dims=dict(recess=photo(2.6, "EXPR", "dark middle", 0.5)),
    profile=solid(
        lathe([(0, 0), (2.9, 0), (2.75, 0.8), (1.8, 1.7), (0, 2.0)], colour="#b8babd", metal=True),
        dict(xy=star(2.6), h=3, at=[0, 0, 0.8], cut=True),
        c="est",
        src=None,
        tol=0.5,
    ),
    look=dict(type="screw", style="button"),
    material="steel, zinc plated",
    colour="#b8babd silver",
    finish="shiny",
    refs=[
        ("EXPR", "both sides of the mains block", [160, 1290, 450, 1420]),
        ("REAR", "the same in shade", rear_crop(350, 5, 417, 38)),
    ],
    build=["Two, left and right of the inlet."],
)
A(
    "screw_base",
    "Button head screw under the base plate",
    "screw",
    dict(dia=photo(7.0, "REAL", "outline under the front edge", 1.0), h=photo(2.7, "REAL", "2 to 3.5 mm below the base", 0.8)),
    profile=solid(
        lathe([(0, 0), (3.5, 0), (3.2, 1.2), (2.0, 2.4), (0, 2.7)], colour="#101012"),
        src="REAL",
        tol=0.8,
        base="base plate; the head points down",
    ),
    look=dict(type="screw", style="button"),
    material="steel, blackened",
    colour="#101012",
    finish="black",
    refs=[("REAL", "four small bumps under the front edge", [180, 545, 720, 680]), ("SIDE", "base line of the case")],
    build=["Four near the front edge; more may sit further back."],
    unknown=["screws further back under the base"],
)

# ---- 7. PIECES: modules, strips and panels -------------------------------------------------------------------------------------------
T501, T101, T108 = J("text-m501"), J("text-m101"), J("text-m108")
T104, R108 = J("text-real-m104"), J("text-real-m108")
UP = 0.18  # the picture of the M-102 reads the panel 0.18 mm too low against its own four holes
T102 = [dict(t, y0=t["y0"] - UP, y1=t["y1"] - UP) for t in J("text-m102")]
T104 = T104[:14] + [dict(text="LP", x0=7.65, y0=46.27, x1=9.79, y1=47.63, h=1.45)] + T104[14:]
T108 = [t for t in T108 if t["y0"] < 24] + [
    t for t in R108 if t["y0"] > 24 and t["text"] != "REV 1"
]  # the console carries the lettering of the loose module under the dials, but its lamp columns stand where the render shows them
f1, f2 = J("text-f101"), J("text-f102")
shift = lambda t, dx, dy: dict(t, x0=t["x0"] + dx, x1=t["x1"] + dx, y0=t["y0"] + dy, y1=t["y1"] + dy)
g1, g2 = {t["text"]: t for t in f1 if t["y0"] > 130}, {t["text"]: t for t in f2 if t["y0"] > 130}
TF1 = (
    f1
    + [shift(g2[k], -19.3, 0.34) for k in ("2", "1")]
    + [shift(max((t for t in f2 if t["text"] == "0"), key=lambda t: t["y0"]), -19.3, 0.34)]
)
TF2 = [t for t in f2 if t["text"] != "4"] + [shift(g1[k], 19.3, -0.34) for k in ("6", "5", "4")]
UV5, UVS = (
    lambda s: 11.82 + 38.07 * s,
    lambda i: 11.73 + 38.1 * i,
)  # from the dark seams, the holes and the prints on HYB, checked on the real photo
V5, VS = 48.28, 59.9

# places on each module, in its own frame (x right, y down from the top left corner)
GEO = dict(
    m501=dict(
        size=(37.88, 133.35),
        dials=[
            ("gain", "GAIN", 14.83, 19.61, "black"),
            ("out", "OUT", 14.83, 38.42, "black"),
            ("hi", "HI", 14.83, 57.33, "blue"),
            ("mid", "MID", 14.83, 76.16, "green"),
            ("freq", "FREQ", 14.83, 94.94, "green"),
            ("low", "LOW", 14.83, 113.79, "red"),
        ],
        lenses=[
            ("48v", "48V phantom power", 28.9, 53.7),
            ("hiz", "HI Z", 28.9, 65.65),
            ("pad", "PAD", 28.9, 77.7),
            ("phase", "PHASE", 28.9, 89.85),
            ("nq", "NARROW Q", 28.9, 101.85),
            ("eqin", "EQ IN", 28.9, 114.0),
        ],
        leds=[(28.84, 12.66 + 3.49 * i, i) for i in range(7)],
        screws=[(18.84, 3.94), (18.83, 129.23)],
        pins=(-6.0, 0.0),
    ),
    m101=dict(
        size=(75.85, 30.0),
        brass=(14.5, 19.4),
        lenses=[("phono", "PHONO", 46.4, 19.7), ("mx180", "MX180", 62.1, 19.7)],
        leds=[(x, 2.97 + 3.52 * i, i) for x in (29.2, 34.27) for i in range(7)],
        corners=[(3.43, 7.38), (73.08, 7.38), (3.42, 22.6), (73.08, 22.64)],
    ),
    m102=dict(
        size=(75.85, 30.0),
        dials=[("low", "LOW", 14.4, 18.82, "red"), ("mid", "MID", 38.15, 18.82, "green"), ("hi", "HI", 61.96, 18.82, "blue")],
        lenses=[("on", "ON", 62.15, 5.68)],
        corners=[(3.47, 7.38), (73.0, 7.38), (3.5, 22.62), (72.96, 22.62)],
        pins=(0.0, 6.5),
    ),
    m104=dict(
        size=(75.85, 50.5),
        dials=[
            ("gain", "GAIN", 14.4, 18.58, "black"),
            ("out", "OUT", 38.1, 18.58, "black"),
            ("dyn", "DYN", 61.9, 18.58, "black"),
            ("lphp", "LP/HP", 14.4, 39.37, "black"),
            ("freq", "FREQ", 38.1, 39.37, "yellow"),
            ("res", "RES", 61.9, 39.37, "black"),
        ],
        lenses=[("on", "ON", 61.83, 5.75)],
        corners=[(3.4, 7.5), (72.85, 7.5), (3.4, 43.05), (72.85, 43.05)],
        pins=(0.0, 6.5),
    ),
    m108=dict(
        size=(75.85, 30.0),
        brass=(14.43, 18.69),
        dials=[("out", "OUT", 38.12, 18.69, "black")],
        lenses=[],
        boost=(26.49, 20.91),
        leds=[(x, 3.1 + 3.5 * i, i) for x in (58.05, 65.03) for i in range(7)],
        corners=[(3.4, 7.4), (72.7, 7.4), (3.4, 22.6), (72.7, 22.6)],
        pins=(0.0, 6.5),
    ),
    f101=dict(
        size=(37.85, 230.0),
        dials=[
            ("pan", "PAN", 14.97, 73.17, "black"),
            ("aux1", "AUX 1", 14.97, 92.01, "yellow"),
            ("aux2", "AUX 2", 14.95, 110.83, "orange_red"),
        ],
        lenses=[
            ("mom", "MOM, solo only while pressed", 29.1, 70.2),
            ("pfl", "PFL", 29.1, 82.25),
            ("bus1", "BUS 1", 29.1, 94.35),
            ("bus2", "BUS 2", 29.1, 106.5),
            ("master", "MASTER", 29.1, 118.5),
        ],
        leds=[(29.7, 155.0 + 3.48 * i, i) for i in range(7)],
        screws=[(18.9, 3.93), (18.9, 226.0), (15.0, 125.3), (14.95, 205.4)],
        keys=[("on", "ON", "black", 14.85, 27.5), ("solo", "SOLO", "white", 14.95, 50.2)],
        fader=(14.91, 165.29, 2.82, 70.78),
        switch=(29.71, 139.64, 3.13, 10.14),
    ),
    f102=dict(
        size=(76.1, 230.0),
        dials=[
            ("bal", "BAL", 34.18, 72.93, "black"),
            ("aux1", "AUX 1", 34.18, 91.75, "yellow"),
            ("aux2", "AUX 2", 34.18, 110.54, "orange_red"),
        ],
        lenses=[
            ("mom", "MOM, solo only while pressed", 48.1, 70.29),
            ("pfl", "PFL", 48.1, 82.28),
            ("bus1", "BUS 1", 48.1, 94.34),
            ("bus2", "BUS 2", 48.1, 106.36),
            ("master", "MASTER", 48.1, 118.5),
        ],
        leds=[(x, 154.62 + 3.505 * i, i) for x in (48.86, 55.88) for i in range(7)],
        screws=[(19.03, 4.1), (57.1, 4.1), (19.03, 225.9), (57.1, 225.9), (34.2, 125.1), (34.14, 205.25), (62.94, 168.18)],
        keys=[("on", "ON", "black", 34.12, 27.31), ("solo", "SOLO", "white", 34.13, 50.06)],
        fader=(34.13, 165.1, 2.82, 70.78),
        switch=(48.81, 139.5, 3.13, 10.14),
    ),
)


def panel_solids(g, h, colour):
    """the front panel of a module with all its holes"""
    w, d = g["size"]
    holes = (
        [(x, y, 8.8) for _, _, x, y in g.get("lenses", [])]
        + [(x, y, 2.25) for x, y, _ in g.get("leds", [])]
        + [(x, y, 5.5) for x, y in g.get("screws", [])]
    )
    if g.get("pins"):
        holes += [(x + g["pins"][0], y + g["pins"][1], 2.1) for _, _, x, y, _ in g["dials"]]
    if g.get("boost"):
        holes.append((*g["boost"], 5.0))
    openings = [(x - 9.1, y - 9.1, x + 9.1, y + 9.1, 0.5) for *_, x, y in g.get("keys", [])]
    for k in ("fader", "switch"):
        if g.get(k):
            x, y, a, b = g[k]
            openings.append((x - a / 2, y - b / 2, x + a / 2, y + b / 2, a / 2 - 0.05))
    return plate_solids(w, d, h, colour, openings, holes)


ORIGIN = "underside of the panel; at x, y = distance from its middle, y down the plate"
panel_mat = dict(material="aluminium panel", finish="satin, white print")
A(
    "m501_panel",
    "M-501 mic/line preamp and EQ: front panel",
    "panel",
    dict(
        w=photo(37.88, "M501", None, 0.15),
        d=photo(133.35, "M501", "scaled on the format height, checked on hole distance", 0.2),
        h=photo(3.0, "T501S", "true side view", 0.2),
    ),
    dims=dict(
        slot_pitch=pub(38.1, "F500", "1.5 in", 0.05),
        format_height=pub(133.35, "F500", "5.25 in", 0.05),
        module_depth=pub(170.0, "D_501", "17.00 x 13.30 x 3.80 cm", 1.0),
        fixing_holes=[[18.84, 3.94], [18.83, 129.23]],
        fixing_hole_dia=photo(3.14, "M501", "countersunk to 5.5", 0.1),
        lamp_hole_dia=photo(8.8, "M501", None, 0.2),
        led_hole_dia=photo(2.15, "M501", None, 0.15),
        locating_holes="diameter 2.1 beside every dial, 6.0 mm to its left",
    ),
    profile=solid(panel_solids(GEO["m501"], 3.0, PLATEC), src="M501+T501S", tol=0.2, base=ORIGIN),
    look=dict(type="panel"),
    colour=CH2,
    printed=dict(
        frame="origin top left of the panel, x right, y down, mm",
        words=local(T501),
        rings="six dials, see the printed_ticks in dossier.json",
        logo_zone=[23.6, 1.6, 36.8, 5.0],
    ),
    maker_part="ROD-100021",
    detail=[
        "Six knobs on the left, six lens buttons and seven LEDs on the right.",
        "Behind it two boards, two transformers and a perforated screen plate, 170 mm deep over the knobs; hidden in the console.",
    ],
    refs=[("M501", "straight on"), ("M501K", "three quarter view"), ("T501S", "true side view"), ("D_501", "published size")],
    build=[
        "Plate 37.88 x 133.35 x 3 mm, square corners.",
        "Cut six bushing holes, six 8.8 mm lens holes and seven 2.15 mm LED holes at the control places.",
        "Print white: words, label boxes with dark letters, rings.",
    ],
    **panel_mat,
)
A(
    "k7_bar",
    "K7 adapter: end bar",
    "panel",
    dict(
        w=photo(76.0, "K7", "two slots less a fine gap", 0.15),
        d=photo(10.5, "K7+HYB+REAL", "10.65 on the loose adapter, 10.9 on the render, 10.3 on the real photo", 0.3),
        h=est(3.0, "level with the 3 mm panels beside it", 0.5),
    ),
    dims=dict(
        adapter_height=pub(133.35, "D_K7", None, 0.1),
        adapter_width=pub(76.2, "D_K7", None, 0.1),
        fixing_holes=[[18.84, 3.8], [57.0, 3.8]],
    ),
    profile=solid(plate_solids(76.0, 10.5, 3.0, PLATEC), src="K7", tol=0.3, base=ORIGIN),
    look=dict(type="panel"),
    material="metal, black",
    colour="#242326 like the bay plate",
    finish="satin, no print",
    maker_part="ROD-100130 (whole adapter)",
    detail=["One above and one below the three 100 series modules, two black screws each."],
    refs=[
        ("K7", "both bars"),
        ("K7T", "studio photo"),
        ("HYB", "in slots 5 to 8", crop("HYB", "bay", 163, 48, 317, 60)),
        ("D_K7", "sizes and layouts"),
    ],
    build=["Plain bar 76.0 x 10.5 mm at the top and bottom of the double slot."],
)
A(
    "k7_rail",
    "K7 adapter: perforated side rail",
    "strip",
    dict(
        w=photo(5.6, "K7", "x 0.8 to 6.4", 0.3), d=photo(112.0, "K7", "between the end bars", 0.4), h=est(1.5, "sheet metal", 0.5)
    ),
    dims=dict(
        hole_dia=photo(2.75, "K7", None, 0.2),
        hole_pitch=pub(5.08, "D_100", "1 HP", 0.02),
        hole_line_from_edge=photo(3.5, "K7", None, 0.2),
    ),
    profile=solid(
        block(5.6, 112, 1.5, colour="#b5b7ba", metal=True),
        [bore(2.75, -0.1, 5.08 * (k - 10.5), h=1.5) for k in range(22)],
        src="K7",
        tol=0.4,
        base="underside of the rail",
    ),
    look=dict(type="panel"),
    material="steel, zinc plated or bare",
    colour="#b5b7ba light metal",
    finish="bare metal",
    detail=["Covered by the modules here; it shows in an empty K7. The four socket cap screws of each module go into its holes."],
    refs=[("K7", "both rails with their row of holes"), ("K7K", "the same at 600 px"), ("K7T", "studio photo")],
    build=["Strip with 22 holes at 5.08 mm, one on each side, 2 mm below the module faces."],
)
W100 = pub(75.85, "D_100", "100 series panel width", 0.1)
T100 = pub(2.0, "D_100", "2 mm aluminium", 0.1)
for q in (
    (
        "m101",
        "M-101 stereo phono/line preamp: front panel",
        30.0,
        "#111111",
        "black",
        "satin, white print",
        T101,
        ["M101A", "T101", "M101B", "D_101"],
        "one brass gain knob, 14 LEDs, two lens buttons, one extra black screw at x 54.18, y 16.34",
        None,
        "The maker's render of this build shows it orange, the maker's product photo and the real console show it black: build it black.",
    ),
    (
        "m102",
        "M-102 stereo equalizer: front panel",
        30.0,
        "#111111",
        "black",
        "satin, white print",
        T102,
        ["M102A", "T102", "M102B", "D_102"],
        "three knobs LOW red, MID green, HI blue and one lens button",
        "ROD-100010",
        None,
    ),
    (
        "m104",
        "M-104 stereo dynamic filter: front panel",
        50.5,
        "#e0e0de",
        "light grey",
        "satin, black print, label boxes black with light letters",
        T104,
        ["T104", "M104A", "M104B", "D_104"],
        "six knobs (FREQ yellow, the others black) and one lens button",
        None,
        "Two printings exist: the one now sold (GAIN, OUT, DYN, LP/HP, FREQ, RES) is used here.",
    ),
    (
        "m108",
        "M-108 discrete stereo line preamp: front panel",
        30.0,
        "#ff7000",
        "acid orange",
        "satin, white print",
        T108,
        ["M108A", "T108", "M108B", "D_108"],
        "brass gain knob, +30dB push button, OUT knob and 14 LEDs",
        None,
        "The studio photo of a loose module also shows REV 1 at x 68.8 to 72.9, y 26.9 to 28.0; it is not on the console pictures.",
    ),
):
    i, name, dd, col, colname, fin, tx, rf, what, no, more = q
    A(
        i + "_panel",
        name,
        "panel",
        dict(w=W100, d=pub(dd, "D_100", "actual height of a 6 HP or 10 HP panel", 0.15), h=T100),
        dims=dict(
            fixing_holes=[list(c) for c in GEO[i]["corners"]],
            fixing_hole_dia=photo(3.1, rf[1], None, 0.1),
            measured_size=photo(
                75.85, rf[1], "scaled on this width; the height then reads %.2f" % (50.6 if dd > 40 else 30.05), 0.2
            ),
        ),
        profile=solid(panel_solids(GEO[i], 2.0, col), src=rf[1] + "+D_100", tol=0.2, base=ORIGIN),
        look=dict(type="panel"),
        material="aluminium, 2 mm",
        colour=f"{col} {colname}",
        finish=fin,
        printed=dict(frame="origin top left of the panel, x right, y down, mm", words=local(tx), logo_zone=[4.4, 1.3, 22.2, 4.9]),
        maker_part=no,
        detail=[f"Carries {what}."] + ([more] if more else []) + ["Fixed by four black socket cap screws at the corner holes."],
        refs=[
            (rf[0], "straight on"),
            (rf[1], "studio photo straight on"),
            (rf[2], "at an angle with the boards"),
            (rf[3], "published size"),
        ],
        build=[
            "Plate 2 mm thick, square corners; its face is level with the bay plate.",
            "Cut the holes at the control places, print the words, boxes and rings.",
        ],
    )
A(
    "blank_panel",
    "Blank panel for an empty slot",
    "panel",
    dict(
        w=photo(37.9, "REAL", "seams at u 316.4, 354.6 and 392.9", 0.4),
        d=photo(133.3, "HYB", None, 0.4),
        h=est(3.0, "as the M-501 panel", 0.5),
    ),
    dims=dict(fixing_holes=[[18.9, 3.94], [18.9, 129.23]]),
    profile=solid(plate_solids(37.8, 133.2, 3.0, PLATEC), src="REAL+HYB", tol=0.4, base=ORIGIN),
    look=dict(type="panel"),
    material="aluminium panel",
    colour=CH2,
    finish="satin, no print",
    detail=[
        "Two of them in slots 9 and 10 with a visible seam between them on the real photo; the render shows one plate without the seam."
    ],
    refs=[("REAL", "slots 9 and 10", [815, 120, 950, 340]), ("HYB", "the same slots", crop("HYB", "bay", 317, 48, 393, 182, 0))],
    build=["Plain plate, one black button head screw above and below."],
)
A(
    "meter_panel",
    "Master meter panel",
    "panel",
    dict(
        w=photo(44.55, "BASE", "u 393.15 to 437.7", 0.3),
        d=photo(133.2, "BASE", None, 0.4),
        h=est(3.0, "as the module panels", 0.5),
    ),
    dims=dict(
        fixing_holes=[[18.8, 3.85], [18.75, 129.05]],
        bar_window_w=photo(2.7, "BASE", "two slots with round ends", 0.2),
        bar_window_d=photo(102.4, "BASE", None, 0.2),
    ),
    profile=solid(
        plate_solids(
            44.55,
            133.2,
            3.0,
            PLATEC,
            [(x - 1.35, 15.25, x + 1.35, 117.65, 1.3) for x in (14.79, 29.78)],
            [(18.8, 3.85, 5.5), (18.75, 129.05, 5.5)],
        ),
        src="BASE",
        tol=0.3,
        base=ORIGIN,
    ),
    look=dict(type="panel"),
    colour=CH2,
    detail=["Scale dB, +26 to -24 and ON in 20 rows of 5.0 mm with a tick on both sides of every number."],
    refs=[
        ("BASE", "whole panel", crop("BASE", "bay", 393, 48, 438, 182, 1)),
        ("HYB", "lit from ON to -15"),
        ("REAL", "lit in segments", [900, 145, 990, 350]),
    ],
    build=["Plate at the right end of the bay opening, two slots for the meter bars."],
    **panel_mat,
)
for i, name, ww, orange, tx, rf, hh in (
    (
        "f101",
        "MX-F-101 mono channel strip: front panel",
        photo(37.85, "F101+HYB", None, 0.15),
        False,
        TF1,
        ["F101", "F101B", "HYB", "D_STRIP"],
        [[18.9, 3.93], [18.9, 226.0]],
    ),
    (
        "f102",
        "MX-F-102 stereo channel strip: front panel",
        photo(76.1, "F102", None, 0.2),
        True,
        TF2,
        ["F102", "HYB", "REAL", "D_STRIP"],
        [[19.03, 4.1], [57.1, 4.1], [19.03, 225.9], [57.1, 225.9]],
    ),
):
    A(
        i + "_panel",
        name,
        "panel",
        dict(
            w=ww,
            d=photo(230.0, rf[0], "scaled on the published 230 mm", 0.2),
            h=photo(3.0, "F101B", "edge on the angled picture", 0.4),
        ),
        dims=dict(
            published_length=pub(230, "D_STRIP", "23 cm", 0.5),
            published_width=pub(76 if orange else 38, "D_STRIP", None, 0.5),
            published_depth=pub(85, "D_STRIP", "8.5 cm over the knobs", 1.0),
            fixing_holes=hh,
            fixing_hole_dia=photo(3.17, "F101", "countersunk to 5.5", 0.1),
            key_opening=photo(18.2, "F101", "two square openings", 0.2),
            fader_slot_w=photo(2.82, "F101", "round ends", 0.1),
            fader_slot_d=photo(70.78, "F101", None, 0.2),
            switch_slot_w=photo(3.13, "F101", "round ends", 0.1),
            switch_slot_d=photo(10.14, "F101", None, 0.2),
        ),
        profile=solid(panel_solids(GEO[i], 3.0, "#ff7000" if orange else "#1d1d1f"), src=rf[0], tol=0.25, base=ORIGIN),
        look=dict(type="panel"),
        material="aluminium panel",
        colour=(
            "#ff7000 acid orange (the render shows #ff6344)"
            if orange
            else "#1d1d1f black on the real photo, #242326 charcoal on the render"
        ),
        finish="satin, white print" + (", black screws" if orange else ""),
        printed=dict(frame="origin top left of the strip, x right, y down, mm", words=local(tx)),
        maker_part="ROD-100036" if orange else "ROD-100035",
        detail=[
            "ON key, SOLO key, three knobs, five lens buttons, X/THRU/Y switch, %s, 60 mm fader."
            % ("two columns of seven LEDs" if orange else "seven LEDs")
        ]
        + (["One more black screw at x 62.94, y 168.18."] if orange else []),
        refs=[
            (rf[0], "straight on"),
            (rf[1], "at an angle" if not orange else "two of them on the deck"),
            (rf[2], "on the console"),
            (rf[3], "published size"),
        ],
        build=[
            "Plate with square corners, level with the deck plate.",
            "Cut the openings at the listed places, print words, boxes, rings, ticks and the three switch marks.",
        ],
    )

# master section and FX section: places on the deck plate itself (u, v)
COL = [331.54, 354.38, 377.31, 400.17, 423.1]
MKEYS = [
    ("on_%s" % n, "ON %s" % t, "black", u, 87.6)
    for n, t, u in (
        ("9_10", "9-10", 331.5),
        ("11_12", "11-12", 354.45),
        ("13_14", "13-14", 377.2),
        ("15_16", "15-16", 400.1),
        ("master", "MASTER", 423.05),
    )
]
MKEYS += [
    ("scene_" + t.lower(), "Scene " + t, "black", 423.07, v) for t, v in (("A", 193.65), ("B", 216.5), ("C", 239.3), ("D", 262.2))
]
MKEYS += [("preview", "PREVIEW", "white", 400.5, 239.3), ("solo_release", "SOLO RELEASE", "white", 400.5, 262.4)]
MLENS = [
    ("aux1_usb", "AUX 1 TO USB", 326.73, 110.41), ("aux1_sr", "AUX 1 send or return to USB", 336.77, 110.41),
    ("aux2_usb", "AUX 2 TO USB", 349.6, 110.41), ("aux2_sr", "AUX 2 send or return to USB", 359.65, 110.41),
    ("bus1_usb", "BUS 1 TO USB", 372.45, 110.41), ("bus1_sr", "BUS 1 send or return to USB", 382.53, 110.41),
    ("bus2_usb", "BUS 2 TO USB", 395.38, 110.41), ("bus2_sr", "BUS 2 send or return to USB", 405.45, 110.41),
    ("in_916", "9-16 AG / 9-16 USB", 418.29, 110.41), ("usb_ret_solo", "USB RET SOLO", 428.3, 110.41),
    ("bus1_insert", "BUS 1 INSERT EXT", 400.27, 152.94), ("bus2_insert", "BUS 2 INSERT EXT", 400.26, 171.73),
    ("ins_extra", "INS EXTRA", 354.57, 188.76), ("mstr_bus1", "MSTR / BUS 1", 354.55, 198.86), ("mstr_ins_ext", "MSTR INS EXT", 354.53, 216.76), ("mono", "MONO", 354.54, 239.65),
]  # fmt: skip
MDIAL = [
    ("level_%d" % k, "LEVEL " + t, COL[k], 129.17, "black")
    for k, t in enumerate(("9-10", "11-12", "13-14", "15-16", "MASTER (USB return)"))
]
MDIAL += [
    ("aux1_send", "AUX 1 SEND", COL[0], 151.95, "yellow"),
    ("aux1_return", "AUX 1 RETURN", COL[1], 151.95, "yellow"),
    ("bus1_send", "BUS 1 SEND", COL[2], 151.95, "black"),
    ("bus1_return", "BUS 1 RETURN", COL[4], 151.95, "black"),
]
MDIAL += [
    ("aux2_send", "AUX 2 SEND", COL[0], 170.66, "orange_red"),
    ("aux2_return", "AUX 2 RETURN", COL[1], 170.66, "orange_red"),
    ("bus2_send", "BUS 2 SEND", COL[2], 170.66, "black"),
    ("bus2_return", "BUS 2 RETURN", COL[4], 170.66, "black"),
]
MDIAL += [
    ("ext_in", "EXT IN", COL[0], 193.47, "black"),
    ("mix", "MIX (PFL to MSTR)", COL[0], 216.34, "black"),
    ("hp_level", "Headphones LEVEL", COL[0], 239.24, "black"),
    ("monitor", "MONITOR", COL[1], 261.91, "red"),
]
FXDIAL = [
    ("fx%d_param%d" % (r + 1, k + 1), "FX %d PARAM %d" % (r + 1, k + 1), u, v, "black")
    for r, v in enumerate((17.17, 40.8))
    for k, u in enumerate((384.38, 403.72, 423.07))
]
MSCREW = [(335.75, 64.0), (412.0, 64.0), (335.8, 286.2), (412.0, 286.2), (377.25, 185.1), (377.2, 265.15)]
FXSCREW = [(320.4, 29.6), (433.75, 29.6)]
MFADER = (377.15, 224.97, 2.71, 70.71)
JACKHP, ENC, DISPB = (331.8, 262.0), [(332.6, 17.3), (332.6, 40.55), (399.65, 216.1)], (400.1, 193.5)
SHIFT = [(366.8, 17.0), (366.8, 40.7)]
DISPF = [(351.5, 17.0), (351.5, 40.6)]
MP, FP = dict(u=377.2, v=174.95, w=121.2, d=230.0), dict(u=377.12, v=29.6, w=121.1, d=44.5)


def on_panel(p, places, openings, colour):
    a, b = p["u"] - p["w"] / 2, p["v"] - p["d"] / 2
    return plate_solids(
        p["w"],
        p["d"],
        3.0,
        colour,
        [(u0 - a, v0 - b, u1 - a, v1 - b, r) for u0, v0, u1, v1, r in openings],
        [(u - a, v - b, q) for u, v, q in places],
    )


A(
    "master_panel",
    "Master section: front panel",
    "panel",
    dict(
        w=photo(121.2, "BASE+HYB", "u 316.6 to 437.8 inside the dark seams", 0.3),
        d=photo(230.0, "BASE+HYB", "v 59.95 to 289.95 inside the dark seams", 0.3),
        h=est(3.0, "as the strips", 0.5),
    ),
    dims=dict(
        fixing_holes_uv=[[335.75, 64.0], [412.0, 64.0], [335.8, 286.2], [412.0, 286.2]],
        fader_slot_w=photo(2.71, "BASE", None, 0.1),
        fader_slot_d=photo(70.7, "BASE", None, 0.2),
        key_opening=photo(18.9, "BASE", "eleven square openings", 0.15),
        opening_corner_r=photo(1.5, "BASE", None, 0.4),
        lens_hole_dia=photo(8.8, "BASE", "sixteen", 0.3),
        display_window_w=photo(11.9, "BASE", None, 0.2),
        display_window_d=photo(14.85, "BASE", None, 0.2),
    ),
    profile=solid(
        on_panel(
            MP,
            [(u, v, 5.5) for u, v in MSCREW] + [(u, v, 8.8) for _, _, u, v in MLENS] + [(*JACKHP, 10.0)],
            [(u - 9.45, v - 9.45, u + 9.45, v + 9.45, 1.5) for *_, u, v in MKEYS]
            + [
                (DISPB[0] - 5.95, DISPB[1] - 7.42, DISPB[0] + 5.95, DISPB[1] + 7.42, 1.2),
                (MFADER[0] - 1.35, MFADER[1] - 35.35, MFADER[0] + 1.35, MFADER[1] + 35.35, 1.3),
            ],
            "#1b1b1d",
        ),
        src="BASE",
        tol=0.3,
        base=ORIGIN,
    ),
    look=dict(type="panel"),
    material="aluminium panel",
    colour="#1b1b1d black on the real photo (raw pixels #0f1316), #444446 on the render",
    finish="satin, white print",
    detail=[
        "Holds 9-16 returns, AUX and BUS sends and returns, monitor and headphone section, master fader and the mute controller with scene keys A to D."
    ],
    refs=[
        ("BASE", "whole panel", crop("BASE", "deck", 316, 60, 438, 290, 0)),
        ("HYB", "the same"),
        ("REAL", "from the front right", [630, 390, 910, 590]),
    ],
    build=[
        "Plate at the right end of the deck opening.",
        "Cut the openings at the control places; frame lines, boxes and words as listed.",
    ],
)
A(
    "fx_panel",
    "FX section: front panel",
    "panel",
    dict(
        w=photo(121.1, "BASE+HYB", "u 316.57 to 437.67 inside the dark seams", 0.3),
        d=photo(44.5, "BASE+HYB", "v 7.35 to 51.85 inside the dark seams", 0.3),
        h=est(3.0, "as the strips", 0.5),
    ),
    dims=dict(
        fixing_holes_uv=[[320.4, 29.6], [433.75, 29.6]],
        corner_r=photo(0.8, "BASE", None, 0.4),
        display_window_w=photo(13.5, "BASE", None, 0.2),
        display_window_d=photo(10.8, "BASE", None, 0.3),
        shift_hole_dia=est(9.8, "cap 9.3 and a fine gap", 0.3),
    ),
    profile=solid(
        on_panel(
            FP,
            [(u, v, 5.5) for u, v in FXSCREW] + [(u, v, 9.8) for u, v in SHIFT] + [(u, v + 6.5, 2.1) for *_, u, v, _ in FXDIAL],
            [(u - 6.75, v - 5.4, u + 6.75, v + 5.4, 1.5) for u, v in DISPF],
            PLATEC,
        ),
        src="BASE",
        tol=0.4,
        base=ORIGIN,
    ),
    look=dict(type="panel"),
    colour="#242326 like the deck plate",
    detail=["Two rows, one for each effect engine: SELECT encoder, two digit display, SHIFT key, three PARAM knobs."],
    refs=[
        ("BASE", "whole panel", crop("BASE", "deck", 316, 7, 438, 52, 1)),
        ("HYB", "the same"),
        ("REAL", "from the front right", [780, 345, 955, 420]),
    ],
    build=["Small plate let into the rear right corner of the deck plate."],
    **panel_mat,
)

# ---- 8. PIECES: knobs, buttons, faders, lamps, displays --------------------------------------------------------------------------------
KNOBC, NUTC = "#17181a", "#b9bcc0"
FLUTES = [60 * k for k in range(6)]


def knob_shape(insert, line):
    cuts = []
    for a in FLUTES:
        s, c, lean = math.sin(math.radians(a)), math.cos(math.radians(a)), math.radians(2.76)
        cuts.append(
            cyl(
                2.1,
                14.5,
                6.455 * s,
                -6.455 * c,
                2.4,
                axis=[round(-s * math.sin(lean), 4), round(c * math.sin(lean), 4), round(math.cos(lean), 4)],
                cut=True,
            )
        )
    return solid(
        lathe([(0, 2.9), (5.6, 2.9), (5.75, 3.05), (5.125, 15.65), (4.825, 15.95), (0, 15.95)], colour=KNOBC),
        cuts,
        lathe([(0, 15.9), (4.45, 15.9), (4.45, 16.6), (4.15, 16.9), (0, 16.9)], colour=insert),
        block(1.1, 4.25, 0.1, 0, -2.2, 16.83, colour=line),
        block(1.1, 0.35, 0.75, 0, -4.3, 15.95, colour=line),
        src="T102S+M102A+F101",
        tol=0.3,
        base="face of the panel; the knob itself begins 2.9 mm above it, on the threaded bushing",
        front=dict(
            kind="outline seen from the side",
            rz=L2([(0, 2.9), (5.75, 2.9), (5.125, 15.65), (4.825, 15.95), (4.45, 15.95), (4.45, 16.6), (4.15, 16.9), (0, 16.9)]),
        ),
    )


KNOB_REFS = dict(
    black=[
        ("F101", "PAN, from straight above", [670, 420, 790, 545]),
        ("T108S", "in true profile", [165, 12, 222, 100]),
        ("M501K", "GAIN and OUT at an angle", [450, 280, 700, 680]),
        ("REAL", "FX section", [780, 345, 955, 420]),
    ],
    yellow=[
        ("F101", "AUX 1", [670, 545, 790, 660]),
        ("F101B", "at an angle", [500, 540, 640, 630]),
        ("T104", "FREQ of the M-104"),
    ],
    orange_red=[
        ("F101", "AUX 2", [670, 660, 790, 780]),
        ("F101B", "at an angle", [500, 660, 640, 760]),
        ("REAL", "row of AUX 2 knobs"),
    ],
    blue=[
        ("M501", "HI"),
        ("T102S", "in true profile", [435, 8, 530, 150]),
        ("M501K", "at an angle", [450, 740, 700, 930]),
        ("M102B", "at an angle", [370, 460, 640, 670]),
    ],
    green=[
        ("M501", "MID and FREQ"),
        ("T102S", "in true profile", [260, 8, 355, 150]),
        ("M501K", "at an angle", [450, 970, 700, 1370]),
    ],
    red=[
        ("M501", "LOW"),
        ("T102S", "in true profile", [90, 8, 185, 150]),
        ("BASE", "MONITOR", crop("BASE", "deck", 346, 253, 363, 271)),
        ("M102B", "at an angle", [20, 310, 270, 450]),
    ],
)
KNOB_COLOUR = dict(
    black=("#2c2e30", "#ffffff", "black insert, white line"),
    yellow=("#ecd04a", "#2b2410", "yellow insert, dark line"),
    orange_red=("#e2593f", "#ffffff", "orange red insert, white line"),
    blue=("#2a8bbd", "#ffffff", "blue insert, white line"),
    green=("#177058", "#ffffff", "green insert, white line"),
    red=("#cb2f3a", "#ffffff", "red insert, white line; MONITOR reads #c52831"),
)
for name, (insert, line, say) in KNOB_COLOUR.items():
    A(
        "knob_" + name,
        f"Knob with {name.replace('_', ' ')} insert",
        "knob",
        dict(
            dia=photo(11.5, "T102S+M501", "widest, at the foot", 0.2),
            h=photo(16.9, "T102S+T108S", "panel face to the top of the insert", 0.3),
        ),
        dims=dict(
            starts_above_panel=photo(2.9, "T102S+T108S", "the threaded bushing shows below it", 0.3),
            body_top_dia=photo(10.25, "T102S", None, 0.2),
            insert_dia=photo(8.9, "T102S+F101", None, 0.2),
            insert_proud=photo(0.95, "T102S", None, 0.15),
            flute_w=photo(1.6, "T102S", "six, 60 degrees apart, full height, 1.6 to 2.4 wide", 0.3),
            flute_depth=est(0.35, "from the notch in the side outline", 0.15),
            pointer_w=photo(1.1, "F101+T102S", None, 0.1),
            pointer_len=photo(4.3, "F101", "centre to rim, then down the edge of the insert", 0.2),
        ),
        profile=knob_shape(insert, line),
        look=dict(type="knob", cap_color=insert, body_color=KNOBC, pointer_color=line, angle_deg=[-150, 150]),
        material="black moulded plastic with a pressed in plastic insert",
        colour=f"#17181a body, {insert} {say}",
        finish="body fine matt grain, insert satin",
        motion=dict(
            kind="turn",
            from_deg=-150,
            to_deg=150,
            shown_deg=0,
            note="printed scale runs over 300 degrees; 0 = straight to the rear",
        ),
        detail=[
            "Slim cone with six shallow flutes.",
            "The insert is pushed in without a fixed angle: on six knobs the line sits between 20 degrees before and 25 degrees after a flute. The model has a flute under the line.",
            "All caps have the same shape, only the insert changes.",
        ],
        refs=KNOB_REFS[name],
        build=[
            "Turn the outline, cut the six flutes, add the insert with its bevelled edge.",
            "Inlay the line from the centre to the rim and down the edge of the insert.",
        ],
        same_as=None if name == "black" else "knob_black",
    )
A(
    "pot_nut",
    "Nut, washer and bushing under a knob",
    "other",
    dict(
        dia=photo(11.5, "T102S", "nut across corners, 10.0 across flats", 0.3),
        h=photo(2.9, "T102S", "end of the bushing under the knob", 0.3),
    ),
    dims=dict(
        across_flats=photo(10.0, "T102S", None, 0.3),
        nut_h=photo(1.75, "T102S", None, 0.2),
        washer_dia=photo(11.0, "T102S", None, 0.4),
        washer_h=photo(0.4, "T102S", None, 0.15),
        bushing_dia=photo(5.7, "T102S", None, 0.2),
    ),
    profile=solid(
        lathe([(0, 0), (5.5, 0), (5.5, 0.4), (0, 0.4)], colour=NUTC, metal=True),
        dict(
            xy=ngon(10.0),
            h=1.75,
            at=[0, 0, 0.4],
            within=dict(rz=[[0, 0.3], [5.45, 0.3], [5.85, 0.7], [5.85, 1.85], [5.35, 2.15], [0, 2.15]]),
            colour=NUTC,
            metal=True,
        ),
        lathe([(0, 2.1), (2.85, 2.1), (2.85, 2.9), (0, 2.9)], colour="#a9acb0", metal=True),
        src="T102S+T108S",
        tol=0.3,
        base="face of the panel",
    ),
    look=dict(type="label", style="nut"),
    material="steel and brass, nickel plated",
    colour="#b9bcc0 bright silver",
    finish="shiny nickel",
    detail=["Shows as a bright ring under every knob, also from the front on the real photo."],
    refs=[
        ("T102S", "in true profile under three knobs", [90, 110, 530, 150]),
        ("M102B", "at an angle", [530, 460, 630, 600]),
        ("F101B", "on the strip", [600, 430, 640, 510]),
        ("T108S", "one more in profile", [165, 78, 222, 98]),
    ],
    build=["Hexagon nut with bevelled corners on a thin washer; the bushing stands 0.75 mm out of the nut."],
)
cr, va, half_v = 7.02, 6.42, 6.0
teeth = []
for k in range(12):
    teeth += [
        (cr * math.sin(math.radians(30 * k + a)), cr * math.cos(math.radians(30 * k + a))) for a in (half_v, 12, 18, 30 - half_v)
    ] + [(va * math.sin(math.radians(30 * k + 30)), va * math.cos(math.radians(30 * k + 30)))]
BRASS = "#cfae82"
A(
    "knob_brass",
    "Brass gain knob",
    "knob",
    dict(dia=photo(14.04, "T108S+M108A", "over the ribs", 0.25), h=photo(18.1, "T108S", None, 0.3)),
    dims=dict(
        starts_above_panel=photo(1.8, "T108S", None, 0.3),
        skirt_dia=photo(12.7, "T108S", "smooth, z 1.8 to 4.9", 0.2),
        ribbed_from=photo(4.9, "T108S", None, 0.2),
        ribbed_to=photo(15.8, "T108S", None, 0.2),
        grooves=12,
        groove_depth=photo(0.6, "M108A+T108S", "twelve V grooves", 0.2),
        collar_dia=photo(12.7, "T108S", "smooth collar over the ribs, z 15.8 to 17.8", 0.2),
        face_dia=photo(12.3, "M108A", None, 0.2),
        line_w=photo(0.75, "M108A", "black, 2.2 mm from the centre to the rim", 0.1),
    ),
    profile=solid(
        lathe([(0, 1.8), (6.2, 1.8), (6.35, 1.95), (6.35, 4.9), (0, 4.9)], colour=BRASS, metal=True),
        dict(xy=L2(teeth), h=10.9, at=[0, 0, 4.9], colour=BRASS, metal=True),
        lathe([(0, 15.8), (6.35, 15.8), (6.35, 17.8), (6.15, 18.1), (0, 18.1)], colour="#d9bc92", metal=True),
        block(0.75, 4.0, 0.06, 0, -4.15, 18.07, colour="#2b2622"),
        src="T108S+M108A",
        tol=0.3,
        base="face of the panel",
    ),
    look=dict(type="knob", cap_color="#d9bc92", body_color=BRASS, pointer_color="#2b2622", angle_deg=[-150, 150]),
    material="solid brass, turned and milled",
    colour="#cfae82 pale brass, darker on the skirt",
    finish="fine turned face with a two-winged highlight",
    motion=dict(kind="turn", from_deg=-150, to_deg=150, shown_deg=0),
    refs=[
        ("M108A", "from straight above", [90, 460, 290, 660]),
        ("T108S", "in true profile", [40, 12, 122, 98]),
        ("M108B", "at an angle"),
        ("M101A", "the same knob on the M-101"),
    ],
    build=["Turn the body, mill twelve V grooves between z 4.9 and 15.8, turned rings on the face, black inlaid line."],
)
A(
    "button_30db",
    "+30dB push button of the M-108",
    "button",
    dict(dia=photo(4.75, "T108S", None, 0.2), h=photo(2.7, "T108S", None, 0.3)),
    profile=solid(
        lathe([(0, -3), (2.38, -3), (2.38, 2.35), (2.05, 2.7), (0, 2.7)], colour="#2a1a1c"),
        src="T108S",
        tol=0.3,
        base="face of the panel",
    ),
    look=dict(type="button", style="round", cap_color="#2a1a1c", shape="round"),
    material="dark plastic",
    colour="#2a1a1c almost black, a little red",
    finish="satin, small round edge",
    motion=dict(kind="push", travel_mm=2, latching=True, note="travel est"),
    refs=[("T108S", "in true profile", [128, 82, 152, 98]), ("M108A", "from above"), ("T108", "from straight above")],
    build=["Plain cylinder with a rounded edge in a 5 mm hole."],
)
CLEAR, CORE = "#dfe7e8", "#a9b4b7"
dome = lambda apex, r=4.125, cap=1.5, n=6: [
    (math.sqrt(max(0, 2 * ((r * r + cap * cap) / 2 / cap) * (cap * k / n) - (cap * k / n) ** 2)), apex - cap * k / n)
    for k in range(n, -1, -1)
]


def lens_shape(apex):
    top = [(r, z) for r, z in dome(apex)]
    return solid(
        cyl(8.2, 0.4, z=-4.4, colour="#101113"),
        lathe([(0, -4.0), (3.05, -4.0), (3.05, apex - 1.7), (0, apex - 1.7)], colour=CORE, alpha=0.75),
        lathe([(0, -4.0), (4.125, -4.0)] + top[:-1] + [(0, apex)], colour=CLEAR, alpha=0.3),
        src="T102T+T104S",
        tol=0.3,
        base="face of the panel",
        front=dict(kind="outline seen from the side", rz=L2([(0, 0), (4.125, 0)] + top[:-1] + [(0, apex)])),
    )


LENS = dict(
    dims=dict(
        hole_dia=photo(8.8, "M501", None, 0.2),
        dome_h=photo(1.5, "T102T", "ball radius 6.35", 0.2),
        inner_face_dia=photo(6.1, "M501+F101", "ring that shows through the clear top", 0.2),
        pressed_h=est(0.8, "latched buttons stand about 0.45 to 1 mm out of the panel on the real photo", 0.4),
    ),
    look=dict(type="button", style="lens", shape="round", cap_color=CORE, light="#ffc97a"),
    material="clear plastic (acrylic) push button cap over a pale switch body with a lamp in it",
    colour="clear, no tint; the pale body inside reads #a9b4b7, the whole cap #6a6e72 to #8f989c on the real photo when unlit",
    finish="polished: glass shader, transmission 1, IOR 1.49, roughness 0.03, sharp white reflections on the dome",
    light=dict(
        colour="#ffcf82",
        edge="#e88a22",
        off="#a9b4b7",
        real_photo="whole cap #c59551 to #d9ab64 on average",
        how="when the function is on the top disc glows pale orange, a darker band runs below it and the foot glows amber",
    ),
    motion=dict(
        kind="push", travel_mm=3.1, latching=True, note="stays down when on; travel from the two heights seen on the real photo"
    ),
)
A(
    "lens_button",
    "Clear lens push button, low version",
    "button",
    dict(
        dia=photo(8.25, "T102T+M501", None, 0.15),
        h=photo(3.9, "M501+F101B", "panel face to the top of the dome, not pressed", 0.3),
    ),
    profile=lens_shape(3.9),
    detail=[
        "On M-501 (24) and on the strips (30).",
        "Unlit it is a clear cylinder: the pale switch body, a ring of 6.1 mm and the dark edge of the hole show through it.",
    ],
    refs=[
        ("M501K", "column of six at an angle", [700, 720, 830, 1590]),
        ("F101", "from straight above", [785, 435, 850, 805]),
        ("T501S", "edge view", [55, 240, 270, 540]),
        ("REAL", "lit ones on the strips"),
    ],
    build=[
        "Clear cylinder with a shallow dome, 0.3 mm air to the hole: glass shader without tint.",
        "Inside it the pale switch body of 6.1 mm diameter ends 1.7 mm under the top; dark hole round it.",
        "Lit: the inner body emits warm orange-white, the clear wall picks it up as amber at the foot.",
    ],
    **LENS,
)
A(
    "lens_button_high",
    "Clear lens push button, high version",
    "button",
    dict(
        dia=photo(8.25, "T102T", None, 0.15), h=photo(6.1, "T102T+T104S", "panel face to the top of the dome, not pressed", 0.4)
    ),
    profile=lens_shape(6.1),
    detail=["On the 100 series modules, where the panel is only 2 mm thick, and in the master section (there 6.0, +- 0.7)."],
    refs=[
        ("T102T", "in true profile"),
        ("T104S", "in true profile", [100, 40, 190, 125]),
        ("M102B", "at an angle", [500, 325, 625, 450]),
        ("REAL", "BUS INSERT, lit", [780, 455, 812, 490]),
    ],
    build=["Same cap as the low version, it only stands higher."],
    same_as="lens_button",
    **LENS,
)
A(
    "lens_dome",
    "Clear dome lamp",
    "lens",
    dict(dia=photo(8.8, "BASE", None, 0.2), h=photo(1.5, "REAL", "highlight and outline", 0.8)),
    dims=dict(hole_dia=photo(9.0, "BASE", None, 0.3)),
    profile=solid(
        cyl(8.6, 0.4, z=-3.4, colour="#101113"),
        lathe([(0, -3.0), (2.6, -3.0), (2.2, -0.2), (0, 0.1)], colour="#b9c3c5", alpha=0.8),
        lathe([(0, -3.0), (4.4, -3.0)] + dome(1.5, 4.4)[:-1] + [(0, 1.5)], colour=CLEAR, alpha=0.35),
        src="REAL+BASE",
        tol=0.6,
        base="face of the plate",
    ),
    look=dict(type="lamp", shape="round", cap_color=CORE, light="#ffb52e", off_color="#8b9598"),
    material="clear plastic lens",
    colour="clear with silver reflections when off (#6b7073 on average on the real photo), deep amber when lit",
    finish="polished: glass shader, transmission 1, IOR 1.49, roughness 0.03",
    light=dict(
        colour="#ffb52e",
        core="#ffdf9a",
        off="#8b9598",
        real_photo="#d6a658 on average",
        how="USB, BYPASS, INSERT and post fader lamps; on the real photo USB is lit, BYPASS is off",
    ),
    detail=["Not a button: 17 on the bay plate, 8 on the deck plate."],
    refs=[
        ("BASE", "row of USB and BYPASS lamps", crop("BASE", "bay", 18, 18, 110, 34)),
        ("REAL", "lit and unlit side by side", [775, 95, 880, 125]),
        ("HYB", "the same row"),
        ("BASE", "INSERT lamps on the deck", crop("BASE", "deck", 24, 36, 74, 48)),
    ],
    build=["Shallow clear dome in a 9 mm hole, reflector cone behind it."],
)
for name, col, lit, what in (
    ("red", "#a10417", "#ff2d2d", "top lamp"),
    ("yellow", "#bf7b02", "#ffb400", "second and third lamp"),
    ("green", "#0c6b3d", "#2bff7e", "four lower lamps"),
):
    A(
        "led_" + name,
        f"Flat top LED, {name}",
        "led",
        dict(
            dia=photo(2.15, "M501+F101", "2.03 to 2.33 on 60 lamps", 0.12),
            h=photo(0.5, "T501S+T108S", "0 to 0.5 on M-501, M-101 and the strips, 0.9 on the M-108", 0.4),
        ),
        dims=dict(hole_dia=est(2.25, "lamp and a fine gap", 0.1), pitch=photo(3.49, "M501+F101", "3.48 to 3.52", 0.03)),
        profile=solid(
            lathe([(0, -3), (1.075, -3), (1.075, 0.35), (0.93, 0.5), (0, 0.5)], colour=col),
            src="M501+T501S",
            tol=0.3,
            base="face of the panel",
        ),
        look=dict(type="led", shape="round", color=col, light=lit),
        material="tinted plastic, flat top",
        colour=f"{col} unlit",
        finish="satin top, thin rounded edge",
        light=dict(colour=lit, off=col, how="level lamp"),
        detail=[f"{what.capitalize()} in every column of seven."],
        refs=[
            ("M108A", "two columns", [745, 335, 880, 645]),
            ("M501K", "column at an angle", [740, 265, 850, 560]),
            ("T501S", "edge view behind the panel", [100, 60, 140, 180]),
            ("F101B", "on the strip", [645, 985, 685, 1140]),
        ],
        build=["Short cylinder in a 2.25 mm hole, top 0.5 mm proud."],
        same_as=None if name == "red" else "led_red",
    )
kw_, ks_ = [(-8.7, 0), (8.7, 0), (6.05, 6.75), (-6.05, 6.75)], [(9.05, 0), (-9.05, 0), (-8.1, 6.75), (6.1, 6.75)]


def key_shape(col):
    return solid(
        dict(pts=kw_, d=20, within=dict(pts=ks_, d=20, turn=90), round=0.6, colour=col),
        cyl(70.1, 22, 0, -11, 41.3, axis=[0, 1, 0], cut=True),
        block(14.2, 14.2, 2.0, 0, 0, -3.0, colour="#0a0a0b"),
        src="F101+REAL",
        tol=0.5,
        base="face of the panel; the opening round it is 0.4 mm wider on each side",
        front=dict(wide=L2(kw_), note="seen from the player"),
        side=dict(outline=L2(ks_), note="first number counts toward the player: the front side leans more than the rear side"),
    )


KEYDIM = dict(
    opening_w=photo(18.2, "F101", "18.9 in the master panel", 0.2),
    opening_d=photo(18.2, "F101", "18.9 in the master panel", 0.2),
    top_w=photo(12.1, "F101+BASE", "parallax of the camera taken out", 0.4),
    top_d=photo(14.2, "F101+BASE", "parallax of the camera taken out", 0.4),
    top_centre_to_rear=photo(1.0, "F101+BASE", "the top sits 1.0 mm toward the rear of the foot", 0.35),
    dish_depth=photo(0.5, "REAL", "hollow across the width, radius 35", 0.25),
    edge_radius=photo(0.6, "REAL", None, 0.3),
)
for name, col, what, lets in (
    (
        "black",
        "#131313",
        "ON, scene A to D",
        "ON 4.1 mm and A to D 3.1 mm behind the centre of the top; ON glows green (#24bf76), A lit green, B to D grey (#8d9294) on the pictures",
    ),
    (
        "white",
        "#d4e3e2",
        "SOLO, PREVIEW, SOLO RELEASE",
        "grey letters (#3a3f40): SOLO 4.1 mm, PREVIEW 3.75 mm, SOLO / RELEASE 3.65 and 1.45 mm behind the centre of the top",
    ),
):
    A(
        "key_" + name,
        f"Mechanical keyboard key, {name}",
        "button",
        dict(
            w=photo(17.4, "F101", "foot, side to side", 0.3),
            d=photo(18.1, "F101+BASE", "foot, front to rear", 0.3),
            h=photo(6.75, "REAL+F101B", "panel face to the edge of the top", 0.6),
        ),
        dims=KEYDIM,
        profile=key_shape(col),
        look=dict(type="button", style="keycap", shape="rect", cap_color=col, light="#24bf76" if name == "black" else "#ffffff"),
        material="plastic keycap on a mechanical keyboard switch",
        colour=f"{col} {name}",
        finish="satin, sharp light lines along the top edges",
        light=(
            dict(colour="#24bf76", off="#8d9294", how="the letters glow through the cap: green when on, grey when off")
            if name == "black"
            else dict(colour="#ffffff", off="#3a3f40", how="no lit state on any picture")
        ),
        printed=dict(letters=lets, letter_mm="about 2.4 to 2.8 high, bold"),
        motion=dict(kind="push", travel_mm=4, latching=False, note="usual travel of such a switch"),
        standard="keyswitch_cherry_mx",
        detail=[f"Used for {what}.", "The four sides lean in, the front side most. Beneath the cap the hole is dark."],
        refs=[
            ("F101", "ON and SOLO from straight above", [665, 130, 795, 395]),
            ("F101B", "both at an angle", [555, 130, 650, 395]),
            ("REAL", "scene and solo keys", [715, 495, 830, 565]),
            ("BASE", "keys of the master section", crop("BASE", "deck", 390, 184, 434, 273)),
        ],
        build=[
            "Body both outlines share, edges rounded 0.6 mm.",
            "Cut the hollow of the top with a cylinder that lies front to rear.",
            "Letters printed or lit as listed.",
        ],
        same_as=None if name == "black" else "key_black",
    )
FCW, FCN = [(-10, 1.1), (10, 1.1), (8.9, 14.2), (-8.9, 14.2)], [
    (-4.85, 1.1),
    (4.85, 1.1),
    (3.95, 13.2),
    (0.6, 14.2),
    (-0.6, 14.2),
    (-3.95, 13.2),
]
A(
    "fader_cap",
    "Fader cap, black with a white line",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(20.0, "F101+F101B", "across the slot, at the foot", 0.4),
            d=photo(9.7, "F101+F101B", "along the slot, at the foot", 0.3),
            h=photo(14.2, "F101B+REAL", "panel face to the ridge", 0.5),
        ),
        line="white",
    ),
    dims=dict(
        gap_below=photo(1.1, "F101B", "cap foot over the panel", 0.4),
        top_w=photo(17.8, "F101", None, 0.3),
        shoulder_h=photo(13.2, "F101B", "flat roof falls 1 mm from the ridge to both long edges", 0.4),
        line_w=photo(1.17, "F101", "over the ridge and down both ends to 2.4 mm over the panel", 0.1),
        stem_w=est(1.2, "fits the 1.87 mm crossfader slot", 0.3),
    ),
    profile=solid(
        dict(pts=FCW, d=12, within=dict(pts=FCN, d=22, turn=90), colour="#1c1c1f"),
        dict(pts=[(-9.94, 2.4), (9.94, 2.4), (8.95, 14.25), (-8.95, 14.25)], d=1.17, colour="#f2f2f2"),
        block(1.2, 4, 4.5, 0, 0, -3.2, colour="#3a3b3d"),
        src="F101B+F101+REAL",
        tol=0.5,
        base="face of the panel; the cap itself begins 1.1 mm above it",
        front=dict(wide=L2(FCW), narrow=L2(FCN), note="wide = seen along the slot, narrow = seen across the slot"),
    ),
    look=dict(type="channel_fader", cap_color="#1c1c1f", line_color="#f2f2f2"),
    material="black plastic, painted line",
    colour="#1c1c1f black, #363638 in the light",
    finish="satin, crisp edges",
    motion=dict(kind="slide", travel_mm=60, note="crossfader 45 mm"),
    detail=["Six on the strips (line across the strip); the crossfader carries the same cap turned by 90 degrees."],
    refs=[
        ("F101", "from straight above", [660, 1190, 790, 1265]),
        ("F101B", "at an angle", [505, 1140, 645, 1235]),
        ("REAL", "all seven"),
        ("HYB", "crossfader", crop("HYB", "deck", 137, 295, 191, 318)),
    ],
    build=["Body both outlines share.", "White line 1.17 mm wide over the ridge and down both ends.", "Stem through the slot."],
)
mc = [
    (0.0, 8.7),
    (0.6, 8.7),
    (1.0, 8.9),
    (2.5, 9.2),
    (2.7, 10.1),
    (5.1, 10.4),
    (5.3, 11.3),
    (7.75, 11.6),
    (7.95, 12.3),
    (8.9, 12.3),
    (11.9, 8.0),
    (12.45, 3.6),
    (12.45, 1.1),
]
MASTER_SIDE = [(-y, z) for y, z in mc[:0:-1]] + mc
A(
    "master_cap",
    "Master fader cap, red",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(11.6, "BASE+REAL", "across the slot", 0.4),
            d=photo(24.9, "BASE+REAL", "along the slot", 0.5),
            h=photo(12.3, "REAL", "panel face to the two crests", 0.6),
        ),
        line="white",
    ),
    dims=dict(
        gap_below=est(1.1, "as the black cap", 0.4),
        valley_h=photo(8.7, "REAL", "middle, where the white line runs", 0.6),
        steps="three terraces on each side of the valley, risers at 2.6, 5.2 and 7.85 mm from the middle (+- 0.4), each about 0.9 mm high",
        line_w=photo(1.2, "BASE", "in the valley and down both sides", 0.15),
        crest_from_middle=photo(8.4, "BASE", None, 0.4),
    ),
    profile=solid(
        dict(pts=L2(MASTER_SIDE), d=11.6, turn=90, colour="#c4142c"),
        block(11.7, 1.2, 7.65, 0, 0, 1.1, colour="#f2f2f2"),
        block(1.2, 6, 4.5, 0, 0, -3.2, colour="#3a3b3d"),
        src="REAL+BASE",
        tol=0.6,
        base="face of the panel; the cap itself begins about 1.1 mm above it",
        side=dict(outline=L2(MASTER_SIDE), note="first number counts toward the player"),
    ),
    look=dict(type="channel_fader", cap_color="#c4142c", line_color="#f2f2f2"),
    material="red plastic, white line",
    colour="#c4142c red (#e8203c in the light)",
    finish="satin",
    motion=dict(kind="slide", travel_mm=60),
    detail=["Console style cap: hollow in the middle with stair-like terraces, slopes on both outer ends."],
    refs=[
        ("REAL", "from the front right", [690, 480, 745, 515]),
        ("BASE", "from straight above", crop("BASE", "deck", 368, 200, 386, 245)),
        ("HYB", "the same"),
    ],
    build=["Pull the side outline across 11.6 mm.", "White line 1.2 mm wide through the valley and down both sides."],
)
A(
    "xthru_switch",
    "X / THRU / Y slide switch",
    "switch",
    dict(w=photo(2.8, "F101", "lever", 0.2), d=photo(2.6, "F101", None, 0.2), h=photo(1.6, "F101B", "above the panel", 0.3)),
    dims=dict(slot_w=photo(3.13, "F101", "round ends", 0.1), slot_d=photo(10.14, "F101", None, 0.2), ribs=5),
    profile=solid(
        block(2.8, 2.6, 4.6, z=-3.2, colour="#19191b"),
        [block(2.8, 0.28, 0.25, 0, -1.04 + 0.52 * k, 1.38, colour="#3b3c3f") for k in range(5)],
        block(3.0, 10.0, 0.3, z=-3.4, colour="#0b0b0c"),
        src="F101+F101B",
        tol=0.3,
        base="face of the panel",
    ),
    look=dict(type="switch", style="slide", positions=["X", "THRU", "Y"], cap_color="#19191b"),
    material="black plastic",
    colour="#19191b",
    finish="matt, five cross ribs",
    motion=dict(kind="slide", travel_mm=4.3, positions=["X", "THRU", "Y"], shown="THRU", note="marks 2.15 mm apart"),
    refs=[
        ("F101", "from straight above", [800, 870, 845, 945]),
        ("F101B", "at an angle", [630, 865, 675, 935]),
        ("F102", "on the stereo strip"),
    ],
    build=["Small ribbed block in a slot with round ends."],
)
A(
    "encoder_cap",
    "Encoder cap (SELECT, BANK)",
    "encoder",
    dict(
        dia=photo(10.9, "BASE+REAL", "at the foot", 0.3),
        h=photo(
            16.8,
            "REAL",
            "panel face to the top; on the renders the cap sits on the panel without a nut and its top is only about 13 mm up",
            0.6,
        ),
    ),
    dims=dict(
        top_dia=photo(
            10.0,
            "REAL",
            "width against the light stripe behind the FX 1 cap: 10.4 mm at 11 mm height, 10.1 mm at 15 mm; 10.8 mm on the renders",
            0.4,
        )
    ),
    profile=solid(
        lathe(
            [(0, 1.2), (5.3, 1.2), (5.45, 1.35), (5.45, 2.2), (5.0, 16.2), (4.9, 16.6), (4.65, 16.8), (0, 16.8)], colour="#1a1b1d"
        ),
        lathe([(0, 16.2), (4.5, 16.2), (4.5, 16.82), (0, 16.82)], colour="#212225"),
        src="REAL+BASE",
        tol=0.5,
        base="face of the panel",
    ),
    look=dict(type="encoder", cap_color="#1a1b1d", body_color="#1a1b1d"),
    material="black plastic or rubber",
    colour="#1a1b1d black, no line",
    finish="matt and smooth, flat top; no ribs and no line to be seen on any picture",
    motion=dict(kind="turn", endless=True, push=True, note="push function not stated"),
    refs=[
        ("REAL", "two in the FX section", [780, 345, 820, 395]),
        ("BASE", "from straight above", crop("BASE", "deck", 324, 9, 340, 48)),
        ("HYB", "BANK", crop("HYB", "deck", 392, 208, 408, 225)),
    ],
    build=["Slightly tapered smooth cylinder, flat top, edge rounded 0.4 mm."],
    unknown=["whether the side has ribs too fine for the pictures (real photo 0.7 mm per pixel, render BASE 0.27 mm per pixel)"],
)
A(
    "encoder_ring",
    "Bright nut at the foot of the encoders",
    "other",
    dict(
        dia=est(11.8, "a little wider than the cap on the real photo", 0.8),
        h=photo(1.2, "REAL", "bright band under the cap", 0.5),
    ),
    profile=solid(dict(xy=ngon(10.3), h=1.2, colour=NUTC, metal=True), src="REAL", tol=0.6, base="face of the panel"),
    look=dict(type="label", style="nut"),
    material="steel, nickel plated",
    colour="#b9bcc0 silver",
    finish="shiny",
    detail=["Bright band under both SELECT encoders on the real photo; under BANK it lies in shade."],
    refs=[
        ("REAL", "bright bands", [782, 372, 822, 392]),
        ("BASE", "hidden under the caps", crop("BASE", "deck", 324, 9, 340, 48)),
    ],
    build=["Hexagon nut, probably like the one under the knobs."],
    unknown=["exact shape: only a bright line shows"],
)
A(
    "shift_cap",
    "SHIFT button of the FX section",
    "button",
    dict(dia=photo(9.35, "BASE+HYB", None, 0.15), h=photo(5.0, "REAL", None, 0.5)),
    dims=dict(hole_dia=est(9.8, "cap and a fine gap", 0.3)),
    profile=solid(
        lathe([(0, -2), (4.67, -2), (4.67, 4.1), (4.35, 4.65), (2.5, 4.92), (0, 5.0)], colour="#b4b4b4"),
        src="REAL+BASE",
        tol=0.4,
        base="face of the panel",
    ),
    look=dict(type="button", style="round", shape="round", cap_color="#b4b4b4", light="#8fd8c2"),
    material="milky plastic",
    colour="#b4b4b4 light grey",
    finish="satin, slightly domed top",
    light=dict(colour="#8fd8c2", off="#b4b4b4", how="pale green when lit (seen on the real photo, FX 2)"),
    motion=dict(kind="push", travel_mm=1, latching=False, note="travel est"),
    refs=[
        ("BASE", "from straight above", crop("BASE", "deck", 360, 10, 373, 48)),
        ("REAL", "one lit pale green, one off", [825, 370, 856, 398]),
        ("HYB", "the same"),
    ],
    build=["Cylinder with a rounded edge and a slightly domed top."],
)


def segments(cx, cy, w, h, t, gap=0.12):
    """the seven bars of a digit as outlines, centre at cx, cy; y toward the player"""
    x0, x1, y0, y1, r = cx - w / 2 + t / 2, cx + w / 2 - t / 2, cy - h / 2 + t / 2, cy + h / 2 - t / 2, t / 2
    H_ = lambda y: L2(
        [(x0 + gap, y), (x0 + gap + r, y - r), (x1 - gap - r, y - r), (x1 - gap, y), (x1 - gap - r, y + r), (x0 + gap + r, y + r)]
    )
    V_ = lambda x, a, b: L2(
        [(x, a + gap), (x + r, a + gap + r), (x + r, b - gap - r), (x, b - gap), (x - r, b - gap - r), (x - r, a + gap + r)]
    )
    return dict(a=H_(y0), b=V_(x1, y0, cy), c=V_(x1, cy, y1), d=H_(y1), e=V_(x0, cy, y1), f=V_(x0, y0, cy), g=H_(cy))


SHOW = {
    "0": "abcdef",
    "1": "bc",
    "2": "abged",
    "3": "abgcd",
    "4": "fgbc",
    "5": "afgcd",
    "6": "afgedc",
    "7": "abc",
    "8": "abcdefg",
    "9": "abfgcd",
}
D2 = [segments(-3.2, 0, 5.6, 9.6, 1.25), segments(3.2, 0, 5.6, 9.6, 1.25)]
D1 = [segments(0, 0, 7.7, 13.0, 1.55)]
bars = lambda D_, col: [dict(xy=q, h=0.04, at=[0, 0, -0.02], colour=col) for d in D_ for q in d.values()]
A(
    "display_2digit",
    "Two digit display of an effect engine",
    "display",
    dict(
        w=photo(13.5, "BASE", "window", 0.2), d=photo(10.8, "BASE", None, 0.2), h=photo(0.0, "REAL", "level with the panel", 0.4)
    ),
    dims=dict(
        window_corner_r=photo(1.6, "BASE", None, 0.3),
        digit_w=photo(5.6, "BASE", None, 0.2),
        digit_h=photo(9.6, "BASE", None, 0.2),
        digit_centres=photo(6.4, "BASE", "+- 3.2 from the middle", 0.2),
        bar_w=photo(1.25, "BASE", None, 0.15),
    ),
    profile=solid(
        block(13.4, 10.7, 3.0, z=-3.0, r=1.55, colour="#170f10"),
        bars(D2, "#2b1516"),
        src="BASE+HYB",
        tol=0.3,
        base="face of the panel",
    ),
    look=dict(type="display", segment="7", digits=2, color="#ff1f1f", off_color="#170f10"),
    material="seven segment LED module, upright digits",
    colour="#170f10 dark window when off, red bars",
    finish="satin dark face",
    light=dict(
        colour="#ff1f1f",
        off="#2b1516",
        how="bars glow red; #a10f0f on the real photo",
        segments=D2,
        shows=SHOW,
        note="bars in the piece's own axes: x right, y toward the player",
    ),
    refs=[
        ("BASE", "both displays: 12 and 26", crop("BASE", "deck", 344, 10, 359, 47)),
        ("HYB", "the same"),
        ("REAL", "both lit, other digits", [808, 370, 842, 397]),
    ],
    build=[
        "Dark window with round corners level with the panel.",
        "Seven bars for each digit with pointed ends, 0.24 mm apart; upright, no slant.",
    ],
)
A(
    "display_1digit",
    "One digit BANK display",
    "display",
    dict(
        w=photo(11.9, "BASE", "window", 0.2), d=photo(14.85, "BASE", None, 0.2), h=photo(0.0, "REAL", "level with the panel", 0.4)
    ),
    dims=dict(
        window_corner_r=photo(1.2, "BASE", None, 0.3),
        digit_w=photo(7.7, "BASE", None, 0.2),
        digit_h=photo(13.0, "BASE", None, 0.2),
        bar_w=photo(1.55, "BASE", None, 0.2),
    ),
    profile=solid(
        block(11.8, 14.75, 3.0, z=-3.0, r=1.15, colour="#170f10"),
        bars(D1, "#2b1516"),
        src="BASE+HYB",
        tol=0.3,
        base="face of the panel",
    ),
    look=dict(type="display", segment="7", digits=1, color="#ff1f1f", off_color="#170f10"),
    material="seven segment LED module, upright digit",
    colour="#170f10 dark window on the renders; the real photo shows a grey module face (#5b6361) with red bars",
    finish="satin",
    light=dict(
        colour="#ff1f1f",
        off="#2b1516",
        how="bars glow red",
        segments=D1,
        shows=SHOW,
        note="bars in the piece's own axes: x right, y toward the player",
    ),
    refs=[
        ("BASE", "shows 9", crop("BASE", "deck", 393, 185, 407, 202)),
        ("HYB", "the same"),
        ("REAL", "grey face, red bars", [760, 488, 788, 508]),
    ],
    build=["As the two digit display, one larger digit."],
)
METER = ["#281511"] * 2 + ["#423c1a"] * 8 + ["#121e1c"] * 10
METER_LIT = ["#ff2a22"] * 2 + ["#ffd21c"] * 8 + ["#13f70a"] * 10
A(
    "meter_bar",
    "LED bar of the master meter",
    "display",
    dict(
        w=photo(2.6, "BASE", None, 0.15),
        d=photo(102.4, "BASE", "round ends", 0.3),
        h=photo(0.0, "REAL", "level with the panel", 0.4),
    ),
    dims=dict(
        blocks=20,
        block_pitch=photo(4.99, "BASE+HYB", "one block for each number of the scale", 0.05),
        gap=photo(0.35, "REAL+HYB", "thin dark line between blocks", 0.2),
        first_block_above_centre=photo(47.5, "BASE", "+26 row", 0.2),
    ),
    profile=solid(
        block(2.6, 102.4, 3.0, z=-3.0, r=1.28, colour="#0d0d0e"),
        [
            dict(
                box=[2.44, 4.65, 0.04],
                r=0.05,
                at=[0, p2(-47.4 + 4.99 * k), -0.02],
                colour=c,
                within=dict(box=[2.5, 102.2, 9], r=1.24, at=[0, 0, -4]),
            )
            for k, c in enumerate(METER)
        ],
        src="BASE+HYB+REAL",
        tol=0.3,
        base="face of the panel",
    ),
    look=dict(
        type="led_meter",
        leds=dict(
            count=20,
            pitch=4.99,
            w=2.44,
            d=4.65,
            colors=METER_LIT,
            off_colors=METER,
            shape="rect",
            first_uv_v=67.24,
            first_v=-47.4,
        ),
    ),
    material="diffuser strips over LEDs",
    colour="#121e1c dark green, #423c1a dark yellow, #281511 dark red when off",
    finish="satin",
    light=dict(
        colour="#13f70a",
        yellow="#ffd21c",
        red="#ff2a22",
        how="lit from the ON row upward: ON to -0 green (10 blocks), +3 to +22 yellow (8), +24 and +26 red (2)",
    ),
    detail=[
        "On the render the bars are lit from ON up to -15; on the real photo only the ON row is lit and reads yellow green (#a6d66e, hottest part #daf6b9)."
    ],
    refs=[
        ("HYB", "both bars, lower part lit", crop("HYB", "bay", 400, 60, 431, 170)),
        ("BASE", "both bars", crop("BASE", "bay", 400, 60, 431, 170)),
        ("REAL", "lit blocks with dark gaps", [900, 145, 990, 325]),
    ],
    build=["Slot with round ends filled with 20 blocks of 4.99 mm pitch."],
)
A(
    "jack_headphone",
    "6.35 mm headphone socket",
    "socket",
    dict(dia=photo(11.5, "BASE+REAL", "nut across corners", 0.5), h=photo(3.7, "REAL", None, 0.6)),
    dims=dict(
        hole_dia=photo(8.5, "BASE", "bright ring, dark middle", 0.6),
        across_flats=est(10.0, "from the corners", 0.5),
        bore=est(6.5, "1/4 inch plug", 0.2),
    ),
    profile=solid(
        dict(xy=ngon(10.0), h=3.7, holes=[ngon(8.4, 32)], colour="#c6c9cc", metal=True),
        cyl(8.4, 3.4, colour="#1a1a1c"),
        cyl(6.5, 14, z=-8, cut=True),
        lathe([(0, -8), (4.2, -8), (4.2, -7), (0, -7)], colour="#050506"),
        src="REAL+BASE",
        tol=0.6,
        base="face of the panel",
    ),
    look=dict(type="socket", style="jack_6_35 hex", shape="round"),
    material="metal nut, black plastic socket",
    colour="#c6c9cc chrome ring, #1a1a1c inside",
    finish="shiny",
    refs=[
        ("BASE", "from straight above", crop("BASE", "deck", 324, 254, 340, 270)),
        ("HYB", "the same"),
        ("REAL", "from the front right"),
    ],
    build=["Hexagon nut with a black sleeve and a 6.5 mm hole."],
)

# ---- 9. PIECES: rear sockets and what sits in the niche. Own axes on the rear: x to the viewer's right, y down, z out of the wall -------
JACKC = "#1c1c1e"
A(
    "jack_ts",
    "6.35 mm jack socket with black nut",
    "socket",
    dict(
        dia=photo(10.5, "REAR", "round nose", 0.4),
        protrude=photo(4.2, "REAR", "3.4 to 5.0 from the parallax of the front rim", 0.9),
    ),
    dims=dict(
        nut_across_flats=photo(11.9, "REAR", None, 0.3),
        nut_across_corners=photo(13.7, "REAR", None, 0.3),
        nut_h=est(2.4, "usual 3/8 inch nut", 0.4),
        recess_dia=photo(15.3, "REAR", "washer under the nut", 0.4),
        washer_h=est(0.8, "usual washer", 0.3),
        hole_dia=photo(6.7, "REAR", None, 0.15),
    ),
    profile=solid(
        lathe([(0, 0), (7.65, 0), (7.65, 0.5), (7.4, 0.8), (0, 0.8)], colour=JACKC),
        dict(
            xy=ngon(11.9, 6, 30),
            h=2.4,
            at=[0, 0, 0.8],
            within=dict(rz=[[0, 0.7], [6.85, 0.7], [6.85, 2.7], [6.0, 3.2], [0, 3.2]]),
            colour=JACKC,
        ),
        lathe([(0, 0), (5.25, 0), (5.25, 3.9), (4.95, 4.2), (0, 4.2)], colour=JACKC),
        cyl(6.7, 14, z=-8, cut=True),
        lathe([(0, -9), (4.4, -9), (4.4, -8), (0, -8)], colour="#040405"),
        src="REAR",
        tol=0.6,
        base="rear wall",
    ),
    look=dict(type="socket", style="jack_6_35 hex black", shape="round"),
    material="black plastic",
    colour="#1c1c1e black, fine light lines on the edges",
    finish="satin",
    standard="jack_6_35_thread_rean_nrj6hf",
    detail=["One corner of the nut points up and one down on every socket of the picture."],
    refs=[
        ("REAR", "monitor and insert sockets", rear_crop(355, 85, 396, 160)),
        ("EXPR", "the same sockets on the expander, brightly lit", [450, 780, 660, 1200]),
        ("REAR15", "the same at 1500 px"),
    ],
    build=[
        "Washer, hexagon nut with bevelled corners, round nose with a 6.7 mm hole.",
        "Centre distance 25 mm in both directions.",
    ],
)
pin_ring = [(-4.25, 0.35), (4.25, 0.35), (0, 4.7)]
A(
    "xlr_male",
    "XLR output, 3 pins, black",
    "socket",
    dict(
        dia=photo(23.35, "REAR", "collar", 0.3),
        protrude=est(2.7, "collar of the usual D size plug (standard part); the shadow fits", 0.8),
    ),
    dims=dict(
        bore_dia=photo(17.8, "REAR", "dark inside at the front edge", 0.8),
        pin_circle_r=photo(4.25, "REAR", "two pins level with each other, the third below them", 0.4),
        pin_dia=est(2.4, "usual contact pin", 0.2),
        pin_depth=est(3, "pin ends lie behind the collar front", 2),
    ),
    profile=solid(
        lathe([(0, -10), (11.68, -10), (11.68, 2.2), (11.2, 2.7), (0, 2.7)], colour="#1b1b1d"),
        cyl(17.8, 12, z=-8.6, cut=True),
        [
            lathe([(0, -9), (1.2, -9), (1.2, -1.2), (0.7, -0.6), (0, -0.4)], x, y, 0, colour="#c79b4a", metal=True)
            for x, y in pin_ring
        ],
        src="REAR",
        tol=0.6,
        base="rear wall",
    ),
    look=dict(type="socket", style="xlr_male", shape="round"),
    material="black metal or plastic shell, gold plated pins",
    colour="#1b1b1d black, #c79b4a pins",
    finish="satin black",
    standard="xlr_male_d_neutrik_nc3md_s",
    detail=[
        "Mounted from behind: only the round collar shows, its two screws stand diagonal beside it (upper left and lower right as seen from behind)."
    ],
    refs=[
        ("REAR", "both, with their screws", rear_crop(405, 72, 435, 142)),
        ("REAR15", "the same at 1500 px"),
        ("SHOP", "XLR master output, balanced"),
    ],
    build=["Round collar with a rounded front edge, dark bore, three gold pins on a circle of 4.25 mm radius."],
)


def dshape(w, h, r, lean=10.0):
    t = h * math.tan(math.radians(lean))
    return L2(
        round_off([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2 - t, h / 2), (-w / 2 + t, h / 2)], {0: r, 1: r, 2: r, 3: r}, 4)
    )


A(
    "dsub25",
    "D-sub 25 socket",
    "socket",
    dict(
        w=photo(39.4, "REAR", "wide side, outer edge of the rim", 0.6),
        hgt=photo(9.1, "REAR", None, 0.3),
        protrude=est(5.8, "usual height of the shell over the panel; the shadow fits", 1.0),
    ),
    dims=dict(
        rim=photo(0.9, "REAR", "bright front rim", 0.3),
        side_lean_deg=photo(10, "REAR", None, 2),
        post_distance=pub(47.04, "DSUB", "measured 46.7 to 47.05", 0.13),
        flare=photo(1.0, "REAR", "the foot of the shell is 1 mm wider on each side", 0.5),
    ),
    profile=solid(
        dict(xy=dshape(39.4, 9.1, 1.6), h=5.8, holes=[dshape(37.7, 7.4, 1.2)], colour="#c3c4c4", metal=True),
        dict(xy=dshape(40.9, 10.2, 2.2), h=0.8, holes=[dshape(37.7, 7.4, 1.2)], colour="#8f8f8d", metal=True),
        dict(xy=dshape(38.0, 7.7, 1.2), h=1.2, colour="#070708"),
        src="REAR+EXPR",
        tol=0.6,
        base="rear wall",
    ),
    look=dict(type="socket", style="dsub", contacts=25),
    material="tin plated steel shell, black insulator",
    colour="#c3c4c4 bright rim, #070708 inside",
    finish="shiny rim",
    detail=["The wide side is up.", "No contact can be seen in the dark inside."],
    refs=[
        ("REAR", "1-8 insert send", rear_crop(140, 88, 195, 102)),
        ("EXPR", "send and return, brightly lit", [1090, 1010, 1320, 1170]),
        ("DSUB", "cutout and screw distance"),
    ],
    build=["Shell as a thin ring with 10 degree sides, black floor 4.6 mm below the rim, two hexagon posts beside it."],
    unknown=["pins or sockets inside: the pictures show only black; the shell is as high as one for pins (9.1 mm outside)"],
)
PINROW = [(-9.59 + 2.74 * k, -1.35) for k in range(8)] + [(-8.22 + 2.74 * k, 1.52) for k in range(7)]
A(
    "dsub15",
    "D-sub 15 plug with pins (control link)",
    "socket",
    dict(
        w=photo(26.6, "REAR+EXPR", "wide side, outer edge of the rim", 0.7),
        hgt=photo(9.1, "REAR", None, 0.4),
        protrude=est(5.8, "as the D-sub 25", 1.0),
    ),
    dims=dict(
        opening_inside_w=photo(25.2, "REAR", None, 0.4),
        pin_pitch=photo(2.74, "REAR", "8 above, 7 below", 0.05),
        pin_rows=photo(2.87, "REAR", None, 0.1),
        post_distance=pub(33.32, "DSUB", "measured 33.07", 0.13),
        flare=photo(1.0, "REAR", "foot of the shell 1 mm wider on each side", 0.5),
    ),
    profile=solid(
        dict(xy=dshape(26.6, 9.1, 2.6), h=5.8, holes=[dshape(25.2, 7.7, 2.0)], colour="#6f6d68", metal=True),
        dict(xy=dshape(28.4, 10.6, 3.2), h=0.8, holes=[dshape(25.2, 7.7, 2.0)], colour="#6a6863", metal=True),
        dict(xy=dshape(25.4, 7.9, 2.0), h=0.9, colour="#070708"),
        [lathe([(0, 0.5), (0.5, 0.5), (0.5, 4.6), (0.25, 5.0), (0, 5.0)], x, y, colour="#c9c9c4", metal=True) for x, y in PINROW],
        src="REAR+EXPR",
        tol=0.6,
        base="rear wall",
    ),
    look=dict(type="socket", style="dsub", contacts=15),
    material="plated steel shell, black insulator, 15 pins",
    colour="#6f6d68 duller and darker shell than the 25-way ones, #c9c9c4 pins",
    finish="satin metal",
    detail=["Links one or more expanders: CONTROL LINK OUT above, IN below.", "The wide side with eight pins is up."],
    refs=[
        ("REAR", "control link out", rear_crop(200, 88, 240, 102)),
        ("EXPR", "both, brightly lit", [910, 1010, 1070, 1170]),
        ("DSUB", "cutout and screw distance"),
    ],
    build=["Shell as a thin ring with 10 degree sides and rounder corners than the 25-way, black floor, 8 + 7 pins."],
)
A(
    "jack_35",
    "3.5 mm jack socket (CV in)",
    "socket",
    dict(dia=photo(6.2, "REAR", "bright round rim", 0.2), protrude=est(1.2, "the rim throws a short shadow", 0.7)),
    dims=dict(hole_dia=photo(4.1, "REAR", None, 0.25)),
    profile=solid(
        lathe([(0, -3), (3.1, -3), (3.1, 0.9), (2.8, 1.2), (0, 1.2)], colour="#b5b6b8", metal=True),
        cyl(3.9, 10, z=-6, cut=True),
        cyl(5.6, 0.5, z=-6.4, colour="#040405"),
        src="REAR",
        tol=0.5,
        base="rear wall",
    ),
    look=dict(type="socket", style="jack_3_5", shape="round"),
    material="nickel plated bushing",
    colour="#b5b6b8 silver rim, dark hole",
    finish="shiny",
    standard="jack_3_5_thread_lumberg_1503_09",
    detail=["Four in a square, 18.1 x 15.0 mm apart, stereo: one socket for two channels."],
    refs=[
        ("REAR", "four CV sockets", rear_crop(86, 116, 115, 152)),
        ("REAR15", "the same at 1500 px"),
        ("EXPR", "the same on the expander"),
    ],
    build=["Round metal rim with a 4 mm hole."],
)
A(
    "jack_recessed",
    "3.5 mm jack socket behind the wall (PFL link, side chain, extra CV)",
    "socket",
    dict(
        dia=photo(3.8, "REAR", "hole in the wall", 0.15), protrude=est(0.0, "the socket lies behind the wall, no rim shows", 0.4)
    ),
    dims=dict(hole_dia=photo(3.8, "REAR", None, 0.15)),
    profile=solid(
        lathe([(1.75, -7), (3.0, -7), (3.0, -2.1), (1.75, -2.1), (1.75, -7)], colour="#1a1a1c"),
        cyl(6.0, 0.5, z=-7.4, colour="#040405"),
        src="REAR",
        tol=0.4,
        base="rear wall",
    ),
    look=dict(type="socket", style="jack_3_5 recessed", shape="round"),
    material="black plastic socket behind a plain hole",
    colour="#0a0a0b dark hole",
    finish="matt",
    detail=["Only a plain 3.8 mm hole can be seen."],
    refs=[("REAR", "three holes in a row", rear_crop(120, 111, 168, 127)), ("REAR15", "the same at 1500 px")],
    build=["Hole in the wall with a dark tube behind it."],
)
RCA_DIMS = dict(
    insulator_dia=photo(6.6, "REAR", None, 0.3),
    hole_dia=photo(3.0, "REAR", "dark middle", 0.4),
    row_spacing=photo(14.0, "REAR", "upper to lower", 0.1),
    pair_spacing=photo(18.05, "REAR", None, 0.1),
)
for name, col, side in (("white", "#e9e7e2", "left, upper row"), ("red", "#d0202a", "right, lower row")):
    A(
        "rca_" + name,
        f"RCA socket, {name}",
        "socket",
        dict(
            dia=photo(8.75, "REAR", "gold collar", 0.15),
            protrude=photo(8.5, "REAR", "8.3 to 8.8 from the parallax of the front rim", 1.0),
        ),
        dims=RCA_DIMS,
        profile=solid(
            lathe([(0, 0), (4.375, 0), (4.375, 8.2), (4.1, 8.5), (0, 8.5)], colour="#c9a24b", metal=True),
            cyl(6.6, 6, z=6.0, cut=True),
            lathe([(0, 0), (3.3, 0), (3.3, 7.9), (0, 7.9)], colour=col),
            cyl(3.0, 12, z=1.0, cut=True),
            lathe([(0, 0.5), (1.45, 0.5), (1.45, 1.2), (0, 1.2)], colour="#0a0a0a"),
            src="REAR",
            tol=0.5,
            base="rear wall",
        ),
        look=dict(type="socket", style="rca_" + name, shape="round"),
        material="gold plated collar, coloured insulator",
        colour=f"#c9a24b gold collar, {col} {name} insulator",
        finish="shiny gold",
        standard="rca_jack_pcb_stacked_pair_rcj22",
        detail=[f"{side.capitalize()}: four pairs, one for every two channels."],
        refs=[
            ("REAR", "RCA field", rear_crop(12, 118, 80, 152)),
            ("EXPR", "the same on the expander, brightly lit", [1560, 790, 1850, 930]),
            ("REAR15", "the same at 1500 px"),
        ],
        build=["Gold tube 8.75 mm wide, coloured disc 0.6 mm below the rim, 3 mm hole."],
        same_as=None if name == "white" else "rca_white",
    )
A(
    "ground_post",
    "Ground post",
    "terminal",
    dict(dia=photo(8.4, "REAR", "flat round head", 0.2), protrude=est(8.5, "from the shift against its shadow", 2.0)),
    dims=dict(head_h=est(3.0, "side not visible", 1.5), stud_dia=est(4.0, "M4", 0.5)),
    profile=solid(
        cyl(4.0, 6.0, colour="#8f9092", metal=True),
        lathe([(0, 5.5), (4.0, 5.5), (4.2, 5.7), (4.2, 8.3), (4.0, 8.5), (0, 8.5)], colour="#8b8c8e", metal=True),
        src="REAR",
        tol=1.5,
        base="rear wall",
    ),
    look=dict(type="terminal", style="ground", shape="round"),
    material="nickel plated steel or brass",
    colour="#8b8c8e grey metal",
    finish="satin, flat face",
    refs=[("REAR", "below the RCA sockets", rear_crop(22, 102, 54, 115)), ("REAR15", "the same at 1500 px")],
    build=["Stud with a flat round head; the real one is probably knurled."],
    unknown=["side view: length and knurl"],
)
fx0, fz0 = 383.25, 21.37  # middle of the flange
lx, ly = lambda x: p2(fx0 - x), lambda z: p2(fz0 - z)
flange_out = L2(
    round_off(
        [(-23.25, -16.25), (23.25, -16.25), (34.2, 0), (23.25, 16.25), (-23.25, 16.25), (-34.2, 0)],
        {0: 2, 1: 2, 2: 5, 3: 2, 4: 2, 5: 5},
        6,
    )
)
ix, iy = lx(397.5), ly(21.26)
inlet = L2(
    round_off(
        [
            (ix - 8.5, iy - 12.33 + 5.4),
            (ix - 8.5 + 5.4, iy - 12.33),
            (ix + 8.5, iy - 12.33),
            (ix + 8.5, iy + 12.33),
            (ix - 8.5 + 5.4, iy + 12.33),
            (ix - 8.5, iy + 12.33 - 5.4),
        ],
        {2: 2.5, 3: 2.5},
        5,
    )
)
sx, sy = lx(368.4), ly(21.17)
A(
    "mains_block",
    "Mains block: inlet, fuse drawer and switch frame in one flange",
    "socket",
    dict(
        w=photo(66.3, "REAR+EXPR", "flange over both tips", 0.6),
        hgt=photo(32.5, "REAR+EXPR", None, 0.6),
        protrude=photo(4.5, "EXPR", "raised frame over the niche back; est 4 to 5", 1.5),
    ),
    dims=dict(
        flange_h=pub(3.0, "std:iec_c14_switch_fuse_module", "flange of such a block", 0.3),
        flange_flat_edge=photo(46.5, "EXPR", "upper and lower edge", 1.0),
        frame_w=photo(49.2, "REAR+EXPR", "raised frame", 0.5),
        frame_h=photo(28.6, "REAR+EXPR", None, 0.5),
        inlet_w=photo(17.0, "REAR+EXPR", None, 0.3),
        inlet_h=photo(24.65, "REAR+EXPR", None, 0.3),
        inlet_corner_cut=photo(5.4, "REAR+EXPR", "both corners on the outer side, 45 degrees", 0.3),
        blade_spacing=pub(14.0, "std:iec_c14_switch_fuse_module", "L to N", 0.1),
        earth_offset=pub(4.0, "std:iec_c14_switch_fuse_module", "toward the cut corners; reads 3.6 on the picture", 0.3),
        cavity_depth=pub(17.0, "std:iec_c14_switch_fuse_module", None, 0.5),
        fuse_drawer="between inlet and switch, fine ribs across, x 376 to 388",
        screw_distance=photo(55.9, "REAR", None, 0.3),
    ),
    profile=solid(
        dict(xy=flange_out, h=3.0, colour="#19191b"),
        dict(box=[49.2, 28.6, 4.5], r=2.6, at=[lx(382.54), ly(21.6), 0], colour="#19191b"),
        block(48.0, 27.0, 14, lx(382.54), ly(21.6), -14, r=1.0, colour="#121214"),
        dict(xy=inlet, h=22, at=[0, 0, -12.5], cut=True),
        block(14.85, 21.4, 22, lx(368.4), ly(21.17), -10, r=0.4, cut=True),
        block(17.0, 24.65, 0.8, ix, iy, -13.3, colour="#08080a"),
        [block(2.0, 4.0, 11.5, ix + 3.1, iy + s * 7.0, -13, colour="#b0a88f", metal=True, turn=90) for s in (-1, 1)],
        block(2.0, 4.0, 12.5, ix - 0.9, iy, -13, colour="#b0a88f", metal=True, turn=90),
        [block(4.5, 0.35, 0.3, lx(381.5) + 0.8, ly(33.5) + 1.45 * k, 4.4, colour="#2b2c2e") for k in range(17)],
        block(11.6, 26.0, 0.2, lx(382.2), ly(21.4), 4.4, r=0.5, colour="#1d1d1f"),
        src="REAR+EXPR",
        tol=0.8,
        base="back of the niche",
    ),
    look=dict(type="socket", style="iec"),
    material="black moulded plastic, plated blades",
    colour="#19191b black",
    finish="satin, fine bright edge lines",
    standard="iec_c14_switch_fuse_module",
    detail=[
        "Seen from behind: inlet left with its two cut corners outside, fuse drawer in the middle, rocker right.",
        "Lies on its side: the blades stand one above the other.",
        "Two silver screws in the tips of the flange.",
    ],
    refs=[
        ("EXPR", "whole block, brightly lit", [160, 1280, 450, 1420]),
        ("REAR", "the same in shade", rear_crop(348, 4, 418, 39)),
        ("REAR15", "the same at 1500 px"),
    ],
    build=[
        "Six-sided flange with round tips, raised frame with 2.6 mm corners.",
        "Cut the inlet with two 5.4 mm corners, three blades inside.",
        "Ribbed fuse drawer; opening for the rocker.",
    ],
)
A(
    "mains_rocker",
    "Mains switch rocker",
    "switch",
    dict(
        w=photo(10.45, "REAR+EXPR", None, 0.3),
        hgt=photo(19.2, "EXPR", "11.5 mm lit face, the sunk upper end in shade", 1.0),
        protrude=est(5.5, "the lower end stands out of the frame, the pressed end lies in it", 1.5),
    ),
    dims=dict(
        frame_w=photo(14.85, "REAR", "opening in the block", 0.4),
        frame_h=photo(21.4, "REAR", None, 0.4),
        mark_line_h=photo(3.0, "EXPR", "I, 0.45 wide", 0.5),
        mark_ring_dia=photo(3.4, "REAR", "O, line 0.45", 0.3),
    ),
    profile=solid(
        dict(
            pts=[(-9.6, -4), (9.6, -4), (9.6, 3.4), (7.9, 4.6), (-3.6, 2.4), (-9.6, 0.6)],
            d=10.45,
            turn=90,
            round=0.3,
            colour="#1b1b1d",
        ),
        block(0.45, 3.0, 0.1, 0, -2.3, 2.62, axis=[0, -0.188, 0.982], colour="#efefef"),
        lathe(
            [(1.25, 0), (1.7, 0), (1.7, 0.12), (1.25, 0.12), (1.25, 0)], 0, 5.6, 4.14, axis=[0, -0.188, 0.982], colour="#efefef"
        ),
        src="REAR+EXPR",
        tol=0.8,
        base="back of the niche; the rocker is drawn as on the pictures, upper end pressed (I = on)",
    ),
    look=dict(type="switch", style="rocker", positions=["I", "O"], cap_color="#1b1b1d"),
    material="black plastic, white marks",
    colour="#1b1b1d, light grey where the lamp hits it",
    finish="satin",
    printed=dict(marks="I above, O below, white"),
    motion=dict(kind="rock", positions=["I on", "O off"], shown="I", angle_deg=11),
    refs=[("EXPR", "brightly lit", [335, 1300, 400, 1395]), ("REAR", "marks I and O", rear_crop(360, 10, 376, 33))],
    build=[
        "Flat faced rocker in the opening of the mains block, tilted 11 degrees with its upper end in; white I above and O below."
    ],
)
A(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=photo(9.15, "REAR+EXPR", "bright shell", 0.25),
        hgt=photo(3.54, "REAR+EXPR", None, 0.25),
        protrude=est(0.3, "nearly level with the wall", 0.4),
    ),
    dims=dict(tongue_w=pub(6.7, "std:usb_c_receptacle", None, 0.05), tongue_h=pub(0.7, "std:usb_c_receptacle", None, 0.05)),
    profile=solid(
        block(9.1, 3.5, 7.0, z=-6.7, r=1.7, colour="#aeb0b2", metal=True),
        block(8.4, 2.8, 8.0, z=-6.2, r=1.38, cut=True),
        block(8.5, 2.9, 0.4, z=-6.6, r=1.4, colour="#060607"),
        block(6.7, 0.7, 5.6, z=-6.4, colour="#141416"),
        src="REAR+EXPR",
        tol=0.3,
        base="back of the niche",
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#aeb0b2 silver",
    finish="satin metal",
    standard="usb_c_receptacle",
    detail=["The USB trident is printed above it."],
    refs=[("REAR", "in the niche", rear_crop(205, 7, 220, 18)), ("EXPR", "brightly lit"), ("REAR15", "the same at 1500 px")],
    build=["Shell with full round ends, tongue in the middle."],
)
A(
    "sn_label",
    "Serial number sticker",
    "label",
    dict(w=photo(30.8, "REAR", None, 0.4), hgt=photo(8.7, "REAR", None, 0.4), protrude=est(0.1, "paper or foil", 0.05)),
    profile=solid(block(30.8, 8.7, 0.1, colour="#e4e4e2"), src="REAR", tol=0.3, base="back of the niche"),
    look=dict(type="label", style="sticker"),
    material="white foil",
    colour="#e4e4e2 white",
    finish="matt",
    detail=["Blank white field on the pictures."],
    refs=[
        ("REAR", "in the niche", rear_crop(112, 8, 150, 22)),
        ("REAR15", "the same at 1500 px"),
        ("EXPR", "the same on the expander"),
    ],
    build=["Thin white rectangle left of the letters S/N; leave it blank."],
)
# ---- 10. PLACES: case -------------------------------------------------------------------------------------------------------------
LIT = J("lit")
# letters on the keys, in the key's own axes (x right, y toward the player from the middle of its foot, z above the panel): size and place read on the straight-on pictures
GREEN_, GREY_, INK_ = "#24bf76", "#8d9294", "#3a3f40"
glyph = lambda text, y, w, h, off=GREY_, on=GREEN_: dict(
    text=text, x=0, y=y, z=6.25, w=w, h=h, colour=off, **(dict(colour_lit=on) if on else {})
)
LETTERS = {
    "ON": [glyph("ON", -5.1, 5.5, 2.9)],
    "A": [glyph("A", -4.1, 2.84, 3.15)],
    "B": [glyph("B", -4.1, 2.43, 3.1)],
    "C": [glyph("C", -4.1, 2.5, 3.2)],
    "D": [glyph("D", -4.1, 2.57, 3.1)],
    "SOLO": [glyph("SOLO", -5.1, 7.55, 2.28, INK_, None)],
    "PREVIEW": [glyph("PREVIEW", -4.75, 9.6, 1.52, INK_, None)],
    "SOLO RELEASE": [glyph("SOLO", -4.65, 6.0, 1.5, INK_, None), glyph("RELEASE", -2.45, 9.1, 1.48, INK_, None)],
}
P.place("base_tray", "base_tray", photo(MID, "REAR", None, 0.4), 0, 0, note="drawn in unit coordinates")
P.place("rear_shell", "rear_shell", photo(MID, "REAR", None, 0.4), 0, 0, note="drawn in unit coordinates")
P.place("fold_strip", "fold_strip", photo(MID, "REAL", None, 0.5), 0, 0, note="drawn in unit coordinates")
P.place(
    "cheek", "cheek_left", photo(1.0, "REAR", None, 0.3), 0, 0, note="drawn in unit coordinates; mirror image of the right one"
)
P.place("cheek", "cheek_right", photo(float(W) - 1.0, "REAR", None, 0.3), 0, 0, note="drawn in unit coordinates")
set_("bay_plate", "bay_plate", "bay", MID, 101.95, "BASE", 0.4, h=-3.8)
set_("deck_plate", "deck_plate", "deck", MID, 164.55, "BASE", 0.4, h=-3.8)
for n, face, v in (
    ("bay_rear", "bay", 52.2),
    ("bay_front", "bay", 177.5),
    ("deck_rear", "deck", 63.7),
    ("deck_front", "deck", 285.8),
):
    set_(
        "module_rail",
        "rail_" + n,
        face,
        MID,
        v,
        "BASE",
        0.8,
        h=-6.8,
        parent=face + "_plate",
        note="behind the plate, hidden by the modules",
    )
for i, (x, y) in enumerate(((30, 75), (419.4, 75), (30, 575), (419.4, 575))):
    P.place(
        "foot", f"foot_{i + 1}", est(x, "place not seen on any picture", 15), est(y, "place not seen on any picture", 40), 0.0
    )
set_(
    "back_board",
    "back_board",
    "bay",
    220.8,
    113.0,
    "BASE",
    5,
    h=-170.6,
    parent="bay_plate",
    note="hidden in this build; the distance behind the plate is an estimate (length of a module)",
    tag=est,
)
for k in range(11):
    set_(
        "edge_connector",
        f"edge_connector_{k + 1}",
        "bay",
        30.3 + 38.1 * k,
        113.0,
        "BASE",
        2,
        h=-169.0,
        parent="back_board",
        note="hidden in this build; the distance behind the plate is an estimate (length of a module)",
        tag=est,
    )

for i, (u, v) in enumerate(SCREW_BAY):
    set_("screw_frame", f"screw_bay_{i + 1}", "bay", u, v, "BASE", 0.15, h=-2.4, parent="bay_plate")
for i, (u, v) in enumerate(SCREW_DECK):
    set_(
        "screw_frame",
        f"screw_deck_{i + 1}" if i < 9 else f"screw_crossfader_{i - 8}",
        "deck",
        u,
        v,
        "BASE",
        0.15,
        h=-2.4,
        parent="deck_plate",
    )
for k, f in CS.items():
    if k.startswith("cheek-screw"):
        n, y, z = k.split("-")[-1], photo(f["x"], "SIDE+REAL", None, 1.0), p2(f["y"] + F)
        P.place("screw_frame", f"screw_cheek_right_{n}", p2(float(W) - 2.4), y, z, face="right", parent="cheek_right")
        P.place(
            "screw_frame",
            f"screw_cheek_left_{n}",
            2.4,
            y,
            z,
            face="left",
            parent="cheek_left",
            note="mirror image of the right cheek",
        )
for k, f in VENT.items():
    if k.startswith("roof-screw"):
        set_("screw_head", "screw_roof_" + k[-1], "roof", f["x"], f["y"], "REAR", 0.3, parent="rear_shell")
for k, f in JH.items():
    at = lambda q=f: (photo(q["x"], "REAR", None, 0.2), WALL_Y(q["y"]), p2(q["y"] + F))
    if k.startswith("wallscrew"):
        P.place("screw_head", "screw_wall_" + k[-2:], *at(), face="rear", parent="rear_shell")
    if k.startswith("smallscrew"):
        P.place("screw_small", "screw_small_" + k.split("-")[1], *at(), face="rear", parent="rear_shell")
    if k.startswith("xlrscrew"):
        P.place("screw_xlr", "screw_xlr_" + k.split("-")[1], *at(), face="rear", parent="rear_shell")
for side, x in (("left", 16.55), ("right", 434.9)):
    P.place(
        "screw_head",
        "screw_corner_" + side,
        photo(x, "REAR", None, 0.4),
        photo(25.0, "REAR+SIDE", None, 1.5),
        p2(4.0 + F),
        axis=(0, -0.857, -0.515),
        parent="rear_shell",
        note="square to the 59 degree corner",
    )
for side, x in (("a", 355.1), ("b", 411.0)):
    P.place(
        "screw_mains",
        "screw_mains_" + side,
        photo(x, "REAR+EXPR", None, 0.4),
        p2(NICHE_Y - 3.0),
        p2(21.1 + F),
        face="rear",
        parent="mains_block",
    )
for i, x in enumerate((23.5, 158.5, 291.0, 426.0)):
    P.place(
        "screw_base",
        f"screw_base_{i + 1}",
        photo(x, "REAL", None, 3.0),
        photo(600.0, "REAL", None, 5.0),
        F,
        face="bottom",
        parent="base_tray",
    )


# ---- 11. PLACES: modules in the bay --------------------------------------------------------------------------------------------------
def dial(id, face, u, v, section, name, colour, src, tol=0.25, module=None, high=0.0):
    pin(
        "knob_" + colour,
        id,
        face,
        u,
        v,
        section,
        name,
        src,
        tol,
        high,
        rot_deg=0,
        **(dict(inside=module) if module and face == "bay" else dict(module=module) if module else {}),
    )
    set_("pot_nut", id + "_nut", face, u, v, src, tol, h=high, parent=id)


def brass(id, u, v, section, name, src, module):
    pin("knob_brass", id, "bay", u, v, section, name, src, 0.3, rot_deg=0, inside=module)


LEDC = dict(red=("#a10417", "#ff2d2d"), yellow=("#bf7b02", "#ffb400"), green=("#0c6b3d", "#2bff7e"))


def lamp_row(id, face, u, v, section, col, g, src, module=None, up=0.0):
    """columns of seven level lamps, red on top: every lamp is a piece of its own, a column is one control (a level meter)"""
    own = dict(inside=module) if module and face == "bay" else dict(module=module) if module else {}
    kind = lambda i: "red" if i == 0 else "yellow" if i < 3 else "green"
    for x in sorted({q[0] for q in g}):
        L, ids = [q for q in g if q[0] == x], []
        for _, y, i in L:
            ids.append(f"{id}_led{col(x)}_{i + 1}")
            set_("led_" + kind(i), ids[-1], face, u + x, v + y, src, 0.2, h=up, parent=module)
        mid, pitch = v + (L[0][1] + L[-1][1]) / 2, (L[-1][1] - L[0][1]) / 6
        yy, zz = PL[face].yz(mid, up)
        P.control_of(
            ids, f"{id}_level{col(x)}", (photo(u + x, src, None, 0.2), photo(yy, src, None, 0.2)), section, "Level lamps", "led_meter", c="photo", src=src, tol=0.2,
            w=2.15, d=p2(6 * pitch + 2.15), h=p2(0.5 + up), z_base=p2(zz), base_z=p2(zz - float(H)), tilt_deg=PL[face].tilt, on=face, uv=[p2(u + x), p2(mid)],
            leds=dict(count=7, pitch=p2(pitch), w=2.15, d=2.15, shape="round", colors=[LEDC[kind(i)][1] for i in range(7)], off_colors=[LEDC[kind(i)][0] for i in range(7)], order="from the rear edge toward the player", lit=0), **own,
        )  # fmt: skip


def lens(id, face, u, v, section, name, src, part="lens_button", module=None, **kw):
    pin(
        part,
        id,
        face,
        u,
        v,
        section,
        name,
        src,
        0.25,
        lit=id in LIT["lit"],
        **(dict(inside=module) if module and face == "bay" else dict(module=module) if module else {}),
        **kw,
    )


def fixing(ids, face, places, src="HYB", part="screw_module", h=-1.6, parent=None):
    for i, (u, v) in enumerate(places):
        set_(part, f"screw_{ids}_{i + 1}", face, u, v, src, 0.3, h=h, parent=parent)


MOD = {}  # module id -> plate, origin and which printing it carries
for s in range(4):
    g, id, u, v, sec = GEO["m501"], f"m501_{s + 1}", UV5(s), V5, f"Slot {s + 1}: M-501"
    MOD[id] = ("m501", "bay", u, v)
    set_("m501_panel", id, "bay", u + 18.94, v + 66.675, "HYB+M501", 0.3, h=-3.0, parent="bay_plate")
    for k, n, x, y, c in g["dials"]:
        dial(f"{id}_{k}", "bay", u + x, v + y, sec, n, c, "M501+HYB", 0.25, id)
    for k, n, x, y in g["lenses"]:
        lens(f"{id}_{k}", "bay", u + x, v + y, sec, n, "M501+HYB", module=id)
    lamp_row(id, "bay", u, v, sec, lambda x: "", g["leds"], "M501+HYB", id)
    fixing(id, "bay", [(u + x, v + y) for x, y in g["screws"]], "M501+HYB", parent=id)
for slot, u, stack in (
    (5, 164.1, (("m101", 10.58), ("m102", 41.06), ("m104", 71.54))),
    (7, 240.25, (("m108", 10.58), ("m102", 41.06), ("m104", 71.54))),
):  # rows as on the real photo: 6 HP = 30.48 mm apart
    k7 = f"k7_{slot}_{slot + 1}"
    for n, dv in (("rear", 5.25), ("front", 128.1)):
        set_("k7_bar", f"{k7}_bar_{n}", "bay", u + 38.1, V5 + dv, "K7+HYB", 0.3, h=-3.0, parent="bay_plate")
    for n, du in (("left", 3.6), ("right", 72.6)):
        set_(
            "k7_rail",
            f"{k7}_rail_{n}",
            "bay",
            u + du,
            V5 + 66.7,
            "K7",
            0.4,
            h=-3.5,
            parent=k7 + "_bar_rear",
            note="behind the modules, 2 mm below their faces",
        )
    fixing(k7, "bay", [(u + x, V5 + y) for x in (18.84, 57.0) for y in (3.8, 129.4)], "K7+HYB", parent=k7 + "_bar_rear")
    for m, dv in stack:
        g, id, u0, v0 = GEO[m], f"{m}_{slot}", u + (0.05 if slot == 7 else -0.1), V5 + dv
        sec, src = (
            f"Slots {slot} and {slot + 1}: {m[0].upper()}-{m[1:]}",
            {"m101": "M101A", "m102": "M102A", "m104": "T104", "m108": "M108A"}[m] + "+HYB",
        )
        MOD[id] = (m, "bay", u0, v0)
        set_(m + "_panel", id, "bay", u0 + g["size"][0] / 2, v0 + g["size"][1] / 2, src, 0.3, h=-2.0, parent=k7 + "_bar_rear")
        if "brass" in g:
            brass(id + "_gain", u0 + g["brass"][0], v0 + g["brass"][1], sec, "GAIN", src, id)
        for k, n, x, y, c in g.get("dials", []):
            dial(f"{id}_{k}", "bay", u0 + x, v0 + y, sec, n, c, src, 0.3, id)
        for k, n, x, y in g["lenses"]:
            lens(f"{id}_{k}", "bay", u0 + x, v0 + y, sec, n, src, "lens_button_high", id)
        if "leds" in g:
            mid = sum(x for x, _, _ in g["leds"]) / len(g["leds"])
            lamp_row(
                id,
                "bay",
                u0,
                v0,
                sec,
                lambda x, mid=mid: "_left" if x < mid else "_right",
                g["leds"],
                src,
                id,
                0.4 if m == "m108" else 0.0,
            )
        if "boost" in g:
            pin("button_30db", id + "_boost", "bay", u0 + g["boost"][0], v0 + g["boost"][1], sec, "+30dB", src, 0.3, inside=id)
        fixing(id, "bay", [(u0 + x, v0 + y) for x, y in g["corners"]], src, "screw_cap", 0.0, id)
        if m == "m101":
            set_("screw_module", "screw_m101_extra", "bay", u0 + 54.18, v0 + 16.34, "T101", 0.3, h=-1.6, parent=id)
for k, u in ((9, 335.45), (10, 373.65)):
    set_("blank_panel", f"blank_{k}", "bay", u, 114.85, "REAL+HYB", 0.4, h=-3.0, parent="bay_plate")
    fixing(f"blank_{k}", "bay", [(u, V5 + 3.94), (u, V5 + 129.23)], "HYB+REAL", "screw_blank", 0.0, f"blank_{k}")
set_("meter_panel", "meter_panel", "bay", 415.43, 114.95, "BASE", 0.2, h=-3.0, parent="bay_plate")
fixing("meter", "bay", [(411.95, 52.2), (411.9, 177.4)], "BASE", parent="meter_panel")
for n, u in (("left", 407.94), ("right", 422.93)):
    pin("meter_bar", "meter_" + n, "bay", u, 114.8, "Master meter", f"MASTER level {n}", "BASE", 0.2, lit_blocks=1)
for i in range(8):
    for n, du in (("USB", 24.4), ("BYPASS", 36.45)):
        lens(f"lamp_{n.lower()}_{i + 1}", "bay", du + 38.07 * i, 24.55, f"Slot {i + 1}", f"{n} {i + 1}", "BASE", "lens_dome")
lens("lamp_post_fader", "bay", 322.8, 24.4, "Slots", "1-8 USB POST FADER", "BASE", "lens_dome")

# ---- 12. PLACES: deck -----------------------------------------------------------------------------------------------------------------
for i in range(8):
    lens(f"lamp_insert_{i + 1}", "deck", 30.46 + 38.13 * i, 41.8, f"Channel {i + 1}", f"INSERT {i + 1}", "BASE", "lens_dome")
CAPY = dict(ch1=153.65, ch2=173.4, ch3=152.15, ch4=161.65, ch5_6=150.15, ch7_8=158.9)  # caps as they stand on the real photo
STRIPS = [
    ("ch1", "f101", 0, "Channel 1"),
    ("ch2", "f101", 1, "Channel 2"),
    ("ch3", "f101", 2, "Channel 3"),
    ("ch4", "f101", 3, "Channel 4"),
    ("ch5_6", "f102", 4, "Channels 5 and 6"),
    ("ch7_8", "f102", 6, "Channels 7 and 8"),
]
for id, m, i, sec in STRIPS:
    g, u, v, src = GEO[m], UVS(i), VS, m.upper() + "+HYB"
    MOD["strip_" + id] = (m, "deck", u, v)
    mod = "strip_" + id
    set_(m + "_panel", mod, "deck", u + (18.9 if m == "f101" else 38.05), v + 115.0, src, 0.3, h=-3.0, parent="deck_plate")
    for k, n, c, x, y in g["keys"]:
        pin(
            "key_" + c,
            f"{id}_{k}",
            "deck",
            u + x,
            v + y,
            sec,
            n,
            src,
            0.25,
            letter=n,
            letter_places=LETTERS[n],
            letters_lit=f"{id}_{k}" in LIT["letters_lit"],
            module=mod,
        )
    for k, n, x, y, c in g["dials"]:
        dial(f"{id}_{k}", "deck", u + x, v + y, sec, n, c, src, 0.25, mod)
    for k, n, x, y in g["lenses"]:
        lens(f"{id}_{k}", "deck", u + x, v + y, sec, n, src, module=mod)
    mid = sum(x for x, _, _ in g["leds"]) / len(g["leds"])
    lamp_row(
        id,
        "deck",
        u,
        v,
        sec,
        (lambda x: "") if m == "f101" else (lambda x, mid=mid: "_left" if x < mid else "_right"),
        g["leds"],
        src,
        mod,
    )
    x, y, a, _ = g["switch"]
    pin("xthru_switch", id + "_xthru", "deck", u + x, v + y, sec, "Crossfader X / THRU / Y", src, 0.25, module=mod)
    x, y, a, b = g["fader"]
    pin(
        "fader_cap",
        id + "_fader",
        "deck",
        u + x,
        v + CAPY[id],
        sec,
        "Fader",
        src,
        0.25,
        how="cap position read on the real photo",
        slot_uv=dict(u=p2(u + x), v0=p2(v + y - b / 2), v1=p2(v + y + b / 2), w=a),
        travel_mm=60,
        module=mod,
    )
    fixing(id, "deck", [(u + x, v + y) for x, y in g["screws"]], src, parent=mod)
pin(
    "fader_cap",
    "crossfader",
    "deck",
    169.75,
    XF["v"],
    "Crossfader",
    "Crossfader X to Y",
    "BASE",
    0.3,
    how="cap position read on the real photo",
    type="crossfader",
    orientation="horizontal",
    slot_uv=dict(v=XF["v"], u0=XF["u0"], u1=XF["u1"], w=XF["w"]),
    travel_mm=45,
)

set_("master_panel", "master_panel", "deck", MP["u"], MP["v"], "BASE", 0.3, h=-3.0, parent="deck_plate")
set_("fx_panel", "fx_panel", "deck", FP["u"], FP["v"], "BASE", 0.3, h=-3.0, parent="deck_plate")
fixing("master", "deck", MSCREW, "BASE", parent="master_panel")
fixing("fx", "deck", FXSCREW, "BASE", parent="fx_panel")
SEC = lambda k: (
    "Mute controller"
    if k.startswith(("scene", "preview", "solo_rel", "bank"))
    else (
        "Monitor and headphones"
        if k in ("ext_in", "mix", "hp_level", "monitor", "ins_extra", "mstr_bus1", "mstr_ins_ext", "mono")
        else (
            "Channels 9 to 16"
            if k.startswith(("on_9", "on_11", "on_13", "on_15", "level_0", "level_1", "level_2", "level_3"))
            else "AUX and BUS" if k.startswith(("aux", "bus")) else "Master"
        )
    )
)
KEYWORD = dict(scene_a="A", scene_b="B", scene_c="C", scene_d="D", preview="PREVIEW", solo_release="SOLO RELEASE")
for k, n, c, u, v in MKEYS:
    pin(
        "key_" + c,
        k,
        "deck",
        u,
        v,
        SEC(k),
        n,
        "BASE",
        0.25,
        letter=KEYWORD.get(k, "ON"),
        letter_places=LETTERS[KEYWORD.get(k, "ON")],
        letters_lit=k in LIT["letters_lit"],
        module="master_panel",
    )
for k, n, u, v in MLENS:
    lens(k, "deck", u, v, SEC(k), n, "BASE", "lens_button_high", "master_panel")
for k, n, u, v, c in MDIAL:
    dial(k, "deck", u, v, SEC(k), n, c, "BASE", 0.25, "master_panel")
pin(
    "master_cap",
    "master_fader",
    "deck",
    MFADER[0],
    216.0,
    "Master",
    "MASTER fader",
    "BASE",
    0.3,
    how="cap position read on the real photo",
    slot_uv=dict(u=MFADER[0], v0=p2(MFADER[1] - MFADER[3] / 2), v1=p2(MFADER[1] + MFADER[3] / 2), w=MFADER[2]),
    travel_mm=60,
    module="master_panel",
)
pin("encoder_cap", "bank_encoder", "deck", *ENC[2], "Mute controller", "BANK", "BASE", 0.3, module="master_panel")
pin(
    "display_1digit",
    "bank_display",
    "deck",
    *DISPB,
    "Mute controller",
    "BANK display",
    "BASE",
    0.2,
    lit=True,
    shows="9",
    module="master_panel",
)
pin(
    "jack_headphone",
    "headphone_jack",
    "deck",
    *JACKHP,
    "Monitor and headphones",
    "HEADPHONES",
    "BASE",
    0.3,
    module="master_panel",
)
for r in (0, 1):
    n = f"FX {r + 1}"
    pin("encoder_cap", f"fx{r + 1}_select", "deck", *ENC[r], n, f"{n} SELECT", "BASE", 0.3, module="fx_panel")
    set_("encoder_ring", f"fx{r + 1}_select_nut", "deck", *ENC[r], "REAL", 0.5, parent=f"fx{r + 1}_select")
    pin(
        "display_2digit",
        f"fx{r + 1}_display",
        "deck",
        *DISPF[r],
        n,
        f"{n} preset display",
        "BASE",
        0.2,
        lit=True,
        shows=("12", "26")[r],
        module="fx_panel",
    )
    pin(
        "shift_cap",
        f"fx{r + 1}_shift",
        "deck",
        *SHIFT[r],
        n,
        f"{n} SHIFT",
        "BASE",
        0.3,
        lit=f"fx{r + 1}_shift" in LIT["lit"],
        module="fx_panel",
    )
for k, n, u, v, c in FXDIAL:
    dial(k, "deck", u, v, n[:4], n, c, "BASE", 0.25, "fx_panel")

# ---- 13. PLACES: rear wall and niche. x is counted from the left edge as seen from the front ----------------------------------------------
JACKS = {
    "monitor-l": "MONITOR OUT L", "monitor-r": "MONITOR OUT R", "mins-send-l": "MASTER INSERT SEND L", "mins-send-r": "MASTER INSERT SEND R", "mins-ret-l": "MASTER INSERT RETURN L", "mins-ret-r": "MASTER INSERT RETURN R",
    "aux1-send-l": "AUX 1 SEND L", "aux1-send-r": "AUX 1 SEND R", "aux1-ret-l": "AUX 1 RETURN L", "aux1-ret-r": "AUX 1 RETURN R", "aux2-send-l": "AUX 2 SEND L", "aux2-send-r": "AUX 2 SEND R", "aux2-ret-l": "AUX 2 RETURN L", "aux2-ret-r": "AUX 2 RETURN R",
    "bus1-send-l": "BUS 1 SEND L", "bus1-send-r": "BUS 1 SEND R", "bus1-ret-l": "BUS 1 RETURN L", "bus1-ret-r": "BUS 1 RETURN R", "bus2-send-l": "BUS 2 SEND L", "bus2-send-r": "BUS 2 SEND R", "bus2-ret-l": "BUS 2 RETURN L", "bus2-ret-r": "BUS 2 RETURN R",
    "ext-out-l": "EXT OUT L", "ext-out-r": "EXT OUT R", "ext-in-l": "EXT IN L", "ext-in-r": "EXT IN R",
}  # fmt: skip


def rear(part, id, x, z, name, src="REAR", tol=0.2, wall=None, **kw):
    P.put(
        part,
        id,
        (photo(x, src, None, tol), photo(z + F, src, "height above the base plate plus the feet", tol)),
        "Rear",
        name,
        face="rear",
        face_y=WALL_Y(z) if wall is None else wall,
        **kw,
    )


for k, n in JACKS.items():
    rear(
        "jack_ts",
        "rear_" + k.replace("-", "_").replace("mins", "master_insert").replace("_ret_", "_return_"),
        JH["jack-" + k]["x"],
        JH["jack-" + k]["y"],
        n,
    )
rear("xlr_male", "rear_master_l", 420.15, 126.65, "MASTER OUT L")
rear("xlr_male", "rear_master_r", 420.15, 86.73, "MASTER OUT R")
DS = FT("rear-dsub")
for part, k, id, n, half in (
    ("dsub25", "expander", "rear_expander_in", "EXPANDER IN", 23.52), ("dsub25", "send", "rear_insert_send_1_8", "1-8 INSERT SEND", 23.52), ("dsub25", "return", "rear_insert_return_1_8", "1-8 INSERT RETURN", 23.52),
    ("dsub25", "out18", "rear_out_1_8", "1-8 OUT", 23.52), ("dsub25", "out916", "rear_out_9_16", "9-16 OUT", 23.52), ("dsub25", "in18", "rear_in_1_8", "1-8 IN", 23.52), ("dsub25", "in916", "rear_in_9_16", "9-16 IN", 23.52),
    ("dsub15", "linkout", "rear_link_out", "CONTROL LINK OUT", 16.66), ("dsub15", "linkin", "rear_link_in", "CONTROL LINK IN", 16.66),
):  # fmt: skip
    a, b = DS[f"dsubscrew-{k}-a"], DS[f"dsubscrew-{k}-b"]
    x, z = p2((a["x"] + b["x"]) / 2), p2((a["y"] + b["y"]) / 2)
    rear(part, id, x, z, n)
    for q, s in (("a", 1), ("b", -1)):
        P.place(
            "dsub_post",
            f"post_{id[5:]}_{q}",
            photo(x + s * half, "REAR+DSUB", None, 0.2),
            WALL_Y(z),
            p2(z + F),
            face="rear",
            parent=id,
        )
for k, a, b, n in (
    ("cv56", "cv56", "cv56-rim", "CV IN 5-6"),
    ("cv12", "cv12", "cv12-rim", "CV IN 1-2"),
    ("cv78", "cv78", "cv78-rim", "CV IN 7-8"),
    ("cv34", "cv34", "cv34-rim", "CV IN 3-4"),
):
    rear("jack_35", "rear_" + k, JH[b]["x"], JH[b]["y"], n)
for k, id, n in (
    ("hole-pfl", "rear_pfl_link", "PFL LINK"),
    ("hole-sidechain", "rear_side_chain", "SIDE CHAIN"),
    ("hole-extracv", "rear_extra_cv", "EXTRA CV"),
):
    rear("jack_recessed", id, JH[k]["x"], JH[k]["y"], n)
for q in ("12", "34", "56", "78"):
    for s, c in (("l", "white"), ("r", "red")):
        rear("rca_" + c, f"rear_rca_{q}{s}", JH[f"rca-{q}{s}"]["x"], JH[f"rca-{q}{s}"]["y"], f"RCA IN {q[0]}-{q[1]} {s.upper()}")
rear("ground_post", "rear_ground", 46.06, 108.8, "GND")
P.place(
    "mains_block",
    "mains_block",
    photo(fx0, "REAR+EXPR", "middle of the flange", 0.4),
    NICHE_Y,
    p2(fz0 + F),
    face="rear",
    parent="base_tray",
)
P.control_of(
    ["mains_block"],
    "mains_inlet",
    (photo(397.5, "REAR+EXPR", None, 0.4), photo(21.26 + F, "REAR+EXPR", None, 0.4)),
    "Rear",
    "Mains inlet with fuse drawer",
    "socket",
    face="rear",
    c="photo",
    src="REAR+EXPR",
    z=p2(21.26 + F),
    w=17.0,
    hgt=24.65,
    protrude=4.5,
    face_y=NICHE_Y,
    x_rear_view=p2(float(W) - 397.5),
    style="iec",
)
P.place(
    "mains_rocker",
    "mains_switch_rocker",
    photo(368.4, "REAR+EXPR", None, 0.4),
    NICHE_Y,
    p2(21.17 + F),
    face="rear",
    parent="mains_block",
)
P.control_of(
    ["mains_switch_rocker"],
    "mains_switch",
    (photo(368.4, "REAR+EXPR", None, 0.4), photo(21.17 + F, "REAR+EXPR", None, 0.4)),
    "Rear",
    "Mains switch",
    "switch",
    face="rear",
    c="photo",
    src="REAR+EXPR",
    z=p2(21.17 + F),
    w=10.45,
    hgt=19.2,
    protrude=5.5,
    face_y=NICHE_Y,
    x_rear_view=p2(float(W) - 368.4),
    style="rocker",
    positions=["I", "O"],
)
rear("usb_c", "rear_usb_c", 212.5, 10.25, "USB-C, 18 in 18 out", "REAR+EXPR", 0.3, NICHE_Y)
rear("sn_label", "sn_label", 130.1, 15.14, "Serial number sticker", "REAR", 0.4, NICHE_Y)
# ---- 14. PRINTING: all of it. On the plates every rect is given twice: rect = plan view of the unit, uv = its true place on the plate -------
LINE = lambda face, u0, v0, u1, v1, src, **kw: ink("printed_line", face, u0, v0, u1, v1, src, color=kw.pop("color", WHITE), **kw)


def zone(face, u0, v0, u1, v1, src, what, **kw):
    """a maker's logo: only its place, never its shape"""
    q = PL[face]
    P.brand([p2(u0), p2(q.yz(v0)[0]), p2(u1), p2(q.yz(v1)[0])], src, what, on=face, uv=[p2(u0), p2(v0), p2(u1), p2(v1)], **kw)


# module bay
words(J("text-bay"), "bay", 0, 0, "BASE")
ink(
    "printed_text",
    "bay",
    383.15,
    190.8,
    424.75,
    195.4,
    "REAL+BASE",
    text="MX MODULAR",
    size_mm=4.6,
    color=WHITE,
    note="place read on the real photo; the renders show it 1.25 mm farther right",
)
zone("bay", 337.5, 17.6, 427.9, 34.4, "BASE", "maker's logo")
METER_V = [t["left"][2:] for t in J("meter-ticks")]
for a, b in METER_V:
    for u0, u1 in ((409.54, 412.33), (418.10, 420.92)):
        LINE("bay", u0, (a + b) / 2 - 0.21, u1, (a + b) / 2 + 0.21, "BASE", module="meter_panel")

# modules and strips, each from its own frame
HALF = [m for m in RING if abs(m[0]) == 150]
LOGO = dict(
    m501=(23.6, 1.6, 36.8, 5.0),
    m101=(4.4, 1.3, 22.2, 4.9),
    m102=(4.4, 1.3, 22.2, 4.9),
    m104=(4.4, 1.3, 22.2, 4.9),
    m108=(4.4, 1.3, 22.2, 4.9),
)
TXT = dict(m501=T501, m101=T101, m102=T102, m104=T104, m108=T108, f101=TF1, f102=TF2)
PIC = dict(
    m501="M501+HYB", m101="M101A+HYB", m102="M102A+HYB", m104="T104+HYB", m108="M108A+T108+REAL", f101="F101+HYB", f102="F102+HYB"
)
for id, (m, face, u, v) in MOD.items():
    g, grey = GEO[m], m == "m104"
    col = DARK if grey else WHITE
    words(TXT[m], face, u, v, PIC[m], col, on_box="#e0e0de" if grey else "#ff7000" if m in ("m108", "f102") else DARK, group=id)
    for _, _, x, y, _ in g.get("dials", []):
        ring(face, u + x, v + y, PIC[m], col, *((0.72, 0.25) if grey else ()), group=id)
    if "brass" in g:
        ring(face, u + g["brass"][0], v + g["brass"][1], PIC[m], col, marks=HALF if m == "m101" else RING, group=id)
    if m in LOGO:
        a, b, c, d = LOGO[m]
        zone(face, u + a, v + b, u + c, v + d, PIC[m], "maker's logo", module=id)
    if m in ("f101", "f102"):
        x0, x1, y0 = (7.7, 13.5, 136.32) if m == "f101" else (27.6, 32.3, 135.96)
        for k in range(11):
            LINE(face, u + x0, v + y0 + 5.824 * k - 0.235, u + x1, v + y0 + 5.824 * k + 0.235, PIC[m], module=id)
        if m == "f101":
            dots, dia, sx, sy, ln = [137.85, 140.03, 142.17], 1.13, 26.98, 140.03, (25.5, 26.98, 0.4)
        else:
            dots, dia, sx, sy, ln = [137.35, 139.5, 141.65], 1.2, 52.4, 139.5, (52.4, 53.85, 0.35)
        q = PL[face]
        P.print(
            "printed_dots",
            [p2(u + sx - dia / 2), p2(q.yz(v + dots[0] - dia / 2)[0]), p2(u + sx + dia / 2), p2(q.yz(v + dots[2] + dia / 2)[0])],
            PIC[m],
            on=face,
            uv=[p2(u + sx - dia / 2), p2(v + dots[0] - dia / 2), p2(u + sx + dia / 2), p2(v + dots[2] + dia / 2)],
            points=[[p2(u + sx), p2(q.yz(v + t)[0])] for t in dots],
            points_uv=[[p2(u + sx), p2(v + t)] for t in dots],
            dot_mm=dia,
            color=WHITE,
            module=id,
        )
        for t in dots:
            LINE(face, u + ln[0], v + t - ln[2] / 2, u + ln[1], v + t + ln[2] / 2, PIC[m], module=id)

# deck plate
words(J("text-deck"), "deck", 0, 0, "BASE")
for u in (49.56, 125.86, 202.15, 278.45):
    LINE("deck", u - 36.15, 51.7 - 0.55, u + 36.15, 51.7 + 0.55, "BASE")
for v, hh in ((300.65, 5.6), (311.05, 5.4)):
    for j in range(9):
        u, w = 140.57 + 5.857 * j, 1.0 if j in (0, 8) else 0.62
        LINE("deck", u - w / 2, v - hh / 2, u + w / 2, v + hh / 2, "BASE")

# master and FX section
TM = [dict(t) for t in J("text-master")]
for i in (40, 43, 46, 49, 52, 88, 95):
    TM[i].update(y1=TM[i]["y0"] + 1.5, h=1.5)
TM[94].update(x0=336.5, x1=342.0, y0=222.95, y1=224.45)
TM[99].update(x0=337.0, x1=341.1, y0=245.98, y1=247.45)
TM[105].update(x0=359.75, x1=363.85, y0=268.55, y1=270.0)
TM[78].update(x1=430.81)
FX_WORDS, MASTER_WORDS = TM[:5], TM[5:]
for u in (320.04, 342.86, 365.82, 388.78, 411.59, 434.55):
    LINE("deck", u - 0.25, 71.41, u + 0.25, 140.09, "BASE", module="master_panel")
for v in (71.41, 140.09):
    LINE("deck", 319.79, v - 0.25, 434.8, v + 0.25, "BASE", module="master_panel")
words(FX_WORDS, "deck", 0, 0, "BASE", group="fx_panel")
words(MASTER_WORDS, "deck", 0, 0, "BASE", group="master_panel")
for _, _, u, v, _ in FXDIAL:
    ring("deck", u, v, "BASE", group="fx_panel")
for _, _, u, v, _ in MDIAL:
    ring("deck", u, v, "BASE", group="master_panel")
for t in J("master-ticks"):
    w = 0.81 if t["text"] in ("0", "-inf") else 0.48
    LINE("deck", 370.15, t["v"] - w / 2, 374.16 if t["text"] == "-inf" else 375.6, t["v"] + w / 2, "BASE", module="master_panel")
# two small signs of a push button, up and down, before SEND and RETURN (points in mm from the upper left corner of the sign)
UPSIGN = [
    (0, 1.44),
    (0, 1.25),
    (0.35, 0.95),
    (0.38, 0.75),
    (0.36, 0.1),
    (0.45, 0),
    (1.05, 0),
    (1.14, 0.1),
    (1.12, 0.75),
    (1.15, 0.95),
    (1.5, 1.25),
    (1.5, 1.44),
]
DOWNSIGN = [
    (0, 0.76),
    (0, 0.6),
    (0.4, 0.3),
    (0.5, 0.05),
    (0.65, 0),
    (0.95, 0),
    (1.1, 0.05),
    (1.2, 0.3),
    (1.55, 0.6),
    (1.55, 0.76),
]
for t in MASTER_WORDS:
    if t["text"] in ("SEND", "RETURN", "9-16 AG", "9-16 USB") and 99 < t["y0"] < 104:
        up = t["text"] in ("SEND", "9-16 AG")
        a, b = t["x0"] - 1.76, t["y0"] + (0.22 if up else 0.96)
        L, q = UPSIGN if up else DOWNSIGN, PL["deck"]
        ink(
            "printed_icon",
            "deck",
            a,
            b,
            a + L[-1][0],
            b + L[0][1],
            "BASE",
            what="push button standing up" if up else "push button pressed down",
            outline_uv=[[p2(a + x), p2(b + y)] for x, y in L],
            outline=[[p2(a + x), p2(q.yz(b + y)[0])] for x, y in L],
            color=WHITE,
            module="master_panel",
        )

# rear wall and niche: rect = [x0, z0, x1, z1], x from the left edge as seen from the front, z above the desk
back_ink = lambda kind, x0, z0, x1, z1, src="REAR", **kw: P.print(
    kind,
    [p2(x0), p2(z0 + F), p2(x1), p2(z1 + F)],
    src,
    face="rear",
    color=WHITE,
    wall_y=kw.pop("wall", None) or p2(WALL_Y((z0 + z1) / 2)),
    **kw,
)
for t in J("text-rear"):
    back_ink(
        "printed_text", t["x0"], t["z0"], t["x1"], t["z1"], text=t["text"], size_mm=p2(t["h"]), wall=NICHE_Y if t["yy"] else None
    )
back_ink("printed_text", 315.9, 31.7, 346.7, 34.3, "REAR+EXPR", text="100-240V ~ 47-63Hz", size_mm=2.6, wall=NICHE_Y)
for x0, x1 in ((87.3, 113.6), (14.8, 78.4)):
    back_ink("printed_line", x0, 152.3, x1, 152.9)
RZ = lambda L: [[p2(x), p2(z + F)] for x, z in L]
for L in (
    [(41.88, 108.8), (37.9, 108.8), (37.9, 106.1)],
    [(39.3, 106.1), (36.54, 106.1)],
    [(39.1, 106.0), (40.0, 104.45)],
    [(37.9, 106.0), (38.9, 104.45)],
    [(36.7, 106.0), (37.6, 104.45)],
):
    xs, zs = [x for x, _ in L], [z for _, z in L]
    back_ink(
        "printed_lines",
        min(xs) - 0.25,
        min(zs) - 0.25,
        max(xs) + 0.25,
        max(zs) + 0.25,
        points=RZ(L),
        line_mm=0.5,
        what="chassis ground sign",
    )
back_ink("printed_icon", 104.74, 10.68, 111.74, 16.15, what="CE mark", wall=NICHE_Y)
back_ink("printed_icon", 96.07, 12.6, 101.96, 19.62, what="crossed out waste bin", wall=NICHE_Y)
back_ink("printed_line", 96.5, 10.7, 101.5, 12.2, what="bar under the waste bin", wall=NICHE_Y)
back_ink(
    "printed_icon", 209.26, 13.6, 215.93, 17.03, what="USB trident, round end toward the left as seen from behind", wall=NICHE_Y
)
P.brand([347.1, p2(64.4 + F), 396.3, p2(73.5 + F)], "REAR", "maker's logo", face="rear", wall_y=WALL_Y(69))
P.brand([35.6, p2(22.0 + F), 85.2, p2(30.3 + F)], "REAR", "maker's logo in the niche", face="rear", wall_y=NICHE_Y)
# ---- 15. CAMERAS, VARIANTS, BRIEF, GAPS ----------------------------------------------------------------------------------------------
P.camera_file("REAL", "work/cam-REAL.json", "Real unit from the front right, 1280 px")
P.camera_file("SIDE", "work/cam-SIDE.json", "Right side in perspective, 1280 px")
P.camera_file("REAR", "work/cam-REAR.json", "Rear, almost straight on, 2000 px")
P.flat_file(
    "HYB",
    "work/flat.json",
    "The layout was read on the 2000 px picture of the Base Console and on the straight-on pictures of the single modules; this is another picture.",
)

BAY_U, STRIP_U = [p2(UV5(k)) for k in range(10)], [p2(UVS(i)) for i in range(8)]
K7A, K7B = "K7 with M-101, M-102, M-104 (from the rear)", "K7 with M-108, M-102, M-104 (from the rear)"
P.extra["variants"] = dict(
    note="All builds share the case, both plates, the master panel, the FX panel, the meter, the crossfader and the rear. Only the slots differ, and they are filled with the same pieces. A slot of the bay is 38.1 mm wide and 133.35 mm high, a strip place on the deck 38.1 x 230 mm; K7 adapters and MX-F-102 strips take two places.",
    bay_slot_u=BAY_U,
    bay_slot_v=V5,
    strip_place_u=STRIP_U,
    strip_place_v=VS,
    k7_layout="module origin = slot u + 0.175; v from the slot top: end bar 0 to 10.65, first module 10.8, second 41.28, third 71.76, end bar 122.7 to 133.35",
    hybrid_performance=dict(
        measured=True,
        maker_part="ROD-100125",
        bay={"1-4": "M-501", "5-6": K7A, "7-8": K7B, "9": "blank panel", "10": "blank panel"},
        deck={"1-4": "MX-F-101", "5-6": "MX-F-102", "7-8": "MX-F-102"},
        src="HYB+REAL+KIT_H",
    ),
    base_console=dict(
        bay="slots 1 to 10 open, only the meter panel is fitted: see open_bays",
        deck="places 1 to 8 open, master and FX panel fitted",
        src="BASE+SHOP",
    ),
    producer=dict(
        bay="as the Base Console",
        deck={"1-4": "MX-F-101", "5-6": "MX-F-102", "7-8": "MX-F-102"},
        src="DIM",
        note="no picture of this build was found; the contents come from the maker's documentation",
    ),
    full_tracking=dict(bay={"1-8": "M-501", "9-10": "blank panels"}, deck={"1-8": "MX-F-101"}, src="FT"),
    quad_djplus=dict(
        bay={"1-2": K7A, "3-4": K7A, "5-6": K7A, "7-8": K7A, "9-10": "blank panels"},
        deck={"1-2": "MX-F-102", "3-4": "MX-F-102", "5-6": "MX-F-102", "7-8": "MX-F-102"},
        src="QUAD",
    ),
    expander=dict(
        what="a second unit in the same case, linked by cable: no master section, no FX section, no meter, no crossfader; not measured here",
        bay="ten open slots, blank panel in place of the meter; lamps read IN B, BYPASS and POST FADER",
        deck="eight open strip places, blank panel in place of the FX section, and a panel of its own at the lower right: knobs EX IN 1, EX IN 2, AUX 1 and AUX 2 (send and return), BUS 1 and BUS 2 (send and return) and eleven lens buttons",
        src="EXP+EXPR+EXPL",
    ),
)
P.extra["open_bays"] = dict(
    what="what shows in the Base Console, where the slots are open. The pieces edge_connector, back_board and module_rail are placed in assembly.json and hidden by the modules in this build",
    bay=dict(
        connectors_u=[p2(30.3 + 38.1 * k) for k in range(11)],
        connectors_v=113.0,
        board="green board, white print, one white 2-row header with a grey flat cable at its lower edge for each slot, a bright round bar below it across the whole bay; the maker's logo on the board stays blank",
        rails="a light metal rail with one threaded hole at every slot centre along both long edges of the opening",
    ),
    deck=dict(
        cable_26_way=dict(
            what="grey flat cable from left to right, about 33 mm wide, with eight black 2 x 13 sockets",
            sockets_u=[p2((x - 167.5) / 3.7027) for x in (286, 402, 563, 713, 828, 989, 1137, 1291)],
            v=[p2((1165 - 779.4) / 3.7055), p2((1285 - 779.4) / 3.7055)],
        ),
        cable_14_way=dict(
            what="grey flat cable, about 18 mm wide, with eight black 2 x 7 sockets",
            sockets_u=[p2((x - 167.5) / 3.7027) for x in (288, 428, 553, 710, 850, 981, 1138, 1278)],
            v=[p2((1650 - 779.4) / 3.7055), p2((1720 - 779.4) / 3.7055)],
        ),
        studs_uv=[[p2((x - 167.5) / 3.7027), p2((y - 779.4) / 3.7055)] for x, y in ((318, 1088), (776, 1085), (1236, 1085))],
        nut_uv=[p2((355 - 167.5) / 3.7027), p2((1760 - 779.4) / 3.7055)],
        floor="black sheet of the base tray, about 60 to 90 mm below the deck face",
        note="u and v are where the pieces appear in the straight view; they lie deeper than the plate, so their true place can be some mm further from the middle",
    ),
    src="BASE",
    tol=3,
)
P.extra["lit_state"] = dict(
    what="which lamps glow in the measured view, read on the real photo; every control carries the same as lit / letters_lit / shows in dossier.json and assembly.json",
    lit=LIT["lit"],
    letters_lit=LIT["letters_lit"],
    displays=dict(
        fx1_display="12",
        fx2_display="26",
        bank_display="9",
        note="figures of the maker's renders; the real photo shows other presets",
    ),
    meter=LIT["meter"],
    src="REAL",
)
P.play += [
    "M-501 (slots 1 to 4): GAIN 29 to 60 dB, OUT level, three band EQ (HI, MID with FREQ, LOW), buttons 48V phantom power, HI Z instrument input, PAD, PHASE, NARROW Q, EQ IN; seven level LEDs +18 to -12.",
    "M-101 (slots 5 and 6): GAIN, PHONO (phono or line), MX180 (correction curve), two columns of seven level LEDs. M-108 (slots 7 and 8): GAIN, +30dB, OUT, two columns of LEDs.",
    "M-102: LOW, MID, HI, ON. M-104: GAIN, OUT, DYN, LP/HP, FREQ, RES, ON (filter that follows the level).",
    "Lamps above the slots: USB = channel goes to USB, BYPASS = module bypassed, 1-8 USB POST FADER; lamps on the deck: INSERT on for channel 1 to 8.",
    "Strips MX-F-101 (mono) and MX-F-102 (stereo): ON, SOLO (MOM = only while pressed), PAN or BAL, AUX 1, AUX 2, routing buttons PFL, BUS 1, BUS 2, MASTER, switch X / THRU / Y for the crossfader, 60 mm fader with scale 10 to 0, level LEDs +24 to -21.",
    "Section 9-16: ON and LEVEL for the stereo pairs 9-10 to 15-16 and for the USB return of the master; small buttons send AUX 1, AUX 2, BUS 1, BUS 2 to USB, before or after the return (SEND / RETURN), 9-16 AG or USB, USB RET SOLO.",
    "AUX 1, AUX 2, BUS 1, BUS 2: SEND and RETURN level; BUS INSERT EXT switches the external insert of both buses.",
    "Monitor and headphones: EXT IN level, MIX between PFL and master, LEVEL, MONITOR level, MONO; INS EXTRA puts the extra slot into the master or bus 1 (MSTR / BUS 1), MSTR INS EXT switches the master insert.",
    "MASTER: red 60 mm fader, scale 0 to minus infinity.",
    "Mute controller: BANK encoder picks one of nine banks (display), keys A to D recall a scene (hold three seconds to store), PREVIEW, SOLO RELEASE.",
    "FX 1 and FX 2 (on AUX 1 and AUX 2): SELECT encoder, preset display 1 to 99, SHIFT, PARAM 1 to 3.",
    "Crossfader X to Y between the strips that are switched to X or Y.",
]
P.brief = dict(
    summary="A console with two working faces: a control deck that slopes 9.3 degrees toward the player and a module bay behind it at 60.1 degrees. Dark charcoal case, two acid orange stereo strips, an orange and two light grey module fronts. Measured build: Hybrid Performance.",
    start_from="Do not start from a flat top. 1. Make the case from `body.outline_yz` (side outline) with the pieces base_tray, two cheeks, rear_shell and fold_strip: they are drawn in unit coordinates. "
    "2. Make an empty for each plate from `assembly.json` > `faces` (deck, bay, roof): origin, u axis, v axis, normal. 3. Lay deck_plate and bay_plate in them, then panels and modules, then controls at their `uv` with the height `h_seat` (0 = plate face). "
    "The absolute point `x, y, z` and `axis` in `assembly.json` give the same place without the empties; `axis` already holds the tilt, so do not apply `tilt_deg` once more. "
    "All panels and module fronts lie level with the plate they sit in. The printing in `dossier.json` > `top_panel.panels_and_prints` carries `on` and `uv`: draw it on the plate, not on the plan view. "
    "`tools/assemble_sloped.py` builds the whole unit this way in Blender, with printing, lit lamps and displays, as a scene to start from.",
    new_shapes=[
        "The wedge: side outline with 8 corners (`body.outline_yz`), the same at both ends; cheeks 2 mm, plates 3.8 mm on top.",
        "Joint between the plates: an open gap of 5 mm with the light frame corner behind it (fold_strip).",
        "Roof with 84 vent slots and a narrow slit along each cheek.",
        "Rear niche under the wall: mains block, USB-C and label lie 28 mm in, with round upright edges.",
        "Knob: slim cone with six flutes and a pressed in coloured insert, standing on a bright nut (knob_*, pot_nut).",
        "Brass gain knob with twelve grooves (knob_brass).",
        "Clear lens push button: a clear cylinder with a shallow dome over a pale core; warm white with amber rim when on (lens_button, lens_button_high).",
        "Keyboard key with a cylindrical hollow in the top (key_black, key_white).",
        "Red master cap with three terraces on both sides of a valley (master_cap).",
        "Fader cap with a ridge, a slightly falling roof and a white line over the ridge (fader_cap).",
    ],
)
P.gaps += [
    "Bottom view: no picture of the underside was found. Size, number and place of the feet, their 9.2 mm height (285 published less 275.8 measured), the folds of the base tray and further base screws are estimates. One photo of the underside, or the maker's straight front view (FRONTW, host closed from here), would settle them.",
    "Front view: the only straight front picture is on the maker's own host, which is closed from here (FRONTW in images.json). The plain front wall was read on the angled real photo and the side picture.",
    "Left side: no picture shows the left cheek of the console; it is taken as the mirror image of the right one. The expander picture (EXPL) shows a left cheek of the same case with the same outline.",
    "Upper end of the roof: 274.7 mm above the base plate on the side picture, 276.8 on the maker's rear render. The mean 275.8 is used (+- 1.1). On the rear overlay the top edge therefore lies about 4 px (1 mm) low. A straight side view would settle it.",
    "Place of the bay plate down its own slope: the real photo and the side render differ by 1.3 mm; the real photo was followed. The gap between the two plates (5.1 mm) carries the same doubt.",
    "Depth of the rear niche: 28 mm (25 to 31 possible) from the parallax between wall and niche on the rear render; no picture looks into it from below.",
    "Depths behind the plates (rails, connectors, back board, lens cores, fader stems) are estimates: they are hidden, or seen from straight above only.",
    "Piece back_board, foot and encoder_ring: width and depth are estimates, because the pictures show them only in part. A photo of an open Base Console from an angle and a close photo of the FX section would settle them.",
    "Colour of the M-101: the maker's render shows it orange, the maker's product photos and the real console show it black. Black is used.",
    "M-108: the loose module on the studio photos has its LED columns 2.4 mm further left and carries REV 1; the pictures of the console show them at x 58.05 and 65.03 on the panel. The console was followed.",
    "Lettering of the 100 series modules differs between the renders and the studio photos (older and newer print); the print now sold was used where the real console shows it.",
    "Knob inserts are pushed in at no fixed angle to the flutes; the model puts a flute under the line. All knobs are drawn at the middle of their range, not at the angles of a picture.",
    "Contacts inside the 25-way D-sub sockets cannot be seen on any picture (black inside); number and pitch are the standard ones, not measured.",
    "Ground post, 3.5 mm sockets and rear screws: their height out of the wall comes from shadows and usual parts, not from a side view of the rear. The side picture hides them.",
    "Number of ribs on the encoder caps cannot be counted on the pictures (estimate 40).",
    "Travel of keys, buttons, SHIFT and the push function of the encoders are not stated by the maker.",
    "Producer build: contents known from the documentation, no picture found.",
    "Maker's manual pages could be read as text only (documentation.rodec.com): no drawing with sizes, no parts list and no exploded view was found, and no shop sells single caps or knobs of this unit.",
]
P.write(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
