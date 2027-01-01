"""Roland DJ-505 packet. Run: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder, see sources.json)
Places on the top were read on the rectified top picture (8 px per mm) in a first scale of 530 mm = the lower rim. The top face itself is 527.8 x 386.4 mm,
so X() and Y() bring those readings to the final scale. fx() and rx() do the same for the front and the rear picture."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "roland-dj-505"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
R2 = lambda v: round(float(v), 2)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source("SPEC", url="https://www.roland.com/global/products/dj-505/specs/", title="Maker page: specifications", kind="page")
P.source(
    "TOP",
    "sera_roland-dj-505-top_4260x2961.jpg",
    title="Maker render straight from above, 4260 px (Serato hardware page)",
    tag="photo",
    tol=0.3,
)
P.source("HERO", "clynemedia_Roland_DJ-505_DR.jpg", title="Maker render, three-quarter view from the front right, 2400 px")
P.source("FRONT", "roland_dj-505_f_gal.jpg", title="Maker render, front straight on, 1680 px", tag="photo", tol=0.3)
P.source("REAR", "roland_dj-505_r_gal.jpg", title="Maker render, rear straight on, 1680 px", tag="photo", tol=0.3)
P.source("FRONT2", "sera_roland-dj-505-front-xl.jpg", title="Serato hardware page, front, 1800 px")
P.source("REAR2", "sera_roland-dj-505-reverse-xl.jpg", title="Serato hardware page, rear, 1800 px")
for i, t in (
    (1, "front right corner, low"),
    (2, "right jog"),
    (3, "left pads and front corner"),
    (4, "mixer"),
    (5, "TR-S section"),
):
    P.source(f"PART{i}", f"roland_dj-505_parts_{i}_gal.jpg", title=f"Maker close-up {i}: {t}, 1573 px")
P.source("DL", "roland_dj-505_dl_gal.jpg", title="Maker render, three-quarter view from the front left")
P.source("ANGLE", "sera_roland-dj-505-top-down-angle-xl.jpg", title="Serato hardware page, high three-quarter view, 1800 px")
P.source("LOW", "sera_roland-dj-505-hero-shot-xl.jpg", title="Serato hardware page, low view, 1800 px")
P.source("REAL_F", "marktplaats_a0eb2358-fc41-4dc6-9614-67815108f50f.jpg", title="Used unit, whole front from above")
P.source(
    "REAL_M", "marktplaats_5a6c1a11-732f-4f54-a441-f15b7c49c156.jpg", title="Used unit, unlit: mixer, TR-S section and right jog"
)
P.source("REAL_R", "marktplaats_6968ae51-0ee5-4522-a8ea-ca16d7e4efad.jpg", title="Used unit, rear from above")
P.source(
    "SHOP_R",
    "lg_4_ff79eace75c0f9b50377cb80863d71d9_050ee944-ad0f-496c-9081-a0da869c8298.webp",
    title="Used unit in a shop, rear with the cord hook",
)
P.source(
    "SHOP_F",
    "lg_4_ff79eace75c0f9b50377cb80863d71d9_33349820-ec73-4b9a-8637-6cc606f01d6d.webp",
    title="Used unit in a shop, front from the left, unlit",
)
P.source(
    "SHOP_L",
    "lg_4_ff79eace75c0f9b50377cb80863d71d9_c9c46772-71ee-4d58-b832-7acdc7e1a4e8.webp",
    title="Used unit in a shop, left end and front corner",
)
P.source("MAN8", "manual/DJ-505_ptb02_W.pdf", page=8, title="Owner's manual p.8: rear and front panel (pictures)")
P.source("MAN4", "manual/DJ-505_ptb02_W.pdf", page=4, title="Owner's manual p.4: top panel (picture)")
P.source("SPARE_F", "bigcommerce_5100055819__15188.1567106780.jpg", title="Spare channel fader 5100055819")

# ---- 2. scale helpers and body ---------------------------------------------------------------------------------------------
KX, KY = 0.99585, 0.99588
X = lambda x, t=0.3: photo(R2(x * KX), "TOP", "straight top render", t)
Y = lambda y, t=0.3: photo(R2(y * KY), "TOP", "straight top render", t)
S = lambda s, t=0.3, src="TOP": photo(R2(s * KX), src, "straight top render", t)
XY = lambda x, y, t=0.3: (X(x, t), Y(y, t))
fx = lambda x, t=0.3: photo(R2(x - 1.1), "FRONT", "straight front render", t)
rx = lambda x, t=0.3: photo(R2(528.9 - x), "REAR", "straight rear render", t)
H0 = 52.0
fz = lambda v, t=0.3: photo(R2(H0 - v), "FRONT", "straight front render", t)
rz_ = lambda v, t=0.3: photo(R2(H0 - v), "REAR", "straight rear render", t)
FR = lambda s, t=0.3: photo(s, "FRONT", "straight front render", t)
RE = lambda s, t=0.3: photo(s, "REAR", "straight rear render", t)
seen = lambda v, src, what, t=0.4: photo(v, src, what, t)
hero = lambda v, what, t=0.4: photo(v, "HERO+PART4", what, t)

W = photo(527.8, "TOP+FRONT", "top face; the lower rim of the slab is 1.1 mm wider on each side and gives the published 530", 0.4)
D = photo(386.4, "TOP", "top face; the circles of the panel are round at this depth", 0.4)
H = photo(H0, "FRONT+REAR", "top face above the desk, both straight pictures and five solved pictures", 0.5)
FOOT = photo(2.3, "FRONT+PART1", "feet below the case, read on the front, the rear and the low close-up", 0.5)
SEAM = photo(27.0, "FRONT+REAR", "joint between the upper slab and the lower case, desk = 0", 0.4)
w_, d_, h_ = float(W), float(D), float(H)
P.identity = dict(
    brand="Roland",
    model="DJ-505",
    maker="Roland",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2017, "HERO", "launch news of August 2017 on the page of this picture", 0),
    status="discontinued or no longer listed as new (not checked with the maker)",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(1.0, "corners look sharp on every picture, a hairline of light on the edge", 0.5),
    published=dict(width_mm=pub(530, "SPEC"), depth_mm=pub(402, "SPEC"), height_mm=pub(73, "SPEC"), weight_kg=pub(3.5, "SPEC")),
    measured=dict(
        slab_bottom_rim_width_mm=FR(530.0, 0.4),
        slab_height_mm=FR(25.0, 0.4),
        depth_over_knob_and_cord_hook_mm=photo(402.5, "TOP", "386.4 top face + 8.6 front knob + 7.5 cord hook", 0.8),
        height_over_knobs_mm=photo(71.8, "FRONT+PART2+PART4+PART5", "top face 52 + mixer knob 19.8; the maker says 73", 0.7),
    ),
    feet=dict(count=6, w_mm=29, centres_mm=None),
    engine=dict(
        body_color="#19191b",
        face_color="#19191b",
        top_color="#1e1e21",
        legend_color="#e8e8ec",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="slab, lower case", material="ABS (est)", finish="fine matt texture", color="#19191b", src="PART1"),
    dict(
        part="deck panels",
        material="painted panel (est)",
        finish="matt, a touch lighter and warmer than the case",
        color="#222225",
        src="PART2",
    ),
    dict(
        part="mixer panel and TR-S band", material="painted panel (est)", finish="matt, near black", color="#19191c", src="PART4"
    ),
    dict(part="jog plate", material="aluminium (est)", finish="round brushed, dark brown-black", color="#2a2728", src="PART2"),
]
P.specs = dict(power="AC adaptor PSB-1U, 2,000 mA", weight_kg=3.5, channels=2, decks_controlled=4)
P.io = [
    dict(panel="rear", what="Kensington slot", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MIDI OUT, 5-pin DIN", count=1),
    dict(panel="rear", what="MIC IN, 6.35 mm", count=1),
    dict(panel="rear", what="INPUT CH 1 and CH 2, RCA pair with phono ground", count=2),
    dict(panel="rear", what="MASTER OUT 1, XLR male, pair", count=1),
    dict(panel="rear", what="MASTER OUT 2, RCA pair", count=1),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS, pair", count=1),
    dict(panel="rear", what="DC IN", count=1),
    dict(panel="front", what="PHONES 6.35 mm and 3.5 mm", count=2),
]
P.check("overall width: lower rim of the slab, top scale taken from the round prints", 530.0, 530, "SPEC", 0.5)
P.check("overall depth: top face + front knob + cord hook", 402.5, 402, "SPEC", 0.5)
P.check("overall height: top face + mixer knob with its raised pointer", 71.8, 73, "SPEC", 2.0)
P.check("roundness of the printed circles on the top picture (width : depth x 100)", 99.95, 100, "TOP", 0.3)

# ---- 3. case ---------------------------------------------------------------------------------------------------------------
CASE, DARK, GREEN, RED, WHITE = "#19191b", "#0d0d0f", "#19e07a", "#ff2a22", "#e8e8ec"
YS = 66.0 * KY  # rear edge of the deck and mixer panels
RIM = 2.3
P.part(
    "slab",
    "Upper case: flat slab with the front, rear and end walls",
    "chassis",
    dict(w=W + 2.2, d=D, h=H - SEAM),
    dims=dict(
        top_width=W,
        bottom_width=FR(530.0),
        end_wall_lean_out=FR(1.1, 0.2),
        pocket_w=w_ - 2 * RIM,
        pocket_d=d_ - 2 * RIM,
        pocket_depth=est(2.0, "usual thickness of a let-in panel", 0.7),
        rim_w=S(2.3, 0.3),
    ),
    profile=dict(
        kind="outline",
        pts=[[-1.1, 27.0], [528.9, 27.0], [527.8, 52.0], [0, 52.0]],
        base="the desk; the slab starts at the joint",
        c="photo",
        src="FRONT+REAR",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=CASE,
    finish="fine matt texture, sharp edges",
    detail=[
        "One flat slab over the whole plan, 25 mm high; both ends lean out 1.1 mm toward the bottom.",
        "The deck and mixer panels are let in: a rim 2.3 mm wide stays on both ends and at the front. Behind the panels the TR-S band is part of the same surface up to the edges.",
        "White maker and partner names stand on all four walls: blank zones.",
    ],
    refs=[
        ("PART1", "front right corner with rim, joint and lower case"),
        ("FRONT", "outline"),
        ("REAR", "outline"),
        ("SHOP_L", "left end on a used unit"),
    ],
    build=["Extrude the outline over the depth.", "Pocket for the panels.", "0.5 mm chamfer on the upright edges."],
    unknown=["wall thickness", "lean of the front and rear wall (drawn upright)"],
)
P.place("slab", "body", w_ / 2, d_ / 2, 0)
XJ0, XJ1 = 18.1, 38.7  # x of the left end plane of the lower case at the joint and at the bottom
XW0, XW1 = -1.1, 19.4  # same for the rear wall
_h, _c = round(27.0 - 2.3, 2), w_ / 2
P.part(
    "lower_case",
    "Lower case with slanted ends",
    "panel",
    dict(
        w=photo(R2(w_ - 2 * XJ0), "FRONT+PART1", "at the joint", 0.6),
        d=photo(383.4, "PART1+TOP", "top face depth less the rear wall", 1.5),
        h=SEAM - FOOT,
    ),
    dims=dict(
        width_at_joint=FR(R2(w_ - 2 * XJ0), 0.6),
        width_at_bottom=FR(R2(w_ - 2 * XJ1), 0.8),
        end_slope_from_upright_deg=FR(39.8, 1.5),
        joint_groove_h=FR(0.4, 0.2),
        step_under_slab=FR(19.2, 0.6),
    ),
    profile=dict(
        kind="outline",
        pts=[
            [XJ0 - _c, _h],
            [XJ1 - _c + 0.4, 0.3],
            [XJ1 - _c + 0.9, 0],
            [_c - XJ1 - 0.9, 0],
            [_c - XJ1 - 0.4, 0.3],
            [_c - XJ0, _h],
        ],
        base="underside of the case, 2.3 mm above the desk",
        c="photo",
        src="FRONT+PART1",
        tol=0.7,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=CASE,
    finish="fine matt texture",
    detail=[
        "The front is flush with the slab; a fine dark joint runs along it at 27 mm.",
        "Both ends lean in: 20.6 mm over 24.7 mm of height. The low close-up shows the same section at least over the first 39 mm from the front; it is drawn so up to the rear wall.",
        "The slab hangs over the end of this case by 19 mm.",
    ],
    refs=[
        ("FRONT", "front outline"),
        ("PART1", "right end at the front, along the end wall"),
        ("HERO", "front right"),
        ("SHOP_L", "left end"),
    ],
    build=["Pull the outline along the depth, 0.5 mm soft edge at the bottom front."],
    unknown=["underside: screws, vents, label (no picture found)", "whether the ends stay the same all the way to the rear"],
)
P.place("lower_case", "lower_case", w_ / 2, R2(383.4 / 2 + 3.0), 2.3)
P.part(
    "rear_wall",
    "Rear wall panel with cut lower corners",
    "panel",
    dict(w=RE(530.0, 0.5), d=est(3.0, "thin bright edge on the used unit, no straight measure", 1.0), h=SEAM - FOOT),
    dims=dict(width_at_bottom=RE(R2(w_ - 2 * XW1), 0.8), corner_cut_w=RE(20.5, 0.5)),
    profile=dict(
        kind="outline",
        pts=[[XW0 - _c, _h], [XW1 - _c, 0], [_c - XW1, 0], [_c - XW0, _h]],
        base="underside of the case, 2.3 mm above the desk",
        c="photo",
        src="REAR+SHOP_R",
        tol=0.7,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=CASE,
    finish="fine matt texture",
    detail=[
        "Seen from the rear the wall is one piece from the top face to the bottom, without a joint line: model it together with the rear face of the slab.",
        "It is wider than the lower case in front of it, so its slanted corners stand out as thin wings behind the ends.",
    ],
    refs=[("REAR", "outline"), ("SHOP_R", "wing at the corner"), ("REAL_R", "from above")],
    build=["Pull the outline 3 mm deep.", "Join it with the rear face of the slab."],
    unknown=["true thickness"],
)
P.place("rear_wall", "rear_wall", w_ / 2, 1.5, 2.3)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=FR(29.0, 0.4),
        d=est(
            14.6,
            "the maker's DJ-202 has feet of the same width, a long round pad 30.1 x 14.6 mm on its photo from below; not seen on this unit",
            8,
        ),
        h=FOOT + 0.6,
        corner_r=est(7.2, "same", 3),
    ),
    dims=dict(collar_w=FR(32, 0.6), collar_h=est(0.6, "thin lighter line between case and foot", 0.3)),
    profile=dict(
        kind="inset", inset=[[0.3, 0], [0, 0.3], [0, 2.9]], r=7.2, base="the desk", c="photo", src="FRONT+REAR", tol=0.4
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    detail=["Only the width is seen on this unit, 29 mm on the front and the rear picture."],
    refs=[("FRONT", "three feet in a row"), ("REAR", "three feet in a row")],
    build=["Long pad with round ends let 0.6 mm into the case."],
    unknown=["shape seen from below", "distance from the front and rear edge"],
)
for n, x in (("left", 83.0), ("middle", 265.25), ("right", 447.0)):
    for m, y in (("rear", 32.0), ("front", 352.0)):
        P.place(
            "foot",
            f"foot_{m}_{n}",
            fx(x, 0.4),
            est(y, "no picture from below; three feet show at the front and three at the rear", 15),
            0,
            parent="lower_case",
        )


def plate(id, name, x0, x1, y0, y1, colour, refs, **kw):
    P.part(
        id,
        name,
        "plate",
        dict(
            w=photo(R2(x1 - x0), "TOP", "seams on the top picture", 0.4),
            d=photo(R2(y1 - y0), "TOP", "seams on the top picture", 0.4),
            h=est(2.0, "usual thickness of a let-in panel", 0.7),
            corner_r=0.3,
        ),
        look=dict(type="plate"),
        material="plastic or painted sheet (est)",
        colour=colour,
        finish="matt",
        refs=refs,
        build=["Flat plate, one opening for each control, then the white print."],
        **kw,
    )
    P.place(id, id, R2((x0 + x1) / 2), R2((y0 + y1) / 2), h_ - 2.0, parent="body")


E0, E1, M0, M1, BY = RIM, w_ - RIM, 206.45 * KX, 323.0 * KX, d_ - RIM
plate(
    "trs_band",
    "TR-S band along the rear",
    E0,
    E1,
    RIM,
    YS - 0.25,
    "#1a1a1d",
    [("TOP", "layout"), ("PART5", "close up"), ("REAL_M", "unlit")],
    detail=[
        "On the real unit this is the top of the slab itself: no seam at its ends and rear. It is a plate here only so that its openings can be cut.",
        "The groove toward the panels in front is about 1 mm wide and dark.",
    ],
)
plate(
    "deck_panel_l",
    "Left deck panel",
    E0,
    M0 - 0.25,
    YS + 0.25,
    BY,
    "#222225",
    [("TOP", "layout"), ("PART3", "close up"), ("SHOP_F", "used unit")],
)
plate(
    "mixer_panel",
    "Mixer panel",
    M0 + 0.25,
    M1 - 0.25,
    YS + 0.25,
    BY,
    "#19191c",
    [("TOP", "layout"), ("PART4", "close up"), ("REAL_M", "unlit")],
    detail=["Darker than the deck panels next to it."],
)
plate(
    "deck_panel_r",
    "Right deck panel",
    M1 + 0.25,
    E1,
    YS + 0.25,
    BY,
    "#222225",
    [("TOP", "layout"), ("PART2", "close up"), ("REAL_M", "unlit")],
    detail=["Same layout as the left one, moved by 319.8 mm, not mirrored."],
)

# ---- 4. pieces on the top --------------------------------------------------------------------------------------------------
KNOB = [[6.4, 0.7], [7.0, 0.7], [7.0, 2.6], [6.7, 3.0], [6.1, 3.3], [5.2, 18.8], [4.95, 19.4], [0, 19.4]]
KNOBS = dict(
    size=lambda: dict(
        dia=hero(12.2, "body above the skirt"),
        skirt_dia=hero(14.0, "skirt"),
        h=photo(19.4, "PART2+PART4+PART5", "MASTER knob met from three solved pictures; single pictures 18.8 to 19.4", 0.4),
        top_dia=hero(9.9, "flat of the top", 0.3),
    )
)


def knob(id, name, cap, style, finish, refs, pointer=True, kind="knob", **kw):
    dims = dict(
        skirt_h=hero(2.3, "skirt edge"),
        body_dia_bottom=hero(12.2, "at 3.3 mm"),
        body_dia_top=hero(9.9, "flat of the top", 0.3),
        flutes=seen(18, "PART4", "counted on half the body, doubled", 3),
    )
    if pointer:
        dims.update(
            pointer_w=S(1.15, 0.2),
            pointer_len=S(5.2, 0.4),
            pointer_rises_above_cap=est(0.35, "raised white rib on the top, seen edge on", 0.15),
        )
    P.part(
        id,
        name,
        kind,
        KNOBS["size"](),
        dims=dims,
        look=dict(type=kind, style=style, cap_color=cap, body_color="#0c0c0d", ribs=18),
        profile=dict(kind="revolve", rz=KNOB, base="top face", c="photo", src="REAR+PART4", tol=0.4),
        material="plastic",
        colour="#0c0c0d",
        finish=finish,
        refs=refs,
        motion=(
            dict(kind="rotate", axis="z", range_deg=S(300, 3))
            if kind == "knob"
            else dict(kind="rotate and push", axis="z", range_deg=None)
        ),
        build=["Revolve the outline.", "Cut the flutes from the skirt up to the top edge.", "Flat top with a thin bright edge."]
        + (
            ["White rib from the middle of the top to the edge; it runs down the front of the body as a thin line."]
            if pointer
            else []
        ),
        mount="push fit on a shaft (not seen)",
        unknown=["shaft"],
        **kw,
    )


knob(
    "knob_gloss",
    "Rotary knob, gloss, spun top",
    "#2a2a2c",
    "knob_pointer fluted",
    "gloss black, spun top face, white pointer",
    [("PART4", "TRIM, MASTER, BOOTH and MIXING close up"), ("PART5", "FX knobs"), ("REAR", "side outline")],
    detail=["The deep flutes flash on the gloss body; the top face is spun like metal."],
)
knob(
    "knob_matt",
    "Rotary knob, matt",
    "#1a1a1c",
    "knob_pointer fluted",
    "matt black rubber-like body, matt top, white pointer",
    [("PART4", "HI, MID, LOW, FILTER and TR/SAMPLER LEVEL close up"), ("PART2", "same knobs"), ("TOP", "plan")],
    detail=["Same shape as the gloss knob, shallower look because of the matt skin."],
)
knob(
    "knob_endless",
    "Encoder knob, gloss, no pointer",
    "#2a2a2c",
    "encoder fluted",
    "gloss black, spun top face, no pointer",
    [("PART5", "browse and BEATS knobs"), ("PART4", "browse knob"), ("TOP", "plan")],
    pointer=False,
    kind="encoder",
    detail=["Browse (press to go into a folder) and BEATS."],
)
P.part(
    "knob_value",
    "VALUE encoder knob",
    "encoder",
    dict(dia=RE(13.0), h=hero(11.0, "domed top; edge at 10.2", 0.6), top_dia=RE(12.4)),
    look=dict(type="encoder", style="encoder smooth", cap_color="#1c1c1e", body_color="#131314"),
    dims=dict(knurl_band_h=RE(1.8, 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[6.2, 0.5], [6.5, 0.5], [6.4, 8.4], [6.3, 10.0], [5.8, 10.4], [3.5, 10.8], [0, 11.0]],
        base="top face",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="rubber coated plastic (est)",
    colour="#141415",
    finish="matt, slightly domed top",
    detail=["Smooth side; only the uppermost 2 mm carry a fine knurl."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None),
    refs=[("REAR", "side outline"), ("PART5", "close up"), ("TOP", "plan")],
    build=["Revolve the outline.", "Fine vertical grooves in the top band."],
    unknown=["whether it can be pressed (the manual says turn)"],
)
P.part(
    "knob_small",
    "Small knob (LEVEL, ATTACK, TUNE, DECAY)",
    "knob",
    dict(dia=RE(11.8), h=hero(13.7, "single pictures 13.45 and 14.3", 0.5), top_dia=RE(9.3)),
    look=dict(type="knob", style="knob_pointer", cap_color="#1c1c1e", body_color="#131314"),
    dims=dict(
        pointer_w=S(1.0, 0.2),
        pointer_len=S(2.4, 0.3),
        pointer_rises_above_cap=est(0.05, "printed or inlaid mark", 0.05),
        knurl_band_h=RE(1.8, 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[5.6, 0.5], [5.9, 0.5], [5.8, 2.0], [4.9, 12.3], [4.6, 13.4], [0, 13.7]],
        base="top face",
        c="photo",
        src="REAR+PART5",
        tol=0.4,
    ),
    material="rubber coated plastic (est)",
    colour="#141415",
    finish="matt",
    detail=["Smooth cone, fine knurl round the top edge, short white mark at the edge of the top and down the side."],
    motion=dict(kind="rotate", axis="z", range_deg=S(300, 5)),
    refs=[("REAR", "side outline"), ("HERO", "four knobs"), ("REAL_M", "used unit")],
    build=["Revolve the outline.", "Fine grooves in the top band.", "White mark."],
    unknown=["shaft"],
)
OFF = "Off, the key is dark smoke-grey and only its edge shows as a lighter frame; on the real unlit unit the dark top almost merges with it."


def key(id, name, ow, od, h, foot, top, dark, colour, where, refs, r=0.8, **kw):
    """translucent key in its opening: sloping glowing sides, dark printed field on the top. ow, od = opening; foot, top, dark = [w, d] of the key itself"""
    look = kw.pop("look", {})
    ix, iy = (foot[0] - top[0]) / 2, (foot[1] - top[1]) / 2
    wedge = [
        dict(
            side=[
                [q * foot[1] / 2, 0.3],
                [q * (foot[1] / 2 + 3), 0.3],
                [q * (foot[1] / 2 + 3), h + 1.5],
                [q * (foot[1] / 2 - iy * (h + 1.2) / (h - 0.3)), h + 1.5],
            ],
            w=60,
            cut=True,
        )
        for q in (-1, 1)
    ]
    P.part(
        id,
        name,
        "button",
        dict(
            w=hero(foot[0], "foot of the key", 0.3),
            d=hero(foot[1], "foot of the key", 0.3),
            h=hero(h, "height of the edge on the solved pictures", 0.25),
            corner_r=S(r, 0.3),
        ),
        dims=dict(
            opening_w=S(ow),
            opening_d=S(od),
            opening_corner_r=S(r + 0.3, 0.3),
            top_w=hero(top[0], "top edge", 0.3),
            top_d=hero(top[1], "top edge", 0.3),
            dark_top_w=hero(dark[0], "dark field", 0.3),
            dark_top_d=hero(dark[1], "dark field", 0.3),
        ),
        look=dict(dict(type="button", style="framed", light=colour), **look),
        light=dict(colour=colour, where=where),
        material="translucent plastic with a dark printed field",
        colour="#3a3b3e",
        finish="satin body, gloss dark field",
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="HERO+PART4",
            tol=0.3,
            solids=[dict(inset=[[0, -1.0], [0, 0.3], [R2(ix), h]], w=foot[0], d=foot[1], r=r, colour=colour, glow=0.45)]
            + wedge
            + [dict(box=[dark[0], dark[1], 0.06], r=0.5, at=[0, 0, h - 0.01], colour=DARK)],
        ),
        detail=kw.pop("detail", [])
        + ["The key fills its opening nearly to the long sides; at both short ends a dark gap of about 0.7 mm stays.", OFF],
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
        refs=refs,
        build=[
            "Rounded box of clear smoke plastic, long sides sloping in by %.1f mm, short sides by %.1f mm." % (iy, ix),
            "Dark field on the top.",
            "Light from below.",
        ],
        **kw,
    )


KH = 1.6
WK = (22.75, 7.72, KH, [21.2, 7.4], [20.4, 5.4], [19.5, 4.45])
key(
    "key_wide",
    "Wide key, green (SHIFT, SYNC, KEY LOCK, LOAD, AUTO LOOP)",
    *WK,
    GREEN,
    "body glows green, top field stays dark",
    [("PART2", "SHIFT and SYNC close up"), ("PART4", "LOAD, KEY LOCK, AUTO LOOP"), ("TOP", "plan"), ("SHOP_F", "unlit")],
)
key(
    "key_wide_fx",
    "Wide key, red (FX ON, TAP)",
    *WK,
    RED,
    "body glows red, dim when the effect is off",
    [("PART2", "four keys close up"), ("PART5", "FX 1 keys"), ("TOP", "plan")],
    same_as="key_wide",
)
for i, n, c in ((1, "HOT CUE", "#e8e6ff"), (2, "ROLL", "#22d2f0"), (3, "TR", "#ff3020"), (4, "SAMPLER", "#8a7bff")):
    key(
        f"key_mode_{i}",
        f"Wide key, pad mode {n}",
        *WK,
        c,
        "body glows in the colour of the mode, many colours possible",
        [("PART2", "four mode keys close up"), ("PART3", "left deck"), ("TOP", "plan")],
        same_as="key_wide",
    )
key(
    "key_small",
    "Small key, green",
    13.63,
    7.69,
    KH,
    [12.2, 7.4],
    [11.5, 5.3],
    [10.35, 4.25],
    GREEN,
    "body glows green, top field stays dark",
    [("PART5", "TR-S keys and CH ASSIGN keys"), ("PART4", "loop keys"), ("TOP", "plan"), ("REAL_M", "unlit")],
)
key(
    "key_cue_mix",
    "Headphone CUE key",
    21.2,
    6.5,
    KH,
    [19.7, 6.2],
    [18.9, 4.4],
    [18.0, 3.5],
    GREEN,
    "body glows green, top field stays dark",
    [("PART4", "three keys close up"), ("PART2", "right CUE key"), ("TOP", "plan")],
)


def lit(id, name, w, d, h, r, colour, off, refs, **kw):
    solids = kw.pop("solids")
    kind = kw.pop("kind", "button")
    look = kw.pop("look", {})
    P.part(
        id,
        name,
        kind,
        dict(w=S(w), d=S(d), h=hero(h, "height of the edge on the solved pictures"), corner_r=S(r, 0.4)),
        dims=dict(
            dict(
                opening_w=S(w + 0.8), opening_d=S(d + 0.8), opening_corner_r=S(r + 0.4, 0.4), top_bevel=est(0.4, "soft edge", 0.2)
            ),
            **kw.pop("dims", {}),
        ),
        look=dict(dict(type="button", style="rect lit_full", light=colour), **look),
        light=dict(colour=colour, where="the whole key glows, brightest in the middle"),
        material="milky translucent plastic",
        colour=off,
        finish="satin",
        profile=dict(kind="solids", base="top face", c="photo", src="PART5+HERO", tol=0.4, solids=solids),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
        refs=refs,
        **kw,
    )


def step_solids(c):
    return [
        dict(inset=[[0, -1.0], [0, 0.3], [0.03, 0.55], [0.25, 0.8]], w=9.1, d=15.9, r=0.5, colour="#dfe3e0", glow=0.12),
        dict(box=[7.6, 13.0, 0.03], r=0.4, at=[0, 0.4, 0.79], colour=c, glow=1.0),
    ]


for i, (n, c) in enumerate((("1 to 4", "#ff3a2a"), ("5 to 8", "#ff9a3c"), ("9 to 12", "#ffd84a"), ("13 to 16", "#e6e4ff"))):
    lit(
        f"key_step_{i + 1}",
        f"Step key {n}",
        9.14,
        15.97,
        0.8,
        0.5,
        c,
        "#e9e9e2",
        [("PART5", "sixteen keys close up"), ("TOP", "plan"), ("REAL_M", "unlit: light cream")],
        solids=step_solids(c),
        look=dict(cap_color="#e9e9e2"),
        dims=dict(
            top_w=hero(9.05, "top edge", 0.3),
            top_d=hero(15.4, "top edge", 0.3),
            frame_w=hero(0.8, "clear frame round the lit field", 0.3),
        ),
        detail=[
            "A low, solid block of clear plastic; the lit field shines through its flat top and leaves a clear frame of about 0.8 mm, wider at the rear edge.",
            "All sixteen are the same moulding; the LED below gives the colour. Unlit they are light cream.",
        ],
        build=["Low rounded box of clear plastic, milky lit field just below the top, light behind it."],
        **({} if i == 0 else dict(same_as="key_step_1")),
    )
lit(
    "key_start",
    "START/STOP key",
    16.0,
    9.9,
    0.9,
    0.5,
    "#2ce890",
    "#e9e9e2",
    [("PART5", "close up"), ("TOP", "plan"), ("REAL_M", "unlit: light cream")],
    look=dict(cap_color="#e9e9e2"),
    detail=["Same build as the step keys: clear frame round the lit field, a wider clear strip along the rear edge."],
    build=["Low rounded box of clear plastic, milky lit field just below the top, light behind it."],
    solids=[
        dict(inset=[[0, -1.0], [0, 0.4], [0.25, 0.9]], w=15.93, d=9.86, r=0.5, colour="#dfe3e0", glow=0.12),
        dict(box=[14.2, 7.4, 0.03], r=0.4, at=[0, 0.4, 0.89], colour="#2ce890", glow=1.0),
    ],
)
PADC = ["#e8606a", "#f08a78", "#7c86f0", "#e2ea62", "#3fe0a0", "#c884f0", "#6aa8f8", "#c678ee"]
for i, c in enumerate(PADC):
    lit(
        f"pad_{i + 1}",
        f"Performance pad {i + 1}",
        22.0,
        22.0,
        1.95,
        2.0,
        c,
        "#e4e2d6",
        [("PART3", "left pads close up"), ("PART1", "right pads, low view"), ("TOP", "plan"), ("SHOP_F", "unlit: cream")],
        kind="pad",
        look=dict(type="performance_pad", style="pad_rgb", photo_color="#e4e2d6"),
        dims=dict(
            opening_w=S(23.4),
            opening_d=S(23.4),
            opening_corner_r=S(2.2, 0.4),
            side_lean=est(0.5, "sides lean in a little", 0.3),
            pitch=S(26.15, 0.1),
        ),
        solids=[dict(inset=[[0, -1.0], [0.1, 1.0], [0.4, 1.7], [1.1, 1.95]], w=21.91, d=21.91, r=2.0, colour=c, glow=0.8)],
        detail=[
            "Soft milky silicone, flat top, rounded edge. Each pad can take any colour; the picture shows the colours given here.",
            "Unlit all eight are the same warm cream.",
        ],
        build=["Rounded box, edge radius about 1 mm."],
        **({} if i == 0 else dict(same_as="pad_1")),
    )


def ringkey(id, name, dia, top, h, colour, opening, refs, extra=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=S(dia), h=hero(h, "height of the edge on the solved pictures")),
        dims=dict(opening_dia=S(opening), top_print_dia=S(top), top_bevel=est(0.4, "light edge", 0.2), **kw.pop("dims", {})),
        look=dict(type="button", style="round_icon", light=colour, hole_dia=R2(opening * KX)),
        light=dict(colour=colour, where="ring glows, the dark disc on the top stays dark"),
        material="translucent plastic with a dark printed disc",
        colour="#3a3b3e",
        finish="satin",
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="PART2+TOP",
            tol=0.4,
            solids=[
                dict(cyl=[R2(dia * KX), h], bevel=0.35, colour=colour, glow=0.5),
                dict(cyl=[R2(top * KX), 0.06], at=[0, 0, h - 0.01], colour=DARK),
            ]
            + list(extra),
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
        refs=refs,
        build=["Round key of clear plastic, dark disc on the top, light from below."],
        detail=[OFF] + kw.pop("detail", []),
        **kw,
    )


ringkey("key_clear", "CLEAR key", 11.6, 9.4, 1.8, RED, 12.3, [("PART5", "close up"), ("HERO", "at an angle"), ("TOP", "plan")])
ringkey("key_slip", "SLIP key", 12.8, 9.3, 1.8, GREEN, 13.5, [("PART2", "close up"), ("PART4", "right deck"), ("TOP", "plan")])
ringkey(
    "key_deck",
    "DECK 3 / DECK 4 key",
    11.63,
    9.4,
    2.4,
    RED,
    16.05,
    [("PART2", "close up with its dished ring"), ("PART4", "left deck"), ("TOP", "plan")],
    detail=["Stands in a round dish 16 mm wide with a glossy rolled edge, 17 mm outside."],
)
P.part(
    "deck_dish",
    "Dish round the DECK key",
    "ring",
    dict(dia=S(17.2), h=est(2.2, "0.3 mm rim above the panel, floor below it", 0.6)),
    dims=dict(inner_dia=S(12.4)),
    look=dict(type="ring"),
    material="ABS (est)",
    colour="#0f0f10",
    finish="gloss",
    profile=dict(
        kind="solids",
        base="1.9 mm below the top face",
        what="ring with a floor that dips toward the key",
        c="photo",
        src="PART2",
        tol=0.5,
        solids=[
            dict(rz=[[6.2, 0], [7.95, 0], [7.95, 1.9], [8.6, 1.9], [8.4, 2.2], [7.8, 2.2], [6.6, 0.6], [6.2, 0.6], [6.2, 0]])
        ],
    ),
    refs=[("PART2", "right deck"), ("PART4", "left deck")],
    build=["Revolve the outline."],
    unknown=["depth of the dish"],
)


def big(id, name, w, d, h, colour, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=S(w),
            d=S(d),
            h=hero(h, "read against the built model in the low close-up; the front picture gave more, 1.8 to 2.7", 0.6),
            corner_r=S(0.9, 0.3),
        ),
        dims=dict(opening_w=S(24.9), opening_d=S(kw.pop("od")), opening_corner_r=S(1.4, 0.4), edge_bevel=S(0.7, 0.2)),
        look=dict(type="button", style="transport", light=colour, cap_color="#101012"),
        light=dict(colour=colour, where="only the sign glows"),
        material="black gloss plastic",
        colour="#101012",
        finish="high gloss; the top picture shows spun-metal like reflections",
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="PART2+PART3",
            tol=0.4,
            solids=[dict(inset=[[0, -1.0], [0, h - 0.7], [0.7, h]], w=R2(w * KX), d=R2(d * KY), r=0.9, colour="#101012")],
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a switch", 0.3)),
        refs=refs,
        build=[
            "Rounded box with a 0.7 mm bevel, gloss black.",
            "Dark gap about 1 mm all round.",
            "Glowing sign let into the top.",
        ],
        **kw,
    )


big(
    "key_cue",
    "CUE key",
    22.4,
    18.6,
    1.4,
    "#ff8a1a",
    [("PART2", "close up"), ("PART3", "left deck"), ("TOP", "plan"), ("REAL_M", "unlit")],
    od=20.2,
    detail=["CUE glows orange in cut letters; below it a white field with a dark 'to start' sign."],
)
big(
    "key_play",
    "PLAY/PAUSE key",
    23.1,
    19.6,
    1.4,
    "#1fe082",
    [("PART3", "close up"), ("PART4", "right deck"), ("TOP", "plan"), ("REAL_F", "used unit")],
    od=21.0,
    detail=["Play sign, slash and pause sign glow green."],
)

# jog
RB, RT, HJ = 72.0, 64.6, 15.8
lean = 6.9 / 15.5
SC = [[-9.25, -1.5], [9.25, -1.5], [6.4, 14.0], [5.6, 14.8], [-5.6, 14.8], [-6.4, 14.0]]  # outer edge of a scoop on the wall
FL = [[-7.2, -1.5], [7.2, -1.5], [4.5, 12.4], [3.9, 13.0], [-3.9, 13.0], [-4.5, 12.4]]  # its floor
scoops, SD, NS = [], 2.0, 4
for k in range(20):
    a = math.radians(10 + 18 * k)
    s_, c_ = math.sin(a), math.cos(a)
    for m in range(NS):  # sloping side walls as four steps; model them as one flat slope
        f = (m + 0.5) / NS
        pts = [[round(p[0] + (q[0] - p[0]) * f, 2), round(p[1] + (q[1] - p[1]) * f, 2)] for p, q in zip(SC, FL)]
        scoops.append(
            dict(
                pts=pts,
                d=round(2 * SD * (m + 1) / NS, 2),
                at=[round(RB * s_, 3), round(RB * c_, 3), -0.6],
                axis=[round(-lean * s_, 4), round(-lean * c_, 4), 1],
                cut=True,
            )
        )
P.part(
    "jog_rim",
    "Jog wheel, rim with 20 finger scoops",
    "jog",
    dict(
        dia=photo(2 * RB, "TOP+PART2", "foot of the leaning wall", 1.2),
        top_dia=S(129.0, 0.6),
        h=photo(HJ, "PART1+PART2+PART4", "plate top met from the solved pictures at 15.5 to 16.0", 0.5),
        hub_dia=S(47.6, 0.3),
        recess_dia=S(148.0),
    ),
    dims=dict(
        opening_dia=S(157.0, 0.6),
        scoop_count=seen(20, "TOP", "counted on the unrolled rim", 0),
        scoop_pitch_deg=seen(18, "TOP", "unrolled rim", 0.2),
        first_scoop_deg=seen(
            10, "PART1+PART2", "from the front edge, counter-clockwise from above; 6 on the top picture, the wheel turns", 1
        ),
        scoop_w_bottom=hero(18.5, "outer edge at the foot", 0.8),
        scoop_w_top=hero(12.0, "outer edge at the top", 0.6),
        scoop_floor_w_bottom=hero(14.4, "floor", 0.6),
        scoop_floor_w_top=hero(8.3, "floor", 0.6),
        scoop_top_h=hero(13.0, "upper edge above the top face", 0.7),
        scoop_depth=est(2.0, "from the width of the sloping side walls, about 1.7 mm seen", 0.7),
        plate_seat_dia=S(124.6, 0.5),
    ),
    profile=dict(
        kind="solids",
        what="leaning wall with scoops, flat top ring",
        base="top face",
        c="photo",
        src="FRONT+REAR+TOP",
        tol=0.7,
        solids=[
            dict(
                rz=[
                    [0, -1.5],
                    [RB, -1.5],
                    [RB, -0.6],
                    [RT + 0.5, 14.9],
                    [RT - 0.2, 15.6],
                    [62.3, HJ],
                    [62.2, HJ - 0.6],
                    [0, HJ - 0.6],
                ]
            )
        ]
        + scoops,
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped metal",
        top_finish="metal",
        top_color="#2a2728",
        rim_color="#4b4d52",
        scallops=20,
        scallop_len_mm=10,
    ),
    material="plastic, metallic paint (est)",
    colour="#4b4d52",
    finish="satin dark silver-grey, fine sparkle",
    detail=[
        "The wall leans in by about 24 degrees; twenty scoops, wide at the foot and narrower at the top, open at the foot, each with a flat floor, sloping side walls 1.7 mm wide and upper corners of about 1.5 mm radius.",
        "The side is touch-free for scratching only on the plate: the metal plate feels the hand.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("PART1", "low view of the rim"),
        ("PART2", "right jog"),
        ("FRONT", "side outline"),
        ("REAR", "side outline"),
        ("SHOP_F", "used unit"),
    ],
    build=[
        "Revolve the outline.",
        "Cut twenty scoops along the leaning wall, edges rounded by 0.5 mm.",
        "Drop the plate into the top.",
    ],
    unknown=["true scoop depth", "gap to the ring below"],
)
P.part(
    "jog_plate",
    "Jog wheel, brushed metal plate",
    "jog",
    dict(dia=S(124.2, 0.5), h=est(0.7, "sheet let into the rim", 0.3)),
    dims=dict(hub_disc_dia=S(7.2, 0.3), hub_print_dia=S(47.4, 0.3)),
    look=dict(type="plate", style="metal", cap_color="#2a2728"),
    material="aluminium (est)",
    colour="#2a2627",
    finish="round brushed, dark brown-black, bright flash lines from the middle",
    detail=[
        "Bright bare metal print in the middle: disc, two broken rings, one fine ring with six pairs of legs, 36 bars.",
        "Capacitive touch surface.",
    ],
    profile=dict(
        kind="solids",
        base="seat in the rim",
        c="photo",
        src="TOP+PART2",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [61.85, 0], [61.85, 0.6], [61.7, 0.7], [0, 0.7]], metal=True, colour="#2a2627"),
            dict(cyl=[7.2, 0.1], at=[0, 0, 0.68], colour="#c9c9cc", metal=True),
        ],
    ),
    refs=[("PART2", "close up"), ("TOP", "plan"), ("REAL_M", "used unit")],
    build=["Disc, circular brushing.", "Etched pattern in bare metal, see the prints on the plate."],
)
P.part(
    "jog_ring",
    "Light ring round the jog",
    "ring",
    dict(dia=hero(156.0, "outer foot; the bright edge on top is 154.2", 0.6), h=hero(1.0, "bright edge near the outside", 0.3)),
    dims=dict(inner_dia=S(148.0, 0.5), led_count=seen(4, "TOP", "four glow spots", 0), led_deg=S(47, 2)),
    look=dict(type="ring"),
    light=dict(
        colour=GREEN, where="four spots at 47 degrees left and right of the rear and front; the ring carries the glow round"
    ),
    material="milky translucent plastic",
    colour="#8c9196",
    finish="satin light grey, a bright line on the edge",
    profile=dict(
        kind="solids",
        base="top face",
        what="slopes up from the wheel to a rounded edge, then down to the panel",
        c="photo",
        src="TOP+PART2",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [73.7, -1.5],
                    [78.0, -1.5],
                    [78.0, 0],
                    [77.6, 0.5],
                    [77.1, 1.0],
                    [76.7, 0.95],
                    [74.1, -0.1],
                    [73.7, -0.4],
                    [73.7, -1.5],
                ],
                colour="#8c9196",
            )
        ],
    ),
    refs=[("PART2", "ring close up"), ("PART4", "left ring"), ("TOP", "plan"), ("REAL_M", "unlit")],
    build=["Revolve the outline, light from four spots below."],
)
# faders
WIDE = [[-10.65, 0.8], [10.65, 0.8], [9.75, 16.0], [9.6, 16.3], [-9.6, 16.3], [-9.75, 16.0]]
NARROW = [[-4.5, 0.8], [4.5, 0.8], [3.0, 16.0], [2.85, 16.3], [-2.85, 16.3], [-3.0, 16.0]]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=S(21.4), d=S(9.0), h=hero(16.3, "top edge", 0.6), color="#1a1a1c", finish="satin", line=True, line_color="#eef0f2"
        )
    ),
    dims=dict(top_w=S(19.4), top_d=S(5.9), line_w=S(1.4, 0.2), base_above_panel=est(0.8, "small gap below the cap", 0.4)),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    profile=dict(kind="outline", wide=WIDE, narrow=NARROW, base="top face", c="photo", src="TOP+PART4", tol=0.4),
    detail=[
        "All four faces lean in. A white line 1.4 mm wide runs along the top in the long direction and down both narrow end faces, let into a fine groove.",
        "Sharp top edges with a bright hairline.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=S(45.4, 0.3)),
    refs=[("FRONT", "both outlines: both caps"), ("PART4", "three caps close up"), ("PART1", "crossfader")],
    build=["Body both outlines share.", "White line along the top and down the two narrow ends."],
    unknown=["fader stem"],
)
P.spare(
    "fader_cap",
    "5100055819",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/original/products/390984/114847/5100055819__15188.1567106780.jpg",
    "https://instrumentalparts.com/roland-dj-505-channel-fader-replacement-5100055819",
    "the channel fader with its circuit board (shop photo); fits below this cap",
)
_s = [[9.8, 0.8], [9.8, 3.3], [8.0, 3.6], [5.8, 4.6], [4.0, 6.5], [3.1, 9.0], [2.9, 11.3], [3.15, 12.4]]
SADDLE = _s + [[-a, b] for a, b in reversed(_s)]
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=S(18.0, 0.4),
            d=hero(19.6, "front lip to rear lip", 0.6),
            h=hero(12.4, "ridge", 0.5),
            color="#1c1c1e",
            finish="satin",
            line=True,
            line_color="#eef0f2",
        )
    ),
    dims=dict(
        line_w=S(1.3, 0.2),
        ridge_len=hero(16.4, "ridge", 0.4),
        ridge_depth=hero(6.3, "flat of the ridge", 0.4),
        end_edge_h=hero(3.3, "front lip", 0.6),
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1c1c1e",
    finish="satin, dark",
    profile=dict(
        kind="outline",
        wide=[[-9.0, 0.8], [9.0, 0.8], [8.2, 12.4], [-8.2, 12.4]],
        narrow=SADDLE,
        base="top face",
        c="photo",
        src="PART5+PART4",
        tol=0.7,
    ),
    detail=[
        "Saddle shape: a flat ridge 6.3 mm deep across the middle with the white line in it, hollow flanks to the front and the rear, thin lips at both ends."
    ],
    motion=dict(kind="slide", axis="y", travel_mm=S(60.3, 0.4)),
    refs=[("PART5", "left slider close up"), ("PART4", "from the front"), ("PART2", "right slider"), ("REAL_M", "used unit")],
    build=["Prism from the side outline across the width.", "White line on the ridge."],
    unknown=["slider stem"],
)
# displays
P.part(
    "tempo_display",
    "Four-digit red display with its dark window",
    "display",
    dict(w=S(34.5), d=S(17.2), h=est(0.3, "window about level with the band", 0.4)),
    dims=dict(
        opening_w=S(35.0), opening_d=S(17.6), digit_h=S(9.2, 0.3), digits=seen(4, "TOP", "counted", 0), dish_margin=S(1.0, 0.5)
    ),
    look=dict(type="display", style="segment", accent="#ff2a20", screen=dict(x=72.6, y=29.4, w=28, d=11)),
    light=dict(colour="#ff2a20", where="four seven-segment digits with points"),
    material="smoked acrylic",
    colour="#0b0a0b",
    finish="gloss",
    detail=[
        "Shows 128.0 on the pictures; unlit segments shimmer dark grey.",
        "The band dips softly toward the window all round.",
    ],
    refs=[("PART5", "close up"), ("TOP", "plan"), ("REAL_M", "off: plain black")],
    build=["Dark gloss plate.", "Seven-segment digits glowing from behind, slanted by about 5 degrees."],
    unknown=["depth of the soft dish round the window"],
)
ROWS = [R2((290.35 + 6.04 * i + dy) * KY) for i in range(6) for dy in (0, 2.3)]
COLS = [R2(x * KX) for x in (254.3, 261.3, 268.4, 275.3)]
MC = (264.8 * KX, 306.5 * KY)
CELL = ["#ff2030"] * 2 + ["#ff9a1c"] * 4 + ["#2cf08c"] * 6
P.part(
    "meter_window",
    "Level meter window with 48 cells",
    "lens",
    dict(w=S(40.4), d=S(44.2), h=est(0.3, "window about level with the panel", 0.3)),
    dims=dict(opening_w=S(40.8), opening_d=S(44.6), cell_w=S(2.0, 0.2), cell_d=S(1.9, 0.2)),
    look=dict(type="led_meter", style="gloss window"),
    light=dict(colour="#2cf08c", where="four columns, six pairs of cells each: 1 pair red, 2 pairs orange, 3 pairs green"),
    material="smoked acrylic",
    colour="#0a0a0b",
    finish="gloss",
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="TOP+PART4",
        tol=0.3,
        solids=[dict(box=[40.23, 44.02, 0.3], r=0.6)]
        + [
            dict(box=[2.0, 1.9, 0.05], at=[R2(x - MC[0]), R2(y - MC[1]), 0.29], colour=CELL[j], glow=1.0)
            for x in COLS
            for j, y in enumerate(ROWS)
        ],
    ),
    detail=[
        "Two cells of a pair stand 2.3 mm apart, the pairs 6.0 mm.",
        "Columns: channel 1, master left, master right, channel 2.",
    ],
    refs=[("PART4", "close up"), ("TOP", "plan"), ("REAL_M", "off")],
    build=["Dark gloss plate.", "48 glowing cells behind it."],
)

# ---- 5. sockets, switches and knobs on the front and rear ------------------------------------------------------------------------
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=RE(11.0), protrude=est(0.8, "low ring", 0.5)),
    dims=dict(hole_dia=est(6.5, "standard plug 6.35 mm", 0.2)),
    look=dict(type="socket", style="jack_6_35 black"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss ring",
    standard="jack-6.35",
    refs=[("REAR", "MIC IN and BOOTH OUT"), ("FRONT", "PHONES"), ("SHOP_R", "used unit")],
    build=["Ring with a round hole."],
)
P.part(
    "jack_35",
    "3.5 mm jack",
    "socket",
    dict(dia=FR(8.0), protrude=est(0.6, "low ring", 0.4)),
    dims=dict(hole_dia=est(3.6, "standard plug 3.5 mm", 0.1)),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic",
    colour="#0b0b0c",
    finish="gloss ring",
    standard="jack-3.5",
    refs=[("FRONT", "PHONES"), ("MAN8", "front panel picture")],
    build=["Ring with a round hole."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=RE(10.4), protrude=est(8.5, "usual length of a phono socket; seen from above on the used unit", 1.5)),
    dims=dict(
        barrel_dia=est(8.3, "standard phono socket", 0.2), collar_dia=RE(10.4), insert_dia=RE(6.2, 0.4), pitch=RE(14.1, 0.2)
    ),
    look=dict(type="socket", style="rca_white"),
    material="nickel plated barrel, coloured insert",
    colour="#c8c8c8",
    finish="bright metal",
    standard="rca-socket",
    refs=[("REAR", "all three pairs"), ("REAR2", "angled"), ("SHOP_R", "used unit")],
    build=[
        "Barrel, coloured insert, centre hole.",
        "INPUT pairs stand on one light-edged yoke with a screw between them; MASTER OUT 2 has round black collars.",
    ],
)
P.part(
    "rca_yoke",
    "Yoke plate of an INPUT pair",
    "label",
    dict(w=RE(26.3, 0.4), hgt=RE(16.5, 0.6), protrude=est(0.5, "flat bright edge on the picture", 0.3)),
    look=dict(type="label"),
    material="plastic (est)",
    colour="#8f9296",
    finish="light edge round a dark field",
    profile=dict(
        kind="solids",
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
        solids=[
            dict(cyl=[12.0, 0.5], at=[-7.05, 2.4, 0], colour="#a4a7ab"),
            dict(cyl=[12.0, 0.5], at=[7.05, 2.4, 0], colour="#a4a7ab"),
            dict(cyl=[8.0, 0.5], at=[0, -4.6, 0], colour="#a4a7ab"),
            dict(box=[13, 6.5, 0.5], at=[0, 0, 0], colour="#a4a7ab"),
        ],
    ),
    refs=[("REAR", "CH 1 and CH 2"), ("REAR2", "angled")],
    build=["Two rings and a lug round the screw, as one flat plate."],
)
P.part(
    "xlr",
    "XLR male socket",
    "socket",
    dict(dia=RE(22.0, 0.4), protrude=est(1.5, "thin round flange", 0.8)),
    dims=dict(cup_dia=RE(17.6, 0.5), pins=3, pin_dia=est(2.4, "XLR standard", 0.1), key_w=RE(5.4, 0.5)),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic",
    colour="#101011",
    finish="satin",
    standard="xlr-male-round",
    refs=[("REAR", "two sockets"), ("REAR2", "angled"), ("SHOP_R", "used unit")],
    build=["Round flange, deep cup, three gold pins, key at the top."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=RE(11.8), hgt=RE(10.6), recess=est(1.0, "sits just inside the wall", 0.8)),
    dims=dict(frame_w=RE(12.7), frame_h=RE(11.5)),
    look=dict(type="socket", style="usb_b"),
    material="metal shell, black tongue",
    colour="#b8b8ba",
    finish="bright shell",
    standard="usb-b-receptacle",
    refs=[("REAR", "socket"), ("REAR2", "angled"), ("MAN8", "rear panel picture")],
    build=["Opening with the shell just inside."],
)
P.part(
    "din5",
    "MIDI OUT, 5-pin DIN socket",
    "socket",
    dict(dia=RE(15.5), protrude=est(0.4, "about level with the wall", 0.4)),
    dims=dict(face_dia=RE(12.0), ring_dia=RE(18.0, 0.5), pins=5),
    look=dict(type="socket", style="din"),
    material="black plastic",
    colour="#0d0d0e",
    finish="satin",
    standard="din-5",
    refs=[("REAR", "socket"), ("REAR2", "angled"), ("MAN8", "rear panel picture")],
    build=["Round face with five holes on a half circle, key notch at the top."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=RE(3.7, 0.2), hgt=RE(8.0, 0.3), recess=est(4, "usual depth", 1.5)),
    look=dict(type="socket", style="kensington"),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR", "slot"), ("MAN8", "rear panel picture")],
    build=["Upright slot with round ends."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(w=RE(9.8), hgt=RE(11.8), recess=est(0.5, "about level with the wall", 0.5)),
    dims=dict(barrel_dia=RE(5.5, 0.4), pin_dia=RE(1.8, 0.4)),
    look=dict(type="socket", style="dc"),
    material="black plastic",
    colour="#131314",
    finish="satin",
    standard="dc-barrel",
    refs=[("REAR", "socket"), ("MAN8", "rear panel picture")],
    build=["Black block in a square opening, round hole with a metal pin."],
)
P.part(
    "ground",
    "PHONO GROUND terminal",
    "terminal",
    dict(dia=RE(10.4), protrude=est(9.0, "knurled thumb nut, seen from above on the used unit", 2)),
    look=dict(type="terminal", style="ground"),
    material="nickel plated metal",
    colour="#d6d6d8",
    finish="bright, knurled edge",
    refs=[("REAR", "terminal"), ("SHOP_R", "used unit")],
    build=["Knurled nut on a screw."],
)
P.part(
    "power_key",
    "POWER push button",
    "button",
    dict(w=RE(6.8), hgt=RE(11.8), protrude=est(3.0, "push-push switch in its outer place", 1.0)),
    dims=dict(opening_w=RE(8.7), opening_h=RE(14.0)),
    look=dict(type="switch", style="push", cap_color="#121213"),
    material="black plastic",
    colour="#121213",
    finish="satin, bright edge",
    refs=[("REAR", "button"), ("REAR2", "angled"), ("MAN8", "rear panel picture")],
    build=["Box with fine bevels in a dark opening."],
)
P.part(
    "sens_knob",
    "MIC SENS knob",
    "knob",
    dict(dia=RE(7.6), protrude=est(3.0, "low trimmer knob", 1.0)),
    dims=dict(cap_dia=RE(6.2)),
    look=dict(type="knob", style="smooth", body_color="#0e0e0f"),
    material="black plastic",
    colour="#0e0e0f",
    finish="satin",
    refs=[("REAR", "knob"), ("MAN8", "rear panel picture")],
    motion=dict(kind="rotate", axis="y", range_deg=RE(270, 20)),
    build=["Low cylinder with a pointer notch."],
)
P.part(
    "front_knob",
    "VOLUME and MIC LEVEL knob",
    "knob",
    dict(dia=FR(11.0), protrude=photo(8.6, "TOP+HERO", "stands out past the front edge on the top picture", 0.5)),
    dims=dict(recess_dia=FR(14.0), flutes=FR(18, 2), pointer_w=FR(1.0, 0.2)),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#5a5b5f", body_color="#17171a"),
    material="plastic",
    colour="#17171a",
    finish="black, spun top, white pointer",
    profile=dict(
        kind="solids",
        base="front wall",
        c="photo",
        src="FRONT+TOP",
        tol=0.5,
        solids=[
            dict(cyl=[14.0, 0.05], colour="#060607"),
            dict(cyl=[11.0, 8.6], bevel=0.5),
            dict(cyl=[9.6, 0.05], at=[0, 0, 8.58], colour="#5a5b5f", metal=True),
            dict(box=[1.0, 4.2, 0.2], at=[0, -2.9, 8.55], colour="#f0f0f2"),
        ],
    ),
    motion=dict(kind="rotate", axis="y", range_deg=FR(300, 10)),
    refs=[("FRONT", "both knobs"), ("PART3", "VOLUME"), ("PART1", "MIC LEVEL"), ("SHOP_L", "used unit")],
    build=["Fluted cylinder in a round dark recess.", "Spun top, white pointer."],
)


def switch(id, name, w, ow, steps, dx):
    P.part(
        id,
        name,
        "switch",
        dict(w=FR(w), hgt=FR(11.2), protrude=est(1.2, "lever about level with the frame", 0.8)),
        dims=dict(
            opening_w=FR(ow), opening_h=FR(6.7), lever_w=FR(4.6), lever_h=FR(5.4), positions=steps, frame_line_w=FR(0.3, 0.1)
        ),
        look=dict(type="switch", style="slide", shape="slide"),
        material="plastic",
        colour="#101011",
        finish="satin",
        profile=dict(
            kind="solids",
            base="front wall",
            c="photo",
            src="FRONT",
            tol=0.4,
            solids=[
                dict(box=[w, 11.2, 0.15], r=0.6, colour="#2a2a2d"),
                dict(box=[w - 0.7, 10.5, 0.2], r=0.4, colour="#19191b"),
                dict(box=[ow, 6.7, 0.22], r=0.3, colour="#050505"),
                dict(box=[4.6, 5.4, 1.2], r=0.4, bevel=0.3, at=[dx, 0, 0], colour="#3a3b3f"),
                dict(box=[0.7, 3.4, 0.08], at=[dx, 0, 1.19], colour="#f0f0f2"),
            ],
        ),
        motion=dict(kind="slide", axis="x", travel_mm=FR(3.0 * (steps - 1), 0.5)),
        refs=[("FRONT", "switch"), ("PART3", "front left"), ("MAN8", "front panel picture")],
        build=["Fine raised frame, dark opening, small lever with a white line."],
    )


switch("switch3_mid", "Three-way slide switch (CURVE)", 20.4, 11.0, 3, 0.0)
switch("switch3_left", "Three-way slide switch (channel input)", 20.6, 13.1, 3, -2.2)
switch("switch2", "Two-way slide switch (REVERSE)", 17.5, 9.0, 2, -0.7)


def screw(id, name, dia, colour, finish, refs):
    P.part(
        id,
        name,
        "screw",
        dict(dia=RE(dia, 0.3), h=est(1.6, "low round head", 0.5)),
        dims=dict(cross_w=RE(dia * 0.55, 0.4)),
        look=dict(type="screw"),
        material="steel",
        colour=colour,
        finish=finish,
        refs=refs,
        build=["Low round head with a cross."],
    )


screw(
    "screw_black", "Screw of an INPUT pair", 6.0, "#1a1a1c", "black", [("REAR", "between the RCA sockets"), ("REAR2", "angled")]
)
screw(
    "screw_steel",
    "Screw of the XLR and MASTER OUT 2 sockets",
    6.0,
    "#6a6a6e",
    "dark bright steel",
    [("REAR", "beside the XLR sockets"), ("SHOP_R", "used unit")],
)
P.part(
    "cord_hook",
    "Cord hook",
    "other",
    dict(w=RE(24.2), hgt=RE(9.5), protrude=photo(7.5, "TOP+SPEC", "402 mm overall less case and front knob", 1.0)),
    dims=dict(screw_dia=RE(6.5, 0.3), stud_dia=RE(2.6, 0.4)),
    look=dict(type="plate"),
    material="plastic",
    colour="#1c1c1f",
    finish="satin",
    profile=dict(
        kind="solids",
        base="rear wall",
        c="photo",
        src="REAR+SHOP_R",
        tol=0.8,
        solids=[
            dict(box=[24.2, 9.5, 7.5], r=0.6, bevel=0.4),
            dict(box=[25.5, 5.6, 4.6], at=[4.2, 0, -0.05], cut=True),
            dict(cyl=[6.5, 0.8], at=[0.3, 0, 7.2], colour="#0c0c0d"),
            dict(box=[3.0, 0.7, 0.1], at=[0.3, 0, 7.98], colour="#3a3a3e"),
            dict(box=[0.7, 3.0, 0.1], at=[0.3, 0, 7.98], colour="#3a3a3e"),
        ],
    ),
    refs=[("REAR", "straight on"), ("SHOP_R", "used unit"), ("REAL_R", "used unit from above")],
    build=["Flat bridge held by one screw; the adaptor cord is clamped below it."],
    unknown=["shape of the channel below the bridge"],
)
P.part(
    "cord_stud",
    "Small stud above the cord hook",
    "other",
    dict(dia=RE(2.6, 0.4), h=est(3.0, "short round peg", 1.5)),
    look=dict(type="plate"),
    material="plastic",
    colour="#1c1c1f",
    finish="satin",
    refs=[("REAR", "above the hook"), ("SHOP_R", "used unit")],
    build=["Short peg."],
)

# ---- 6. printing helpers ---------------------------------------------------------------------------------------------------
INK = "#141416"
box = lambda x0, y0, x1, y1: [R2(x0 * KX), R2(y0 * KY), R2(x1 * KX), R2(y1 * KY)]


def T(text, x0, y0, x1, y1, dark=False, **k):
    P.text(text, box(x0, y0, x1, y1), "TOP", color=k.pop("color", INK if dark else WHITE), **k)


def inlay(x, y, w, d, dx=0.0):
    """white printed frame round a key: a filled field with rounded corners; the key and its opening stand in it"""
    P.print("printed_box", box(x - w / 2 + dx, y - d / 2, x + w / 2 + dx, y + d / 2), "TOP", color=WHITE, corner_r=1.3)


def arc(x, y, a0=-150, a1=150, gap=0.0, r=8.82, w=0.55):
    arcs = [dict(a0=a0, a1=-gap), dict(a0=gap, a1=a1)] if gap else [dict(a0=a0, a1=a1)]
    P.print(
        "printed_arc",
        box(x - r, y - r, x + r, y + r),
        "TOP",
        centre=[R2(x * KX), R2(y * KY)],
        r_outer=R2((r + w / 2) * KX),
        w_centre=w,
        w_ends=w,
        arcs=arcs,
        color=WHITE,
    )


def hline(x0, x1, y, w=0.55):
    P.print(
        "printed_line",
        box(x0, y - w / 2, x1, y + w / 2),
        "TOP",
        points=[[R2(x0 * KX), R2(y * KY)], [R2(x1 * KX), R2(y * KY)]],
        line_mm=w,
        color=WHITE,
    )


def dots(pts, dot=0.95):
    P.print(
        "printed_dots",
        box(
            min(p[0] for p in pts) - 0.5, min(p[1] for p in pts) - 0.5, max(p[0] for p in pts) + 0.5, max(p[1] for p in pts) + 0.5
        ),
        "TOP",
        points=[[R2(x * KX), R2(y * KY)] for x, y in pts],
        dot_mm=dot,
        color=WHITE,
    )


# ---- 7. TR-S band ----------------------------------------------------------------------------------------------------------
P.put("knob_value", "trs.value", XY(34.675, 28.94), "trs", "Value", label="VALUE", manual_ref="TR-S")
P.put("tempo_display", "trs.display", XY(72.9, 29.5), "trs", "Tempo display")
for id, part, x, y, name, label, sub in (
    ("shift", "key_wide", 34.74, 54.21, "Shift", "SHIFT", None),
    ("sync", "key_wide", 73.07, 54.4, "Sync", "SYNC", "SYNC OFF"),
    ("scale", "key_small", 109.2, 18.2, "Scale", "SCALE", None),
    ("tr_rec", "key_small", 129.4, 18.15, "TR-REC", "TR-REC", "INST-REC"),
    ("shuffle", "key_small", 109.3, 36.3, "Shuffle", "SHUFFLE", "NUDGE"),
    ("inst", "key_small", 129.4, 36.35, "Instrument", "INST", "KIT"),
    ("mute", "key_small", 109.3, 54.47, "Mute", "MUTE", None),
    ("pattern", "key_small", 129.4, 54.5, "Pattern", "PATTERN", "ACC"),
):
    P.put(part, f"trs.{id}", XY(x, y), "trs", name, label=label, sublabel=sub)
P.put("key_start", "trs.start", XY(158.27, 36.3), "trs", "Start / stop", label="START/STOP")
SND = ["BD", "SD", "CH", "OH", "LT", "HC", "RS", "RC"] + [f"S{i}" for i in range(1, 9)]
for i in range(16):
    P.put(
        f"key_step_{i // 4 + 1}",
        f"trs.step{i + 1}",
        XY(184.6 + 16.09 * i, 36.36),
        "trs",
        f"Step {i + 1}",
        label=str(i + 1),
        sublabel=SND[i],
    )
P.put("key_clear", "trs.clear", XY(445.8, 36.36), "trs", "Clear", label="CLEAR")
for id, x, y in (("level", 472.95, 24.6), ("attack", 495.2, 24.6), ("tune", 472.95, 47.8), ("decay", 495.15, 47.8)):
    P.put("knob_small", f"trs.{id}", XY(x, y), "trs", id.title(), label=id.upper(), scale=dict(dots=2))
for a in (
    (34.74, 54.21, 24.7, 9.55),
    (73.07, 55.86, 24.7, 12.7),
    (129.38, 19.59, 15.6, 12.65),
    (109.29, 37.76, 15.6, 12.65),
    (129.43, 37.8, 15.6, 12.65),
    (129.44, 55.96, 15.6, 12.65),
):
    inlay(*a)
arc(34.675, 28.94, -180, 180, r=8.58)
for t, *b in (
    ("SCALE", 104.88, 10.38, 113.38, 12.62),
    ("TR-REC", 124.25, 10.38, 134.25, 12.62),
    ("SHUFFLE", 103.25, 28.62, 115.12, 30.88),
    ("INST", 126.25, 28.62, 132.5, 30.88),
    ("MUTE", 105.25, 46.88, 113.25, 49.12),
    ("PATTERN", 123.25, 46.88, 135.5, 49.12),
    ("VALUE", 30.25, 38.88, 39.25, 41.0),
    ("SHIFT", 30.88, 46.5, 38.62, 48.75),
    ("SYNC", 69.38, 46.5, 76.88, 48.75),
    ("START/STOP", 147.88, 24.0, 169.38, 26.75),
    ("CLEAR", 441.5, 24.62, 450.25, 26.75),
    ("TR", 238.75, 51.5, 243.0, 54.25),
    ("SAMPLER", 368.62, 51.5, 384.62, 54.25),
    ("LEVEL", 469.0, 34.25, 477.12, 36.38),
    ("ATTACK", 489.75, 34.25, 500.62, 36.38),
    ("TUNE", 469.12, 57.5, 476.62, 59.62),
    ("DECAY", 490.5, 57.5, 499.75, 59.62),
    ("-∞", 463.38, 32.38, 467.12, 33.62),
    ("+9", 478.88, 32.0, 482.12, 34.0),
):
    T(t, *b)
for t, *b in (
    ("INST-REC", 123.2, 22.9, 135.6, 24.7),
    ("NUDGE", 104.5, 41.0, 114.0, 42.75),
    ("KIT", 127.5, 41.0, 131.38, 42.75),
    ("ACC", 126.88, 59.12, 132.0, 61.0),
    ("SYNC OFF", 66.62, 59.0, 79.5, 60.88),
):
    T(t, *b, dark=True)
NB = [
    (184.0, 185.25),
    (199.75, 201.62),
    (215.88, 217.62),
    (231.88, 233.88),
    (248.12, 249.88),
    (264.0, 265.88),
    (280.12, 281.88),
    (296.12, 298.0),
    (312.25, 314.0),
    (327.5, 331.12),
    (343.62, 346.75),
    (359.62, 363.12),
    (375.75, 379.25),
    (391.75, 395.5),
    (407.88, 411.38),
    (424.0, 427.62),
]
SB = [
    (182.5, 187.0),
    (198.62, 203.0),
    (214.5, 219.0),
    (230.25, 235.38),
    (247.38, 250.75),
    (262.75, 267.38),
    (279.0, 283.12),
    (295.0, 299.25),
    (311.38, 314.62),
    (327.25, 331.12),
    (343.38, 347.12),
    (359.38, 363.38),
    (375.5, 379.25),
    (391.62, 395.38),
    (407.75, 411.38),
    (423.75, 427.62),
]
for i in range(16):
    T(str(i + 1), NB[i][0], 24.05, NB[i][1], 26.75)
    T(SND[i], SB[i][0], 46.05, SB[i][1], 48.7)
hline(179.8, 302.0, 50.0)
hline(308.0, 430.7, 50.0)
dots(
    [
        (468.1, 33.02),
        (477.8, 33.03),
        (490.4, 33.0),
        (500.0, 33.0),
        (468.16, 56.26),
        (477.72, 56.27),
        (490.34, 56.23),
        (499.93, 56.24),
    ],
    1.0,
)
P.brand(box(5, 4.8, 71, 15.5), "TOP", "maker logo")
P.brand(box(482, 4, 525, 15), "TOP", "software partner logo")
P.brand(box(354.1, 51.5, 367.5, 54.25), "TOP", "software partner name in front of the word SAMPLER")
P.brand(box(252, 57.3, 278.5, 60.8), "TOP", "TR-S mark of the maker")
P.brand(box(477, 376.5, 523.5, 381.5), "TOP", "model name mark DJ-505")
# digits of the display, seven-segment: rows of small bars
SEG = {"1": "bc", "2": "abged", "8": "abcdefg", "0": "abcdef"}


def digit(c, x, y0=24.6, w=5.2, h=9.0):
    L, y1, ym, sl = [], y0 + h, y0 + h / 2, 0.6
    pts = dict(
        a=(x + sl, y0, x + w + sl, y0),
        b=(x + w + sl, y0, x + w + sl / 2, ym),
        c=(x + w + sl / 2, ym, x + w, y1),
        d=(x, y1, x + w, y1),
        e=(x + sl / 2, ym, x, y1),
        f=(x + sl, y0, x + sl / 2, ym),
        g=(x + sl / 2, ym, x + w + sl / 2, ym),
    )
    return [[R2(v * (KX if i % 2 == 0 else KY)) for i, v in enumerate(pts[s])] for s in SEG[c]]


bars = digit("1", 59.9) + digit("2", 67.9) + digit("8", 75.5) + digit("0", 81.9)
P.print(
    "printed_lines",
    box(60, 24, 88, 34.2),
    "TOP",
    points=bars,
    line_mm=0.8,
    color="#ff2a20",
    on="trs.display",
    note="not printed: the lit digits 128.0 as on the pictures",
)

# ---- 8. decks ----------------------------------------------------------------------------------------------------------------
DX = 321.1
MODES = (
    ("hot_cue", "HOT CUE", "CUE LOOP", 65.12),
    ("roll", "ROLL", "SLICER", 91.3),
    ("tr", "TR", "PATTERN", 117.48),
    ("sampler", "SAMPLER", "VELOCITY", 143.68),
)
JOGS = dict(
    deck_left=(104.3, 212.6), deck_right=(425.4, 212.6)
)  # axis from the outer edge of the light ring, which lies at panel height
for s, dx, n, a in (("deck_left", 0.0, 3, 1), ("deck_right", DX, 4, 2)):
    put = lambda part, id, x, y, name, **k: P.put(part, f"{s}.{id}", XY(x + dx, y), s, name, **k)
    t = lambda text, x0, y0, x1, y1, **k: T(text, x0 + dx, y0, x1 + dx, y1, **k)
    # column A: channel assign
    put("key_small", "assign_1", 26.83, 80.9, "Assign deck to channel 1 / 3", label="1", sublabel="3")
    put("key_small", "assign_2", 26.83, 99.0, "Assign deck to channel 2 / 4", label="2", sublabel="4")
    put("key_small", "assign_tr", 26.83, 117.0, "Assign effect to TR/SAMPLER", label="TR/SAMPLER", group_label="CH ASSIGN")
    # effects
    for i in range(4):
        x = 62.07 + 28.2 * i
        put(
            "knob_gloss" if i < 3 else "knob_endless",
            f"fx{i + 1}" if i < 3 else "beats",
            x + 0.2,
            93.9,
            f"FX {a} knob {i + 1}" if i < 3 else f"FX {a} beats",
            label=str(i + 1) if i < 3 else "BEATS",
        )
        put(
            "key_wide_fx",
            f"fx_on{i + 1}" if i < 3 else "fx_tap",
            x,
            117.15,
            f"FX {a} effect {i + 1} on" if i < 3 else f"FX {a} tap",
            label="ON" if i < 3 else "TAP",
            sublabel="FX SELECT" if i < 3 else "FX MODE",
        )
        arc(x + dx + 0.25, 93.9, *((-150, 150) if i < 3 else (-180, 180)))
        inlay(x, 118.6, 24.7, 12.7, dx)
        t("ON" if i < 3 else "TAP", *((x - 2.0, 109.1, x + 2.15, 111.2) if i < 3 else (144.25, 109.2, 149.5, 111.3)))
        t(
            "FX SELECT" if i < 3 else "FX MODE",
            *((x - 6.6, 121.7, x + 7.1, 123.6) if i < 3 else (140.6, 121.7, 153.1, 123.6)),
            dark=True,
        )
    for q, x0, x1 in (("1", 61.75, 62.88), ("2", 89.75, 91.38), ("3", 118.0, 119.5), ("BEATS", 142.75, 151.25)):
        t(q, x0, 81.6, x1, 83.8)
    t(f"FX {a}", 100.5, 73.5, 108.5, 76.75)
    hline(49.6 + dx, 159.6 + dx, 78.4)
    # tempo
    cy = 109.9
    put(
        "tempo_cap",
        "tempo",
        182.15,
        cy,
        "Tempo",
        slot=dict(x=R2((182.15 + dx) * KX), y0=R2(74.9 * KY), y1=R2(143.3 * KY), w=R2(3.37 * KX)),
        motion_note="shown in the middle",
    )
    rows = [
        [R2(v * (KX if j % 2 == 0 else KY)) for j, v in enumerate((q0 + dx, 78.9 + 6.035 * i, q1 + dx, 78.9 + 6.035 * i))]
        for i in range(11)
        for q0, q1 in ((171.1, 179.6), (184.75, 193.1))
    ]
    wide = [r for r in rows if r[1] in (rows[0][1], rows[10][1], rows[20][1])]
    P.print(
        "printed_lines",
        box(171.1 + dx, 78.6, 193.1 + dx, 139.6),
        "TOP",
        points=[r for r in rows if r not in wide],
        line_mm=0.3,
        color=WHITE,
    )
    P.print("printed_lines", box(171.1 + dx, 78.6, 193.1 + dx, 139.6), "TOP", points=wide, line_mm=0.65, color=WHITE)
    hline(168.12 + dx, 170.38 + dx, 78.9, 0.45)
    t("0", 168.75, 108.0, 170.25, 110.12)
    t("+", 168.0, 138.12, 170.25, 140.38)
    # keys round the jog
    put("key_slip", "slip", 27.0, 159.3, "Slip", label="SLIP", sublabel="VINYL")
    put("key_wide", "key_lock", 181.93, 159.55, "Key lock", label="KEY LOCK", sublabel="TEMPO RANGE")
    P.place(
        "deck_dish", f"{s}.deck_dish", X(181.82 + dx), Y(265.8), h_ - 1.9, parent="deck_panel_l" if dx == 0 else "deck_panel_r"
    )
    put("key_deck", "deck", 181.82, 265.8, f"Deck {n}", label=f"DECK {n}")
    put("key_wide", "shift", 26.8, 269.2, "Shift", label="SHIFT")
    put("key_wide", "sync", 26.8, 304.7, "Sync", label="SYNC", sublabel="SYNC OFF")
    put("key_cue", "cue", 26.6, 329.7, "Cue", cap_text="CUE")
    put("key_play", "play", 26.6, 359.1, "Play / pause", cap_icon="play_pause", label="PLAY/PAUSE", sublabel="STUTTER")
    for i, (id, name, sub, x) in enumerate(MODES):
        put(f"key_mode_{i + 1}", f"mode_{id}", x, 304.7, f"Pad mode {name}", label=name, sublabel=sub)
        inlay(x, 306.12, 24.7, 12.7, dx)
    for i in range(8):
        put(f"pad_{i + 1}", f"pad{i + 1}", (65.2, 91.4, 117.5, 143.7)[i % 4], (331.2, 357.5)[i // 4], f"Pad {i + 1}")
    put("key_wide", "auto_loop", 181.93, 304.7, "Auto loop", label="AUTO LOOP", sublabel="LOOP ACTIVE")
    for id, x, y, name, label, sub in (
        ("loop_half", 171.75, 323.5, "Loop half", "1/2X", "LOOP SHIFT"),
        ("loop_double", 191.85, 323.5, "Loop double", "2X", None),
        ("loop_in", 171.75, 341.6, "Loop in", "IN", "SLOT SELECT"),
        ("loop_out", 191.85, 341.6, "Loop out", "OUT", "RELOOP/EXIT"),
        ("param_minus", 171.75, 359.8, "Parameter minus", None, "PARAMETER 2"),
        ("param_plus", 191.85, 359.8, "Parameter plus", None, None),
    ):
        put("key_small", id, x, y, name, label=label, sublabel=sub)
    # jog
    jx, jy = JOGS[s]
    P.put("jog_rim", f"{s}.jog", XY(jx, jy), s, "Jog wheel")
    P.place("jog_plate", f"{s}.jog_plate", X(jx), Y(jy), h_ + HJ - 0.6, parent=f"{s}.jog")
    P.place("jog_ring", f"{s}.jog_ring", X(jx), Y(jy), h_, parent="deck_panel_l" if dx == 0 else "deck_panel_r")
    cx_, cy_ = jx * KX, jy * KY
    pol = lambda r, q: [R2(cx_ + r * math.sin(math.radians(q - 1.0))), R2(cy_ - r * math.cos(math.radians(q - 1.0)))]
    LV = HJ + 0.13
    sq = lambda r: [R2(cx_ - r), R2(cy_ - r), R2(cx_ + r), R2(cy_ + r)]
    metal = "#d4d6da"
    for r0, r1, half in ((4.3, 5.3, 26), (9.6, 11.5, 28), (14.8, 15.7, 28.6)):
        P.print(
            "printed_arc",
            sq(r1),
            "TOP",
            centre=[R2(cx_), R2(cy_)],
            r_outer=r1,
            w_centre=R2(r1 - r0),
            w_ends=R2(r1 - r0),
            arcs=[dict(a0=30 + 60 * k - half - 1, a1=30 + 60 * k + half - 1) for k in range(6)],
            color=metal,
            level=LV,
            note="bare metal in the plate",
        )
    P.print(
        "printed_lines",
        sq(15.6),
        "TOP",
        points=[pol(15.6, 60 * k + q * 1.9) + pol(12.7, 60 * k + q * 2.3) for k in range(6) for q in (-1, 1)],
        line_mm=0.6,
        color=metal,
        level=LV,
        note="pairs of legs on the fine ring",
    )
    P.print(
        "printed_icon",
        sq(23.7),
        "TOP",
        icon="36 bars round the middle, bare metal",
        outlines=[
            [pol(16.8, 10 * k - 2.8), pol(23.7, 10 * k - 3.5), pol(23.7, 10 * k + 3.5), pol(16.8, 10 * k + 2.8)]
            for k in range(36)
        ],
        color=metal,
        level=LV,
    )
    # printing
    P.print(
        "printed_frame",
        box(14.65 + dx, 71.55, 38.95 + dx, 125.45),
        "TOP",
        line_mm=0.6,
        corner_r=1.3,
        color=WHITE,
        note="round the three assign keys",
    )
    P.print(
        "printed_frame",
        box(161.78 + dx, 294.44, 202.14 + dx, 351.36),
        "TOP",
        line_mm=0.6,
        corner_r=1.3,
        color=WHITE,
        note="round the loop keys",
    )
    for q in (
        (26.8, 82.28, 15.6, 12.65),
        (26.8, 100.42, 15.6, 12.65),
        (181.93, 161.03, 24.7, 12.7),
        (26.8, 269.23, 24.7, 9.55),
        (26.8, 306.12, 24.7, 12.7),
        (181.93, 306.12, 24.7, 12.7),
        (181.96, 325.3, 35.87, 12.83),
        (181.96, 343.45, 35.87, 12.83),
        (181.96, 361.64, 35.87, 12.83),
        (26.5, 360.86, 26.6, 24.75),
    ):
        inlay(*q, dx)
    arch = (
        [[19.1, 168.9]]
        + [[27.0 - 7.9 * math.cos(math.radians(q)), 159.3 - 7.9 * math.sin(math.radians(q))] for q in range(0, 181, 12)]
        + [[34.9, 168.9], [34.0, 169.9], [20.0, 169.9]]
    )
    P.print(
        "printed_icon",
        box(19.1 + dx, 151.4, 34.9 + dx, 169.9),
        "TOP",
        icon="white field round the SLIP key, round at the rear",
        outline=[[R2((x + dx) * KX), R2(y * KY)] for x, y in arch],
        color=WHITE,
    )
    # SKIP field: read on the ring unrolled round its axis; angles from the rear, clockwise
    ap = lambda r, q: [R2((jx + r * math.sin(math.radians(q))) * KX), R2((jy - r * math.cos(math.radians(q))) * KY)]
    skip = [ap(80.0, q) for q in [162.6 - 25.0 * n / 12 for n in range(13)]] + [
        ap(84.1, q) for q in [140.4 + 19.2 * n / 10 for n in range(11)]
    ]
    P.print(
        "printed_icon",
        [min(p[0] for p in skip), min(p[1] for p in skip), max(p[0] for p in skip), max(p[1] for p in skip)],
        "TOP",
        icon="white curved field with the word SKIP, plus and minus",
        outline=skip,
        color=WHITE,
    )
    P.print(
        "printed_arc_text",
        sq(83.0),
        "TOP",
        text="SKIP",
        centre=[R2(cx_), R2(cy_)],
        r_mm=82.75,
        from_deg=152.0,
        to_deg=147.9,
        size_mm=2.0,
        reads="from outside",
        color=INK,
    )
    P.print(
        "printed_lines",
        [ap(82.05, 158.6)[0], ap(82.05, 157.1)[1] - 1, ap(82.05, 157.1)[0], ap(82.05, 158.6)[1] + 1],
        "TOP",
        points=[ap(82.05, 158.55) + ap(82.05, 157.15), ap(81.05, 157.85) + ap(83.05, 157.85)],
        line_mm=0.35,
        color=INK,
        note="plus sign",
    )
    P.print(
        "printed_lines",
        [ap(81.95, 142.9)[0], ap(81.95, 141.5)[1], ap(81.95, 141.5)[0], ap(81.95, 142.9)[1]],
        "TOP",
        points=[ap(81.95, 142.9) + ap(81.95, 141.5)],
        line_mm=0.35,
        color=INK,
        note="minus sign",
    )
    hline(155.9 + dx, 163.1 + dx, 359.9, 0.5)
    for q in (
        ("1", 26.38, 72.5, 27.5, 74.75),
        ("2", 26.25, 90.62, 27.75, 92.9),
        ("TR/SAMPLER", 17.62, 109.38, 36.25, 111.62),
        ("CH ASSIGN", 19.38, 125.75, 34.5, 127.88),
        ("SLIP", 24.25, 148.38, 29.88, 150.75),
        ("KEY LOCK", 175.25, 151.62, 189.0, 153.88),
        (f"DECK {n}", 177.25, 254.3, 186.88, 256.5),
        ("SHIFT", 23.05, 261.3, 30.88, 263.5),
        ("SYNC", 23.1, 296.6, 30.68, 298.8),
        ("HOT CUE", 59.15, 296.6, 71.25, 298.8),
        ("ROLL", 88.0, 296.6, 94.88, 298.8),
        ("TR", 115.75, 296.6, 119.2, 298.8),
        ("SAMPLER", 137.25, 296.6, 150.25, 298.8),
        ("AUTO LOOP", 173.62, 296.6, 190.25, 298.8),
        ("1/2X", 168.6, 315.8, 175.35, 318.1),
        ("2X", 190.2, 315.8, 193.85, 318.1),
        ("IN", 170.5, 333.95, 173.25, 336.2),
        ("OUT", 189.1, 333.95, 195.2, 336.2),
        ("PARAMETER", 173.3, 352.1, 190.4, 354.4),
        ("PLAY/PAUSE", 17.95, 345.35, 35.45, 347.65),
    ):
        t(*q)
    hline(169.7 + dx, 172.0 + dx, 353.4, 0.4)
    t("+", 191.9, 352.3, 194.2, 354.4)
    for q in (
        ("3", 26.62, 85.12, 27.5, 87.0),
        ("4", 26.38, 103.38, 27.5, 105.12),
        ("VINYL", 23.38, 166.45, 30.62, 168.25),
        ("TEMPO RANGE", 172.0, 164.0, 192.1, 166.0),
        ("SYNC OFF", 20.2, 309.2, 33.45, 311.2),
        ("CUE LOOP", 58.3, 309.2, 72.05, 311.2),
        ("SLICER", 86.9, 309.2, 95.75, 311.2),
        ("PATTERN", 111.5, 309.2, 123.5, 311.2),
        ("VELOCITY", 137.0, 309.2, 150.4, 311.2),
        ("LOOP ACTIVE", 173.0, 309.2, 191.0, 311.2),
        ("LOOP SHIFT", 174.1, 328.4, 190.1, 330.4),
        ("SLOT SELECT", 164.3, 346.65, 178.4, 348.6),
        ("RELOOP/EXIT", 185.15, 346.65, 199.3, 348.6),
        ("PARAMETER 2", 172.4, 364.75, 191.6, 366.75),
        ("STUTTER", 20.8, 369.95, 32.8, 372.0),
    ):
        t(*q, dark=True)
    P.print(
        "printed_box",
        box(22.55 + dx, 332.4, 30.0 + dx, 336.2),
        "TOP",
        color=WHITE,
        corner_r=0.5,
        on=f"{s}.cue",
        note="white field on the CUE key",
    )
    P.print(
        "printed_icon",
        box(24.2 + dx, 333.1, 28.3 + dx, 335.4),
        "TOP",
        icon="to start: bar and triangle to the left",
        outlines=[
            [[R2((x + dx) * KX), R2(y * KY)] for x, y in L]
            for L in (
                [[24.25, 333.1], [24.55, 333.1], [24.55, 335.4], [24.25, 335.4]],
                [[28.3, 333.1], [25.5, 334.25], [28.3, 335.4]],
            )
        ],
        color=INK,
        on=f"{s}.cue",
    )
    t("CUE", 21.35, 326.8, 31.2, 330.8, color="#ff8a1a", on=f"{s}.cue")
    P.print(
        "printed_icon",
        box(19.6 + dx, 357.4, 32.9 + dx, 361.2),
        "TOP",
        icon="play sign, slash, pause sign",
        outlines=[
            [[R2((x + dx) * KX), R2(y * KY)] for x, y in L]
            for L in (
                [[19.6, 357.5], [24.0, 359.3], [19.6, 361.1]],
                [[26.8, 357.5], [27.6, 357.5], [25.8, 361.1], [25.0, 361.1]],
                [[29.0, 357.4], [30.4, 357.4], [30.4, 361.2], [29.0, 361.2]],
                [[31.5, 357.4], [32.9, 357.4], [32.9, 361.2], [31.5, 361.2]],
            )
        ],
        color="#1fe082",
        on=f"{s}.play",
    )

# ---- 9. mixer ----------------------------------------------------------------------------------------------------------------
P.print(
    "printed_fill",
    box(208.9, 213.6, 242.5, 244.6),
    "REAL_M",
    color="#221e1c",
    corner_r=0.3,
    note="field in a slightly browner, glossier black behind FILTER 1; only visible in slanting light",
)
P.print("printed_fill", box(287.8, 213.6, 321.0, 244.6), "REAL_M", color="#221e1c", corner_r=0.3, note="same behind FILTER 2")
P.print(
    "printed_fill",
    box(243.2, 213.6, 287.0, 259.5),
    "REAL_M",
    color="#221e1c",
    corner_r=0.3,
    note="same behind TR/SAMPLER LEVEL and its CUE key",
)
for c, x, dx in ((1, 224.96, 0.0), (2, 305.36, 80.4)):
    m = lambda part, id, y, name, x_=x, **k: P.put(part, f"mixer.{id}_{c}", XY(x_, y), "mixer", f"{name}, channel {c}", **k)
    m("key_wide", "load", 80.85, "Load", 224.87 + dx, label="LOAD", sublabel=("BPM", "KEY")[c - 1])
    m("knob_gloss", "trim", 108.0, "Trim", label="TRIM")
    for id, y in (("hi", 138.15), ("mid", 168.38), ("low", 198.58), ("filter", 228.76)):
        m("knob_matt", id, y, id.upper(), label=id.upper())
        arc(x + 0.1, y, gap=2.6)
    m("key_cue_mix", "cue", 254.9, "Headphone cue", 224.84 + dx, label="CUE", sublabel="TAP")
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        XY(224.7 + dx, 283.0),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=R2((224.6 + dx) * KX), y0=R2(278.7 * KY), y1=R2(333.7 * KY), w=R2(2.6 * KX)),
        label=str(c),
    )
    rows = [
        [R2(v * (KX if j % 2 == 0 else KY)) for j, v in enumerate((q0 + dx, 283.5 + 4.54 * i, q1 + dx, 283.5 + 4.54 * i))]
        for i in range(11)
        for q0, q1 in ((214.0, 222.3), (227.7, 236.0))
    ]
    P.print(
        "printed_lines",
        box(214 + dx, 283.2, 236 + dx, 329.2),
        "TOP",
        points=[r for i, r in enumerate(rows) if i // 2 not in (0, 5, 10)],
        line_mm=0.3,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        box(214 + dx, 283.2, 236 + dx, 329.2),
        "TOP",
        points=[r for i, r in enumerate(rows) if i // 2 in (0, 5, 10)],
        line_mm=0.65,
        color=WHITE,
    )
    inlay(224.87 + dx, 82.27, 24.7, 12.7)
    P.print("printed_box", box(212.75 + dx, 261.7, 237.25 + dx, 265.9), "TOP", color=WHITE, corner_r=0.1)
    dots([(219.59 + dx, 117.1), (230.19 + dx, 117.1)], 1.0)
    e = 0.05
    for q in (
        ("LOAD", 221.05, 72.88, 228.75, 75.1),
        ("TRIM", 221.3, 118.5, 228.25, 120.62),
        ("-∞", 214.7, 116.5, 218.62, 117.75),
        ("+9", 231.3, 116.12, 234.6, 118.0),
        ("HI", 223.62, 149.62, 226.25, 151.85),
        ("MID", 222.25, 179.88, 227.75, 182.1),
        ("LOW", 221.88, 210.1, 228.25, 212.25),
        ("FILTER", 220.8, 240.25, 229.25, 242.45),
        ("CUE", 222.3, 248.25, 227.62, 250.38),
        ("LOW", 215.05, 237.62, 220.65, 239.5),
        ("HI", 229.42, 237.62, 231.75, 239.5),
    ):
        T(q[0], q[1] + dx, q[2], q[3] + dx, q[4])
    for y in (147.2, 177.4, 207.6):
        T("-∞", 215.75 + dx, y + 0.1, 220.65 + dx, y + 1.35)
        T("+6", 229.3 + dx, y - 0.1, 232.62 + dx, y + 1.75)
    T(("BPM", "KEY")[c - 1], *((222.0, 85.38, 227.75, 87.35), (302.75, 85.38, 307.75, 87.35))[c - 1], dark=True)
    T("TAP", 222.62 + dx, 262.88, 227.5 + dx, 264.75, dark=True)
    T(str(c), *((223.88, 271.5, 225.75, 275.62), (304.0, 271.45, 306.75, 275.62))[c - 1])
P.put("knob_endless", "mixer.browse", XY(265.10, 84.78), "mixer", "Browse, turn and press")
P.put("key_small", "mixer.back", XY(255.07, 107.98), "mixer", "Back", label="BACK", sublabel="SONG")
P.put("key_small", "mixer.prepare", XY(275.23, 107.99), "mixer", "Add to prepare list", label="ADD PREPARE", sublabel="ARTIST")
arc(265.1, 84.78, -180, 180, r=8.81)
inlay(255.07, 109.43, 15.6, 12.65)
inlay(275.23, 109.44, 15.6, 12.65)
for id, part, y, label in (
    ("master_level", "knob_gloss", 138.15, "MASTER LEVEL"),
    ("booth_level", "knob_gloss", 168.38, "BOOTH LEVEL"),
    ("mixing", "knob_gloss", 198.58, "MIXING"),
    ("sampler_level", "knob_matt", 228.76, "TR/SAMPLER LEVEL"),
):
    P.put(part, f"mixer.{id}", XY(265.2, y), "mixer", label.title(), label=label)
    arc(265.2, y, gap=2.6 if id == "mixing" else 0.0)
P.put("key_cue_mix", "mixer.cue_sampler", XY(264.98, 254.99), "mixer", "Headphone cue, TR/SAMPLER", label="CUE")
P.put(
    "meter_window",
    "mixer.meter",
    XY(264.8, 306.5),
    "mixer",
    "Level meter",
    label="MASTER",
    leds=dict(count=12, pitch=3.0, y0=ROWS[0], columns=COLS, rows_y=ROWS, cell_mm=[2.0, 1.9], colors=CELL),
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    XY(265.1, 363.0),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=R2(362.7 * KY), x0=R2(240.0 * KX), x1=R2(290.0 * KX), w=R2(3.2 * KY)),
    sublabel=None,
)
cols = [
    [R2(v * (KX if j % 2 == 0 else KY)) for j, v in enumerate((242.6 + 4.52 * i, q0, 242.6 + 4.52 * i, q1))]
    for i in range(11)
    for q0, q1 in ((351.6, 359.8), (365.3, 373.5))
]
P.print(
    "printed_lines",
    box(242.3, 351.6, 288.1, 373.5),
    "TOP",
    points=[r for i, r in enumerate(cols) if i // 2 not in (0, 5, 10)],
    line_mm=0.3,
    color=WHITE,
)
P.print(
    "printed_lines",
    box(242.3, 351.6, 288.1, 373.5),
    "TOP",
    points=[r for i, r in enumerate(cols) if i // 2 in (0, 5, 10)],
    line_mm=0.65,
    color=WHITE,
)
for x in (242.8, 287.4):
    P.print(
        "printed_line",
        box(x - 0.27, 68, x + 0.27, 282),
        "TOP",
        points=[[R2(x * KX), R2(68 * KY)], [R2(x * KX), R2(282 * KY)]],
        line_mm=0.55,
        color=WHITE,
    )
hline(208.8, 241.0, 93.7), hline(289.3, 321.2, 93.7), hline(244.8, 285.5, 120.7)
for q in (
    ("BACK", 251.4, 100.15, 258.75, 102.35),
    ("ADD", 272.12, 97.75, 278.25, 99.75),
    ("PREPARE", 269.25, 100.15, 281.12, 102.35),
    ("MASTER LEVEL", 255.0, 149.62, 275.5, 151.85),
    ("BOOTH LEVEL", 255.88, 179.88, 274.88, 182.1),
    ("CUE", 256.12, 207.38, 260.88, 209.35),
    ("MASTER", 269.75, 207.38, 279.62, 209.35),
    ("MIXING", 260.0, 210.05, 270.5, 212.25),
    ("TR/SAMPLER LEVEL", 251.5, 240.25, 279.0, 242.45),
    ("CUE", 262.65, 248.25, 267.88, 250.38),
    ("1", 254.12, 279.75, 255.12, 281.88),
    ("MASTER", 259.62, 279.65, 271.0, 281.88),
    ("2", 275.0, 279.75, 276.5, 281.88),
    ("A", 223.0, 360.5, 227.0, 364.7),
    ("B", 304.0, 360.5, 306.88, 364.65),
):
    T(*q)
for y in (147.2, 177.4, 237.8):
    T("-∞", 256.05, y + 0.1, 260.9, y + 1.35)
    T("0", 269.62, y - 0.05, 270.88, y + 1.75)
T("SONG", 251.25, 112.5, 258.88, 114.5, dark=True)
T("ARTIST", 270.5, 112.5, 280.0, 114.5, dark=True)

# ---- 10. front ----------------------------------------------------------------------------------------------------------------
F_ = lambda x, v: (fx(x), fz(v))
P.put("jack_635", "front.phones_635", F_(60.5, 35.0), "front", "Headphones 6.35 mm", face="front", label="PHONES")
P.put("jack_35", "front.phones_35", F_(80.4, 34.8), "front", "Headphones 3.5 mm", face="front")
P.put("front_knob", "front.volume", F_(109.7, 35.0), "front", "Headphone volume", face="front", label="VOLUME")
P.put("switch3_mid", "front.curve", F_(153.2, 36.5), "front", "Crossfader curve", face="front", label="CURVE", position=1)
P.put("switch2", "front.reverse", F_(182.2, 36.5), "front", "Crossfader reverse", face="front", label="REVERSE", position=0)
P.put("switch3_left", "front.input_1", F_(224.1, 36.5), "front", "Input switch channel 1", face="front", label="CH 1", position=0)
P.put("switch3_left", "front.input_2", F_(304.8, 36.5), "front", "Input switch channel 2", face="front", label="CH 2", position=0)
P.put("front_knob", "front.mic_level", F_(348.0, 35.0), "front", "Microphone level", face="front", label="MIC LEVEL")
# ---- 11. rear -----------------------------------------------------------------------------------------------------------------
R_ = lambda x, v: (rx(x), rz_(v))
P.put("kensington", "rear.lock", R_(15.8, 16.7), "rear", "Security slot", face="rear")
P.put("usb_b", "rear.usb", R_(72.7, 28.6), "rear", "USB", face="rear", label="PC")
P.put("din5", "rear.midi_out", R_(102.7, 24.6), "rear", "MIDI out", face="rear", label="MIDI OUT")
P.put("jack_635", "rear.mic", R_(191.4, 32.7), "rear", "Microphone in", face="rear", label="MIC IN")
P.put("sens_knob", "rear.mic_sens", R_(209.4, 32.9), "rear", "Microphone sensitivity", face="rear", label="MIC SENS")
for c, xs in ((2, (232.4, 246.6, 239.6)), (1, (282.7, 296.8, 289.8))):
    P.place("rca_yoke", f"rear.yoke_{c}", rx((xs[0] + xs[1]) / 2), 0, rz_(30.6), face="rear", parent="body")
    P.put("rca", f"rear.in{c}_r", R_(xs[0], 33.0), "rear", f"Input {c}, right", face="rear", label="R", style="rca_red")
    P.put("rca", f"rear.in{c}_l", R_(xs[1], 33.0), "rear", f"Input {c}, left", face="rear", label="L", style="rca_white")
    P.place("screw_black", f"rear.in{c}_screw", rx(xs[2]), 0, rz_(25.7), face="rear", parent="body")
P.put("ground", "rear.ground", R_(264.8, 33.0), "rear", "Phono ground", face="rear", label="PHONO GROUND")
for n, x in (("r", 335.0), ("l", 360.0)):
    P.put(
        "xlr",
        f"rear.master1_{n}",
        R_(x, 27.0),
        "rear",
        f"Master out 1, {dict(r='right', l='left')[n]}",
        face="rear",
        label=n.upper(),
    )
for i, (x, v) in enumerate(((325.6, 16.8), (344.9, 36.8), (350.5, 16.8), (370.1, 36.8), (392.6, 26.3))):
    P.place("screw_steel", f"rear.screw_{i + 1}", rx(x), 0, rz_(v), face="rear", parent="body")
P.put("rca", "rear.master2_r", R_(385.4, 33.2), "rear", "Master out 2, right", face="rear", label="R", style="rca_red")
P.put("rca", "rear.master2_l", R_(399.5, 33.2), "rear", "Master out 2, left", face="rear", label="L", style="rca_white")
P.put("jack_635", "rear.booth_r", R_(422.7, 33.5), "rear", "Booth out, right", face="rear", label="R")
P.put("jack_635", "rear.booth_l", R_(440.7, 33.5), "rear", "Booth out, left", face="rear", label="L")
P.put("power_key", "rear.power", R_(464.7, 34.3), "rear", "Power", face="rear", label="POWER")
P.put("dc_in", "rear.dc_in", R_(482.7, 34.8), "rear", "DC in", face="rear", label="DC IN")
P.place("cord_hook", "rear.cord_hook", rx(515.2), 0, rz_(16.8), face="rear", parent="body")
P.place("cord_stud", "rear.cord_stud", rx(514.5), 0, rz_(10.0), face="rear", parent="body")


# WALLPRINT
# ---- 12. printing on the walls: x from the left edge of the top face, z above the desk --------------------------------------------
def fbox(x0, v0, x1, v1):
    return [R2(x0 - 1.1), R2(H0 - v1), R2(x1 - 1.1), R2(H0 - v0)]


def rbox(x0, v0, x1, v1):
    return [R2(528.9 - x1), R2(H0 - v1), R2(528.9 - x0), R2(H0 - v0)]


for t, *b in (
    ("PHONES", 65.0, 20.9, 76.3, 23.2),
    ("VOLUME", 104.6, 20.9, 116.6, 23.2),
    ("CROSS FADER", 158.2, 14.1, 177.2, 16.3),
    ("CURVE", 149.2, 17.6, 158.6, 19.8),
    ("REVERSE", 176.4, 17.6, 188.6, 19.8),
    ("ON", 176.2, 21.0, 180.5, 23.2),
    ("OFF", 184.4, 21.0, 189.7, 23.2),
    ("CH 1", 221.0, 17.6, 227.4, 19.8),
    ("PC", 215.7, 21.1, 219.2, 23.3),
    ("LINE", 221.2, 21.1, 227.3, 23.3),
    ("PHONO", 229.3, 21.1, 239.7, 23.3),
    ("CH 2", 301.5, 17.7, 307.9, 19.9),
    ("PC", 296.2, 21.2, 299.7, 23.4),
    ("LINE", 301.7, 21.2, 307.8, 23.4),
    ("PHONO", 309.8, 21.2, 320.2, 23.4),
    ("MIC LEVEL", 340.8, 21.3, 355.2, 23.5),
    ("-∞", 100.7, 41.9, 104.6, 43.2),
    ("0", 116.4, 41.6, 117.9, 43.5),
    ("-∞", 338.2, 42.2, 342.1, 43.5),
    ("0", 354.0, 41.9, 355.5, 43.8),
):
    P.text(t, fbox(*b), "FRONT", face="front", color=WHITE)
fdots = [
    (106.1, 42.6),
    (115.1, 42.6),
    (150.6, 28.4),
    (153.6, 28.4),
    (156.6, 28.4),
    (180.1, 28.4),
    (184.2, 28.4),
    (221.2, 28.5),
    (224.2, 28.5),
    (227.2, 28.5),
    (301.6, 28.7),
    (304.6, 28.7),
    (307.6, 28.7),
    (343.4, 43.0),
    (352.5, 43.0),
]
P.print(
    "printed_dots",
    fbox(105, 28, 353, 44),
    "FRONT",
    face="front",
    points=[[R2(x - 1.1), R2(H0 - v)] for x, v in fdots],
    dot_mm=1.2,
    color=WHITE,
)
CURVES = [
    [[146.6, 22.7], [147.3, 21.1], [149.3, 21.1], [150.0, 22.7]],
    [[151.8, 22.7], [153.0, 22.0], [155.4, 21.0]],
    [[155.4, 22.7], [154.2, 22.0], [151.8, 21.0]],
    [[157.2, 22.8], [160.8, 21.0]],
    [[160.8, 22.8], [157.2, 21.0]],
]
for q in CURVES:
    P.print(
        "printed_path",
        fbox(min(a[0] for a in q), min(a[1] for a in q), max(a[0] for a in q), max(a[1] for a in q)),
        "FRONT",
        face="front",
        points=[[R2(x - 1.1), R2(H0 - v)] for x, v in q],
        line_mm=0.35,
        color=WHITE,
    )
P.brand(fbox(30.5, 4.5, 109, 17), "FRONT", "maker logo", face="front")
P.brand(fbox(439, 5, 499, 20), "FRONT", "software partner logo", face="front")
P.print(
    "printed_line",
    fbox(19.5, 25.0, 510.5, 25.4),
    "FRONT",
    face="front",
    points=[[18.4, 26.8], [509.4, 26.8]],
    line_mm=0.4,
    color="#070708",
    note="not printed: the dark joint between slab and lower case",
)
for t, *b in (
    ("PC", 70.8, 4.9, 74.2, 7.1),
    ("MIDI OUT", 95.8, 4.8, 109.4, 7.0),
    ("MIC IN", 195.7, 4.4, 204.8, 6.7),
    ("INPUT", 260.5, 4.2, 268.8, 6.5),
    ("CH 2", 236.3, 8.3, 242.8, 10.6),
    ("LINE/PHONO", 230.3, 12.4, 248.8, 14.7),
    ("CH 1", 286.7, 8.3, 293.2, 10.6),
    ("LINE/PHONO", 280.7, 12.4, 299.2, 14.7),
    ("MIC SENS", 202.9, 23.0, 216.0, 25.3),
    ("MIN", 200.1, 37.0, 205.1, 39.2),
    ("MAX", 213.8, 37.0, 219.9, 39.2),
    ("R", 231.7, 22.9, 233.4, 25.2),
    ("L", 245.9, 22.9, 247.3, 25.2),
    ("R", 282.0, 22.9, 283.7, 25.2),
    ("L", 296.2, 22.9, 297.7, 25.2),
    ("PHONO", 259.4, 20.4, 270.0, 22.7),
    ("GROUND", 258.4, 22.9, 271.0, 25.2),
    ("MASTER OUT", 355.2, 4.4, 373.7, 6.7),
    ("1", 347.4, 8.5, 348.6, 10.8),
    ("2", 391.8, 8.5, 393.4, 10.8),
    ("R", 334.5, 12.3, 336.2, 14.5),
    ("L", 359.9, 12.3, 361.3, 14.5),
    ("R", 384.6, 23.0, 386.3, 25.2),
    ("L", 398.9, 23.0, 400.3, 25.2),
    ("BOOTH OUT", 423.4, 4.7, 440.2, 7.0),
    ("R", 421.8, 23.0, 423.5, 25.2),
    ("L", 440.0, 23.0, 441.4, 25.2),
    ("POWER", 459.8, 4.8, 470.0, 7.1),
    ("DC IN", 479.2, 4.8, 486.9, 7.1),
    ("PSB-1U", 477.9, 20.4, 487.5, 22.6),
    ("ADAPTOR ONLY", 471.8, 23.4, 493.7, 25.6),
    ("USE", 473.9, 17.4, 479.6, 19.6),
):
    P.text(t, rbox(*b), "REAR", face="rear", color=WHITE)
for x0, x1, v in (
    (64.2, 81.2, 8.1),
    (94.2, 111.4, 7.9),
    (185.7, 214.8, 7.5),
    (226.4, 302.8, 7.4),
    (324.1, 404.8, 7.5),
    (417.2, 446.0, 7.7),
    (458.8, 470.8, 7.9),
    (477.0, 488.6, 7.9),
):
    P.print(
        "printed_line",
        rbox(x0, v - 0.28, x1, v + 0.28),
        "REAR",
        face="rear",
        points=[[R2(528.9 - x1), R2(H0 - v)], [R2(528.9 - x0), R2(H0 - v)]],
        line_mm=0.55,
        color=WHITE,
    )
P.print(
    "printed_dots",
    rbox(206, 37.5, 213, 38.8),
    "REAR",
    face="rear",
    points=[[R2(528.9 - x), R2(H0 - 38.1)] for x in (206.5, 212.3)],
    dot_mm=1.2,
    color=WHITE,
)
P.brand(rbox(480.6, 17.2, 492.2, 19.8), "REAR", "maker name in the line USE ... PSB-1U ADAPTOR ONLY", face="rear")
P.brand(rbox(117.5, 7.5, 179, 17), "REAR", "maker logo", face="rear")
P.brand(rbox(125.5, 29, 171.5, 41), "REAR", "software partner logo", face="rear")
P.print("printed_icon", rbox(69.2, 17.0, 76.0, 20.4), "REAR", face="rear", icon="USB trident sign", color=WHITE)
P.print(
    "printed_icon",
    rbox(14.0, 27.0, 17.9, 32.3),
    "REAR",
    face="rear",
    icon="padlock",
    color=WHITE,
    outline=[
        [R2(528.9 - x), R2(H0 - v)]
        for x, v in (
            (14.0, 29.4),
            (14.6, 29.4),
            (14.6, 28.2),
            (15.3, 27.2),
            (16.6, 27.2),
            (17.3, 28.2),
            (17.3, 29.4),
            (17.9, 29.4),
            (17.9, 32.3),
            (14.0, 32.3),
        )
    ],
)
# end walls: first number = distance from the rear edge of the top face, second = height above the desk
P.brand([286.3, 33.0, 365.3, 45.4], "PART1", "maker logo near the front", face="right")
P.brand([15, 32, 68, 46], "HERO", "software partner logo near the rear, seen at a very flat angle, 3 mm", face="right")
P.brand([315, 32, 368, 46], "SHOP_L", "software partner logo near the front, 6 mm", face="left")
P.brand([18, 32, 97, 46], "SHOP_L", "maker logo near the rear: not seen, expected from the order on the right end", face="left")

# ---- 13. proof and words ----------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="laid over with the key openings as outlines (the keys themselves are 0.3 to 1.5 mm smaller). The pieces beyond 0.5 mm are knobs, caps and jogs: they are 12 to 20 mm tall and dark, so the search catches their shadow, scale ring or top edge; their places come from the printed rings and scales, and the overlays of the five solved pictures confirm them.",
    )
for k, s in (("hero", "HERO"), ("p1", "PART1"), ("p2", "PART2"), ("p4", "PART4"), ("p5", "PART5")):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(s, f"work/cam-{k}.json")
P.gaps = [
    "Bottom (underside): no picture from below found (17 shops with their own search, used listings, reviews; video stills not used). Feet places along the depth, their shape from below (29 mm wide; drawn as a long pad like on the DJ-202), screws, vents and label are open.",
    "Straight pictures of the left and right end were not found. The ends were read on angled pictures; how the slanted end of the lower case meets the rear wall is seen on one used unit only.",
    "Overall height: the maker says 73 mm; top face and mixer knobs met from five solved pictures give 71.8 mm. The knobs were kept as measured. Feet or knobs may be about 1 mm taller on a real unit.",
    "Heights of CUE and PLAY/PAUSE (1.4 mm) are the least certain on the top: two pictures disagree by about 1 mm.",
    "Depth of the scoops in the jog rim comes from the width of their sloping walls, not from a side view.",
    "How far sockets, terminal, power button and cord hook stand out of the rear: no picture from the side; standard sizes or read from above.",
    "Service manual, exploded view and pictures of the inside: not found.",
    "Roland's product pictures and outline data stand behind licence terms: not opened.",
]
P.brief = dict(
    summary="Flat black two-deck controller with a TR-S drum strip along the rear, two metal-topped jogs with light rings, a dark mixer panel in the middle and slanted lower ends.",
    start_from="pioneer-dj-ddj-sb3 for the method; the maker's own DJ-202 (measured at the same time, by its own pictures) has the same family of parts and gave close numbers: knob 19.5 mm high (here 19.4), wide key top 20.4 x 5.45 (here 20.4 x 5.4), light ring 154.8 (here 154.2 on its edge).",
    new_shapes=[
        "Clear smoke-coloured keys with a glowing body and a dark field on the top.",
        "Low clear step keys with a lit field and a clear frame.",
        "Saddle-shaped tempo cap.",
        "Lower case narrower than the slab with ends slanting in, and a rear wall panel that stands out as thin wings.",
    ],
)
P.play = [
    "PLAY/PAUSE and CUE: transport of the deck.",
    "Jog wheel: plate to scratch, rim to bend.",
    "DECK 3 / DECK 4: the left side controls deck 1 or 3, the right side deck 2 or 4.",
    "Step keys 1 to 16 with TR-REC: write the drum pattern; START/STOP runs it.",
    "Pads with HOT CUE, ROLL, TR, SAMPLER modes.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
