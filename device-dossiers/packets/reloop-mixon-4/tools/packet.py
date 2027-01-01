"""Reloop Mixon 4 packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)

Frame: x from the left edge, y from the rear edge of the case, z above the desk. Places and plan sizes were read off the maker's own
straight-on view in the manual (M5, laid to the published width) and off the straight-on picture (TOP); the two agree to 0.16 mm.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-mixon-4"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, QS = "manual/236534_Reloop_IM.pdf", "manual/Reloop-Reloop_MIXON4_Quickstart_Guide.pdf"
OLD = "manual/reloop-mixon-4.pdf"

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source("M5", OLD, page=5, title="First manual p.5: straight-on front, top and rear views, shaded line art", tag="drw", tol=0.3)
P.source("M3", OLD, page=3, title="First manual p.3: straight-on views with the connections", tag="drw", tol=0.3)
P.source("IM5", MAN, page=5, title="Manual V4 p.5: front, top and rear with numbers 1 to 46")
P.source("IM6", MAN, page=6, title="Manual V4 p.6: what every control does")
P.source("QS3", QS, page=3, title="Quick start guide p.3: overview drawing", tag="drw", tol=0.6)
P.source(
    "SPEC", url="https://www.reloop.com/reloop-mixon-4", title="Maker page: size, weight, pads, jog, docking station", kind="page"
)
P.source("TOP", "236534_Reloop_TP.jpg", title="Maker picture, straight from above, 2953 px", tag="photo", tol=0.4)
P.source("FRONT", "236534_Reloop_FR.jpg", title="Maker picture, whole front, 2953 px", tag="photo", tol=0.4)
P.source("REAR", "236534_Reloop_BA.jpg", title="Maker picture, whole rear, 2953 px", tag="photo", tol=0.4)
P.source("ANGLE", "236534_Reloop_AB2.jpg", title="Maker picture, left front corner, 2953 px", tag="photo", tol=0.5)
P.source(
    "ANGLE3", "236534_Reloop_AB3.jpg", title="Maker picture, right front corner with a laptop behind it", tag="photo", tol=0.5
)
P.source("HIGH", "236534_Reloop_AB9.jpg", title="Maker picture, high front view", tag="photo", tol=0.5)
P.source("REAR2", "reloop_general_4.jpg", title="Maker page, rear with the second logo print")
P.source("DJOG", "reloop_detail_jog.jpg", title="Maker close-up, jog from above")
P.source("DPADS", "reloop_detail_pads.jpg", title="Maker close-up, pads and mode keys")
P.source("DFX", "reloop_detail_fx.jpg", title="Maker close-up, filter knobs, M1, LOAD and CUE keys")
P.source("DLOOP", "reloop_detail_slip_loop.jpg", title="Maker close-up, side keys and loop section")
P.source("SERATO", "top-down-flat-xl.jpg", title="Serato hardware page, straight from above, 1800 px")
P.source("B1", "Totale_3.jpg", title="Review photo of a real unit, high front view")
P.source("B2", "4_Mixing_Section-2048x1239.jpg", title="Review photo, mixer: knobs and LEDs")
P.source("B3", "Mixing_Section_2-2048x1239.jpg", title="Review photo, faders, switches and browse knob, unlit")
P.source("B4", "Deck_2-2048x1239.jpg", title="Review photo, right deck")
P.source("B5", "FX_Section-2048x1239.jpg", title="Review photo, effect section, dock end and pitch fader")
P.source("B6", "Loop_Section-2048x1239.jpg", title="Review photo, side keys and loop knob")
P.source("B7", "Performance_Pads-2048x1239.jpg", title="Review photo, pads and mode keys, unlit")
P.source("B8", "Anschluesse_1-2048x1239.jpg", title="Review photo, rear, right half")
P.source("B9", "Anschluesse_2-2048x1239.jpg", title="Review photo, rear, left half")
P.source("COVER", "thomann_11481439.jpg", title="Real unit under a dust cover, straight front, 3000 px")
P.source("COVER2", "thomann_11481444.jpg", title="Real unit under a dust cover, at an angle, 3000 px")
P.source("USED", "7173ac4a-c35b-4e91-b418-e3e9f0160ef2.jpg", title="Used unit in its box, rear")
P.source("LABEL", "d8fad770-2a60-4c0a-b8fd-541ec5d73d2a.jpg", title="Used unit, rating label")
REV = "https://www.bonedo.de/artikel/reloop-mixon-4-test/"
P.source("BONEDO", url=REV, title="Review (February 2017): size and weight", kind="page")

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(657, "SPEC"), drw(374.8, "M5", "case without the parts that stick out", 0.8)
H, FOOT = drw(47.8, "M5", "front view, desk to top face", 0.4), drw(2.65, "M5", "front view, foot", 0.3)
WF, DF, HF = float(W), float(D), float(H)
R_ = lambda x: round(WF - x, 2)  # the right deck is the mirror image in place, not in order
P.identity = dict(
    brand="Reloop",
    model="Mixon 4",
    maker="Global Distribution GmbH, Muenster (made in Taiwan)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2016, "BONEDO", "first tests in November and December 2016, on sale early 2017"),
    status="discontinued",
    naming='The top reads "MIXON 4 HIGH PERFORMANCE HYBRID CONTROLLER": that is the slogan of the same unit, there is no second model. Order number 236534.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.2, "TOP", "small bevel on the upright edges", 0.4),
    published=dict(
        width_mm=W, depth_mm=pub(376, "SPEC"), height_mm=pub(45, "SPEC", "body without feet"), weight_kg=pub(5.3, "SPEC")
    ),
    measured=dict(
        body_height_without_feet_mm=drw(45.15, "M5", "front view", 0.3),
        dock_width_mm=pub(320, "SPEC"),
        dock_depth_mm=pub(9, "SPEC"),
    ),
    feet=dict(
        count=4,
        dia_mm=30,
        centres_mm=[[101.4, 50], [555.5, 50], [101.4, 325], [555.5, 325]],
        note="two feet seen in the front view at x 101.4 and 555.5; how many stand behind them and their y are estimates, no picture of the underside was found",
    ),
    engine=dict(
        body_color="#1c1c1e",
        face_color="#232325",
        top_color="#1a1a1c",
        legend_color="#e9e9ea",
        legend_dim_color="#a6a6a8",
        top_roughness=0.55,
        top_metalness=0.2,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="sheet metal, painted",
        finish="matt black, very fine grain, white print",
        color="#1a1a1c",
        src="B1",
    ),
    dict(
        part="case",
        material="metal and plastic (maker: metal panel construction)",
        finish="matt black, smooth",
        color="#1c1c1e",
        src="FRONT",
    ),
    dict(part="jog plate", material="aluminium", finish="spun, bright fan highlights", color="#b9bbbd", src="DJOG"),
    dict(
        part="keys",
        material="translucent plastic with a printed black top",
        finish="satin; milky blue-grey when unlit",
        color="#8b929c",
        src="B5",
    ),
]
P.specs = dict(
    power="external power supply 12 V DC, 3 A (label: 36 W)",
    weight_kg=5.3,
    pads="16 RGB pads, 30 x 30 mm, velocity sensitive",
    jog="155 mm, aluminium plate, touch, lit ring",
    audio="4-channel mixer, balanced XLR master out",
    software="Serato DJ, djay Pro (Mac, PC, iOS, Android)",
)
P.io = [
    dict(panel="rear", what="MASTER OUT 1, XLR male, pair (R, L)", count=2),
    dict(panel="rear", what="MASTER OUT 2, RCA pair (R, L)", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS jack, pair (R, L)", count=2),
    dict(panel="rear", what="iOS, mini-DIN socket", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="PSU 12 V / 3 A, DC barrel socket", count=1),
    dict(panel="front", what="HEADPHONES 3.5 mm", count=1),
    dict(panel="front", what="HEADPHONES 6.35 mm", count=1),
    dict(panel="front", what="MIC INPUT 6.35 mm jack with VOL knob", count=1),
]
P.check("depth of the case at the scale of the published width", 374.8, 376, "SPEC", 0.6)
P.check("height of the body without feet", 45.15, 45, "SPEC", 1.0)
P.check("jog wheel diameter", 154.6, 155, "SPEC", 0.5)
P.check("pad width at the top edge", 30.08, 30, "SPEC", 0.7)
P.check("inner width of the tablet dock", 318.0, 320, "SPEC", 1.0)

# ---- 3. heights above the top face, read on the solved pictures (see work/ in the raw folder) ------------------------------
HK = dict(fx=18.0, small=20.4, filt=18.0, browse=9.0)

# ---- 4. chassis pieces -----------------------------------------------------------------------------------------------------
L = [[24.1, 2.65], [0.0, 20.7], [0.6, 42.5], [5.67, 47.8]]
UND = [
    [426.0, 2.65],
    [419.1, 5.56],
    [237.9, 5.56],
    [231.0, 2.65],
]  # read on the maker front and rear pictures (both agree and are symmetric); the drawing shows it 13 to 18 mm elsewhere
OUT = [[x, z] for x, z in L] + [[WF - x, z] for x, z in reversed(L)] + UND
PLX, PLR, PLF = (
    photo(7.3, "TOP", "from the case edge to the plate, left and right", 0.4),
    photo(3.0, "TOP", "from the rear edge to the plate", 0.4),
    photo(3.0, "TOP", "from the front edge to the plate", 0.4),
)
PW, PD = W - PLX * 2, D - PLR - PLF
P.part(
    "case_shell",
    "Case shell: front, rear and end walls",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        pocket_w=WF - 2 * 6.8,
        pocket_d=DF - 2 * 2.6,
        pocket_depth=est(1.6, "as deep as the plate is thick", 0.7),
        end_slope_run=drw(24.1, "M5", "front view"),
        end_slope_rise=drw(18.05, "M5", "front view"),
        top_chamfer=drw(5.3, "M5", "front view, 45 degrees"),
        underside_recess_h=drw(2.9, "M5", "front view, middle third"),
        rim_w=photo(2.6, "TOP", "front and rear strip", 0.3),
        rim_side_w=photo(1.6, "TOP", "side strip beside the plate", 0.3),
    ),
    profile=dict(
        kind="outline_xz",
        what="front elevation, heights from the desk, pulled along the depth",
        pts=OUT,
        c="drw",
        src="M5",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="metal and plastic",
    colour="#1c1c1e",
    finish="matt black, smooth",
    detail=[
        "Both lower ends are cut away: from the flat underside at 24.1 mm in to the widest line 20.7 mm above the desk.",
        "The upper long edges at the ends are bevelled 45 degrees, 5.3 mm.",
        "Front and rear walls carry a flat field that lies a little deeper and follows the outline; a fine line shows its edge.",
        "The underside is 2.9 mm higher in the middle third.",
    ],
    refs=[
        ("M5", "front view"),
        ("FRONT", "front wall"),
        ("REAR", "rear wall"),
        ("COVER", "real unit, straight front"),
        ("ANGLE", "left end"),
    ],
    build=[
        "Extrude the front outline along the depth.",
        "Bevel the upright corners 1.2 mm.",
        "Cut the pocket for the top plate.",
        "Press the wall field 0.4 mm in, front and rear.",
    ],
    unknown=["joints of the case under the desk side", "depth of the wall field"],
)
P.part(
    "top_plate",
    "Top plate, sheet metal",
    "plate",
    dict(w=PW, d=PD, h=est(1.5, "sheet steel or aluminium of this size", 0.5)),
    dims=dict(gap_w=photo(0.4, "TOP", "dark gap between the rim and the plate", 0.2)),
    look=dict(type="plate"),
    material="sheet metal, painted",
    colour="#1a1a1c",
    finish="matt black, fine grain, white print",
    refs=[("TOP", "outline, openings and print"), ("M5", "outline"), ("B1", "finish")],
    build=["Flat plate let into the case.", "Cut one opening for every control.", "24 countersunk screws hold it."],
    unknown=["true thickness"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(30.05, "M5", "front view", 0.4), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    profile=dict(kind="revolve", rz=[[14.4, 0], [15.0, 0.6], [15.0, 2.65]], base="desk", c="drw", src="M5", tol=0.4),
    refs=[("M5", "front view, two feet"), ("M3", "front view, two feet")],
    build=["Low cylinder with a small bevel."],
    unknown=["round or square seen from below", "how many"],
)
torx = [
    [
        round((1.3 if i % 2 == 0 else 0.92) * math.cos(math.radians(30 * i)), 3),
        round((1.3 if i % 2 == 0 else 0.92) * math.sin(math.radians(30 * i)), 3),
    ]
    for i in range(12)
]
P.part(
    "top_screw",
    "Countersunk screw with a six-lobe recess",
    "screw",
    dict(dia=photo(6.0, "TOP", "head", 0.2), h=est(1.6, "countersunk head of a 3 mm screw", 0.4)),
    dims=dict(
        recess_dia=photo(2.6, "TOP", "over the lobes", 0.2), opening_dia=photo(6.3, "TOP", "dark ring round the head", 0.2)
    ),
    look=dict(type="screw"),
    profile=dict(
        what="flat head level with the plate, six-lobe recess",
        c="photo",
        src="TOP",
        tol=0.3,
        solids=[dict(rz=[[1.5, 0], [3.0, 1.35], [3.0, 1.6]]), dict(xy=torx, h=2, at=[0, 0, 0.6], cut=True)],
    ),
    material="steel",
    colour="#19191b",
    finish="black, satin",
    refs=[("TOP", "24 heads from above"), ("B3", "two heads close up"), ("B5", "three heads close up")],
    build=["Countersunk head level with the plate.", "Six-lobe recess 2.6 mm wide."],
)
DX0, DX1, DY0, DY1 = 165.1, 491.9, 13.2, 30.8
P.part(
    "dock",
    "Tablet dock: rubber-lined trough",
    "panel",
    dict(
        w=photo(DX1 - DX0, "TOP", "outer edge", 0.4),
        d=photo(DY1 - DY0, "TOP", "outer edge", 0.4),
        h=est(11.5, "trough and lip", 4),
    ),
    dims=dict(
        opening_w=round(DX1 - DX0 - 1.0, 2),
        opening_d=round(DY1 - DY0 - 1.0, 2),
        slot_w=pub(320, "SPEC"),
        slot_d=pub(9, "SPEC"),
        lip_h=est(0.8, "lip stands a little above the plate on the review photo", 0.4),
        slot_depth=est(9.5, "a tablet leans in it up to its frame; no picture shows the floor", 4),
        corner_r=photo(4.7, "TOP", "outer corners", 0.4),
    ),
    profile=dict(
        what="rounded frame with a long trough; heights from the underside of the trough",
        c="photo",
        src="TOP",
        tol=0.5,
        solids=[
            dict(inset=[[1.0, 0], [1.0, 10.7], [0, 10.7], [0, 11.1], [0.5, 11.5]], w=DX1 - DX0, d=DY1 - DY0, r=4.7),
            dict(inset=[[0.6, 0], [0, 9.0], [0, 10.4], [-0.9, 12]], w=318.6, d=9.6, r=1.0, at=[0, 0.0, 1.6], cut=True),
        ],
    ),
    look=dict(type="panel"),
    material="rubber (est)",
    colour="#141416",
    finish="soft matt, a little glossier than the plate",
    refs=[("TOP", "from above"), ("B5", "right end close up"), ("REAR", "rear lip"), ("M5", "plan")],
    build=["Rounded frame, 0.8 mm proud of the plate.", "Trough with leaning walls."],
    unknown=["depth of the trough"],
)

# ---- 5. knobs --------------------------------------------------------------------------------------------------------------
ROT = dict(kind="rotate", axis="z", range_deg=drw(300, "M5", "first and last dot", 4))


def knob(id, name, dia, rz, flutes, flute_r, pointer, refs, h, kind="knob", **kw):
    """fluted cap on a wide smooth skirt; the pointer lies on the top edge and runs down the side"""
    c = pointer or "#101012"
    r_top, zt = rz[-1][0], rz[-1][1]
    body = [p for p in rz]
    lo, hi = kw.pop("flute_z")
    rm = kw.pop("flute_at")
    sol = [dict(rz=body), dict(cyl=[6.0, 2.0], at=[0, 0, -1.0], colour="#060607")]
    sol += [
        dict(
            cyl=[flute_r * 2, zt - lo + 2],
            at=[
                round((rm + flute_r * 0.62) * math.sin(2 * math.pi * (i + 0.5) / flutes), 3),
                round(-(rm + flute_r * 0.62) * math.cos(2 * math.pi * (i + 0.5) / flutes), 3),
                lo,
            ],
            cut=True,
        )
        for i in range(flutes)
    ]
    pl = kw.pop("pointer_len")
    if pointer:
        sol += [dict(box=[kw.get("pw", 1.0), pl, 0.12], at=[0, -(r_top - pl / 2), zt - 0.02], colour=pointer)]
        if kw.pop("down_side", False):
            m = [q for q in rz if q[1] > lo]
            sol += [
                dict(
                    side=[
                        [-(m[0][0] + 0.12), m[0][1]],
                        [-(m[-1][0] + 0.12), zt],
                        [-(m[-1][0] - 0.6), zt],
                        [-(m[0][0] - 0.6), m[0][1]],
                    ],
                    w=kw.get("pw", 1.0),
                    colour=pointer,
                )
            ]
    kw.pop("pw", None)
    kw.pop("down_side", None)
    P.part(
        id,
        name,
        kind,
        dict(dia=dia, h=h, skirt_dia=dia),
        look=dict(
            type=kind,
            style=("knob_pointer fluted" if kind == "knob" else "encoder_large fluted") + ("" if pointer else " no_pointer"),
            cap_color="#17171a",
            body_color="#0f0f11",
            pointer_color=pointer,
            ribs=flutes,
        ),
        profile=dict(
            what="skirt, fluted body, flat top; heights from the top face", c="photo", src="FRONT", tol=0.5, solids=sol, rz=rz
        ),
        material="plastic, soft touch (est)",
        colour="#121214",
        refs=refs,
        unknown=["shaft"],
        **kw,
    )


hf, hs, hl = HK["fx"], HK["small"], HK["filt"]
FXRZ = [[8.7, 0.6], [9.3, 1.2], [9.3, 2.9], [8.05, 5.2], [7.85, 5.6], [7.65, hf - 0.6], [7.3, hf]]
SMRZ = [[6.8, 0.6], [7.25, 1.2], [7.25, 2.8], [6.2, 4.9], [6.0, 5.4], [5.3, hs - 0.6], [4.9, hs]]
FLRZ = [[8.6, 0.6], [9.2, 1.2], [9.2, 2.9], [8.05, 5.2], [7.85, 5.6], [7.65, hl - 0.6], [7.3, hl]]
knob(
    "knob_fx",
    "Effect knob (1 to 3), blue pointer",
    drw(19.0, "M5", "outer edge", 0.3),
    FXRZ,
    18,
    0.7,
    "#49a7e8",
    [("M5", "plan"), ("B5", "close up"), ("FRONT", "side")],
    photo(hf, "FRONT", "solved picture", 0.5),
    flute_z=(5.6, hf),
    flute_at=7.85,
    pointer_len=3.2,
    pw=1.2,
    down_side=True,
    motion=ROT,
    finish="matt grainy top, satin fluted side",
    detail=[
        "18 fine flutes (counted on the review photo, about); they end on the skirt.",
        "The blue line runs from the rim of the top down the side to the skirt (seen on the maker rear picture and the review photo of the sockets).",
        "A dark gap of about 0.6 mm stays under the skirt.",
    ],
    build=["Revolve the outline.", "Cut the flutes.", "Lay the pointer into the top and down the side."],
)
knob(
    "knob_beats",
    "Beats / parameter encoder",
    drw(19.0, "M5", "outer edge", 0.3),
    FXRZ,
    18,
    0.7,
    None,
    [("M5", "plan, 16 dots all round"), ("B5", "close up")],
    photo(hf, "FRONT", "solved picture", 0.5),
    kind="encoder",
    flute_z=(5.6, hf),
    flute_at=7.85,
    pointer_len=3.2,
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    finish="matt grainy top, satin fluted side",
    detail=["The same cap as the effect knobs with a small notch in place of the pointer."],
    build=["As knob_fx without the pointer."],
)
knob(
    "knob_loop",
    "Loop encoder",
    drw(18.5, "M5", "outer edge", 0.4),
    FXRZ,
    18,
    0.7,
    None,
    [("M5", "plan"), ("B6", "close up"), ("DLOOP", "from above")],
    photo(hf, "FRONT", "solved picture", 0.5),
    kind="encoder",
    flute_z=(5.6, hf),
    flute_at=7.85,
    pointer_len=3.2,
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    finish="matt grainy top, satin fluted side",
    detail=["The same cap as BEATS / PARAM."],
    build=["As knob_fx without the pointer."],
)
knob(
    "knob_small",
    "Mixer knob (gain, EQ, master section), white pointer",
    drw(15.0, "M5", "outer edge", 0.3),
    SMRZ,
    12,
    0.7,
    "#e4e4e4",
    [("M5", "plan"), ("B2", "close up"), ("REAR", "pointer side of 20 knobs"), ("FRONT", "side")],
    photo(hs, "REAR", "solved picture", 0.5),
    flute_z=(5.6, hs),
    flute_at=5.75,
    pointer_len=4.0,
    pw=0.9,
    down_side=True,
    motion=ROT,
    finish="matt top, satin fluted side",
    detail=["The white line runs over the top and all the way down the side to the skirt."],
    build=["Revolve the outline.", "Cut the flutes.", "Pointer over top and side."],
)
knob(
    "knob_sampler",
    "SAMPLER knob, blue pointer",
    drw(15.0, "M5", "outer edge", 0.3),
    SMRZ,
    12,
    0.7,
    "#49a7e8",
    [("M5", "plan"), ("B2", "close up"), ("TOP", "colour")],
    photo(hs, "REAR", "solved picture", 0.5),
    flute_z=(5.6, hs),
    flute_at=5.75,
    pointer_len=4.0,
    pw=0.9,
    down_side=True,
    motion=ROT,
    finish="as the mixer knob",
    build=["As knob_small with a blue line."],
)
knob(
    "knob_filter",
    "FILTER / FX knob, blue pointer",
    drw(18.83, "M5", "outer edge", 0.3),
    FLRZ,
    18,
    0.7,
    "#49a7e8",
    [("M5", "plan"), ("DFX", "from above"), ("ANGLE", "side"), ("B3", "close up")],
    photo(hl, "FRONT", "solved picture", 0.5),
    flute_z=(5.6, hl),
    flute_at=7.85,
    pointer_len=4.0,
    pw=1.2,
    down_side=True,
    motion=ROT,
    finish="matt grainy top, satin fluted side",
    build=["As knob_fx, longer pointer."],
)
hb = HK["browse"]
BRD = 23.6
P.part(
    "browse_knob",
    "Browse encoder",
    "encoder",
    dict(
        dia=photo(BRD, "FRONT", "solved picture", 0.6),
        h=photo(hb, "FRONT", "solved picture", 0.5),
        ring_dia=drw(28.7, "M5", "dark recess round the knob", 0.4),
    ),
    dims=dict(
        opening_dia=drw(28.7, "M5", "dark recess", 0.4), top_dish_dia=photo(21.6, "TOP", "bright edge of the spun top", 0.6)
    ),
    look=dict(type="encoder", style="encoder_large smooth metal_top", cap_color="#1b1b1e", body_color="#0c0c0e"),
    profile=dict(
        what="plain cylinder with a shallow turned dish on top",
        c="photo",
        src="FRONT",
        tol=0.6,
        solids=[
            dict(rz=[[BRD / 2, -1.2], [BRD / 2, hb - 0.8], [BRD / 2 - 0.8, hb], [10.8, hb], [0.2, hb - 0.7]]),
            dict(rz=[[14.35, -1.6], [14.35, -1.2], [0.2, -1.2]], colour="#08080a"),
        ],
        rz=[[BRD / 2, 0], [BRD / 2, hb - 0.8], [BRD / 2 - 0.8, hb]],
    ),
    material="plastic",
    colour="#121214",
    finish="gloss side, spun top with fan highlights",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    refs=[("M5", "plan"), ("B3", "close up"), ("TOP", "spun top"), ("FRONT", "side")],
    build=["Cylinder in a round recess.", "Shallow turned dish on top."],
    unknown=["depth of the recess"],
)

# ---- 6. keys ---------------------------------------------------------------------------------------------------------------
AMBER, BLUE, WHITE_L, YELLOW, GREEN = "#ff9a2e", "#4a78ff", "#fff4ee", "#ffe24a", "#5fe070"
OFFK = "#7f8791"
# printed tops matched between the straight picture and the solved left front picture (work/th.py), checked on the solved front picture
KEYH = dict(side=1.6, param=1.7, mode=1.9, load=1.3, big=1.8, sync=1.6, fx=1.4, pfl=1.2, back=1.0, shift=1.8, loop=1.6, deck=1.7)


def key(id, name, w, d, h, light, refs, lean=0.5, r=0.8, frame=1.0, src="M5", foot=-1.5, **kw):
    """w, d = upper edge of the key as drawn; the body is 1 mm larger at its foot (TOP); the black print leaves a lit frame"""
    bw, bd = round(w + 1.0, 2), round(d + 1.0, 2)
    P.part(
        id,
        name,
        "button",
        dict(
            w=drw(bw, "M5+TOP", "foot of the key", 0.3),
            d=drw(bd, "M5+TOP", "foot of the key", 0.3),
            h=h,
            corner_r=est(r, "read by eye on the close-ups", 0.3),
        ),
        dims=dict(
            opening_w=round(bw + 0.5, 2),
            opening_d=round(bd + 0.5, 2),
            top_w=drw(w, "M5", "upper edge", 0.25),
            top_d=drw(d, "M5", "upper edge", 0.25),
            print_w=photo(round(w - 2 * frame, 2), "TOP", "black field", 0.3),
            print_d=photo(round(d - 2 * frame, 2), "TOP", "black field", 0.3),
        ),
        look=dict(
            type="button", style="framed", light=light, cap_color="#070708", hole=dict(w=round(bw + 0.5, 2), d=round(bd + 0.5, 2))
        ),
        profile=dict(
            what="rounded block that leans in a little, black print on top",
            c="photo",
            src="ANGLE",
            tol=0.4,
            solids=[
                dict(inset=[[0, foot], [0, 0.3], [lean, float(h) - 0.05]], w=bw, d=bd, r=r, colour=light, glow=0.35),
                dict(box=[w - 2 * frame, d - 2 * frame, 0.05], r=0.2, at=[0, 0, float(h) - 0.05], colour="#070708"),
            ],
        ),
        material="translucent plastic with a printed black top",
        colour=light,
        finish="satin body, smooth black print",
        light=dict(colour=light, where="body and lettering; the black field stays dark"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
        detail=[f"Unlit the body is milky blue-grey (about {OFFK}) and the lettering dark grey."] + kw.pop("detail", []),
        refs=refs,
        build=[
            "Rounded block with leaning sides.",
            "Black print on top, lit frame round it.",
            "Lettering lights through the print.",
        ],
        **kw,
    )


kh = lambda k, how="solved picture": photo(KEYH[k], "ANGLE", how, 0.4)
key(
    "key_side",
    "Side key (SLIP, LOCK, key SYNC)",
    15.02,
    11.10,
    kh("side"),
    AMBER,
    [("M5", "plan"), ("TOP", "body and print"), ("DLOOP", "from above"), ("B6", "unlit"), ("ANGLE", "side")],
)
key(
    "key_param",
    "PARAM - and PARAM + key",
    14.95,
    11.10,
    kh("param"),
    AMBER,
    [("M5", "plan"), ("TOP", "body and print"), ("B6", "unlit"), ("ANGLE", "side")],
)
key(
    "key_shift",
    "SHIFT key",
    15.02,
    11.10,
    kh("shift"),
    WHITE_L,
    [("M5", "plan"), ("TOP", "body and print"), ("B4", "unlit"), ("ANGLE", "side")],
    foot=-3.0,
    detail=["It stands in a shallow sunk field, so its white side shows about 3.5 mm high."],
)
P.part(
    "shift_well",
    "Sunk field round the SHIFT key",
    "panel",
    dict(
        w=photo(19.5, "TOP", "outer edge", 0.4), d=photo(15.9, "TOP", "outer edge", 0.4), h=est(2.7, "floor under the plate", 0.8)
    ),
    dims=dict(
        opening_w=19.5,
        opening_d=15.9,
        sunk=photo(1.7, "ANGLE", "foot of the key against the plate on the solved picture", 0.6),
        corner_r=est(0.8, "read by eye", 0.4),
    ),
    look=dict(type="panel"),
    profile=dict(
        what="flat floor under a rectangular opening of the plate",
        c="photo",
        src="ANGLE",
        tol=0.6,
        solids=[dict(box=[19.5, 15.9, 1.0], colour="#141416")],
    ),
    material="plastic",
    colour="#141416",
    finish="matt",
    refs=[("TOP", "edge of the field"), ("ANGLE", "foot of the key and the dark field"), ("B4", "real unit")],
    build=["Opening in the plate, floor 1.7 mm lower.", "The key stands in it."],
    unknown=["true depth"],
)
key(
    "key_autoloop",
    "AUTO LOOP key",
    30.23,
    9.14,
    kh("loop"),
    AMBER,
    [("M5", "plan"), ("TOP", "body and print"), ("DLOOP", "from above"), ("B6", "unlit")],
)
key(
    "key_sync",
    "SYNC key",
    36.93,
    13.6,
    kh("sync"),
    YELLOW,
    [("M5", "plan"), ("TOP", "body and print"), ("ANGLE", "side"), ("B1", "unlit")],
)
key(
    "key_cue",
    "CUE key",
    37.04,
    29.68,
    kh("big"),
    AMBER,
    [("M5", "plan"), ("TOP", "body and print"), ("ANGLE", "side"), ("B1", "unlit")],
)
key(
    "key_play",
    "PLAY / PAUSE key",
    37.04,
    29.68,
    kh("big"),
    GREEN,
    [("M5", "plan"), ("TOP", "body and print"), ("ANGLE", "side"), ("B1", "unlit")],
)
key(
    "key_fx",
    "Effect key (ON, TAP)",
    30.19,
    9.15,
    kh("fx"),
    BLUE,
    [("M5", "plan"), ("TOP", "body and print"), ("B5", "half lit, close up")],
)
key(
    "key_mode",
    "Pad mode key",
    29.46,
    8.49,
    kh("mode"),
    AMBER,
    [("M5", "plan"), ("DPADS", "from above"), ("B7", "unlit"), ("ANGLE", "side")],
    r=1.6,
    frame=1.35,
)
key("key_load", "LOAD key", 36.03, 6.51, kh("load"), WHITE_L, [("M5", "plan"), ("DFX", "from above"), ("B3", "unlit")])
key("key_pfl", "CUE key (headphones)", 25.24, 9.6, kh("pfl"), AMBER, [("M5", "plan"), ("DFX", "from above"), ("B3", "unlit")])
key("key_back", "Back key", 12.53, 7.03, kh("back"), WHITE_L, [("M5", "plan"), ("TOP", "body and print"), ("B3", "unlit")])
hp = photo(2.3, "FRONT", "solved picture", 0.4)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=drw(31.0, "M5+TOP", "foot of the pad", 0.3),
        d=drw(31.0, "M5+TOP", "foot of the pad", 0.3),
        h=hp,
        corner_r=photo(2.0, "TOP", "corners", 0.4),
    ),
    dims=dict(opening_w=31.6, opening_d=31.6, top_w=pub(30, "SPEC"), top_d=pub(30, "SPEC")),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#d9d6cf", cap_color="#d9d6cf"),
    profile=dict(
        what="rounded block with soft upper edges",
        c="photo",
        src="ANGLE",
        tol=0.4,
        solids=[dict(inset=[[0, -1.5], [0, float(hp) - 1.2], [0.25, float(hp) - 0.5], [0.9, float(hp)]], w=31, d=31, r=2.0)],
    ),
    material="translucent silicone rubber",
    colour="#d9d6cf",
    finish="soft matt, milky white when unlit",
    light=dict(colour="RGB, any colour", where="whole pad"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "rubber pad on a pressure sensor", 0.4)),
    detail=[
        "No lettering on the pad.",
        "Maker pictures light them blue, cyan, green, yellow on the left and orange, red, magenta, purple on the right.",
    ],
    refs=[("M5", "plan"), ("DPADS", "from above"), ("B7", "unlit"), ("ANGLE", "side")],
    build=["Rounded block with a soft upper edge.", "Glow from inside, a little darker toward the rim."],
)
DK = [
    [207, 226.5],
    [209.9, 229.5],
    [209.9, 243.8],
    [199, 255.2],
    [184, 255.2],
    [181, 252],
    [181.5, 249.5],
    [190, 243.6],
    [197, 237],
    [203.5, 228.3],
]
DCX, DCY = 195.4, 240.8
hd = photo(KEYH["deck"], "ANGLE", "solved picture", 0.4)


def inner(pts, t):
    """the outline moved in by t mm on every side"""
    n, area = len(pts), sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    s, out = (1 if area > 0 else -1), []
    for i in range(n):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        u, v = (math.dist(a, b), math.dist(b, c))
        n1, n2 = (-(b[1] - a[1]) / u * s, (b[0] - a[0]) / u * s), (-(c[1] - b[1]) / v * s, (c[0] - b[0]) / v * s)
        k = max(1 + n1[0] * n2[0] + n1[1] * n2[1], 0.5)
        out.append([round(b[0] + t * (n1[0] + n2[0]) / k, 2), round(b[1] + t * (n1[1] + n2[1]) / k, 2)])
    return out


def deck_key(id, name, q):
    """q = 1 deck 3 (left), -1 deck 4 (right, mirror image)"""
    o = [[round(q * (x - DCX), 2), round(y - DCY, 2)] for x, y in DK]
    g = lambda s, t: [[round(x * s, 2), round(y * t, 2)] for x, y in o]
    P.part(
        id,
        name,
        "button",
        dict(w=drw(28.9, "M5", "outline", 0.4), d=drw(28.7, "M5", "outline", 0.4), h=hd),
        dims=dict(
            opening_w=est(
                6,
                "the opening follows the outline; only a small box inside it is given here so that no hole shows beside the arc",
                1,
            ),
            opening_d=est(6, "as above", 1),
        ),
        look=dict(type="button", style="framed", light=AMBER, cap_color="#070708"),
        profile=dict(
            what="outline that follows the jog on one side",
            c="drw",
            src="M5",
            tol=0.4,
            solids=[
                dict(xy=g(1.0, 1.0), h=float(hd) - 0.05, colour=AMBER, glow=0.35),
                dict(xy=inner(o, 1.3), h=0.05, at=[0, 0, float(hd) - 0.05], colour="#070708"),
            ],
        ),
        material="translucent plastic with a printed black top",
        colour=AMBER,
        finish="satin body, smooth black print",
        light=dict(colour=AMBER, where="body and figure"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
        detail=["Its inner side is an arc round the jog wheel."],
        refs=[("M5", "outline"), ("TOP", "colour"), ("B3", "unlit"), ("ANGLE", "side")],
        build=["Extrude the outline.", "Black print on top with a lit frame."],
    )


deck_key("key_deck3", "Deck switch key 3", 1)
deck_key("key_deck4", "Deck switch key 4", -1)
hm = photo(1.6, "ANGLE", "solved picture", 0.5)
P.part(
    "key_m",
    "Round macro key M1 / M2",
    "button",
    dict(dia=drw(6.9, "M5", "outer edge", 0.3), h=hm),
    dims=dict(opening_dia=7.3, core_dia=drw(5.6, "M5", "inner circle", 0.3)),
    look=dict(type="button", style="round_icon", light=BLUE, hole_dia=7.3),
    profile=dict(
        what="low round key",
        c="photo",
        src="ANGLE",
        tol=0.5,
        solids=[dict(rz=[[3.45, -1.5], [3.45, float(hm) - 0.5], [2.9, float(hm)]], colour=BLUE, glow=0.5)],
    ),
    material="translucent plastic",
    colour=BLUE,
    finish="satin",
    light=dict(colour=BLUE, where="whole key"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
    refs=[("M5", "plan"), ("DFX", "from above"), ("B2", "close up")],
    build=["Low cylinder with a rounded edge."],
)
P.part(
    "led_filter",
    "Filter LED",
    "led",
    dict(dia=drw(2.8, "M5", "circle", 0.3), h=est(0.5, "low lens", 0.3)),
    dims=dict(opening_dia=3.0),
    look=dict(type="led", light=BLUE),
    profile=dict(
        what="round lens",
        c="est",
        src="B2",
        tol=0.3,
        solids=[dict(rz=[[1.4, -1], [1.4, 0.2], [0.9, 0.5]], colour=BLUE, glow=0.8)],
    ),
    material="clear plastic",
    colour=BLUE,
    light=dict(colour=BLUE, where="lens"),
    refs=[("M5", "plan"), ("DFX", "lit"), ("B2", "close up")],
    build=["Small lens."],
)
P.part(
    "led_zero",
    "Zero mark LED of the pitch fader",
    "led",
    dict(w=drw(5.4, "TOP", "orange bar", 0.3), d=drw(2.6, "TOP", "orange bar", 0.3), h=est(0.3, "level lens", 0.2)),
    look=dict(type="led", light=AMBER),
    profile=dict(what="flat bar", c="photo", src="TOP", tol=0.3, solids=[dict(box=[5.4, 2.6, 0.3], colour=AMBER, glow=0.8)]),
    material="clear plastic",
    colour=AMBER,
    light=dict(colour=AMBER, where="bar"),
    refs=[("TOP", "lit"), ("B5", "unlit, reddish grey")],
    build=["Flat bar level with the plate."],
)


# ---- 7. meters and loop LEDs ------------------------------------------------------------------------------------------------
RED, ORG, YGR = "#ff4a5a", "#ff9c2a", "#b8e02a"


def meter(id, name, w, d, leds, size, refs):
    P.part(
        id,
        name,
        "lens",
        dict(
            w=drw(w, "M5", "dark panel", 0.3), d=drw(d, "M5", "dark panel", 0.3), h=est(0.3, "nearly level with the plate", 0.2)
        ),
        dims=dict(led_w=photo(size[0], "TOP", "one LED", 0.2), led_d=photo(size[1], "TOP", "one LED", 0.2)),
        look=dict(type="led_meter", cap_color="#1f2022"),
        profile=dict(
            what="dark panel with LED windows",
            c="photo",
            src="TOP",
            tol=0.3,
            solids=[dict(box=[w, d, 0.3], r=0.4, colour="#1f2022")]
            + [dict(box=[size[0], size[1], 0.05], at=[x, y, 0.3], colour=c, glow=0.8) for x, y, c in leds],
        ),
        material="plastic",
        colour="#1f2022",
        finish="satin, unlit windows pale grey-pink and grey-green",
        light=dict(colour="see profile", where="windows"),
        refs=refs,
        build=["Flat dark bar.", "One window for each LED."],
    )


C5, C10 = [RED, ORG, YGR, YGR, YGR], [RED, ORG, ORG, ORG] + [YGR] * 6
meter(
    "meter_channel",
    "Channel level meter, 5 LEDs",
    5.2,
    36.0,
    [(0, round(-13.9 + 6.98 * i, 2), c) for i, c in enumerate(C5)],
    (2.0, 5.0),
    [("M5", "panel"), ("TOP", "LEDs"), ("B2", "close up")],
)
meter(
    "meter_master",
    "Master level meter, 10 LEDs",
    5.2,
    70.9,
    [(0, round(-31.5 + 7.0 * i, 2), c) for i, c in enumerate(C10)],
    (2.1, 5.2),
    [("M5", "panel"), ("TOP", "LEDs"), ("B3", "unlit")],
)
meter(
    "loop_leds",
    "Loop length LEDs, 5 in a row",
    37.2,
    5.3,
    [(round(-14 + 7 * i, 2), 0, ORG) for i in range(5)],
    (5.0, 2.0),
    [("M5", "panel"), ("TOP", "LEDs"), ("DLOOP", "lit"), ("B6", "unlit")],
)

# ---- 8. faders and switches --------------------------------------------------------------------------------------------------
SLB, SLT = [[-4.7, 1.74], [4.7, 1.74], [3.35, 17.0], [2.9, 17.5], [-2.9, 17.5], [-3.35, 17.0]], None
FACE = [[-11.0, 1.74], [11.0, 1.74], [10.55, 17.0], [10.1, 17.5], [-10.1, 17.5], [-10.55, 17.0]]
LINE = "#eeeeee"


def cap(id, name, turn, emblem):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=drw(22.0, "M5", "front view, lower edge", 0.3),
                d=drw(9.4, "M5", "front view of the crossfader cap", 0.3),
                h=drw(17.5, "M5", "front view, top above the plate", 0.4),
                color="#1d1d20",
                finish="satin",
                line=True,
                line_color=LINE,
            )
        ),
        look=dict(type="crossfader" if turn else "channel_fader"),
        dims=dict(
            base_above_panel=drw(1.74, "M5", "front view", 0.3),
            top_w=drw(21.1, "M5", "front view", 0.3),
            top_d=drw(6.7, "M5", "front view of the crossfader cap", 0.3),
            line_w=photo(0.9, "B3", "white line", 0.3),
            stem_w=est(1.6, "thin metal tongue in the slot", 0.6),
        ),
        profile=dict(
            what="slab with two leaning faces; the white line runs over the top and down both narrow ends",
            c="drw",
            src="M5",
            tol=0.4,
            solids=[
                dict(pts=FACE, d=9.4, within=dict(side=SLB, w=22.0), round=0.5),
                dict(box=[4.0, 1.4, 8], at=[0, 0, -4], colour="#2a2a2c"),
                dict(
                    pts=[[p[0] * 1.012, p[1]] for p in FACE[:2]] + [[10.7, 17.05], [10.2, 17.6], [-10.2, 17.6], [-10.7, 17.05]],
                    d=0.9,
                    colour=LINE,
                ),
            ],
        ),
        material="plastic, soft touch (est)",
        colour="#1d1d20",
        finish="satin black, white line",
        motion=dict(
            kind="slide", travel_mm=drw(42.0 if turn else 45.0, "M5", "end marks" if turn else "scale from 0 to 10", 1.5)
        ),
        detail=(
            ["The big face toward the player carries a sunk maker emblem: leave it blank."]
            if emblem
            else ["The same cap turned by 90 degrees, plain faces."]
        ),
        refs=[("M5", "front view and plan"), ("B3", "close up"), ("ANGLE", "from the side"), ("FRONT", "straight front")],
        build=["Slab from the two outlines.", "Lay the white line over the top and both ends.", "Thin tongue into the slot."],
    )


cap("fader_cap", "Channel fader cap", False, True)
cap("crossfader_cap", "Crossfader cap", True, False)
PC = [
    [-9.65, 0.6],
    [-9.65, 3.0],
    [-9.2, 4.2],
    [-6.2, 5.0],
    [-4.2, 7.4],
    [-3.2, 9.6],
    [3.2, 9.6],
    [4.2, 7.4],
    [6.2, 5.0],
    [9.2, 4.2],
    [9.65, 3.0],
    [9.65, 0.6],
]
PCH = 9.6
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(17.5, "M5", "plan", 0.4),
            d=drw(19.3, "M5", "plan", 0.4),
            h=photo(PCH, "FRONT", "solved picture", 0.6),
            color="#1d1d20",
            finish="satin",
            line=True,
            line_color=LINE,
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(ridge_d=photo(6.4, "TOP", "raised bar in the middle", 0.4), line_w=photo(1.0, "TOP", "white line", 0.2)),
    profile=dict(
        what="saddle with a raised bar across the middle, seen from its end",
        c="photo",
        src="FRONT",
        tol=0.6,
        solids=[
            dict(side=PC, w=17.5, round=0.3),
            dict(box=[16.8, 1.0, 0.1], at=[0, 0, PCH], colour=LINE),
            dict(box=[1.6, 8, 5], at=[0, 0, -4], colour="#2a2a2c"),
        ],
    ),
    material="plastic, soft touch (est)",
    colour="#1d1d20",
    finish="satin",
    motion=dict(kind="slide", travel_mm=drw(60.0, "M5", "scale from - to +", 1.0)),
    refs=[("M5", "plan"), ("TOP", "from above"), ("B5", "close up"), ("FRONT", "from the front"), ("ANGLE", "side")],
    build=["Saddle outline pulled along the width.", "White line on the bar."],
)
P.part(
    "pitch_well",
    "Sunk panel of the pitch fader",
    "panel",
    dict(w=drw(19.5, "M5", "plan", 0.3), d=drw(81.4, "M5", "plan", 0.3), h=est(2.6, "panel under the plate", 1)),
    dims=dict(
        opening_w=19.5,
        opening_d=81.4,
        sunk=est(1.6, "shadow at its edges on the review photo", 0.7),
        slot_w=drw(2.35, "M5", "slot", 0.2),
        slot_len=drw(69.6, "M5", "slot", 0.3),
    ),
    look=dict(type="panel"),
    profile=dict(
        what="flat panel with a slot, lower than the plate",
        c="est",
        src="B5",
        tol=1,
        solids=[
            dict(
                xy=[[-9.75, -40.7], [9.75, -40.7], [9.75, 40.7], [-9.75, 40.7]],
                holes=[[[-1.18, -34.8], [1.18, -34.8], [1.18, 34.8], [-1.18, 34.8]]],
                h=1.0,
                at=[0, 0, 0.6],
            ),
            dict(box=[19.5, 81.4, 0.6], colour="#050506"),
        ],
    ),
    material="plastic",
    colour="#17171a",
    finish="matt",
    refs=[("M5", "plan"), ("B5", "close up"), ("TOP", "from above")],
    build=["Flat panel 1.6 mm under the plate with one slot."],
    unknown=["true depth"],
)
SW = photo(1.0, "B3", "low frame", 0.4)


def switch(id, name, kw_lever):
    P.part(
        id,
        name,
        "switch",
        dict(w=drw(17.74, "M5", "frame", 0.3), d=drw(11.71, "M5", "frame", 0.3), h=SW),
        dims=dict(
            opening_w=16.6,
            opening_d=10.6,
            window_w=photo(11.6, "B3", "window in the frame", 0.5),
            window_d=photo(6.6, "B3", "window in the frame", 0.5),
            lever_w=photo(3.4, "B3", "lever", 0.4),
            lever_d=photo(5.6, "B3", "lever", 0.4),
        ),
        look=dict(type="switch", style="slide three positions", shape="slide", position=1),
        profile=dict(
            what="low frame, stepped window, short lever with a white line",
            c="photo",
            src="B3",
            tol=0.5,
            solids=[
                dict(inset=[[0.5, -3.0], [0.5, 0], [0, 0], [0, 0.6], [0.4, 1.0]], w=17.74, d=11.71, r=0.8),
                dict(box=[13.6, 8.4, 3], r=0.4, at=[0, 0, 0.1], cut=True),
                dict(box=[11.6, 6.6, 4], r=0.3, at=[0, 0, -2.2], cut=True),
                dict(inset=[[0, 0], [0, 2.6], [0.4, 3.0]], w=3.4, d=5.6, r=0.3, at=[0, 0, -2.2], colour="#202023"),
                dict(box=[0.8, 3.6, 0.06], at=[0, 0, 0.8], colour="#f2f2f2"),
            ],
        ),
        material="plastic",
        colour="#17171a",
        finish="satin",
        motion=dict(kind="slide", axis="x", positions=3, travel_mm=drw(14, "M5", "marks under the switch", 1)),
        refs=[("M5", "plan"), ("B3", "close up"), ("ANGLE", "side")],
        build=["Frame with a stepped window.", "Short lever with a white line in the middle place."],
        unknown=["travel of the lever itself: the marks are 7 mm apart, the window is only 11.6 mm wide"],
    )


switch("switch_assign", "Crossfader assign switch", None)
switch("switch_curve", "Crossfader curve switch", None)

# ---- 9. jog wheel ------------------------------------------------------------------------------------------------------------
JR, JT = 77.3, 72.15
NS = 28
sc = []
for i in range(NS):
    a = 2 * math.pi * i / NS + math.radians(11)
    s_, c_ = math.sin(a), -math.cos(a)
    # a scoop: round tool of 7.86 mm radius, floor from 2.5 mm deep at the lower edge (11.5 mm wide there) to nothing at the tip (radius 72.9)
    sc.append(
        dict(
            cyl=[15.72, 30],
            at=[round(s_ * 86.72, 3), round(c_ * 86.72, 3), -6.43],
            axis=[round(-s_ * 0.391, 4), round(-c_ * 0.391, 4), 0.92],
            cut=True,
        )
    )
RIM = [[JR - 0.4, 0.4], [JR, 0.6], [JR, 1.8], [72.6, 6.3], [JT, 6.73], [70.25, 6.73], [70.25, 5.5], [0.3, 5.5], [0.3, 0.4]]
P.part(
    "jog_rim",
    "Jog wheel, rim with finger scoops",
    "jog",
    dict(
        dia=drw(154.6, "M5", "plan and front view", 0.4),
        top_dia=drw(144.3, "M5", "front view", 0.4),
        h=drw(6.73, "M5", "front view, above the plate", 0.3),
        recess_dia=drw(160.17, "M5", "ring edge in the plate", 0.4),
    ),
    dims=dict(
        opening_dia=drw(157.9, "M5", "inner edge of the ring", 0.4),
        scallop_count=drw(NS, "M5", "counted on the plan laid out round the axis, both wheels", 0),
        scallop_pitch_deg=drw(12.857, "M5", "360 / 28", 0.05),
        scallop_width=drw(11.5, "M5", "at its lower edge", 0.5),
        scallop_inner_radius=drw(72.9, "M5", "tip of the arch", 0.4),
        scallop_depth=est(2.5, "square to the slope at the lower edge, read by eye on the close-ups", 1.0),
        scallop_outer_radius=drw(76.3, "M5", "lower edge", 0.4),
        led_ring_outer=drw(140.5, "M5", "ring", 0.4),
        led_ring_inner=drw(136.15, "M5", "ring", 0.4),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped metal",
        scallops=NS,
        scallop_len_mm=11.5,
        top_finish="metal",
        top_color="#b9bbbd",
        rim_color="#2a2a2d",
        hub_dia=64.6,
        hub_color="#8e9093",
        led_ring=dict(inner_dia=136.15, outer_dia=140.5, color="#5aa5ff"),
    ),
    profile=dict(
        what="low rim: upright 1.8 mm, then about 45 degrees to the top edge; 28 scoops in the slope",
        c="drw",
        src="M5",
        tol=0.4,
        solids=[dict(rz=RIM)] + sc,
    ),
    material="plastic, metallic black paint",
    colour="#2a2a2d",
    finish="satin black, silvery in the light",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.3, "touch plate, capacitive", 0.3)),
    detail=[
        "28 finger scoops, each a pointed arch: wide below, narrow above.",
        "A dark gap runs round it; the plate has a fine raised edge ring of 160.2 mm.",
    ],
    refs=[
        ("M5", "plan and front view"),
        ("DJOG", "scoops from above"),
        ("FRONT", "rim from the front"),
        ("B4", "real unit"),
        ("ANGLE", "rim at an angle"),
    ],
    build=["Revolve the outline.", "Cut 28 scoops into the slope.", "Set the LED ring and the plate into the top."],
    unknown=["depth of the scoops"],
)
P.part(
    "jog_led_ring",
    "Jog wheel, light ring",
    "ring",
    dict(dia=drw(140.5, "M5", "outer edge", 0.4), h=est(1.2, "thin ring let into the rim", 0.5)),
    dims=dict(inner_dia=drw(136.15, "M5", "inner edge", 0.4)),
    profile=dict(
        what="flat ring",
        c="drw",
        src="M5",
        tol=0.4,
        solids=[dict(rz=[[68.1, 0], [70.25, 0], [70.25, 1.15], [68.1, 1.2], [68.1, 0]], colour="#5aa5ff", glow=0.6)],
    ),
    look=dict(type="ring", light="#5aa5ff"),
    material="translucent plastic",
    colour="#5aa5ff",
    finish="satin, pale grey when unlit",
    light=dict(colour="#3f8bff", where="whole ring"),
    refs=[("M5", "plan"), ("DJOG", "lit"), ("B4", "unlit")],
    build=["Flat ring round the plate."],
)
P.part(
    "jog_plate",
    "Jog wheel, aluminium plate",
    "jog",
    dict(dia=drw(136.15, "M5", "plan", 0.4), h=est(1.0, "sheet let into the rim", 0.4)),
    dims=dict(
        hub_print_dia=drw(64.64, "M5", "grey ring, outer edge", 0.4),
        hub_print_inner=drw(41.75, "M5", "grey ring, inner edge", 0.4),
    ),
    look=dict(type="jog_plate"),
    profile=dict(
        what="flat disc with a printed grey ring in the middle",
        c="drw",
        src="M5",
        tol=0.4,
        solids=[
            dict(cyl=[136.1, 1.0], metal=True, colour="#b9bbbd"),
            dict(rz=[[20.9, 1.0], [32.3, 1.0], [32.3, 1.03], [20.9, 1.03], [20.9, 1.0]], colour="#8a8d91"),
        ],
    ),
    material="aluminium",
    colour="#b9bbbd",
    finish="spun, bright fan highlights",
    detail=["A grey printed ring 41.8 to 64.6 mm; inside it a maker sign, black on metal: leave it blank."],
    refs=[("DJOG", "from above"), ("B4", "real unit"), ("M5", "plan")],
    build=["Flat disc, anisotropic round the axis.", "Grey ring print."],
)

# ---- 10. sockets and pieces of the walls -------------------------------------------------------------------------------------
P.part(
    "jack_35",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=photo(7.3, "FRONT", "black collar", 0.4), protrude=est(0.4, "collar just proud of the wall", 0.3)),
    dims=dict(bore_dia=est(3.6, "standard 3.5 mm plug", 0.1)),
    look=dict(type="socket", style="jack_3_5 black"),
    material="plastic",
    colour="#131315",
    finish="satin",
    refs=[("FRONT", "close up"), ("M5", "front view"), ("COVER", "real unit")],
    build=["Black collar with a 3.6 mm bore."],
    standard="jack-3-5",
)
P.part(
    "jack_63",
    "Jack socket 6.35 mm with a bright ring",
    "socket",
    dict(dia=photo(9.3, "FRONT+REAR", "bright ring, outer edge", 0.4), protrude=est(0.5, "ring just proud of the wall", 0.3)),
    dims=dict(bore_dia=est(6.5, "standard 6.35 mm plug", 0.1), recess_dia=photo(10.6, "FRONT", "dark hole in the wall", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    material="metal ring, black plastic inside",
    colour="#cfcdc8",
    finish="polished ring",
    refs=[("FRONT", "close up"), ("B9", "booth sockets"), ("M5", "front view")],
    build=["Bright ring with a 6.5 mm bore."],
    standard="jack-6-35",
)
MKH = drw(10.0, "M5", "plan, sticks out of the front edge", 0.5)
P.part(
    "knob_mic",
    "Microphone volume knob",
    "knob",
    dict(dia=photo(11.6, "FRONT", "foot", 0.5), protrude=MKH),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#141416", body_color="#101012", pointer_color="#e4e4e4"),
    profile=dict(
        what="fluted knob on the front wall",
        c="photo",
        src="FRONT",
        tol=0.8,
        solids=[
            dict(rz=[[5.8, 0], [5.8, 1.0], [5.4, 1.8], [5.2, 9.5], [4.8, 10.0]]),
            dict(box=[0.9, 4.2, 0.12], at=[0, -2.6, 9.95], colour="#e4e4e4"),
        ],
    ),
    material="plastic",
    colour="#121214",
    finish="satin",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "as the mixer knobs", 20)),
    refs=[("FRONT", "front"), ("TOP", "from above"), ("COVER", "real unit"), ("ANGLE3", "side")],
    build=["Small fluted knob with a white line."],
)
P.part(
    "wall_screw",
    "Black cross screw beside the XLR sockets",
    "screw",
    dict(dia=photo(6.0, "REAR", "head", 0.3), h=est(1.4, "low round head", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        what="low round head with a cross",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(rz=[[3.0, 0], [2.9, 0.7], [1.9, 1.25], [0.2, 1.4]]),
            dict(box=[2.8, 0.7, 2], at=[0, 0, 0.7], cut=True),
            dict(box=[0.7, 2.8, 2], at=[0, 0, 0.7], cut=True),
        ],
    ),
    material="steel",
    colour="#161618",
    finish="black",
    refs=[("REAR", "beside the XLR sockets"), ("B9", "real unit")],
    build=["Low round head, cross recess."],
)
P.part(
    "front_screw",
    "Screw with a six-lobe recess beside the microphone socket",
    "screw",
    dict(dia=photo(5.9, "FRONT", "head", 0.3), h=est(1.4, "low round head", 0.4)),
    dims=dict(recess_dia=est(2.6, "as the screws of the plate", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        what="low round head, six-lobe recess",
        c="photo",
        src="FRONT",
        tol=0.4,
        solids=[dict(rz=[[2.95, 0], [2.85, 0.7], [1.9, 1.25], [0.2, 1.4]]), dict(xy=torx, h=2, at=[0, 0, 0.5], cut=True)],
    ),
    material="steel",
    colour="#161618",
    finish="black",
    refs=[("FRONT", "both sides of the microphone socket"), ("M5", "front view")],
    build=["Low round head, six-lobe recess."],
)
P.part(
    "xlr",
    "XLR socket, male, 3 pins",
    "socket",
    dict(dia=photo(22.1, "REAR", "ring of the flange", 0.4), protrude=est(0.6, "level with the wall", 0.4)),
    dims=dict(cup_dia=photo(16.9, "REAR", "opening of the cup", 0.4), pins=3, pin_circle_dia=est(9.0, "standard 3-pin XLR", 0.5)),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, metal pins",
    colour="#121214",
    finish="satin",
    refs=[("REAR", "two sockets"), ("B9", "close up"), ("M5", "rear view")],
    build=["Round cup with three pins and a key slot."],
    standard="xlr-male",
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(
        dia=photo(8.0, "REAR", "bright sleeve, outer edge", 0.3),
        protrude=photo(
            0.8,
            "REAR",
            "the sleeve stands in a round recess and ends about level with the wall: its rim is not shifted on the solved picture",
            1.0,
        ),
    ),
    dims=dict(
        bore_dia=photo(3.3, "REAR", "centre hole", 0.2),
        insert_dia=photo(5.9, "REAR", "coloured insert", 0.3),
        recess_dia=photo(13.0, "REAR", "dark round field in the wall", 0.4),
    ),
    look=dict(type="socket", style="rca_red"),
    material="metal ring, coloured insert",
    colour="#c23b36",
    finish="polished ring",
    refs=[("REAR", "red R, white L"), ("B9", "close up"), ("M5", "rear view")],
    build=["Round recess 13 mm wide in the wall.", "Metal sleeve with a coloured insert inside it."],
    unknown=["depth of the recess"],
    standard="rca-socket",
)
P.part(
    "mini_din",
    "iOS socket, mini-DIN",
    "socket",
    dict(
        w=photo(14.5, "REAR", "square black body", 0.4),
        hgt=photo(13.3, "REAR", "square black body", 0.4),
        protrude=est(0.6, "nearly level with the wall", 0.4),
    ),
    dims=dict(ring_dia=photo(10.8, "REAR", "bright ring", 0.3), pins=photo(8, "REAR", "holes counted", 1)),
    look=dict(type="socket", style="din"),
    material="black plastic, metal ring",
    colour="#141416",
    finish="satin",
    refs=[("REAR", "close up"), ("B8", "real unit")],
    build=["Square body with a round bright ring and small holes."],
    standard="mini-din-8",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(13.0, "REAR", "metal frame", 0.4),
        hgt=photo(11.7, "REAR", "metal frame", 0.4),
        protrude=est(0.6, "level with the wall", 0.4),
    ),
    look=dict(type="socket", style="usb_b orange"),
    dims=dict(insert_colour="orange"),
    material="metal, orange insert",
    colour="#c9c9c9",
    finish="bright metal",
    detail=["The insert is orange."],
    refs=[("REAR", "close up"), ("B8", "real unit")],
    build=["Square metal frame with two bevelled upper corners and an orange tongue."],
    standard="usb-b-receptacle",
)
P.part(
    "power_switch",
    "Power push switch",
    "switch",
    dict(
        w=photo(17.4, "REAR", "frame with its side guards", 0.4),
        hgt=photo(14.9, "REAR", "frame", 0.4),
        protrude=est(2.0, "key stands proud of its frame", 0.8),
    ),
    dims=dict(
        key_w=photo(12.3, "REAR", "key", 0.4),
        key_h=photo(10.6, "REAR", "key", 0.4),
        guard_w=photo(2.2, "REAR", "raised bar at each side", 0.4),
    ),
    look=dict(type="switch", style="push framed_icon", cap_icon="power", cap_color="#151517"),
    profile=dict(
        what="frame with a raised guard left and right of a square key",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[
            dict(box=[17.4, 14.9, 0.8], r=0.6, bevel=0.3),
            dict(box=[2.2, 14.9, 2.4], r=0.4, bevel=0.3, at=[-7.6, 0, 0]),
            dict(box=[2.2, 14.9, 2.4], r=0.4, bevel=0.3, at=[7.6, 0, 0]),
            dict(box=[12.3, 10.6, 2.0], r=0.6, bevel=0.4),
        ],
    ),
    material="plastic",
    colour="#151517",
    finish="satin",
    motion=dict(kind="push", axis="y", travel_mm=est(3, "latching switch", 1)),
    refs=[("REAR", "close up"), ("B8", "real unit"), ("M5", "rear view")],
    detail=["White power sign on the key."],
    build=["Frame with two raised side bars, key between them."],
)
P.part(
    "dc_jack",
    "Power supply socket",
    "socket",
    dict(
        w=photo(9.45, "REAR", "black body", 0.4),
        hgt=photo(11.5, "REAR", "black body", 0.4),
        protrude=est(0.4, "level with the wall", 0.3),
    ),
    dims=dict(
        bore_dia=photo(6.1, "REAR", "round hole, its middle 1.2 mm above the middle of the body", 0.3),
        pin_dia=est(2.1, "usual pin; not printed anywhere", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    material="plastic",
    colour="#131315",
    finish="satin",
    refs=[("REAR", "close up"), ("B8", "real unit"), ("M5", "rear view")],
    build=["Black body with a round bore and a pin."],
    standard="dc-barrel",
)
P.part(
    "kensington",
    "Kensington lock slot",
    "socket",
    dict(w=photo(3.65, "REAR", "slot", 0.3), hgt=photo(7.7, "REAR", "slot", 0.3), protrude=est(0.2, "a hole in the wall", 0.1)),
    look=dict(type="socket", style="kensington"),
    material="hole in the wall",
    colour="#050506",
    refs=[("REAR", "slot"), ("B9", "real unit"), ("M5", "rear view")],
    build=["Upright slot."],
    standard="kensington-slot",
)
P.part(
    "cable_clip",
    "Cable clip (strain relief)",
    "other",
    dict(
        w=photo(10.5, "REAR", "strap", 0.4),
        d=photo(17.4, "REAR", "strap, 11 to 28.4 mm above the desk", 0.5),
        h=photo(9.0, "TOP", "how far the loop stands off the wall", 2),
    ),
    look=dict(type="other"),
    profile=dict(
        what="nylon strap bent to a loop, held by one screw",
        c="photo",
        src="REAR",
        tol=1,
        solids=[
            dict(box=[10.5, 13.2, 1.2], r=1.2, at=[0, -2.1, 0]),
            dict(box=[10.5, 13.2, 1.2], r=1.2, at=[0, -2.1, 1.2]),
            dict(rz=[[2.9, 0], [4.3, 0], [4.3, 10.5], [2.9, 10.5], [2.9, 0]], at=[-5.25, 4.4, 4.5], axis=[1, 0, 0]),
        ],
    ),
    material="nylon",
    colour="#d8d6d0",
    finish="milky white",
    detail=["Maker picture: loop at the lower end. The reviewed unit has it at the upper end: the screw lets it turn."],
    refs=[("REAR", "from behind"), ("B8", "real unit"), ("M5", "rear view: the loop stands out of the rear edge in the plan")],
    build=["Flat strap, a loop at one end, one cross screw."],
    unknown=["inner width of the loop"],
)
P.part(
    "clip_screw",
    "Screw of the cable clip",
    "screw",
    dict(dia=photo(7.7, "REAR", "head", 0.4), h=est(1.8, "round head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#c4c4c2",
    finish="bright zinc",
    profile=dict(
        what="round head with a cross",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(rz=[[3.85, 0], [3.7, 0.8], [2.6, 1.6], [0.2, 1.8]], metal=True, colour="#c4c4c2"),
            dict(box=[2.8, 0.7, 2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 2.8, 2], at=[0, 0, 0.9], cut=True),
        ],
    ),
    refs=[("REAR", "from behind"), ("B8", "real unit")],
    build=["Round head, cross recess."],
)

# ---- 11. places: chassis -----------------------------------------------------------------------------------------------------
P.place("case_shell", "body", WF / 2, DF / 2, 0)
P.place("top_plate", "plate", WF / 2, DF / 2, H - 1.5, parent="body")
for n, x, y in (("lr", 101.4, 50), ("rr", 555.5, 50), ("lf", 101.4, 325), ("rf", 555.5, 325)):
    P.place(
        "foot", f"foot_{n}", drw(x, "M5", "front view", 0.4), est(y, "not visible anywhere; a usual place", 25), 0, parent="body"
    )
SCREWS = [
    (12.2, 12.3),
    (151.8, 11.9),
    (250.7, 8.4),
    (406.3, 8.4),
    (505, 11.9),
    (644.6, 12.3),
    (69.1, 95.1),
    (189, 95),
    (468, 95),
    (588, 95),
    (12.1, 195),
    (644.8, 195),
    (92.1, 257.7),
    (172, 257.8),
    (485, 257.8),
    (564.7, 257.8),
    (262.5, 132.2),
    (394.5, 132.2),
    (12.2, 363),
    (131.8, 363),
    (242, 363),
    (415, 363),
    (525.2, 363),
    (644.8, 363),
]
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "top_screw",
        f"top_screw_{i + 1}",
        photo(x, "TOP", "centre of the head", 0.2),
        photo(y, "TOP", "centre of the head", 0.2),
        H - 1.6,
        face="top",
        parent="plate",
    )
P.place(
    "dock",
    "dock",
    photo((DX0 + DX1) / 2, "TOP", "middle", 0.3),
    photo((DY0 + DY1) / 2, "TOP", "middle", 0.3),
    H + 0.8 - 11.5,
    parent="plate",
)

# ---- 12. places: decks -------------------------------------------------------------------------------------------------------
m5 = lambda x, y, tol=0.25: (drw(x, "M5", "centre", tol), drw(y, "M5", "centre", tol))
FXD, PADX = 392.8, (78.1, 114.1, 150.1, 186.1)
MODES = (
    ("hot_cue", "HOT CUE", "CUE LOOP"),
    ("loop_roll", "LOOP ROLL", "SAVED LOOPS"),
    ("sampler", "SAMPLER", "PITCH PLAY"),
    ("slicer", "SLICER", "SLICER LOOP"),
)
for s, right in (("deck_left", False), ("deck_right", True)):
    X = (lambda x: R_(x)) if right else (lambda x: x)
    dx = FXD if right else 0.0
    nm = "right" if right else "left"
    unit = "TWO" if right else "ONE"
    for i in range(4):
        x = round(PADX[i] + dx, 2)
        P.put(
            "knob_beats" if i == 3 else "knob_fx",
            f"{s}.fx_knob{i + 1}",
            m5(x, 53.8),
            s,
            f"Effect unit {unit.lower()}, " + ("beats / parameter" if i == 3 else f"effect {i + 1}"),
            label="BEATS / PARAM." if i == 3 else str(i + 1),
            manual_ref="top view, effect section",
        )
        P.put(
            "key_fx",
            f"{s}.fx_key{i + 1}",
            m5(x, 79.2),
            s,
            "Effect tap" if i == 3 else f"Effect {i + 1} on",
            cap_text="TAP" if i == 3 else "ON",
            sublabel="MODE" if i == 3 else "SELECT",
        )
        P.put(
            "key_mode",
            f"{s}.mode_{MODES[i][0]}",
            m5(x, 275.3),
            s,
            f"{MODES[i][1].title()} mode",
            cap_text=MODES[i][1],
            sublabel=MODES[i][2],
        )
        for j, y in enumerate((303.8, 339.8)):
            P.put(
                "pad",
                f"{s}.pad{i + 1 + 4 * j}",
                m5(x, y),
                s,
                f"Pad {i + 1 + 4 * j}",
                photo_color=(("#8f9be8", "#8fc4ee", "#98dd98", "#e6e76a"), ("#f7b06a", "#f08a86", "#cf86d8", "#a48fe0"))[right][
                    i
                ],
            )
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        m5(X(28.6), 71.3),
        s,
        "Pitch fader",
        slot=dict(x=X(28.6), y0=36.7, y1=106.3, w=2.35),
        h_note="the cap runs in a sunk panel",
    )
    P.place(
        "pitch_well",
        f"{s}.pitch_well",
        drw(X(28.6), "M5", "centre", 0.25),
        drw(71.5, "M5", "centre", 0.25),
        H - 3.2,
        parent="plate",
    )
    P.place(
        "led_zero", f"{s}.pitch_led", photo(X(42.7), "TOP", "centre", 0.3), photo(71.6, "TOP", "centre", 0.3), H, parent="plate"
    )
    P.put("key_side", f"{s}.slip", m5(X(27), 128.1), s, "Slip mode", cap_text="SLIP", sublabel="VINYL")
    P.put("key_side", f"{s}.lock", m5(X(27), 149.6), s, "Key lock", cap_text="LOCK", sublabel="PITCH RNG.")
    P.put("key_side", f"{s}.key_sync", m5(X(27), 171.0), s, "Key sync", cap_text="SYNC", sublabel="CENSOR")
    P.put("knob_loop", f"{s}.loop", m5(X(26.8), 198.0), s, "Loop length, press for loop", label="LOOP", sublabel="SHIFT")
    P.place("loop_leds", f"{s}.loop_leds", drw(X(34.75), "M5", "centre", 0.3), drw(215.3, "M5", "centre", 0.3), H, parent="plate")
    P.put("key_autoloop", f"{s}.auto_loop", m5(X(31.5), 230.7), s, "Auto loop", cap_text="AUTO LOOP", sublabel="LOOP ACTIVE")
    P.put(
        "key_param",
        f"{s}.param_minus",
        m5(611.3 if right else 23.9, 255.3),
        s,
        "Parameter minus",
        cap_text="PARAM -",
        sublabel="PARAM 2-",
    )
    P.put(
        "key_param",
        f"{s}.param_plus",
        m5(633.1 if right else 45.7, 255.3),
        s,
        "Parameter plus",
        cap_text="PARAM +",
        sublabel="PARAM 2+",
    )
    P.place(
        "shift_well",
        f"{s}.shift_well",
        photo(X(71.2), "TOP", "middle of the field", 0.3),
        photo(255.1, "TOP", "middle of the field", 0.3),
        H - 2.7,
        parent="plate",
    )
    P.put("key_shift", f"{s}.shift", m5(X(71.1), 255.3), s, "Shift", cap_text="SHIFT")
    P.put("key_sync", f"{s}.sync", m5(X(34.75), 275.4), s, "Sync", cap_text="SYNC", cap_sub="SYNC OFF")
    P.put("key_cue", f"{s}.cue", m5(X(34.75), 303.4), s, "Cue", cap_text="CUE", cap_sub="START")
    P.put("key_play", f"{s}.play", m5(X(34.75), 339.4), s, "Play / pause", cap_text="PLAY/PAUSE", cap_sub="STUTTER")
    P.put("jog_rim", f"{s}.jog", m5(X(128.8), 174.5), s, "Jog wheel")
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        drw(X(128.8), "M5", "centre", 0.25),
        drw(174.5, "M5", "centre", 0.25),
        H + 5.7,
        parent=f"{s}.jog",
    )
    P.place(
        "jog_led_ring",
        f"{s}.jog_ring",
        drw(X(128.8), "M5", "centre", 0.25),
        drw(174.5, "M5", "centre", 0.25),
        H + 5.5,
        parent=f"{s}.jog",
    )
    P.put(
        "key_deck4" if right else "key_deck3",
        f"{s}.deck_switch",
        m5(X(DCX), DCY),
        s,
        f"Deck {4 if right else 3}",
        cap_text="4" if right else "3",
    )

# ---- 13. places: mixer -------------------------------------------------------------------------------------------------------
CH = ((3, 240.4), (1, 284.4), (2, 372.4), (4, 416.4))
for n, x in CH:
    for i, y in (("gain", 54.8), ("high", 85.8), ("mid", 116.8), ("low", 147.8)):
        P.put("knob_small", f"mixer.{i}_{n}", m5(x, y), "mixer", f"{i.title()}, channel {n}", label=i.upper())
    P.put("knob_filter", f"mixer.filter_{n}", m5(x, 185.5), "mixer", f"Filter / FX, channel {n}", label="FILTER | FX")
    P.put(
        "key_m",
        f"mixer.macro_{n}",
        m5(x + 14.6, 169.8),
        "mixer",
        f"Macro effect, channel {n}",
        cap_text={3: "M1", 1: "M1", 2: "M2", 4: "M2"}[n],
    )
    P.place(
        "led_filter",
        f"mixer.filter_led_{n}",
        drw(x - 14.5, "M5", "centre", 0.3),
        drw(169.6, "M5", "centre", 0.3),
        H,
        parent="plate",
    )
    P.put(
        "key_load",
        f"mixer.load_{n}",
        m5(x, 208.1),
        "mixer",
        f"Load, deck {n}",
        cap_text="LOAD",
        label="INSTANT DOUBLES",
        sublabel={3: "LOAD PREPARE", 1: "OPEN PREPARE", 2: "PANELS", 4: "AREA"}[n],
    )
    P.put("key_pfl", f"mixer.pfl_{n}", m5(x, 223.0), "mixer", f"Headphone cue, channel {n}", cap_text="CUE", sublabel="TAP")
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        m5(x, 274.4 if n else 0),
        "mixer",
        f"Channel fader {n}",
        slot=dict(x=x, y0=248.9, y1=299.9, w=2.45),
        sublabel="FADER START",
    )
    P.put(
        "switch_assign",
        f"mixer.assign_{n}",
        m5(x, 315.3),
        "mixer",
        f"Crossfader assign, channel {n}",
        side_labels=["A", "THRU", "B"],
    )
for x, n in ((258.6, 3), (302.4, 1), (354.4, 2), (398.4, 4)):
    P.place("meter_channel", f"mixer.meter_{n}", drw(x, "M5", "centre", 0.3), drw(88.3, "M5", "centre", 0.3), H, parent="plate")
for x, n in ((311.4, "l"), (345.4, "r")):
    P.place(
        "meter_master", f"mixer.master_meter_{n}", drw(x, "M5", "centre", 0.3), drw(269.0, "M5", "centre", 0.3), H, parent="plate"
    )
MX = 328.4
for i, y, lab in (
    ("master", 51.4, "MASTER"),
    ("booth", 82.3, "BOOTH"),
    ("cue_vol", 113.3, "CUE VOL"),
    ("cue_mix", 144.4, "CUE MIX"),
    ("sampler", 175.4, "SAMPLER"),
):
    P.put("knob_sampler" if i == "sampler" else "knob_small", f"mixer.{i}", m5(MX, y), "mixer", lab.title() + " level", label=lab)
P.put("browse_knob", "mixer.browse", m5(MX, 208.1), "mixer", "Browse, press to enter", label="BROWSE", sublabel="ENTER")
P.put("key_back", "mixer.back", m5(MX, 233.7), "mixer", "Back", cap_icon="arrow_left", sublabel="VIEW")
P.put("switch_curve", "mixer.cf_curve", m5(MX, 315.3), "mixer", "Crossfader curve", label="CF CURVE")
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    m5(MX, 348.6),
    "mixer",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=348.6, x0=302.65, x1=354.15, w=2.6),
)

# ---- 14. places: walls -------------------------------------------------------------------------------------------------------
fr = lambda x, z, tol=0.4: (drw(x, "M5", "front view", tol), drw(z, "M5", "front view", tol))
P.put("jack_35", "front.phones_35", fr(121.9, 22.7), "front", "Headphones 3.5 mm", face="front", manual_ref="front view")
P.put("jack_63", "front.phones_63", fr(139.9, 22.9), "front", "Headphones 6.35 mm", face="front")
P.put("jack_63", "front.mic", fr(510.9, 22.8), "front", "Microphone in", face="front")
P.put("knob_mic", "front.mic_vol", fr(531.0, 22.8), "front", "Microphone volume", face="front")
for i, x in enumerate((498.2, 543.7)):
    P.place(
        "front_screw",
        f"front.screw_{i + 1}",
        drw(x, "M5", "front view", 0.4),
        DF,
        drw(22.8, "M5", "front view", 0.4),
        face="front",
        parent="body",
    )
rr = lambda v, z, tol=0.6: (drw(round(WF - v, 2), "M5", "rear view", tol), photo(z, "REAR", "rear wall laid flat", 0.4))
P.put("kensington", "rear.lock", rr(64.0, 27.4), "rear", "Kensington lock", face="rear")
P.put("xlr", "rear.master1_r", rr(103.8, 27.5), "rear", "Master out 1, right", face="rear", label="R")
P.put("xlr", "rear.master1_l", rr(137.8, 27.5), "rear", "Master out 1, left", face="rear", label="L")
for n, v in (("r", 103.8), ("l", 137.8)):
    for k, (a, b) in enumerate(((-10.0, 10.0), (9.8, -9.7))):
        P.place(
            "wall_screw",
            f"rear.xlr_screw_{n}{k + 1}",
            photo(round(WF - v - a, 2), "REAR", "rear wall laid flat", 0.5),
            0,
            photo(round(27.5 + b, 2), "REAR", "rear wall laid flat", 0.4),
            face="rear",
            parent="body",
        )
P.put("rca", "rear.master2_r", rr(177.9, 23.1), "rear", "Master out 2, right", face="rear", label="R", style="rca_red")
P.put("rca", "rear.master2_l", rr(192.9, 23.1), "rear", "Master out 2, left", face="rear", label="L", style="rca_white")
P.put("jack_63", "rear.booth_r", rr(217.5, 21.8), "rear", "Booth out, right", face="rear", label="R")
P.put("jack_63", "rear.booth_l", rr(233.4, 21.8), "rear", "Booth out, left", face="rear", label="L")
P.put("mini_din", "rear.ios", rr(420.4, 21.3), "rear", "iOS", face="rear", label="iOS")
P.put("usb_b", "rear.usb", rr(445.5, 20.9), "rear", "USB", face="rear", label="USB")
P.put("power_switch", "rear.power", rr(472.5, 21.5), "rear", "Power", face="rear")
P.put("dc_jack", "rear.psu", rr(504.6, 20.7), "rear", "Power supply", face="rear", label="PSU")
P.place(
    "cable_clip",
    "rear.cable_clip",
    drw(round(WF - 529.4, 2), "M5", "rear view", 0.8),
    0,
    photo(19.7, "REAR", "rear wall laid flat", 0.5),
    face="rear",
    parent="body",
)
P.place(
    "clip_screw",
    "rear.clip_screw",
    drw(round(WF - 529.4, 2), "M5", "rear view", 0.8),
    -2.4,
    photo(22.3, "REAR", "rear wall laid flat", 0.5),
    face="rear",
    parent="body",
)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "printing.py")).read())

# ---- 16. proof and words -----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="top face laid to the published width; tall parts lean outward because the camera is about 1.5 m away",
    )
# Lens correction of three maker pictures: original size, centre of the correction in original pixels, k per million square pixels,
# white margin added left / top / right / bottom afterwards. The cameras of these three fit the corrected pictures only.
LENS = dict(
    FRONT=("u-FR.png", 2953, 2953, 1491.885667, 1623.128063, 0.006894154213, (0, 0, 0, 0)),
    REAR=("u-BA.png", 2953, 2953, 1496.849595, 1628.653329, 0.007647448732, (0, 0, 0, 0)),
    ANGLE=("u-AB2.png", 2953, 2953, 1123.939187, 1149.977295, -0.017906559796, (706, 654, 0, 0)),
)


def lens_note(src):
    if src not in LENS:
        return "This camera fits the original picture as it is, scaled evenly to the frame given here."
    name, w, h, cx, cy, k, (l, t, r, b) = LENS[src]
    return (
        f"THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE {name}, NOT THE ORIGINAL AT THE URL. Make it from the original ({w} x {h} px, do not scale it): "
        f"for each pixel (u, v) of a new {w} x {h} picture take the original at x = u + (u - cx) * k * r2 / 1000000, y = v + (v - cy) * k * r2 / 1000000, "
        f"with r2 = (u - cx)^2 + (v - cy)^2, cx = {cx:.6f}, cy = {cy:.6f}, k = {k:.12f}; pixel centres at whole numbers counted from 0, cubic interpolation, black outside the original. "
        f"Then add a white margin: left {l}, top {t}, right {r}, bottom {b} px. The result is {w + l + r} x {h + t + b} px, the frame of this camera; focal_px and centre_px count in it. "
        "No homography and no scaling is used. The correction runs from corrected to original pixels, so no formula has to be inverted."
    )


for src, f in CAMS:
    P.camera_file(src, f, note=lens_note(src))
P.gaps = GAPS
P.brief = BRIEF
P.play = PLAY
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
