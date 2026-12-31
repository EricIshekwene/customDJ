"""XDJ-RX2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

_join = _kit.stacked


def _joined(controls, prints):
    """the kit joins the lines of a label; on a leaning face it kept the place of the first line only: give the joined label its whole place"""
    out = _join(controls, prints)
    for p in out:
        if p.get("line_rects") and p.get("on") in P.planes:
            q = P.planes[p["on"]]
            R_ = [[*q.uv(a, b), *q.uv(c, d)] for a, b, c, d in p["line_rects"]]
            p["line_rects_uv"] = [[round(float(v), 2) for v in r] for r in R_]
            p["uv"] = [
                round(float(v), 2)
                for v in (min(r[0] for r in R_), min(r[1] for r in R_), max(r[2] for r in R_), max(r[3] for r in R_))
            ]
    return out


_kit.stacked = _joined

ID = "pioneer-dj-xdj-rx2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, Q = "manual/XDJ-RX2_DRI1479A_manual.pdf", "manual/XDJ-RX2_DRH1448A_quickstart-manual.pdf"
P.source("M12", M, page=12, title="Operating instructions p.12: whole top view", tag="drw", tol=0.15)
P.source("M12u", M, page=12, title="Operating instructions p.12: USB corner", tag="drw", tol=0.1)
P.source("M13", M, page=13, title="Operating instructions p.13: deck section", tag="drw", tol=0.1)
P.source("M27", M, page=27, title="Operating instructions p.27: mixer section", tag="drw", tol=0.1)
P.source("M27m", M, page=27, title="Operating instructions p.27: microphone section", tag="drw", tol=0.1)
P.source("M10", M, page=10, title="Operating instructions p.10: rear elevation", tag="drw", tol=0.15)
P.source("M10f", M, page=10, title="Operating instructions p.10: front elevation, left corner", tag="drw", tol=0.15)
P.source("Q8", Q, page=8, title="Quick start guide p.8: browse section, seen from straight above", tag="drw", tol=0.1)
P.source("Q18", Q, page=18, title="Quick start guide p.18: specifications")
P.source(
    "NEWS",
    url="https://www.pioneerdj.com/en/news/2017/xdj-rx2-all-in-one-dj-system-for-rekordbox/",
    title="Maker news of 14 September 2017 with the main sizes",
    kind="page",
)
P.source("FLAT", "pioneerdj_xdj-rx2_1.png", title="Maker render, straight-on top view, 3500 px")
P.source("REAR", "pioneerdj_xdj-rx2_2.png", title="Maker render, rear view, 3500 px")
P.source("HERO", "pioneerdj_xdj-rx2_3.png", title="Maker render, three-quarter view from the front right, 3500 px")
P.source("FRONT", "pioneerdj_xdj-rx2_4.png", title="Maker render, high front view, 3500 px")
P.source("HEROW", "pioneerdj_xdj-rx2-w_3.png", title="Maker render of the white version, three-quarter view, 3500 px")
P.source("FRONTW", "pioneerdj_xdj-rx2-w_4.png", title="Maker render of the white version, high front view, 3500 px")
P.source("REARW", "pioneerdj_xdj-rx2-w_2.png", title="Maker render of the white version, rear view, 3500 px")
P.source(
    "LEFT",
    "microcms-assets_47C5A310-E2AB-40DB-8588-0085B817AACB.jpg",
    title="Maker picture from the front left: left end, headphone panel and feet",
)
P.source("LOW", "microcms-assets_06789F0B-DA32-404B-9929-D0702B09FF4C.jpg", title="Maker picture, low front view on a table")
P.source("CHOUS", "microcms-assets_BEFB3C80-803F-4097-9380-392A9B82F3C1.jpg", title="Maker close-up: screen housing and mixer")
P.source("CMIX", "microcms-assets_15B002BF-5144-4B78-9195-D41CC8997393.jpg", title="Maker close-up: mixer from above")
P.source("CPADS", "microcms-assets_CED63647-1CCA-4936-8013-17052C47B3BC.jpg", title="Maker close-up: performance pads")
P.source(
    "CBOOTH",
    "microcms-assets_6BD30758-C82D-4400-BE0A-D40ACBE75302.jpg",
    title="Maker close-up: BOOTH sockets, lock slot, USB and CH2 at the rear",
)
P.source("CMIC", "microcms-assets_FE93FA64-1A0F-4A51-BDF9-6524D01D3AB2.jpg", title="Maker close-up: MIC2 and MIC1 sockets")
P.source("CLINE", "microcms-assets_2F7D9F97-2166-4FA7-ADAB-9162FB7D5420.jpg", title="Maker close-up: CH2, CH1 and AUX sockets")
P.source("CSCREEN", "microcms-assets_831717E7-924C-4F03-A67A-0949DDBD5512.jpg", title="Maker close-up: keys left of the screen")
P.source("CUSB", "microcms-assets_35AD89A5-BBDB-4D5E-8EF2-8D59E7AF74F8.jpg", title="Maker close-up: the two USB slots")
P.source("VDJ", "virtualdj_layout.png", title="VirtualDJ hardware page: numbered layout")
T, U, K, X, S = (
    P.drawing("work/top.json", "M12"),
    P.drawing("work/usb.json", "M12u"),
    P.drawing("work/deck.json", "M13"),
    P.drawing("work/mixer.json", "M27"),
    P.drawing("work/mic.json", "M27m"),
)
B, R, F = P.drawing("work/browse.json", "Q8"), P.drawing("work/rear.json", "M10"), P.drawing("work/front.json", "M10f")


def C(V, x, y, w, h=None, tol=0.45):
    """the drawn shape whose centre and size lie nearest to these numbers (mm)"""
    h = w if h is None else h
    d, i = min(
        (abs(f["x"] - x) + abs(f["y"] - y) + abs(f["w"] - w) + abs(f["h"] - h), i) for i, f in V.F.items() if f["kind"] != "line"
    )
    if d > tol:
        raise SystemExit(f"{V.path}: no shape {w} x {h} at {x}, {y}; the nearest is {i}, {d:.2f} mm off")
    return V[i]


m13, m27, q8, m10, m12, m12u, m27m, m10f = (lambda k: lambda v, how, tol=0.1: drw(v, k, how, tol))("M13"), *[
    (lambda k: lambda v, how, tol=0.1: drw(v, k, how, tol))(k) for k in ("M27", "Q8", "M10", "M12", "M12u", "M27m", "M10f")
]
four = "measured on the four big solved renders (HERO, FRONT and their white twins): the edge lies on this height"
hero = lambda v, tol=0.06, how=four: photo(v, "HERO+FRONT", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W = pub(728.2, "Q18", "width; the drawing is scaled to it")
D = m12(378.04, "outer outline, rear edge to front edge")
H = m10(77.51, "top rim of the case", 0.15)
SLAB = m10(37.5, "underside of the case at the ends", 0.15)
DX = float(
    C(T, 598.117, 196.085, 60.11, tol=3).x - C(T, 130.069, 196.085, 60.11, tol=3).x
)  # right deck = left deck moved by this
TILT = 13.9
SIN, COS, TAN = (f(math.radians(TILT)) for f in (math.sin, math.cos, math.tan))
HY0, HY1, HZ = (
    m12(-57.5, "rear edge of the sloping face"),
    m12(66.57, "front edge of the sloping face"),
    m10(108.4, "highest line of the elevation", 0.15),
)
FACE0 = 93.84  # level of the screen face where the rear edge of the case is (y = 0)
slope = lambda y: FACE0 - float(y) * TAN  # level of the screen face at a plan y
SHEET = hero(1.5, 0.03, "the words and the lamp lines read this much below the clear face, the key openings read level with it")
LEAN = (0, SIN, COS)  # where a piece on the screen face points

P.identity = dict(
    brand="Pioneer DJ",
    model="XDJ-RX2",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=pub(2017, "NEWS", "news of 14 September 2017"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel all-in-one DJ system"; never as the maker\'s product.',
    colours=["black XDJ-RX2", "white XDJ-RX2-W (October 2018)"],
)
P.body(
    W,
    D,
    H,
    SLAB,
    corner_r=m12(5.0, "corner of the outer outline", 0.4),
    published=dict(
        width_mm=pub(728.2, "Q18"),
        depth_mm=pub(443.8, "Q18", "screen housing included"),
        height_mm=pub(108.4, "Q18", "desk to the rear edge of the screen housing"),
        weight_kg=pub(9.1, "Q18"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=m10(2.8, "underside of the lower box"),
        overall_height_mm=HZ,
        slab_underside_mm=SLAB,
        screen_housing=dict(
            y_rear_mm=m12(-65.78, "foot of the rear wall"),
            y_front_mm=HY1,
            x0_mm=m12(219.7, "left side at the base"),
            x1_mm=m12(508.3, "right side at the base"),
            tilt_deg=hero(
                TILT,
                0.1,
                "plane through 28 flat marks of the face on the four solved renders; the quick guide draws round parts 0.970 as deep as wide, 14 degrees",
            ),
            face_level_mm=hero(FACE0, 0.1, "level of the face plane at y = 0; it falls 0.2475 mm for each mm toward the player"),
        ),
    ),
    feet=dict(count=4, dia_mm=67.0, note="four large metal-look cylinders; a small stud in the middle does not reach the desk"),
    engine=dict(
        body_color="#2b2b2c",
        face_color="#2b2b2c",
        top_color="#1d1d1e",
        legend_color="#dcdcdc",
        legend_dim_color="#a8a8a8",
        top_roughness=0.38,
        top_metalness=0.35,
        modules=[
            dict(id="deck_left", x=[3.8, 253.4], finish="brushed black metal look, hairlines along x"),
            dict(id="mixer", x=[255.8, 472.4], finish="brushed black metal look, hairlines along x"),
            dict(id="deck_right", x=[474.8, 724.4], finish="brushed black metal look, hairlines along x"),
        ],
        seams=[dict(x=254.6), dict(x=473.6), dict(y=67.7)],
    ),
)
P.plane(
    "screen",
    (
        q8(223.08, "left edge of the face plate"),
        q8(-56.67, "rear edge of the face plate"),
        hero(107.87, 0.1, "level of the face at its rear edge"),
    ),
    hero(TILT, 0.1, "plane through 28 flat marks of the face on the four solved renders"),
    (q8(282.03, "width of the face plate"), q8(126.96, "plan depth 123.24 / cos 13.9 degrees")),
    "Q8",
    "the gloss face of the screen housing: keys, screen, rotary selector and their printing lie on it; its middle stands out behind the case",
)
P.materials = [
    dict(
        part="deck and mixer plates",
        material="sheet with a brushed metal look (est)",
        finish="black, fine hairlines run left to right",
        color="#1d1d1e",
        src="FLAT",
    ),
    dict(
        part="microphone strip, USB strip, screen face",
        material="plastic (est)",
        finish="mirror gloss black",
        color="#060606",
        src="HERO",
    ),
    dict(part="case", material="plastic (est)", finish="fine grained dark grey metallic paint", color="#2b2b2c", src="HERO"),
    dict(part="feet", material="metal look sleeve", finish="brushed round, bright", color="#b5b5b5", src="HERO"),
]
P.specs = dict(
    power="AC 110 to 240 V, 50/60 Hz, 41 W, standby 0.4 W",
    audio="24 bit / 44.1 kHz",
    weight_kg=9.1,
    screen="7-inch colour touch screen",
    pads="8 for each deck, lit in many colours",
)
P.io = [
    dict(panel="rear", what="LINE in CH1 and CH2, RCA pairs", count=2),
    dict(panel="rear", what="PHONO in CH1 and CH2, RCA pairs", count=2),
    dict(panel="rear", what="AUX in, RCA pair", count=1),
    dict(panel="rear", what="MIC1 and MIC2, XLR and 6.35 mm TRS combo", count=2),
    dict(panel="rear", what="MASTER1 out, XLR pair", count=1),
    dict(panel="rear", what="MASTER2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, 6.35 mm TRS pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC IN", count=1),
    dict(panel="rear", what="SIGNAL GND", count=1),
    dict(panel="front", what="PHONES, 6.35 mm and 3.5 mm", count=2),
    dict(panel="top", what="USB type A", count=2),
]
P.check("overall depth: screen housing rear foot to the front edge", D + 65.78, 443.8, "Q18", 0.3)
P.check("overall height: highest line of the rear elevation", HZ, 108.4, "Q18", 0.3)
P.check("jog wheel diameter: rear elevation against the top drawing", 153.46, C(K, 130.07, 196.085, 153.42).w, "M13", 0.3)

# ---- helpers for the control pieces ----------------------------------------------------------------------------------------
TRAVEL = lambda: est(0.4, "tact switch under the key", 0.3)
FACE = "heights count from the top face; minus = below it, down in the bowl or the opening"
OFFGLOW = "The colour comes from the light; switched off the plastic is a pale neutral grey (est)."


def rkey(id, name, hole, body, rz, h, colour, refs, light=None, in_plate=True, style="round_unlit", lens=None, build=(), **kw):
    """round key. hole: diameter of the opening; body: diameter of its side wall; rz: outline from the hidden foot to the middle of the top.
    in_plate: the opening is cut into the top plate; else it is the hole of a bowl or of a clear strip"""
    dims = dict(
        {"opening_dia" if in_plate else "hole_dia": hole},
        body_below_face=est(-rz[0][1], "the wall goes down into the opening, its foot is hidden", 1),
        **kw.pop("dims", {}),
    )
    out = [[round(a, 2), round(z, 2)] for a, z in rz]
    prof = dict(kind="revolve", rz=out, base=FACE, c=h.c, src=h.src, tol=h.tol)
    if lens:
        prof = dict(
            kind="solids",
            solids=[
                dict(rz=out),
                dict(cyl=[plain(lens), 0.5], at=[0, 0, round(float(h) - 0.46, 2)], colour=kw.get("dot", "#ff3b1a"), glow=1.0),
            ],
            base=FACE,
            c=h.c,
            src=h.src,
            tol=h.tol,
        )
        dims["led_window_dia"] = lens
    kw.pop("dot", None)
    P.part(
        id,
        name,
        "button",
        dict(dia=body, h=h),
        dims=dims,
        profile=prof,
        look=dict(type="button", style=style, hole_dia=plain(hole), **({"light": light} if light else {}), **kw.pop("look", {})),
        colour=colour,
        material=kw.pop("material", "plastic"),
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
        refs=refs,
        light=dict(colour=light, where=kw.pop("where", "the whole key glows")) if light else None,
        build=["Revolve the profile.", *build],
        **kw,
    )


def bkey(
    id,
    name,
    opening,
    key,
    face,
    h,
    edge,
    colour,
    refs,
    light=None,
    r=1.0,
    down=-3.0,
    style="framed",
    build=(),
    solids=None,
    in_plate=True,
    **kw,
):
    """rectangular key. opening, key, face: (w, d) of the hole, of the outer outline and of the printed or flat top; edge: level of the outer
    outline, from there a bevel leads up to the top"""
    (ow, od), (w, d), (fw, fd) = opening, key, face
    e = float(edge)
    sol = [
        dict(
            inset=[[0, down], [0, round(e, 2)], [round((float(w) - float(fw)) / 2, 2), round(float(h), 2)]],
            w=plain(w),
            d=plain(d),
            r=r,
        )
    ]
    if style.startswith("framed"):
        sol.append(dict(box=[plain(fw), plain(fd), 0.12], r=0.3, at=[0, 0, round(float(h) - 0.08, 2)], colour="#070708"))
    sol += solids or []
    if light:
        sol[0].update(colour=light, glow=0.6)
    o = "opening_" if in_plate else "hole_"
    P.part(
        id,
        name,
        kw.pop("kind", "button"),
        dict(w=w, d=d, h=h, corner_r=drw(r, w.src, "corner of the key outline", 0.3)),
        dims={
            o + "w": ow,
            o + "d": od,
            o
            + "corner_r": drw(
                kw.pop("hole_r", 1.4), ow.src if ow.src and ow.src != "est" else w.src, "corner of the opening", 0.3
            ),
            "top_face_w": fw,
            "top_face_d": fd,
            "bevel_foot_h": edge,
            "body_below_face": est(-down, "the wall goes down into the opening, its foot is hidden", 1),
            **kw.pop("dims", {}),
        },
        profile=dict(kind="solids", solids=sol, base=FACE, c=h.c, src=h.src, tol=h.tol),
        look=dict(
            dict(type="button", style=style),
            hole=dict(w=plain(ow), d=plain(od)),
            **({"light": light} if light else {}),
            **kw.pop("look", {}),
        ),
        colour=colour,
        material=kw.pop("material", "translucent plastic with a printed top"),
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
        refs=refs,
        light=(
            dict(colour=light, where=kw.pop("where", "side walls and lettering; the printed top stays dark")) if light else None
        ),
        build=[
            "Rounded box; from the outer outline a bevel leads up to the smaller top.",
            *(["Dark printed plate on the top; the lettering is left open and glows."] if style.startswith("framed") else []),
            *build,
        ],
        **kw,
    )


def bowl(id, name, outer, inner, depth, refs, steps=(), **kw):
    """ring let into the panel round a key: rim flush with the panel, then a hollow slope down to the key hole"""
    o, i = float(outer) / 2, float(inner) / 2
    s = [float(v) / 2 for v in steps]
    rim = s[0] if s else o - 0.7
    h = depth + est(1.2, "thickness under the slope, hidden", 0.8)
    top, dep = float(h), float(depth)
    rz = [
        [o, 0],
        [o, top],
        [rim, top],
        *[[a, top - dep * f] for a, f in zip(s[1:], (0.3, 0.6, 0.8))],
        [i + 0.3, top - dep],
        [i, top - dep - 0.2],
        [i, 0],
        [o, 0],
    ]
    P.part(
        id,
        name,
        "ring",
        dict(dia=outer, h=h),
        dims=dict(opening_dia=outer, inner_dia=inner, bowl_depth=depth, **{f"step_{n + 1}_dia": v for n, v in enumerate(steps)}),
        profile=dict(
            kind="revolve",
            rz=[[round(a, 2), round(z, 2)] for a, z in rz],
            base="its own underside; the rim is flush with the panel",
            c=outer.c,
            src=outer.src,
            tol=0.1,
        ),
        look=dict(type="ring"),
        material="plastic",
        colour=kw.pop("colour", "#2a2a2b"),
        finish="satin dark grey, bright silver on the white version",
        refs=refs,
        build=["Ring flush with the panel; its inner side curves down to the key hole."],
        **kw,
    )


def well(
    id, name, w, d, r, floor_w, floor_d, depth, holes, refs, kind="panel", colour="#2a2a2b", in_plate=True, steps=None, **kw
):
    """rectangular bowl let into the panel: flush rim, four sloping sides, a floor with the openings in it. holes: solids to cut.
    steps: [[inset, depth], ...] of the sloping side from the rim to the floor"""
    h = depth + est(1.2, "thickness under the floor, hidden", 0.8)
    top, dep = float(h), float(depth)
    side = steps or [[0.7, 0], [round((float(w) - float(floor_w)) / 2, 2), dep]]
    cut = [[a, round(top - z + (0.02 if z == 0 else 0), 2)] for a, z in reversed(side)]
    sol = [
        dict(inset=[[0, 0], [0, round(top, 2)]], w=plain(w), d=plain(d), r=plain(r)),
        dict(inset=cut, w=plain(w), d=plain(d), r=plain(r), cut=True),
    ] + [dict(q, cut=True) for q in holes]
    o = "opening_" if in_plate else "hole_"
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h, corner_r=r),
        dims={
            o + "w": w,
            o + "d": d,
            o + "corner_r": r,
            "floor_w": floor_w,
            "floor_d": floor_d,
            "bowl_depth": depth,
            "rim_w": est(side[0][0], "flush rim between the two outer lines of the drawing", 0.2),
            **kw.pop("dims", {}),
        },
        profile=dict(
            kind="solids", solids=sol, base="its own underside; the rim is flush with the panel", c=w.c, src=w.src, tol=0.15
        ),
        look=dict(type="panel"),
        material="plastic",
        colour=colour,
        finish="satin dark grey, bright silver on the white version",
        refs=refs,
        build=[
            "Rounded plate flush with the panel.",
            "Four sloping sides lead down to the floor.",
            "Cut the openings of the keys into the floor.",
        ],
        **kw,
    )


def on(V, x, y):
    return (drw(x, V.src, "centre"), drw(y, V.src, "centre"))


RED, ORANGE, BLUE, GREEN, WHITE, LIME, AMBER = "#ff3a30", "#ff9a45", "#2f7dff", "#8fe03a", "#f2f2f2", "#b9dc2a", "#ff9a45"

# ---- deck controls ---------------------------------------------------------------------------------------------------------
JX, JY = 130.069, 196.085
r13 = lambda what="plan": ("M13", what)
rkey(
    "key_loop",
    "LOOP IN / OUT key",
    C(K, 28.06, 91.9, 13.5).w,
    C(K, 28.06, 91.9, 12.8).w,
    [[0, -3.5], [6.4, -3.5], [6.4, 1.0], [5.88, 1.3], [4.6, 1.65], [2.8, 1.9], [0, 2.0]],
    m10(2.0, "highest point of the two keys"),
    "orange, lit",
    [
        r13("plan circles"),
        ("M10", "crown and rim from behind"),
        ("HERO", "both keys glow, standing in dark bowls"),
        ("HEROW", "the same keys in bright bowls"),
    ],
    ORANGE,
    in_plate=False,
    style="round_lit",
    finish="satin translucent",
    material="translucent plastic",
    dims=dict(
        crown_dia=C(K, 28.06, 91.9, 11.76).w,
        crown_h=m10(1.3, "crown circle from behind"),
        side_top_h=m10(1.0, "upper end of the side wall"),
    ),
)
SMALL = [[0, -3.0], [4.14, -3.0], [4.14, -0.2], [4.01, 0], [3.7, 0.29]]  # side wall, two drawn circles 8.27 and 8.02, crown 7.39
small = lambda V_, x, y: dict(crown_dia=C(V_, x, y, 7.39, tol=0.6).w, crown_h=m10(0.29, "crown circle from behind"))
rkey(
    "key_reloop",
    "RELOOP/EXIT key",
    C(K, 84.06, 91.9, 9.0).w,
    C(K, 84.06, 91.9, 8.27).w,
    [*SMALL, [1.55, 0.8], [0, 0.87]],
    m10(0.87, "highest point: the lens"),
    "#2b2b2c",
    [r13("plan circles"), ("M10", "crown and lens from behind"), ("HERO", "dark key with an orange window")],
    ORANGE,
    in_plate=False,
    style="round_unlit_led_dot",
    lens=C(K, 84.06, 91.9, 3.1).w,
    dot=ORANGE,
    where="only the small round window in the middle",
    finish="satin dark grey",
    dims=small(K, 84.06, 91.9),
)
rkey(
    "key_slip",
    "SLIP key",
    C(K, 53.56, 133.08, 9.0).w,
    C(K, 53.56, 133.08, 8.27).w,
    [*SMALL, [1.55, 0.8], [0, 0.87]],
    m10(0.87, "as the RELOOP/EXIT key: the same circles", 0.15),
    "#2b2b2c",
    [r13("plan circles"), ("HERO", "dark key with a red window"), ("M10", "the same key at RELOOP/EXIT from behind")],
    RED,
    in_plate=False,
    style="round_unlit_led_dot",
    lens=C(K, 53.56, 133.08, 3.1).w,
    dot=RED,
    where="only the small round window in the middle",
    finish="satin dark grey",
    dims=small(K, 53.56, 133.08),
)
rkey(
    "key_delete",
    "DELETE key",
    C(T, 174.6, 91.9, 9.0).w,
    C(T, 174.6, 91.9, 8.09, tol=0.6).w,
    [*SMALL, [1.55, 0.8], [0, 0.87]],
    m10(0.87, "as the RELOOP/EXIT key", 0.15),
    "#2b2b2c",
    [("M12", "plan circles"), ("HERO", "dark key in its bowl, no window")],
    None,
    in_plate=False,
    finish="satin dark grey",
    dims=dict(crown_dia=C(T, 174.6, 91.9, 7.3, tol=0.6).w, crown_h=m10(0.29, "as the RELOOP/EXIT key", 0.15)),
)
DOME = [[0, -1.5], [4.14, -1.5], [4.14, -0.2], [4.01, 0], [3.97, 0.29], [3.75, 0.62], [2.9, 1.05], [1.55, 1.38], [0, 1.49]]
dome = dict(
    chamfer_dia=m13(9.23, "inner line of the opening, a 0.2 mm chamfer", 0.05),
    crown_dia=m13(7.39, "crown circle", 0.1),
    crown_h=m10(0.62, "crown from behind"),
)
rkey(
    "key_small",
    "Small round key (CALL, MEMORY)",
    C(T, 130.1, 91.9, 9.6).w,
    C(K, 232.08, 202.58, 8.27).w,
    DOME,
    m10(1.49, "highest point of the dome"),
    "#2b2b2c",
    [("M12", "plan circles"), ("M10", "crown and dome from behind"), ("HERO", "four dark domed keys")],
    None,
    finish="satin dark grey, no bowl",
    dims=dict(dome),
)
rkey(
    "key_tempo",
    "TEMPO range key",
    C(K, 232.08, 202.58, 9.6).w,
    C(K, 232.08, 202.58, 8.27).w,
    DOME,
    m10(1.49, "as the CALL key: the same circles", 0.15),
    "#2b2b2c",
    [r13("plan circles"), ("HERO", "dark domed key"), ("M10", "the same key at CALL from behind")],
    None,
    finish="satin dark grey, no bowl",
    dims=dict(dome),
)
LENS = [*DOME[:4], [4.01, 0.34], [3.7, 0.79], [1.55, 1.37], [0, 1.49]]
rkey(
    "key_master_tempo",
    "MASTER TEMPO key",
    C(K, 232.08, 225.09, 9.6).w,
    C(K, 232.08, 225.09, 8.27).w,
    LENS,
    m10(1.49, "as MASTER REC: the same circles; 1.3 on the renders", 0.2),
    "#2b2b2c",
    [r13("plan circles"), ("HERO", "dark key with a red window"), ("M10", "the same key at MASTER REC from behind")],
    RED,
    style="round_unlit_led_dot",
    lens=C(K, 232.08, 225.09, 3.1).w,
    dot=RED,
    where="only the small round window in the middle",
    finish="satin dark grey, no bowl",
    dims=dict(dome, crown_h=m10(0.79, "crown of the MASTER REC key", 0.15)),
)
FLATKEY = [[0, -3.0], [6.4, -3.0], [6.4, 1.0], [5.75, 1.5], [0, 1.5]]
flat = lambda x, y: dict(top_dia=C(K, x, y, 11.5).w, bevel_foot_h=hero(1.0, 0.1, "outer circle on the solved renders"))
rkey(
    "key_search",
    "TRACK SEARCH / SEARCH key",
    C(K, 19.56, 181.1, 13.5).w,
    C(K, 19.56, 181.1, 12.79).w,
    FLATKEY,
    m10(1.5, "flat top"),
    "#1a1a1b",
    [
        r13("plan circles"),
        ("M10", "flat top and rim from behind"),
        ("HERO", "pairs of dark keys in capsule bowls"),
        ("LEFT", "glossy spun tops"),
    ],
    None,
    in_plate=False,
    style="round_icon",
    finish="glossy black, spun rings in the top, white signs",
    dims=flat(19.56, 181.1),
)
rkey(
    "key_sync",
    "SYNC key",
    C(K, 223.18, 164.5, 13.5).w,
    C(K, 223.18, 164.5, 12.79).w,
    FLATKEY,
    m10(1.5, "flat top"),
    "#2b2b2c",
    [
        r13("plan circles and the flat label field"),
        ("M10", "flat top and rim from behind"),
        ("HERO", "dark key with a white lit label"),
    ],
    WHITE,
    in_plate=False,
    style="round_lit_label",
    finish="satin dark grey",
    where="only the label field across the middle",
    dims=flat(223.18, 164.5),
)
rkey(
    "key_master",
    "MASTER key",
    C(K, 240.98, 164.5, 13.5).w,
    C(K, 240.98, 164.5, 12.79).w,
    FLATKEY,
    m10(1.5, "flat top"),
    "#2b2b2c",
    [
        r13("plan circles and the flat label field"),
        ("M10", "flat top and rim from behind"),
        ("HERO", "dark key with an orange lit label"),
    ],
    ORANGE,
    in_plate=False,
    style="round_lit_label",
    finish="satin dark grey",
    where="only the label field across the middle",
    dims=flat(240.98, 164.5),
)
P.part(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    "button",
    dict(dia=C(K, 34.56, 303.1, 28.58).w, h=m10(1.5, "flat top; the same on the renders")),
    dims=dict(
        hole_dia=C(K, 34.56, 303.1, 29.2).w,
        bevel_foot_dia=C(K, 34.56, 303.1, 28.0).w,
        face_dia=C(K, 34.56, 303.1, 26.0).w,
        bevel_h=m10(1.0, "from 0.5 to 1.5 above the panel"),
        body_below_face=est(3.5, "the wall goes down into the bowl, its foot is hidden", 1),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, -3.5], [14.29, -3.5], [14.29, 0.3], [14.0, 0.5], [13.0, 1.5], [0, 1.5]],
        base=FACE,
        c="drw",
        src="M10",
        tol=0.15,
    ),
    look=dict(type="button", style="transport_metal_cap", hole_dia=29.2),
    material="spun metal face on plastic",
    colour="#c4c4c4",
    finish="spun metal, circular hairlines with fan highlights; bright bevel",
    motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
    refs=[
        r13("plan circles"),
        ("M10", "bevel and flat top from behind"),
        ("HERO", "two metal keys with lit lettering"),
        ("HEROW", "the same on the white version"),
    ],
    detail=["Only the lettering lights: amber CUE, lime PLAY/PAUSE sign.", "It stands in a dark bowl 35.6 mm wide."],
    build=["Revolve the profile.", "Radial anisotropic finish on the top.", "Emissive lettering."],
)
KEYH = dict(rev=hero(0.48), vinyl=hero(0.46), shift=hero(1.47), mode=hero(1.5), pad=hero(2.0))
EDGE = lambda v, tol=0.12: hero(v, tol, "the outer outline of the plan lies on this height in the four solved renders")
near = lambda v: est(v, "the key outline and a gap of 0.3 mm: the opening line cannot be told from the shadow", 0.3)
wh = lambda q: (q.w, q.h)
two = lambda f, w, h, how, tol=0.1: (f(w, how, tol), f(h, how, tol))
bkey(
    "key_rev",
    "DIRECTION REV key",
    (near(15.1), near(9.1)),
    two(m13, 14.52, 8.5, "outer outline of the key"),
    two(m13, 12.6, 6.7, "flat top"),
    KEYH["rev"],
    EDGE(-0.1),
    "red, lit",
    [r13("plan"), ("HERO", "red key in a rounded bowl"), ("HEROW", "the same in a bright bowl")],
    RED,
    r=1.0,
    in_plate=False,
    style="lit_full",
    where="the whole key glows, dark lettering",
    material="translucent plastic",
    finish="satin",
)
bkey(
    "key_vinyl",
    "JOG MODE VINYL key",
    (near(15.1), near(9.1)),
    two(m13, 14.52, 8.5, "outer outline of the key"),
    two(m13, 12.6, 6.7, "flat top"),
    KEYH["vinyl"],
    EDGE(-0.1),
    "blue sides, black top",
    [r13("plan"), ("HERO", "blue key with a dark top in a rounded bowl"), ("HEROW", "the same in a bright bowl")],
    BLUE,
    r=1.0,
    in_plate=False,
    finish="gloss print",
    dims=dict(print_w=C(K, 232.08, 133.08, 11.9, 6.11).w, print_d=C(K, 232.08, 133.08, 11.9, 6.11).h),
)
bkey(
    "key_shift",
    "SHIFT key",
    (near(15.6), near(7.6)),
    two(m13, 15.0, 7.0, "outer outline of the key"),
    two(m13, 13.2, 5.2, "flat top", 0.3),
    KEYH["shift"],
    EDGE(0.4, 0.2),
    "#2b2b2c",
    [r13("plan with the printed frame"), ("HERO", "dark key with a white frame line"), ("FLAT", "from above")],
    None,
    r=1.0,
    in_plate=False,
    style="rubber",
    material="plastic",
    finish="satin dark grey, white print",
)
MODE = (
    ("hot_cue", "HOT CUE", 82.07, WHITE),
    ("beat_loop", "BEAT LOOP", 114.08, "#ff8a2a"),
    ("slip_loop", "SLIP LOOP", 146.09, "#5b8cff"),
    ("beat_jump", "BEAT JUMP", 178.1, "#e8202c"),
)
for i, n, x, col in MODE:
    bkey(
        "key_mode_" + i,
        f"Pad mode key {n}",
        two(m13, 27.6, 7.6, "opening"),
        two(m13, 26.3, 6.3, "outer outline of the key"),
        wh(C(K, 82.07, 289.9, 24.4, 4.4)),
        KEYH["mode"],
        EDGE(1.03),
        f"{col} sides, black top",
        [r13("plan"), ("HERO", "four mode keys in white, orange, blue and red"), ("CPADS", "close up")],
        col,
        r=0.8,
        finish="gloss print",
    )
PADC = ("#ff5a50", "#46c8f0", "#9adf3c", "#5f86ff", "#8be03c", "#ff9a50", "#3fb8f5", "#ffe04a")
SQ = lambda s, c: dict(
    xy=[[-s / 2, -s / 2], [s / 2, -s / 2], [s / 2, s / 2], [-s / 2, s / 2]],
    holes=[[[-s / 2 + 1, -s / 2 + 1], [s / 2 - 1, -s / 2 + 1], [s / 2 - 1, s / 2 - 1], [-s / 2 + 1, s / 2 - 1]]],
    h=0.06,
    colour=c,
    glow=1.0,
)
for n in range(8):
    f = SQ(22.86, PADC[n])
    f["at"] = [0, 0, round(float(KEYH["pad"]) - 0.02, 2)]
    bkey(
        f"pad_{n + 1}",
        f"Performance pad {n + 1}",
        two(m13, 27.6, 27.6, "opening"),
        wh(C(K, 82.07, 318.9, 26.68)),
        two(m13, 25.3, 25.3, "flat top inside the soft edge", 0.3),
        KEYH["pad"],
        EDGE(1.4),
        "#2a2a2b, lit frame line",
        [r13("plan with the lit frame"), ("HERO", "eight pads, each frame in its own colour"), ("CPADS", "close up")],
        None,
        r=2.0,
        style="pad_rgb_edge_lit",
        kind="pad",
        look=dict(type="performance_pad", photo_color=PADC[n], light=PADC[n]),
        material="rubber (est)",
        finish="fine matt grain, dark grey",
        dims=dict(frame_outer_w=C(K, 82.07, 318.9, 22.86).w, frame_inner_w=C(K, 82.07, 318.9, 20.86).w),
        solids=[f],
        detail=["A 1 mm wide square line in the top lights in the colour of the pad; the rest stays dark."],
        build=["Thin emissive square frame, 1 mm wide, flush with the top."],
    )
# bowls and wells of the deck: depth = level of the key hole in the solved renders of the white version, whose bowls are bright
DEEP = lambda v, tol=0.12: photo(v, "HEROW+FRONTW", "level of the key hole in the solved renders of the white version", tol)
BD = dict(
    loop=DEEP(1.0),
    small=DEEP(0.75),
    trans=DEEP(1.15),
    caps=DEEP(0.75),
    rect=DEEP(0.75),
    tempo=hero(3.45, 0.03, "the scale lines printed on the floor read this much below the plate"),
)
bowl(
    "bowl_loop",
    "Bowl round LOOP IN / OUT",
    C(K, 28.06, 91.9, 19.1).w,
    C(K, 28.06, 91.9, 13.5).w,
    BD["loop"],
    [r13("plan circles"), ("HERO", "dark bowl"), ("HEROW", "bright bowl, its hollow shape is easy to see")],
    [C(K, 28.06, 91.9, d).w for d in (17.7, 16.77, 16.27)],
)
bowl(
    "bowl_small",
    "Bowl round RELOOP/EXIT, SLIP and DELETE",
    C(K, 84.06, 91.9, 13.6).w,
    C(K, 84.06, 91.9, 9.0).w,
    BD["small"],
    [r13("plan circles"), ("HERO", "dark bowl"), ("HEROW", "bright bowl")],
    [C(K, 84.06, 91.9, d).w for d in (12.2, 11.27, 10.77)],
)
bowl(
    "bowl_transport",
    "Bowl round CUE and PLAY/PAUSE",
    C(K, 34.56, 303.1, 35.6).w,
    C(K, 34.56, 303.1, 29.2).w,
    BD["trans"],
    [r13("plan circles"), ("HERO", "dark ring round the metal keys"), ("HEROW", "bright ring")],
    [C(K, 34.56, 303.1, d).w for d in (34.2, 32.2)],
)
rect_hole = lambda w, d, r, x=0, y=0: dict(box=[w, d, 30], at=[x, y, -5], r=r)
round_hole = lambda dia, x, y=0: dict(cyl=[dia, 30], at=[x, y, -5])
well(
    "well_rev",
    "Bowl round REV and VINYL",
    C(K, 28.07, 133.08, 22.24, 15.4).w,
    C(K, 28.07, 133.08, 22.24, 15.4).h,
    m13(2.54, "corner"),
    C(K, 28.07, 133.08, 18.1, 11.1).w,
    C(K, 28.07, 133.08, 18.1, 11.1).h,
    BD["rect"],
    [rect_hole(15.1, 9.1, 1.0)],
    [r13("plan"), ("HERO", "dark rounded bowl"), ("HEROW", "bright rounded bowl")],
)
well(
    "well_shift",
    "Bowl round SHIFT",
    C(K, 28.22, 247.09, 21.27, 13.54).w,
    C(K, 28.22, 247.09, 21.27, 13.54).h,
    m13(2.52, "corner"),
    m13(17.1, "floor outline", 0.3),
    m13(9.2, "floor outline", 0.3),
    BD["rect"],
    [rect_hole(15.6, 7.6, 1.0)],
    [r13("plan"), ("HERO", "dark rounded bowl"), ("HEROW", "bright rounded bowl")],
)
for i, n, w, p, seen in (
    (
        "search",
        "TRACK SEARCH and SEARCH",
        34.83,
        C(K, 36.56, 181.1, 13.5).x - C(K, 19.56, 181.1, 13.5).x,
        "two capsules on each deck",
    ),
    ("sync", "BEAT SYNC", 35.6, C(K, 240.98, 164.5, 13.5).x - C(K, 223.18, 164.5, 13.5).x, "one capsule on each deck"),
):
    q = round(float(p) / 2, 2)
    well(
        "well_" + i,
        f"Capsule bowl for the {n} pair",
        m13(w, "capsule outline"),
        m13(17.8, "capsule outline"),
        m13(8.9, "half the depth: round ends"),
        m13(w - 2.6, "floor outline", 0.3),
        m13(15.23, "floor outline", 0.3),
        BD["caps"],
        [round_hole(13.5, -q), round_hole(13.5, q)],
        [r13(seen), ("HERO", "dark capsule bowls"), ("HEROW", "bright capsules")],
        dims=dict(hole_dia=C(K, 19.56, 181.1, 13.5).w, hole_pitch=p),
    )
# ---- jog wheel ---------------------------------------------------------------------------------------------------------------
J = lambda d: C(K, 130.069, 196.085, d).w
P.part(
    "jog_ring",
    "Bright ring and dish round the jog wheel",
    "ring",
    dict(dia=J(166.82), h=est(7.19, "dish depth and the hidden floor under it", 2)),
    dims=dict(
        opening_dia=J(166.82),
        crest_dia=J(165.42),
        crest_inner_dia=J(164.42),
        crest_above_panel=m10(0.19, "thin raised line"),
        dish_foot_dia=J(155.42),
        inner_dia=J(155.01),
        dish_depth=hero(3.5, 0.7, "circle 155.4 mm at the foot of the dish on the solved renders"),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [83.41, 0],
            [83.41, 7.0],
            [82.71, 7.19],
            [82.21, 7.19],
            [80.8, 5.4],
            [79.3, 4.1],
            [77.71, 3.5],
            [77.51, 3.5],
            [77.51, 0],
            [83.41, 0],
        ],
        base="its own underside, 7 mm below the panel",
        c="drw",
        src="M13",
        tol=0.15,
    ),
    look=dict(type="ring"),
    material="plastic with a metal coat (est)",
    colour="#d5d5d6",
    finish="polished silver",
    refs=[
        r13("five circles"),
        ("M10", "raised line on the panel"),
        ("HERO", "bright ring that dips down to the wheel"),
        ("FRONT", "ring from the front"),
    ],
    build=["Turned ring: a 1.4 mm wide crest, then a hollow slope down to the gap at the wheel."],
    unknown=["true depth of the dish floor"],
)
JP = [
    [0, -4.0],
    [76.5, -4.0],
    [76.73, 0.5],
    [75.84, 2.0],
    [71.97, 8.0],
    [71.21, 9.07],
    [68.33, 12.78],
    [67.29, 14.0],
    [66.5, 14.74],
    [65.92, 15.0],
    [63.52, 15.0],
    [63.32, 14.8],
    [63.32, 14.2],
    [30.3, 14.2],
    [30.3, 11.4],
    [0, 11.4],
]


def scoop_solids():
    """20 round finger hollows in the leaning side of the wheel, 15.9 mm wide on the plan, from 1.85 to 14.0 mm above the panel. Two balls
    side by side make each one a little wider than high; the side points outward and up at 35 degrees"""
    out, R0, deep = [], 18.4, 1.6
    for n in range(20):
        a = math.radians(18 * n)
        s, c = math.sin(a), -math.cos(a)
        nx = (s * 0.815, c * 0.815, 0.580)
        k = R0 - deep
        for e in (-1.0, 1.0):
            out.append(
                dict(
                    ball=2 * R0,
                    at=[
                        round(72.0 * s - e * c + nx[0] * k, 2),
                        round(72.0 * c + e * s + nx[1] * k, 2),
                        round(7.95 + nx[2] * k - R0, 2),
                    ],
                    cut=True,
                )
            )
    return out


P.part(
    "jog_wheel",
    "Jog wheel, scalloped side ring",
    "jog",
    dict(dia=J(153.42), h=m10(15.0, "top of the rim; the same on the renders")),
    dims=dict(
        rim_top_outer_dia=J(131.84),
        rim_top_edge_dia=J(133.19),
        plate_seat_dia=J(127.03),
        groove_dia=J(126.64),
        hollow_count=drw(20, "M13", "ovals counted: 40 half outlines", 0),
        hollow_pitch_deg=drw(18, "M13", "360 / 20", 0.1),
        first_hollow_deg=drw(0, "M13", "one hollow points to the rear", 0.3),
        hollow_z0=m10(1.85, "lower end of an oval"),
        hollow_z1=m10(14.0, "upper end of an oval"),
        hollow_width=m13(15.9, "oval at the rear, seen straight on", 0.2),
        hollow_depth=est(1.6, "read from the shading of the render only", 0.8),
        dot_rows=drw(20, "M13", "one row of three raised dots between two hollows", 0),
        dot_foot_dia=m13(2.42, "round dot, long side of its oval", 0.1),
        dot_top_dia=m13(1.72, "round dot, long side of its oval", 0.1),
        dot_rise=m13(0.58, "top circle 0.47 mm farther out than the foot circle on a side that points 35 degrees up", 0.15),
        dot_r=[m13(67.97, "upper dot"), m13(72.0, "middle dot"), m13(75.23, "lower dot")],
        dot_h=[m10(13.1, "upper dot"), m10(8.5, "middle dot"), m10(3.3, "lower dot")],
        dot_first_deg=[m13(7.7, "upper dot"), m13(9.0, "middle dot"), m13(10.15, "lower dot")],
        body_below_face=est(4.0, "the wheel runs down into the dish, its foot is hidden", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=JP), *scoop_solids()],
        dots=[
            dict(r=67.97, count=20, dia=2.42, top_dia=1.72, z=13.05, lean_deg=54.6, rise=0.58, first_deg=7.7),
            dict(r=72.0, count=20, dia=2.42, top_dia=1.72, z=7.95, lean_deg=54.6, rise=0.58, first_deg=9.0),
            dict(r=75.23, count=20, dia=2.42, top_dia=1.72, z=2.95, lean_deg=54.6, rise=0.58, first_deg=10.15),
        ],
        base=FACE,
        c="drw",
        src="M10",
        tol=0.15,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_scalloped_display",
        top_finish="metal",
        top_color="#5b5b5c",
        rim_color="#2e2e2f",
        hub_color="#0a0a0b",
        dot_color="#38383a",
        scallops=20,
    ),
    material="plastic",
    colour="#2e2e2f",
    finish="satin dark grey, soft touch look (est)",
    detail=[
        "20 round finger hollows in the leaning side, one every 18 degrees, the first at the rear.",
        "Between two hollows stands a row of three small raised dots, 2.4 mm wide at the foot; the row leans, its lower dot stands 2.5 degrees farther on.",
        "The side leans in from 153.4 mm at the panel to 133.2 mm at the top edge.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.4, "touch top moves slightly", 0.4)),
    refs=[
        r13("plan with 20 hollows and 60 raised dots"),
        ("M10", "side view with hollows and dots"),
        ("HERO", "side ring at an angle"),
        ("FRONTW", "side ring from the front: hollows shade the other way than the raised dots"),
    ],
    build=["Revolve the profile.", "Cut 20 hollows with a ball or an ellipsoid.", "Add 20 rows of three raised dots."],
    unknown=["exact depth of a hollow"],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate",
    "jog",
    dict(dia=J(126.11), h=est(0.8, "metal sheet let into the rim", 0.4)),
    dims=dict(
        display_dia=J(60.11),
        groove_w=m13(0.26, "gap between plate and rim"),
        level_above_face=hero(15.0, 0.1, "its edge circles read level with the top of the rim"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[30.1, 0], [63.05, 0], [63.05, 0.75], [63.0, 0.8], [30.1, 0.8], [30.1, 0]])],
        base="its underside",
        c="drw",
        src="M13",
        tol=0.1,
    ),
    look=dict(type="jog_plate"),
    material="metal sheet (est)",
    colour="#6a6a6b",
    finish="spun, circular hairlines, two bright fans of light",
    refs=[
        r13("plate edge and display disc"),
        ("HERO", "spun plate at an angle"),
        ("FLAT", "from above"),
        ("HEROW", "bright plate of the white version"),
    ],
    build=["Flat ring with a radial anisotropic finish.", "The display window sits in its middle, level with it."],
    unknown=["thickness"],
)


def jog_graphic(z):
    """the lit graphic: 36 groups (a block and four small fields) and two rings of eight arcs; all read from the plan"""
    out, on = [], dict(glow=1.0)
    for g in range(36):
        a = 10.0 * g
        for r, off, w, l in (
            (17.59, 0, 1.92, 3.45),
            (20.42, -0.61, 0.84, 1.43),
            (20.42, 0.61, 0.84, 1.43),
            (22.33, -0.66, 0.93, 1.64),
            (22.33, 0.66, 0.93, 1.64),
        ):
            s, c = math.sin(math.radians(a)), -math.cos(math.radians(a))
            out.append(
                dict(
                    box=[w, l, 0.05], at=[round(r * s - off * c, 2), round(r * c + off * s, 2), z], turn=a, colour="#f4f6f8", **on
                )
            )
    for r0, r1, a0, a1, col in ((12.0, 13.0, 2.9, 44.3, "#1f93ff"), (8.0, 9.5, 4.3, 44.1, "#a2a4a6")):
        for q in range(4):
            for b0, b1 in ((a0, a1), (90 - a1, 90 - a0)):
                A = [math.radians(90 * q + b0 + (b1 - b0) * i / 7) for i in range(8)]
                out.append(
                    dict(
                        xy=[[round(r1 * math.sin(t), 2), round(-r1 * math.cos(t), 2)] for t in A]
                        + [[round(r0 * math.sin(t), 2), round(-r0 * math.cos(t), 2)] for t in reversed(A)],
                        h=0.05,
                        at=[0, 0, z],
                        colour=col,
                        **on,
                    )
                )
    return out


DISP = hero(3.15, 0.05, "the bars and rings read at 11.85 mm, the edge of the window at 15.0 mm")
P.part(
    "jog_display",
    "Jog wheel, lit display under a clear window",
    "display",
    dict(dia=J(60.11), h=DISP + est(0.3, "black backing under the graphic, hidden", 0.2)),
    dims=dict(
        graphic_below_window=DISP,
        group_count=drw(36, "M13", "groups counted: one every 10 degrees", 0),
        block_w=m13(1.92, "inner block of a group"),
        block_len=m13(3.45, "inner block of a group"),
        block_r=m13(17.59, "middle of the block"),
        field_r=[m13(20.42, "inner pair of small fields"), m13(22.33, "outer pair of small fields")],
        field_size=[m13(0.84, "inner pair, 0.84 x 1.43"), m13(0.93, "outer pair, 0.93 x 1.64")],
        outer_ring_r=[m13(12.0, "inner edge"), m13(13.0, "outer edge")],
        inner_ring_r=[m13(8.0, "inner edge"), m13(9.5, "outer edge")],
        ring_arcs=drw(8, "M13", "arcs in each of the two rings; wide gaps at 0, 90, 180, 270 degrees, narrow ones between", 0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[60.11, 0.3], colour="#050506"),
            *jog_graphic(0.3),
            dict(cyl=[60.11, 3.0], at=[0, 0, 0.45], colour="#ffffff", alpha=0.05),
        ],
        base="underside of the black backing; the window is level with the top plate",
        c="drw",
        src="M13",
        tol=0.1,
    ),
    look=dict(type="display", style="jog display"),
    material="clear acrylic over a black mask (est)",
    colour="#0b0b0c",
    finish="gloss window; white, blue and grey light",
    light=dict(
        colour="white blocks, blue outer ring, grey-white inner ring",
        where="36 groups of blocks, two rings of 8 arcs; on the pictures some neighbouring groups are dark: the mark of the playing position",
    ),
    refs=[
        r13("graphic in the middle"),
        ("HERO", "lit display at an angle, deep under its window"),
        ("FLAT", "from above"),
        ("FRONT", "from the front"),
    ],
    build=[
        "Black disc 3.15 mm below the window.",
        "Emissive graphic on it: 36 groups and two rings of 8 arcs.",
        "Clear disc over it, thin bright line round its edge.",
    ],
)

# ---- tempo slider ------------------------------------------------------------------------------------------------------------
TX, TY = 232.08, 300.6
well(
    "well_tempo",
    "Sunken field of the TEMPO slider",
    m13(24.76, "outer outline"),
    m13(128.77, "outer outline"),
    m13(3.6, "corner", 0.4),
    m13(20.2, "floor outline"),
    m13(124.2, "floor outline"),
    BD["tempo"],
    [rect_hole(2.0, 106.41, 0.9)],
    [r13("nested outlines, slot and scale"), ("HERO", "long sunken field"), ("HEROW", "bright sides")],
    dims=dict(slot_w=m13(2.0, "slot"), slot_len=m13(106.41, "slot 247.39 to 353.80")),
    detail=["Its floor carries the scale: a line every 2 mm, a longer and thicker one every 10 mm."],
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=C(K, 232.08, 300.6, 18.0, 20.0).w,
            d=C(K, 232.08, 300.6, 18.0, 20.0).h,
            h=m10(8.65, "top edge of the cap; the same on the renders"),
            color="#2c2c2d",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="pitch_fader", style="pitch_100"),
    dims=dict(
        line_w=m13(16.9, "white line between the side edges", 0.3),
        line_d=m13(1.0, "white line 300.09 to 301.09"),
        ridge_step=m13(7.0, "steps at 297.1 and 304.1"),
        side_edge_h=m10(5.65, "second line of the elevation"),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-9.0, 0.6], [9.0, 0.6], [9.0, 8.1], [8.45, 8.65], [-8.45, 8.65], [-9.0, 8.1]],
        narrow=[[-10.0, 0.6], [10.0, 0.6], [9.6, 5.2], [3.5, 7.3], [3.0, 8.65], [-3.0, 8.65], [-3.5, 7.3], [-9.6, 5.2]],
        base="the panel face",
        c="drw",
        src="M10",
        tol=0.3,
    ),
    material="plastic",
    colour="#2c2c2d",
    finish="satin dark grey, white line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=m13(100.0, "scale 250.6 to 350.6")),
    refs=[
        r13("plan with the ridge lines"),
        ("M10", "cap seen along the slide"),
        ("HERO", "cap in its field"),
        ("FRONT", "cap from the front"),
    ],
    build=[
        "Low saddle: a ridge 7 mm deep across the middle, both sides slope down.",
        "White line 1 mm wide on the ridge.",
        "Thin stem through the slot.",
    ],
    unknown=["side outline of the saddle: only the lines from above are drawn"],
)


# ---- knobs -------------------------------------------------------------------------------------------------------------------
def knob(
    id,
    name,
    src,
    flange,
    foot,
    crown,
    top,
    h,
    rows,
    colour,
    flange_colour,
    refs,
    flutes=12,
    flute=(3.4, 0.5),
    first=0.0,
    pw=1.6,
    plen=None,
    pointer="#f2f2f2",
    metal=False,
    ptop=0.25,
    collar=(4.5, 3.75),
    detail=(),
    build=(),
    kind="knob",
    style="knob_pointer",
    motion=None,
    dims=None,
    **kw,
):
    """fluted knob. flange, foot, crown, top: diameters from the plan. rows: [[radius, height], ...] of the body, first the foot (end of the
    cone over the flange), then the side, the crown edge and the flat top. The flange is a disc from 1.2 to 2.2 mm with a cone over it
    """
    (r0, z0), (r1, z1), (rc, zc), (rt, zt) = rows
    sol = [
        dict(
            rz=(
                [[0, z0], [r0, z0], [r1, z1], [rc, zc], [rt, zt], [0, zt]]
                if flange
                else [[0, z0], [r0, z0], [r1, z1], [rc, zc], [rt, zt], [0, zt]]
            ),
            **({"colour": "#c9c9ca", "metal": True} if metal else {}),
        )
    ]
    fd, deep = flute
    for n in range(flutes):
        a = math.radians(first + 360 * n / flutes)
        s, c = math.sin(a), -math.cos(a)
        k0, k1 = r1 + fd / 2 - deep, rc + fd / 2 - deep
        sol.append(
            dict(
                cyl=[fd, 40],
                at=[round(k0 * s, 2), round(k0 * c, 2), round(z1 - 0.2, 2)],
                axis=[round((k1 - k0) * s, 3), round((k1 - k0) * c, 3), round(zc - z1, 2)],
                cut=True,
            )
        )
    if flange:
        R = float(flange) / 2
        sol.append(
            dict(rz=[[0, 1.2], [R - 0.15, 1.2], [R, 1.35], [R, 2.05], [R - 0.15, 2.2], [r0, z0], [0, z0]], colour=flange_colour)
        )
    sol.append(
        dict(
            rz=(
                [[0, 0], [collar[0], 0], [collar[1], 1.2], [0, 1.2]]
                if flange
                else [[0, 0], [r0 - 1.5, 0], [r0 - 1.5, z0], [0, z0]]
            ),
            colour="#0c0c0d",
        )
    )
    L = plen or rt + 0.5
    if pointer:
        sol.append(
            dict(
                box=[pw, round(L, 2), ptop + 0.4],
                r=min(pw / 2 - 0.02, 0.7),
                at=[0, round(-L / 2, 2), round(zt - 0.4, 2)],
                colour=pointer,
            )
        )
    q = drw
    P.part(
        id,
        name,
        kind,
        dict(dia=foot, h=h, **({"skirt_dia": flange} if flange else {})),
        dims=dict(
            body_foot_dia=foot,
            crown_edge_dia=crown,
            crown_edge_h=type(h)(zc, h.c, h.src, h.tol, "edge where the side ends and the crown begins"),
            top_dia=top,
            **(
                dict(
                    pointer_w=q(pw, foot.src, "pointer outline", 0.1),
                    pointer_top_h=type(h)(round(zt + ptop, 2), h.c, h.src, h.tol, "highest point of the pointer"),
                )
                if pointer
                else {}
            ),
            flute_count=q(flutes, foot.src, "counted on the plan", 0),
            flute_depth=q(deep, foot.src, "lobe radius less flute radius", 0.1),
            **(
                dict(
                    flange_z0=q(1.2, "M10", "underside of the flange, small knob from behind; the renders agree", 0.15),
                    flange_z1=q(2.2, "M10", "top of the flange edge, small knob from behind; the renders agree", 0.15),
                    cone_top_h=type(h)(z0, h.c, h.src, 0.3, "end of the cone over the flange"),
                )
                if flange
                else {}
            ),
            **(dims or {}),
        ),
        profile=dict(kind="solids", solids=sol, base="the panel face", c=h.c, src=h.src, tol=h.tol),
        look=dict(
            type="rotary_switch" if "selector" in style else "encoder" if kind == "encoder" else "knob",
            style=style,
            cap_color=hexof(colour),
            body_color=hexof(colour),
            ribs=flutes,
            **kw.pop("look", {}),
        ),
        material=kw.pop("material", "plastic"),
        colour=colour,
        finish=kw.pop("finish", "satin; the flat top is spun and shines in two fans"),
        motion=motion or dict(kind="rotate", axis="z", range_deg=q(300, foot.src, "end marks at 210 and 150 degrees", 3)),
        mount="push fit on a shaft (est)",
        refs=refs,
        detail=list(detail),
        build=[
            "Revolve the body, cut the flutes; they follow the slope of the side.",
            *(
                ["Flange ring with a short cone at its foot, on a thin collar that keeps it 1.2 mm above the panel."]
                if flange
                else []
            ),
            *(["White pointer rib from the middle of the top to its edge."] if pointer else []),
            *build,
        ],
        **kw,
    )


def hexof(s):
    import re

    m = re.search(r"#[0-9a-fA-F]{6}", s)
    return m.group(0) if m else "#2b2b2c"


HK = dict(eq=hero(19.7), level=hero(16.05), trim=hero(17.5), color=hero(17.5), sel=hero(19.5, 0.1), time=hero(19.3))
knob(
    "knob_small",
    "Small rotary knob (MIC, VINYL SPEED)",
    "M10",
    C(S, 100.067, 38.07, 15.0).w,
    m10(11.8, "body above the flange"),
    m10(10.4, "body under the top"),
    m10(9.4, "flat top", 0.3),
    m10(18.7, "top without the pointer; 18.7 on the renders too"),
    [[6.15, 3.0], [5.9, 4.4], [5.2, 18.1], [4.7, 18.7]],
    "#1c1c1d",
    "#1c1c1d",
    [
        ("M27m", "plan with 12 flutes"),
        ("M10", "side view, five of them stand on the skyline"),
        ("HERO", "black knobs of the microphone strip"),
        ("FRONT", "the same from the front"),
    ],
    pw=1.1,
    ptop=0.5,
    dims=dict(
        neck_dia_low=m10(9.0, "collar on the panel"),
        neck_dia_high=m10(7.5, "collar under the flange"),
        shoulder_dia=m10(12.3, "at 3.0 mm"),
    ),
    detail=["A cone 12.3 to 15 mm wide joins the flange and the body."],
)
r27 = lambda what="plan with the flutes": ("M27", what)
E9 = C(X, 399.10, 125.48, 16.0)
knob(
    "knob_eq",
    "EQ knob (HI, MID, LOW)",
    "M27",
    E9.w,
    m27(13.8, "outer line of the body"),
    m27(11.42, "edge of the crown"),
    m27(10.4, "flat top"),
    HK["eq"],
    [[6.9, 3.5], [6.45, 5.0], [5.71, 19.2], [5.2, 19.7]],
    "#4a4a4b",
    "#ececec",
    [r27(), ("HERO", "grey knobs with a white ring"), ("CMIX", "close up from above"), ("CHOUS", "at an angle")],
    detail=["The ring at the foot is white; the body is dark grey."],
)
knob(
    "knob_level",
    "Level knob (MASTER, BOOTH, AUX TRIM, PARAMETER, MIXING, phones LEVEL)",
    "M27",
    C(X, 364.09, 97.98, 16.0).w,
    m27(13.8, "outer line of the body"),
    m27(11.42, "edge of the crown"),
    m27(10.4, "flat top"),
    HK["level"],
    [[6.9, 3.5], [6.45, 5.0], [5.71, 15.6], [5.2, 16.05]],
    "#4a4a4b",
    "#3a3a3b",
    [r27(), ("HERO", "grey knobs with a dark ring, lower than the EQ knobs"), ("CMIX", "close up from above")],
    detail=["The same plan as the EQ knob, but 3.65 mm lower and with a dark ring."],
)
knob(
    "knob_depth",
    "Beat FX LEVEL/DEPTH knob",
    "M27",
    C(X, 447.10, 289.58, 16.0).w,
    m27(13.8, "outer line of the body"),
    m27(11.42, "edge of the crown"),
    m27(10.4, "flat top"),
    HK["eq"],
    [[6.9, 3.5], [6.45, 5.0], [5.71, 19.2], [5.2, 19.7]],
    "#4a4a4b",
    "#3a3a3b",
    [r27(), ("HERO", "tall grey knob with a dark ring"), ("CMIX", "close up from above")],
    detail=["The tall knob of the EQ with the dark ring of the level knobs."],
)
knob(
    "knob_trim",
    "Deck TRIM knob",
    "M27",
    C(X, 399.10, 97.98, 14.0).w,
    m27(11.0, "outer line of the body"),
    m27(9.5, "edge of the crown"),
    m27(8.64, "flat top"),
    HK["trim"],
    [[5.5, 3.3], [5.25, 4.6], [4.75, 17.0], [4.32, 17.5]],
    "#a9a9aa",
    "#a9a9aa",
    [r27(), ("HERO", "light grey knobs above the EQ"), ("CMIX", "close up from above")],
    pw=1.4,
    ptop=0.3,
    flute=(2.4, 0.4),
    collar=(3.6, 3.2),
)
knob(
    "knob_color",
    "Sound COLOR knob",
    "M27",
    None,
    m27(18.04, "outer line of the scalloped side"),
    m27(15.88, "edge of the crown"),
    m27(13.88, "flat top"),
    HK["color"],
    [[8.9, 1.2], [9.02, 1.5], [7.94, 16.9], [6.94, 17.5]],
    "#c9c9ca",
    "#c9c9ca",
    [r27(), ("HERO", "two silver knobs with a black pointer"), ("CMIX", "close up from above")],
    flutes=14,
    flute=(3.8, 0.5),
    first=180 / 14,
    pw=1.56,
    plen=8.0,
    ptop=0.18,
    metal=True,
    pointer="#f2f2f2",
    material="plastic with a metal coat (est)",
    finish="satin silver sides, spun top",
    style="knob_pointer_metal",
    dims=dict(pointer_slot_w=m27(2.58, "dark slot round the pointer")),
)
knob(
    "knob_time",
    "Beat FX TIME encoder",
    "M27",
    C(X, 447.10, 254.8, 16.0, tol=0.8).w,
    m27(13.5, "outer line of the body"),
    m27(11.42, "edge of the crown", 0.3),
    m27(10.4, "flat top", 0.3),
    HK["time"],
    [[6.9, 3.5], [6.45, 5.0], [5.71, 18.8], [5.2, 19.3]],
    "#4a4a4b",
    "#3a3a3b",
    [r27("plan: the same knob without a pointer"), ("HERO", "knob without a pointer"), ("CMIX", "from above")],
    pointer=None,
    kind="encoder",
    style="encoder",
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end, with steps (est)"),
)
SEL = [[7.8, 1.2], [8.0, 1.4], [8.0, 2.0], [7.8, 2.2], [7.2, 2.6], [6.4, 18.6], [5.9, 19.5]]
P.part(
    "knob_selector",
    "Beat FX selector (FX select, CH select)",
    "knob",
    dict(dia=m27(14.4, "outer line of the body"), skirt_dia=C(X, 447.1, 196.2, 16.0, tol=0.8).w, h=HK["sel"]),
    dims=dict(
        body_foot_dia=m27(14.4, "outer line of the body"),
        bar_w=m27(5.7, "grip bar between its two long lines"),
        bar_foot_w=m27(6.2, "second pair of lines"),
        bar_len=m27(12.8, "end to end of the bar", 0.3),
        pointer_top_h=hero(19.75, 0.1),
        hollow_foot_h=hero(3.2, 0.6, "the hollow sides end round, a little above the flange"),
        flange_z1=hero(2.2, 0.15),
        pointer_w=m27(1.4, "pointer outline", 0.2),
        pointer_len=m27(8.0, "from the middle over the edge", 0.3),
        positions=drw(8, "M27", "marks counted: DELAY to ROLL; B to MASTER has 7", 0),
        step_deg=m27(30, "angle between two marks", 1),
        first_mark_deg=m27(-105, "DELAY and B, clockwise from the rear", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [4.5, 0], [3.75, 1.2], *SEL, [0, 19.5]]),
            *[
                dict(
                    inset=[[3.0, 0], [1.2, 1.0], [0.4, 2.6], [0, 5.0], [0, 18.0]],
                    w=16.4,
                    d=8.0,
                    r=3.6,
                    at=[0, s * (2.95 + 4.0), 3.2],
                    cut=True,
                )
                for s in (-1, 1)
            ],
            dict(box=[7.0, 1.4, 0.65], r=0.65, at=[3.1, 0, 19.1], colour="#f2f2f2"),
        ],
        base="the panel face; the pointer runs to the right (+x)",
        c="photo",
        src="HERO+FRONT",
        tol=0.1,
    ),
    look=dict(type="rotary_switch", style="selector_pointer", cap_color="#161617", body_color="#161617"),
    material="plastic",
    colour="#161617",
    finish="satin black, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=m27(210, "8 marks 30 degrees apart", 2), detents=8),
    mount="push fit on a shaft (est)",
    refs=[r27("plan with the grip bar and its marks"), ("HERO", "two black selectors at an angle"), ("CMIX", "from above")],
    detail=["A round body with two hollow finger sides; the bar between them carries a white pointer that runs over its edge."],
    build=[
        "Revolve the body.",
        "Scoop out both sides so that a 5.7 mm bar stays.",
        "White pointer rib from the middle to the end of the bar.",
    ],
)

# ---- mixer keys, switches, faders, level window ---------------------------------------------------------------------------------
KEYM = dict(cue=hero(1.52), beat=hero(1.5), fx=hero(1.5))
bkey(
    "key_ch_cue",
    "Headphone CUE key (CH1, MASTER, CH2)",
    wh(C(X, 329.09, 240.89, 20.7, 9.7)),
    two(m27, 19.42, 8.42, "outer outline of the key"),
    two(m27, 18.1, 7.1, "flat top"),
    KEYM["cue"],
    EDGE(1.0),
    "orange, lit",
    [r27("plan"), ("HERO", "orange keys with sloping sides and dark letters"), ("CMIX", "from above")],
    ORANGE,
    r=0.8,
    style="lit_full",
    where="the whole key glows, dark lettering",
    material="translucent plastic",
    finish="satin",
)
bkey(
    "key_beat",
    "BEAT arrow key",
    wh(C(X, 438.8, 134.4, 13.2, 9.25)),
    two(m27, 11.92, 7.97, "outer outline of the key", 0.15),
    two(m27, 10.6, 6.65, "flat top", 0.2),
    KEYM["beat"],
    EDGE(1.0),
    "#2b2b2c",
    [r27("plan"), ("HERO", "two dark keys with white arrows"), ("CMIX", "from above")],
    None,
    r=0.8,
    style="rubber",
    material="plastic",
    finish="satin dark grey, white print",
)
bkey(
    "key_fx",
    "Sound Color FX key (DUB ECHO, SWEEP, NOISE, FILTER)",
    two(m27, 12.5, 9.5, "opening", 0.15),
    two(m27, 11.1, 8.1, "outer outline of the key"),
    wh(C(X, 272.59, 207.99, 9.5, 6.49)),
    KEYM["fx"],
    EDGE(1.0),
    "white sides, black top",
    [r27("plan"), ("HERO", "white keys with a dark top"), ("CMIX", "from above")],
    WHITE,
    r=0.8,
    finish="gloss print",
)
rkey(
    "key_tap",
    "TAP key",
    m27(13.2, "hole of the bowl", 0.2),
    m27(12.2, "outer line of the key", 0.2),
    [[0, -3.0], [6.1, -3.0], [6.1, 0.45], [5.75, 0.65], [4.2, 1.0], [2.2, 1.3], [0, 1.4]],
    hero(1.4, 0.1, "middle of the domed top on the solved renders"),
    "lime side, black top",
    [r27("plan with the dark disc"), ("HERO", "lime ring and a dark domed top"), ("CMIX", "from above")],
    GREEN,
    in_plate=False,
    style="round_lit_ring",
    material="translucent plastic with a printed top",
    finish="gloss print",
    dims=dict(top_print_dia=C(X, 447.2, 158.8, 11.5).w, print_edge_h=hero(0.65, 0.1)),
    where="side wall and lettering",
)
rkey(
    "key_fx_on",
    "Beat FX ON/OFF key",
    m27(18.0, "hole of the bowl"),
    m27(17.3, "outer line of the key"),
    [[0, -3.5], [8.65, -3.5], [8.65, 1.0], [7.71, 1.45], [5.5, 1.8], [2.8, 2.05], [0, 2.15]],
    hero(2.15, 0.3, "soft dome over the crown circle at 1.45"),
    "blue, lit",
    [r27("plan circles"), ("HERO", "blue key glows as a whole, soft dome"), ("CMIX", "from above")],
    "#3d86ff",
    in_plate=False,
    style="round_lit",
    material="translucent plastic",
    finish="satin",
    dims=dict(crown_dia=m27(15.42, "rim of the top"), crown_h=hero(1.45, 0.1), side_top_h=hero(1.0, 0.1)),
)
bowl(
    "bowl_tap",
    "Bowl round TAP",
    C(X, 447.2, 158.8, 18.6).w,
    m27(13.2, "hole of the key", 0.2),
    DEEP(0.8),
    [r27("plan circles"), ("HERO", "dark bowl"), ("HEROW", "bright bowl")],
    [m27(17.2, "inner line of the rim", 0.2), m27(16.3, "second line", 0.2), m27(14.0, "third line", 0.2)],
)
bowl(
    "bowl_fx_on",
    "Bowl round Beat FX ON/OFF",
    C(X, 447.2, 322.0, 23.6).w,
    m27(18.0, "opening"),
    DEEP(1.05),
    [r27("plan circles"), ("HERO", "dark bowl"), ("HEROW", "bright bowl")],
    [m27(d, "plan circle") for d in (22.2, 21.27, 20.77)],
)

SWH = hero(3.0, 0.8)


def slide(id, name, plate, window, lever, refs, src, h, positions, drop, travel, line=False, **kw):
    """slide switch: window cut into the panel, dark floor below it, ribbed lever in the middle"""
    (pw, pd), (w, d), (lw, ld) = plate, window, lever
    hh = float(h)
    lev = [
        dict(
            inset=[[0, -drop], [0, round(hh * 0.45, 2)], [round(float(lw) * 0.16, 2), round(hh, 2)]],
            w=plain(lw),
            d=plain(ld),
            r=0.8,
        )
    ] + [dict(box=[0.45, round(float(ld) - 1.2, 2), 0.5], at=[x, 0, round(hh - 0.3, 2)], cut=True) for x in (-1.4, 1.4)]
    if line:
        lev.append(dict(box=[0.5, round(float(ld) - 2.0, 2), 0.15], at=[0, 0, round(hh - 0.1, 2)], colour="#f0f0f0"))
    P.part(
        id,
        name,
        "switch",
        dict(w=lw, d=ld, h=h),
        dims=dict(
            opening_w=w,
            opening_d=d,
            opening_corner_r=drw(1.0, src, "corner of the window", 0.3),
            travel_mm=travel,
            lever_below_face=est(drop, "the lever goes down into the window", 1),
            **kw.pop("dims", {}),
        ),
        profile=dict(kind="solids", solids=lev, base=FACE, c=h.c, src=h.src, tol=h.tol),
        look=dict(type="switch", style="slide_3pos", cap_color="#2f2f30", positions=positions),
        material="plastic",
        colour="#2f2f30",
        finish="satin dark grey, hollow ribbed top",
        motion=dict(kind="slide", axis="x", positions=positions, travel_mm=travel),
        refs=refs,
        build=[
            "Lever with leaning ends and a hollow ribbed top.",
            "Cut the window; a dark floor lies about 2 mm below the panel.",
        ],
        **kw,
    )


slide(
    "switch_input",
    "Slide switch (AUX level, LINE/PHONO)",
    (17.0, 7.8),
    (m27(17.0, "window"), m27(7.8, "window")),
    (m27(9.6, "lever outline"), m27(6.2, "lever outline")),
    [r27("plan: window and ribbed lever"), ("HERO", "dark levers above the TRIM knobs"), ("CMIX", "from above")],
    "M27",
    SWH,
    3,
    2.0,
    m27(6.0, "two steps between the printed dots", 0.5),
)
slide(
    "switch_curve",
    "CROSS FADER CURVE switch lever",
    (26.4, 15.4),
    (m27(14.1, "window in the sunken plate", 0.2), m27(7.4, "window in the sunken plate", 0.2)),
    (m27(5.7, "lever outline"), m27(6.7, "lever outline")),
    [
        r27("plan: sunken plate, window and lever"),
        ("HERO", "small lever with a white line in a sunken plate"),
        ("CMIX", "from above"),
    ],
    "M27",
    hero(1.0, 0.6),
    3,
    3.0,
    m27(6.0, "three printed dots 3 mm apart", 0.3),
    line=True,
)
slide(
    "switch_mic",
    "MIC ON/OFF/TALK OVER switch lever",
    (26.0, 16.0),
    (m27m(17.8, "window in the plate", 0.2), m27m(7.6, "window in the plate", 0.2)),
    (m27m(9.7, "lever outline"), m27m(6.2, "lever outline")),
    [
        ("M27m", "plan: plate, window and ribbed lever"),
        ("M10", "lever from behind, 4.0 mm high"),
        ("HERO", "dark lever in a grey plate"),
        ("FLAT", "from above"),
    ],
    "M27m",
    m10(4.0, "top of the lever"),
    3,
    2.0,
    m27m(6.0, "three printed dots 3 mm apart", 0.3),
    dims=dict(lever_foot_w=m10(8.65, "foot, from behind")),
)
well(
    "well_curve",
    "Sunken plate of the CROSS FADER CURVE switch",
    C(X, 364.09, 292.09, 26.4, 15.4).w,
    C(X, 364.09, 292.09, 26.4, 15.4).h,
    m27(3.3, "corner"),
    m27(23.2, "floor outline", 0.2),
    m27(12.2, "floor outline", 0.2),
    hero(1.6, 0.8),
    [rect_hole(14.1, 7.4, 1.4)],
    [r27("nested outlines"), ("HERO", "sunken dark plate"), ("HEROW", "bright plate")],
)
well(
    "well_mic",
    "Plate of the MIC switch",
    m27m(25.3, "outer outline 39.76 to 65.06"),
    m27m(15.6, "outer outline 30.07 to 45.67", 0.2),
    m27m(3.2, "corner", 0.4),
    m27m(22.0, "floor outline", 0.3),
    m27m(12.6, "floor outline", 0.3),
    photo(0.6, "HERO", "the plate is only a little hollow inside its raised edge", 0.4),
    [rect_hole(17.8, 7.6, 1.4)],
    [("M27m", "nested outlines"), ("FLAT", "grey grained plate with a raised edge"), ("HERO", "at an angle")],
)
FH = hero(14.5, 0.8)
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=m27(20.8, "outer outline 318.69 to 339.49"),
            d=m27(9.0, "outer outline 309.60 to 318.60"),
            h=FH,
            color="#232324",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="channel_fader", style="fader_flat"),
    dims=dict(
        top_w=m27(16.62, "top face 320.78 to 337.40"),
        top_d=m27(5.02, "top face 311.59 to 316.61"),
        line_w=m27(16.6, "white line over the whole cap", 0.3),
        line_d=m27(1.63, "groove of the white line 313.28 to 314.91"),
        base_above_panel=est(0.8, "thin dark gap under the cap on the render", 0.4),
    ),
    profile=dict(
        kind="two outlines",
        wide=[
            [-10.4, 0.8],
            [10.4, 0.8],
            [9.6, float(FH) - 2.0],
            [8.9, float(FH) - 0.5],
            [8.31, float(FH)],
            [-8.31, float(FH)],
            [-8.9, float(FH) - 0.5],
            [-9.6, float(FH) - 2.0],
        ],
        narrow=[[-4.5, 0.8], [4.5, 0.8], [2.8, float(FH) - 0.5], [2.51, float(FH)], [-2.51, float(FH)], [-2.8, float(FH) - 0.5]],
        base="the panel face",
        c="photo",
        src="HERO",
        tol=0.8,
    ),
    material="plastic",
    colour="#232324",
    finish="satin black, white line over the top and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=m27(44.0, "scale 270.09 to 314.10")),
    refs=[
        r27("plan: base, top and the white line"),
        ("HERO", "tall wedge-shaped caps"),
        ("CMIX", "from above"),
        ("FRONT", "from the front"),
    ],
    build=[
        "Common body of the two outlines; all edges softly rounded.",
        "White line 1.6 mm wide over the top and down both ends.",
        "Stem 1.5 mm thick through the slot.",
    ],
)
P.part(
    "crossfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=m27(11.81, "outer outline 358.19 to 370.00"),
            d=m27(20.8, "outer outline 344.40 to 365.20"),
            h=FH,
            color="#232324",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="crossfader", style="fader_flat"),
    dims=dict(
        top_w=m27(5.0, "top face 361.59 to 366.60"),
        top_d=m27(17.3, "top face 346.15 to 363.45"),
        shoulder_w=m27(8.98, "second line 359.60 to 368.58"),
        line_w=m27(1.6, "groove of the white line 363.22 to 364.97", 0.2),
        line_d=m27(17.3, "white line over the whole cap", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[[0, 0.8], [1.4, round(float(FH) * 0.55, 2)], [3.1, round(float(FH) - 0.5, 2)], [3.4, round(float(FH), 2)]],
                w=11.81,
                d=20.8,
                r=1.4,
                within=dict(inset=[[-6, 0], [-6, round(float(FH) - 1, 2)], [-6, 40]], w=11.81, d=17.4 + 3.4 * 1, r=1.0),
            ),
            dict(box=[1.6, 14.0, 0.1], at=[0, 0, round(float(FH), 2)], colour="#f0f0f0"),
        ],
        base="the panel face",
        c="photo",
        src="HERO",
        tol=0.8,
    ),
    material="plastic",
    colour="#232324",
    finish="satin black, white line over the top and down both ends",
    motion=dict(kind="slide", axis="x", travel_mm=m27(44.0, "scale 342.1 to 386.1", 0.3)),
    refs=[r27("plan: base, top and the white line"), ("HERO", "wedge-shaped cap"), ("FRONT", "from the front")],
    build=[
        "Wedge: base 11.8 x 20.8 mm, top 5.0 x 17.3 mm.",
        "White line 1.6 mm wide over the top and down both ends.",
        "Stem through the slot.",
    ],
)
P.part(
    "meter_window",
    "Level window",
    "lens",
    dict(
        w=m12(36.0, "inner outline 346.09 to 382.09"),
        d=m12(92.02, "inner outline 111.07 to 203.09"),
        h=photo(0.1, "HERO", "flush with the panel: its edge shows no step", 0.2),
    ),
    look=dict(type="led_meter", style="led_bar_4col"),
    dims=dict(
        opening_w=m12(36.61, "outer outline 345.79 to 382.40"),
        opening_d=m12(92.6, "outer outline 110.78 to 203.38"),
        led_rows=drw(12, "M27", "rows counted, 12 dB to -24 dB", 0),
        led_pitch=m27(6.525, "row to row", 0.02),
        leds_below_window_top=est(1.0, "the lit bars seem to lie just under the face", 0.7),
        master_bar_w=m27(1.47, "one of the two bars", 0.05),
        master_bar_d=m27(4.34, "one bar", 0.05),
        channel_bar_w=m27(1.0, "four small lights in one row", 0.05),
        channel_bar_d=m27(4.35, "four small lights in one row", 0.05),
    ),
    light=dict(colour="red for 12 dB, orange for 9 to 0 dB, lime below", count=60),
    material="smoked acrylic (est)",
    colour="#050505",
    finish="gloss black, white figures",
    refs=[r27("window with every light"), ("HERO", "lit window"), ("CMIX", "lit window from above"), ("CHOUS", "at an angle")],
    detail=[
        "MASTER has two bars side by side, one block for each row; CH1 and CH2 have one bar of four small lights for each row.",
        "CLIP under MASTER is printed red.",
    ],
    build=["Gloss plate flush with the panel.", "Emissive bars behind it at the places of the leds list."],
)

# ---- USB strip, microphone strip ------------------------------------------------------------------------------------------------
r12 = lambda what="plan": ("M12u", what)
STRIPKEY = dict(chamfer_dia=C(U, 619.12, 54.57, 9.0).w, crown_dia=C(U, 619.12, 54.57, 7.39).w)
rkey(
    "key_usb_stop",
    "USB STOP / TRACK MARK key",
    C(U, 619.12, 54.57, 9.3).w,
    C(U, 619.12, 54.57, 8.27).w,
    DOME,
    m10(1.49, "as the CALL key: the same inner circles; crown at 0.6 on the renders", 0.15),
    "#2b2b2c",
    [r12("plan circles"), ("HERO", "three dark domed keys on the gloss strip"), ("CUSB", "close up")],
    None,
    finish="satin dark grey, no bowl",
    dims=dict(STRIPKEY, crown_h=hero(0.62, 0.1)),
)
rkey(
    "key_master_rec",
    "MASTER REC / WAKE UP key",
    C(U, 700.126, 26.07, 9.3).w,
    C(U, 700.126, 26.07, 8.27).w,
    [*DOME[:4], [4.01, 0.34], [3.7, 0.79], [1.55, 1.28], [0, 1.4]],
    m10(1.4, "highest point: the lens; 1.1 to 1.3 on the renders at its edge"),
    "#2b2b2c",
    [r12("plan circles"), ("M10", "crown and lens from behind"), ("HERO", "dark key with a red window")],
    RED,
    style="round_unlit_led_dot",
    lens=C(U, 700.126, 26.07, 3.1).w,
    dot=RED,
    where="only the small round window in the middle",
    finish="satin dark grey, no bowl",
    dims=dict(STRIPKEY, crown_h=m10(0.79, "crown from behind", 0.15)),
)
P.part(
    "usb_slot",
    "USB type A slot with its flap",
    "socket",
    dict(w=C(U, 619.12, 26.07, 21.0, 19.4).w, d=C(U, 619.12, 26.07, 21.0, 19.4).h, h=m10(0.19, "frame from behind")),
    look=dict(type="socket", style="usb_a_flap"),
    dims=dict(
        opening_w=C(U, 619.12, 26.07, 21.0, 19.4).w,
        opening_d=C(U, 619.12, 26.07, 21.0, 19.4).h,
        opening_corner_r=m12u(1.46, "corner"),
        frame_line=m12u(1.6, "frame between its outer and inner outline", 0.2),
        flap_w=m12u(17.5, "flap 610.4 to 627.9", 0.2),
        flap_d=m12u(13.0, "flap 19.3 to 32.3", 0.3),
        notch_w=m12u(9.6, "finger notch at the front edge of the flap", 0.4),
        notch_d=m12u(2.5, "finger notch", 0.3),
        socket_below_face=est(3.0, "the USB socket stands upright under the flap, no picture shows it open", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -4], [0, 0.1], [0.15, 0.19]], w=21.0, d=19.4, r=1.46),
            dict(box=[17.9, 16.2, 3], at=[0, -0.1, -1.2], r=0.6, cut=True),
            dict(inset=[[0, -1.6], [0, -0.7], [0.3, -0.4]], w=17.5, d=13.0, r=0.5, at=[0, -0.3, 0], colour="#1a1a1b"),
            dict(cyl=[14.4, 2], at=[0, 12.1, -0.9], cut=True, within=None),
        ],
        base=FACE,
        c="drw",
        src="M12u",
        tol=0.2,
    ),
    material="plastic",
    colour="#232324",
    finish="satin black frame, grained flap",
    refs=[
        r12("plan with frame, flap and finger notch"),
        ("CUSB", "both slots close up"),
        ("HERO", "two flaps on the strip"),
        ("M10", "frame stands 0.2 mm proud"),
    ],
    standard="usb-a-receptacle",
    detail=["A hinged flap closes the slot; a shallow arch-shaped notch at its front edge gives room for a finger."],
    build=["Thin frame.", "Flap a little below the frame, hinged at the rear.", "Finger notch at the front edge of the flap."],
    unknown=["socket under the flap"],
)
P.part(
    "usb_lamp",
    "USB lamp line",
    "lamp",
    dict(
        w=m12u(14.5, "solid middle and dotted ends 611.74 to 626.23"),
        d=m12u(1.5, "line"),
        h=est(0.05, "light behind the gloss face, flush", 0.05),
    ),
    look=dict(type="lamp", style="line"),
    dims=dict(solid_w=m12u(7.0, "solid middle", 0.5), end_fade_w=m12u(3.7, "each end fades out in a fine dot screen", 0.4)),
    light=dict(colour="red", where="line fades out at both ends"),
    material="window in the gloss strip",
    colour="#ff2a1c",
    finish="glows through the black gloss",
    refs=[r12("line with dotted ends"), ("HERO", "two red lines"), ("CUSB", "close up")],
    build=["Emissive bar flush with the strip, brightness falling to both ends."],
)
P.part(
    "lamp_talkover",
    "TALK OVER lamp",
    "lamp",
    dict(w=m27m(1.3, "small upright field"), d=m27m(3.0, "small upright field"), h=est(0.05, "flush light window", 0.05)),
    look=dict(type="lamp", style="window"),
    light=dict(colour="red", where="whole window"),
    material="window in the gloss strip",
    colour="#ff2010",
    finish="glows through the black gloss",
    refs=[("M27m", "plan"), ("FLAT", "red window beside the switch")],
    build=["Emissive rectangle flush with the strip."],
)

# ---- screen housing: everything on it stands at right angles to the sloping face ---------------------------------------------------
V = lambda v: v / COS  # plan depth to length along the slope
FX0, FX1, FY0, FY1 = 223.08, 505.11, -56.67, 66.57
FCX, FCY = (FX0 + FX1) / 2, (FY0 + FY1) / 2
hole_xy = lambda x, y, w, d: [
    [round(x - FCX + u * w / 2, 2), round((y - FCY) / COS + v * d / 2, 2)] for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))
]
hole_rd = lambda x, y, dia: [
    [round(x - FCX + dia / 2 * math.sin(math.radians(a)), 2), round((y - FCY) / COS - dia / 2 * math.cos(math.radians(a)), 2)]
    for a in range(0, 360, 12)
]
LK = [
    ("rekordbox", 252.28, -28.67, WHITE),
    ("midi", 252.28, -13.14, ORANGE),
    ("usb1", 252.28, 2.33, LIME),
    ("usb2", 252.28, 17.86, LIME),
]
TK = [("browse", 310.65), ("tag_list", 346.23), ("info", 381.81), ("menu", 417.39)]
KEYTOP = hero(
    1.47,
    0.05,
    "the lettering on the black tops reads 1.50 to 1.52 mm straight above the face on the four solved renders, 1.47 mm square to it",
)
HH = dict(rotary=q8(11.0, "top circle 2.67 mm nearer to the player than its ring: / sin 14 degrees", 0.6))
HOUSE = [
    [HY1 + 0.0, 77.5],
    [HY1 + 0.0, 70.0],
    [0.5, 60.0],
    [0.5, 51.1],
    [-6.0, 51.1],
    [-30.0, 64.9],
    [-62.5, 77.4],
    [-65.78, 78.65],
    [-57.73, 108.05],
    [-57.0, 108.3],
]
YZ = lambda L: [
    [round(-float(y), 2), round(float(z) - 51.1, 2)] for y, z in L
]  # a side outline for a pts solid turned by 90 degrees
P.part(
    "screen_housing",
    "Screen housing",
    "chassis",
    dict(
        w=m12(288.6, "at the base 219.7 to 508.3"),
        d=m12(132.35, "rear foot -65.78 to front edge 66.57"),
        h=m10(57.3, "underside 51.1 to the top edge 108.4"),
    ),
    dims=dict(
        top_w=m12(285.0, "at the rear top edge 222.1 to 507.1", 0.3),
        tilt_deg=drw(TILT, "Q8", "round parts drawn as ellipses", 0.4),
        rear_top_y=m12(-57.73, "top rear edge"),
        rear_foot_y=m12(-65.78, "foot of the rear wall"),
        side_lean=m12(1.02, "each side leans in from the base to the top", 0.2),
        corner_r=m12(5.0, "rear corners", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=YZ(HOUSE), d=287.6, turn=90, at=[0, 0, 0])],
        base="its lowest point, 51.1 mm above the desk; the outline is the side view",
        c="drw",
        src="M10",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="plastic",
    colour="#1a1a1b",
    finish="gloss black rear wall, dark satin sides",
    refs=[
        ("M10", "rear wall, sides and underside"),
        ("M12", "plan"),
        ("HERO", "right side and its overhang behind the case"),
        ("REAR", "rear wall and underside"),
    ],
    build=[
        "Pull the side outline across the width, let the sides lean in 1 mm.",
        "Round the two rear corners 5 mm.",
        "Glue the sloping face plate and the bezel into its top.",
    ],
    unknown=["depth of the underside steps"],
)
P.part(
    "screen_face",
    "Sloping face plate of the screen housing",
    "panel",
    dict(
        w=q8(282.03, "outline 223.08 to 505.11"),
        d=q8(127.01, "plan 123.24 / cos 14 degrees", 0.3),
        h=est(1.0, "thin gloss sheet", 0.5),
    ),
    dims=dict(
        corner_r=q8(4.0, "rear corners", 0.5),
        window_w=q8(166.1, "opening 281.04 to 447.14"),
        window_d=q8(103.0, "plan 99.96 / cos 14 degrees", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-141.01, 63.5],
                    [-141.01, -59.5],
                    [-139.8, -62.3],
                    [-137.0, -63.5],
                    [137.0, -63.5],
                    [139.8, -62.3],
                    [141.01, -59.5],
                    [141.01, 63.5],
                ],
                h=1.0,
                holes=[
                    hole_xy((281.04 + 447.14) / 2, 16.59, 166.1, V(99.0)),
                    *[hole_xy(x, y, 21.1, V(8.83)) for _, x, y, _ in LK],
                    *[hole_xy(x, -42.35, 29.7, V(7.96)) for _, x in TK],
                    hole_xy(464.4, 51.0, 15.3, V(8.64)),
                    hole_xy(487.5, 51.0, 15.3, V(8.64)),
                    hole_rd(252.28, 37.9, 8.2),
                    hole_rd(252.28, 55.36, 8.2),
                    hole_rd(475.9, -0.34, 38.0),
                    hole_xy(475.9, -22.5, 30.4, V(19.0)),
                    hole_xy(475.9, 21.6, 30.4, V(19.0)),
                ],
            )
        ],
        base="its underside",
        c="drw",
        src="Q8",
        tol=0.2,
    ),
    look=dict(type="panel"),
    material="plastic (est)",
    colour="#060607",
    finish="mirror gloss black",
    refs=[("Q8", "plan with every opening"), ("HERO", "gloss face with a bright reflection"), ("CHOUS", "close up")],
    build=[
        "Cut the outline and all openings, lengths along y are the plan lengths divided by cos 14 degrees.",
        "Print white lettering on it.",
    ],
)
P.part(
    "screen_bezel",
    "Bezel round the screen",
    "bezel",
    dict(w=q8(166.1, "opening 281.04 to 447.14"), d=q8(103.0, "plan 99.96 / cos 14 degrees", 0.3), h=hero(5.5, 1.0)),
    dims=dict(
        inner_w=q8(155.5, "inner edge 286.34 to 441.84"),
        inner_d=q8(86.8, "plan 84.24 / cos 14 degrees", 0.3),
        rim_w=q8(1.3, "flat rim between the two outer lines", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 5.5]], w=166.1, d=103.0, r=1.0),
            dict(inset=[[5.3, 0], [1.3, 5.3], [1.0, 5.6]], w=166.1, d=103.0 - 2.8, r=0.6, at=[0, -1.4, -0.02], cut=True),
        ],
        base="its underside, on the screen glass",
        c="drw",
        src="Q8",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#4a4a4b",
    finish="satin dark grey, brighter on the side toward the player",
    refs=[("Q8", "nested outlines with the four mitre lines"), ("HERO", "sloping frame round the screen"), ("CHOUS", "close up")],
    build=["Frame with four sloping sides that meet in mitres; the screen lies at its foot."],
)
P.part(
    "screen",
    "Touch screen, 7 inch",
    "display",
    dict(
        w=q8(155.5, "visible glass 286.34 to 441.84"),
        d=q8(86.8, "plan 84.24 / cos 14 degrees", 0.3),
        h=est(1.0, "glass thickness", 0.5),
    ),
    dims=dict(diagonal_inch=pub(7.0, "Q18", "7-inch class"), below_face=hero(5.5, 1.0)),
    look=dict(type="display", style="lcd_touch_tilted"),
    material="glass",
    colour="#0a0c10",
    finish="smooth glass, colour picture",
    light=dict(colour="colour picture", where="whole glass"),
    refs=[
        ("Q8", "inner edge of the bezel"),
        ("HERO", "screen with both decks"),
        ("CSCREEN", "close up"),
        ("VDJ", "numbered layout"),
    ],
    build=["Glass plate at the foot of the bezel, parallel to the face.", "Emissive picture."],
)
for i, n, col in (("white", "rekordbox", WHITE), ("orange", "MIDI", ORANGE), ("lime", "USB 1, USB 2", LIME)):
    bkey(
        "key_source_" + i,
        f"Key left of the screen ({n})",
        (C(B, 252.28, -28.67, 21.1, 8.83).w, q8(9.1, "plan 8.83 / cos 14 degrees")),
        two(q8, 19.8, 7.8, "outer outline of the key", 0.4),
        (C(B, 252.28, -28.31, 18.31, 6.12).w, q8(6.31, "plan 6.12 / cos 14 degrees")),
        KEYTOP,
        EDGE(1.0),
        f"{col} sides, black top",
        [("Q8", "plan"), ("HERO", "keys in white, orange and lime"), ("CSCREEN", "close up")],
        col,
        r=0.8,
        in_plate=False,
        finish="gloss print",
    )
bkey(
    "key_browse",
    "Key above the screen (BROWSE, TAG LIST, INFO, MENU)",
    (C(B, 310.65, -42.35, 29.7, 7.96).w, q8(8.2, "plan 7.96 / cos 14 degrees")),
    two(q8, 28.4, 6.9, "outer outline of the key", 0.4),
    (C(B, 310.69, -41.99, 26.9, 5.24).w, q8(5.4, "plan 5.24 / cos 14 degrees")),
    KEYTOP,
    EDGE(1.0),
    f"{LIME} sides, black top",
    [("Q8", "plan"), ("HERO", "four lime keys above the screen"), ("CHOUS", "close up")],
    LIME,
    r=0.8,
    in_plate=False,
    finish="gloss print",
)
bkey(
    "key_load",
    "LOAD key",
    (C(B, 464.4, 51.0, 15.3, 8.64).w, q8(8.9, "plan 8.64 / cos 14 degrees")),
    two(q8, 14.0, 7.6, "outer outline of the key", 0.4),
    (C(B, 464.4, 51.36, 12.4, 5.87).w, q8(6.05, "plan 5.87 / cos 14 degrees")),
    KEYTOP,
    EDGE(1.0),
    "white sides, black top",
    [("Q8", "plan"), ("HERO", "two white keys below the rotary selector"), ("CHOUS", "close up")],
    WHITE,
    r=0.8,
    in_plate=False,
    finish="gloss print",
)
RK = (
    C(B, 252.28, 37.9, 8.2, 7.96).w,
    est(
        7.1,
        "the drawing gives the opening (8.2) and the crown (6.33); the side wall in proportion to the deck keys (9.6, 8.27, 7.39)",
        0.4,
    ),
)
RKD = dict(
    crown_dia=C(B, 252.28, 38.14, 6.33, 6.14).w,
    crown_h=q8(
        1.0,
        "crown circle sits 0.24 mm nearer to the player: 0.24 / sin 14 degrees; its outline fits the four renders at this height",
        0.15,
    ),
)
rkey(
    "key_time_mode",
    "TIME MODE / AUTO CUE key",
    *RK,
    [[0, -1.5], [3.55, -1.5], [3.55, 0.3], [3.45, 0.65], [3.165, 1.0], [2.2, 1.35], [1.1, 1.5], [0, 1.55]],
    hero(1.55, 0.15, "domed like the QUANTIZE key beside it, whose lens reads at 1.6"),
    "#2b2b2c",
    [("Q8", "plan"), ("HERO", "small dark key left of the screen"), ("CSCREEN", "close up")],
    None,
    in_plate=False,
    finish="satin dark grey",
    dims=dict(RKD),
)
rkey(
    "key_quantize",
    "QUANTIZE key",
    *RK,
    [[0, -1.5], [3.55, -1.5], [3.55, 0.3], [3.45, 0.65], [3.165, 1.0], [2.2, 1.35], [1.3, 1.5], [0, 1.6]],
    hero(1.6, 0.1, "edge of the lens on the four solved renders"),
    "#2b2b2c",
    [("Q8", "plan with the lens"), ("HERO", "small key with a red window"), ("CSCREEN", "close up")],
    RED,
    in_plate=False,
    style="round_unlit_led_dot",
    lens=C(B, 252.28, 55.71, 2.6, 2.52).w,
    dot=RED,
    where="only the small round window in the middle",
    finish="satin dark grey",
    dims=dict(RKD),
)
P.part(
    "rotary_dish",
    "Gloss dish round the rotary selector",
    "ring",
    dict(dia=C(B, 475.9, -0.34, 38.0, 36.88).w, h=est(1.5, "thickness of the dish ring", 0.8)),
    dims=dict(
        step_dia=C(B, 475.9, -0.28, 36.99, 35.9).w,
        light_ring_outer_dia=C(B, 475.9, -0.47, 27.0, 26.19).w,
        light_ring_inner_dia=C(B, 475.9, -0.57, 25.0, 24.26).w,
        dish_depth=hero(1.0, 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[19.0, 0], [19.0, 1.3], [18.5, 1.5], [13.5, 0.6], [13.5, 0], [19.0, 0]]),
            dict(rz=[[13.5, 0], [13.5, 0.7], [12.5, 0.7], [12.5, 0], [13.5, 0]], colour="#d8d8d8", glow=0.4),
            dict(cyl=[25.0, 0.3], colour="#050506"),
        ],
        base="the sloping face",
        c="drw",
        src="Q8",
        tol=0.2,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#070708",
    finish="gloss black, bright ring at the foot of the knob",
    refs=[("Q8", "four ellipses"), ("HERO", "gloss dish, bright ring under the knob"), ("CHOUS", "close up")],
    build=["Turned ring, slightly hollow.", "Bright ring 27 mm wide at the foot of the knob."],
)
P.part(
    "knob_rotary",
    "Rotary selector knob",
    "encoder",
    dict(dia=C(B, 475.9, -1.92, 22.2, 19.36).w, h=HH["rotary"]),
    dims=dict(
        top_dia=C(B, 475.9, 2.2, 15.02, 14.58).w,
        flute_count=q8(16, "flutes counted on the plan and the render", 1),
        foot_dia=C(B, 475.9, -1.92, 22.2, 19.36).w,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0.3], [11.1, 0.3], [11.1, 2.0], [9.4, 9.2], [7.51, 11.0], [0, 11.0]]),
            *[
                dict(
                    cyl=[2.6, 30],
                    at=[
                        round(11.3 * math.sin(math.radians(22.5 * n)), 2),
                        round(-11.3 * math.cos(math.radians(22.5 * n)), 2),
                        2.0,
                    ],
                    cut=True,
                )
                for n in range(16)
            ],
        ],
        base="the sloping face",
        c="drw",
        src="Q8",
        tol=0.6,
    ),
    look=dict(type="encoder", style="encoder_large_ring", cap_color="#8a8a8b", body_color="#6a6a6b", ribs=16),
    material="metal look (est)",
    colour="#77777a",
    finish="bright spun top, fluted dark metal sides",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("Q8", "plan with flutes and top circle"), ("HERO", "metal knob on its gloss dish"), ("CHOUS", "close up")],
    build=["Revolve the profile.", "Cut the flutes.", "Spun top."],
    unknown=["steps for each turn"],
)


def wing(front, right):
    """one of the four keys round the rotary selector, seen at right angles to the face; x from the rotary axis, y along the slope"""
    s, m = (1 if front else -1), (1 if right else -1)
    arc = [(x, math.sqrt(max(0, 19.55**2 - x * x))) for x in (13.6, 12.0, 10.0, 8.0, 6.0, 4.0, 2.0, 0.5)]
    outer = [(0.5, 32.5), (4.0, 32.4), (8.0, 32.0), (11.0, 31.5), (12.9, 31.15), (13.4, 30.6), (13.6, 29.7)]
    return [[round(m * x, 2), round(s * y, 2)] for x, y in arc + outer]


WINGS = (
    ("back", "BACK key", 0, 0),
    ("tag_track", "TAG TRACK / REMOVE key", 0, 1),
    ("track_filter", "TRACK FILTER / EDIT key", 1, 0),
    ("short_cut", "SHORT CUT key", 1, 1),
)
for i, n, a, b in WINGS:
    o = wing(a, b)
    cx, cy = (min(p[0] for p in o) + max(p[0] for p in o)) / 2, (min(p[1] for p in o) + max(p[1] for p in o)) / 2
    loc = [[round(x - cx, 2), round(y - cy, 2)] for x, y in o]
    solid = [dict(xy=loc, h=2.0, at=[0, 0, -1.2], round=0.35)]
    if i == "back":
        solid.append(dict(box=[9.8, 0.9, 0.35], r=0.4, at=[-0.3, round(-28.8 - cy, 2), 0.75], colour="#4a4a4b"))
    P.part(
        "key_" + i,
        n,
        "button",
        dict(
            w=q8(13.1, "x from 0.5 to 13.6 mm beside the axis", 0.2),
            d=q8(round(max(p[1] for p in o) - min(p[1] for p in o), 1), "plan depth / cos 14 degrees", 0.4),
            h=hero(0.8, 0.4),
        ),
        dims=dict(gap_w=q8(1.0, "between the two keys of a pair", 0.1), inner_arc_r=q8(19.55, "follows the ring", 0.2)),
        profile=dict(
            kind="solids", solids=solid, base="the sloping face; the key goes 1.2 mm below it", c="drw", src="Q8", tol=0.3
        ),
        look=dict(type="button", style="rubber"),
        material="plastic",
        colour="#2f2f30",
        finish="satin dark grey, upper part hollow" + (", raised bar near its rear edge" if i == "back" else ""),
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
        refs=[("Q8", "plan"), ("HERO", "four keys round the rotary selector"), ("CHOUS", "close up")],
        detail=["An arc across the key divides a flat outer band from a hollow inner part."]
        + (["A raised bar 9.8 mm long marks the key for the finger."] if i == "back" else []),
        build=["Plate with one hollow round side that follows the ring; soft edges."],
    )
WC = {}
for i, n, a, b in WINGS:
    o = wing(a, b)
    WC[i] = ((min(p[0] for p in o) + max(p[0] for p in o)) / 2, (min(p[1] for p in o) + max(p[1] for p in o)) / 2)

# ---- case ------------------------------------------------------------------------------------------------------------------------
REC = dict(x0=32.0, x1=90.1, z0=39.4, z1=66.7, depth=1.7)
P.part(
    "case",
    "Main case",
    "chassis",
    dict(w=W, d=D, h=H - SLAB),
    dims=dict(
        corner_r=m12(5.0, "vertical corners", 0.4),
        side_lean=m10(2.05, "each wall leans in from bottom to top"),
        rim_edge_r=m10(0.33, "top edge"),
        cover_pocket_w=m12(720.7, "plate edge 3.76 to 724.43"),
        cover_pocket_d=m12(371.4, "plate edge 3.0 to 374.4"),
        rear_bay_x0=m10(81.3, "cut-out in the rear wall"),
        rear_bay_x1=m10(647.0, "cut-out in the rear wall"),
        rear_bay_top_z=m10(51.5, "cut-out in the rear wall"),
        phones_recess_x0=m10f(32.0, "recess in the front wall"),
        phones_recess_x1=m10f(90.1, "recess in the front wall", 0.4),
        phones_recess_top_z=m10f(66.7, "recess in the front wall"),
        phones_recess_depth=m12(1.7, "front edge line steps back between x 32 and 90", 0.3),
        front_lower_edge_z=m10f(40.8, "line where the front wall turns under"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[1.2, 0], [0, 0.75], [0, 1.2], [2.05, 39.68], [2.38, 40.01]], w=728.2, d=378.04, r=5.0),
            dict(box=[565.7, 60, 14.0], at=[-(364.1 - 364.15), -189.02, -0.01], cut=True),
            dict(inset=[[0, 0], [1.6, 27.3]], w=58.1, d=14.0, r=1.5, at=[61.05 - 364.1, 189.02 + 5.3, 1.9], cut=True),
        ],
        base="underside of the case, 37.5 mm above the desk",
        c="drw",
        src="M10",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour="#2b2b2c",
    finish="fine grained dark grey metallic paint",
    refs=[
        ("M10", "rear elevation"),
        ("M10f", "front corner"),
        ("M12", "plan outline"),
        ("HERO", "front wall and right end"),
        ("LEFT", "left end"),
    ],
    detail=["All four walls lean in by 2 mm toward the top.", "A thin dark gap runs between the painted rim and the plates."],
    build=[
        "Rounded box with leaning walls.",
        "Cut the bay for the sockets into the rear wall.",
        "Cut the shallow headphone recess into the front wall.",
        "Let the plates into the top.",
    ],
    unknown=["wall thickness", "inside"],
)
P.part(
    "lower_box",
    "Lower box between the feet",
    "chassis",
    dict(
        w=m10(579.4, "at the top 74.4 to 653.8", 0.4),
        d=photo(250.0, "LEFT", "depth guessed until it is measured", 20),
        h=m10(34.7, "z 2.8 to 37.5"),
    ),
    dims=dict(
        w_bottom=m10(566.6, "z 2.8, 80.8 to 647.4"),
        corner_r=m10(3.0, "lower edges", 0.4),
        side_lean=m10(3.36, "from 74.42 at the top to 77.78 near the bottom"),
    ),
    profile=dict(
        kind="outline_xz",
        pts=[[-289.7, 34.7], [-286.3, 2.7], [-285.6, 0.9], [-283.3, 0], [283.3, 0], [285.6, 0.9], [286.3, 2.7], [289.7, 34.7]],
        base="2.8 mm above the desk",
        c="drw",
        src="M10",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour="#1c1c1d",
    finish="fine matt grain",
    refs=[("M10", "rear elevation"), ("REAR", "rear"), ("LEFT", "seen under the front edge")],
    build=["Pull the outline along the depth.", "Its rear face carries the socket panel."],
    unknown=["front end and underside: no picture shows them"],
)
P.part(
    "foot",
    "Foot: metal-look cylinder on a rubber pad",
    "foot",
    dict(dia=m10(67.0, "cylinder"), h=SLAB),
    dims=dict(
        sleeve_z0=m10(7.5, "lower end of the sleeve"),
        sleeve_z1=m10(30.5, "upper end of the sleeve"),
        upper_ring_dia=m10(65.0, "plastic ring above the sleeve"),
        collar_dia=m10(46.0, "gap above the ring"),
        upper_cone_dia_low=m10(58.0, "z 31.5"),
        upper_cone_dia_top=m10(64.9, "z 37.5"),
        lower_cone_dia_top=m10(48.0, "z 7.0"),
        lower_cone_dia_low=m10(35.6, "z 0.8"),
        pad_dia=m10(18.0, "rubber pad"),
        pad_h=m10(0.8, "rubber pad"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [9.0, 0], [9.0, 0.8], [0, 0.8]], colour="#0a0a0a"),
            dict(rz=[[0, 0.8], [17.8, 0.8], [24.0, 7.0], [32.5, 7.0], [33.0, 7.5], [0, 7.5]], colour="#19191a"),
            dict(rz=[[0, 7.5], [33.2, 7.5], [33.5, 7.8], [33.5, 30.2], [33.2, 30.5], [0, 30.5]], colour="#b9b9ba", metal=True),
            dict(
                rz=[[0, 30.5], [33.0, 30.5], [32.5, 31.0], [23.0, 31.0], [23.0, 31.5], [29.0, 31.5], [32.45, 37.5], [0, 37.5]],
                colour="#19191a",
            ),
        ],
        base="the desk",
        c="drw",
        src="M10",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="metal look sleeve on plastic, rubber pad",
    colour="#b9b9ba",
    finish="brushed round, bright",
    refs=[
        ("M10", "two feet from behind"),
        ("M10f", "foot from the front"),
        ("HERO", "two feet under the front edge"),
        ("LEFT", "three feet"),
    ],
    build=["Revolve the four stacked pieces.", "Anisotropic brushed finish round the sleeve."],
    detail=["The sleeve reaches 5 to 6 mm short of the case end."],
)
P.part(
    "stud",
    "Small stud in the middle of the underside",
    "foot",
    dict(dia=m10(10.6, "flange"), h=m10(1.8, "z 1.0 to 2.8")),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2.33, 0], [4.0, 0.4], [4.5, 0.5], [4.7, 1.14], [5.3, 1.5], [5.3, 1.8], [0, 1.8]],
        base="its lowest point, 1.0 mm above the desk",
        c="drw",
        src="M10",
        tol=0.15,
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0f0f10",
    finish="matt",
    refs=[("M10", "small dome in the middle of the lower edge"), ("REAR", "the same place")],
    build=["Low turned dome."],
    detail=["It ends 1 mm above the desk: it only touches when the case bends."],
    unknown=["place along the depth"],
)
P.part(
    "top_cover",
    "Top plates (two deck plates, mixer plate, two gloss strips)",
    "plate",
    dict(
        w=m12(720.67, "plate edge 3.76 to 724.43"),
        d=m12(371.4, "plate edge 3.0 to 374.4", 0.2),
        h=est(1.5, "sheet and cover together, hidden", 0.8),
    ),
    dims=dict(
        deck_left_x0=m12(3.76, "plate edge"),
        deck_left_x1=m12(253.38, "plate edge"),
        mixer_x0=m12(255.78, "plate edge"),
        mixer_x1=m12(472.4, "plate edge"),
        deck_right_x0=m12(474.8, "plate edge"),
        deck_right_x1=m12(724.43, "plate edge"),
        plates_y0=m12(68.77, "rear edge of the three brushed plates"),
        plates_y1=m12(374.4, "front edge of the three brushed plates"),
        strips_y0=m12(3.1, "rear edge of the gloss strips", 0.3),
        strips_y1=m12(66.77, "front edge of the gloss strips"),
        seam_w=m12(1.0, "dark gap between two plates: 254.08 to 255.08"),
        plate_corner_r=m12(0.5, "small inner corners", 0.2),
    ),
    look=dict(type="plate"),
    material="brushed metal look sheets and gloss plastic (est)",
    colour="#1d1d1e",
    finish="decks and mixer brushed black, hairlines along x; the two strips at the rear mirror gloss black",
    refs=[
        ("M12", "plan with every seam and opening"),
        ("FLAT", "brushed plates and gloss strips"),
        ("HERO", "seams at an angle"),
    ],
    detail=[
        "Five plates lie side by side: left deck, mixer, right deck, the microphone strip at the rear left and the USB strip at the rear right.",
        "Between the brushed plates runs a rib of the case: gap 1.0 mm on both sides of a thin rib.",
    ],
    build=[
        "One flat plate for each field with the given edges.",
        "Cut one opening for every control from assembly.json.",
        "Brushed texture runs along x.",
    ],
    unknown=["true thickness"],
)
P.place("case", "main_case", W / 2, D / 2, SLAB, note="x and y are the centre of the outline")
P.place(
    "lower_box",
    "lower_box_1",
    W / 2,
    photo(150.0, "LEFT", "guessed until it is measured", 20),
    m10(2.8, "underside"),
    parent="main_case",
)
P.place(
    "top_cover",
    "top_plates",
    W / 2,
    m12(188.7, "middle of the plates"),
    H - P.parts["top_cover"]["size"]["h"],
    parent="main_case",
    note="upper face level with the rim of the case",
)
FYR = dict(
    rear=photo(
        39.5,
        "HERO",
        "outline of the rear foot under the right end; the same distance from the rear edge as the front foot from the front edge",
        1.5,
    ),
    front=photo(338.5, "FRONT", "both rims of the two sleeves, 0.16 px spread on the solved render", 0.4),
)
for s, x in (("left", m10(39.86, "axis")), ("right", m10(688.34, "axis"))):
    for e, y in FYR.items():
        P.place("foot", f"foot_{e}_{s}", x, y, 0, parent="main_case")
P.place(
    "stud",
    "stud_1",
    m10(364.08, "axis"),
    photo(330.0, "REAR", "guessed: no picture shows the underside", 60),
    m10(1.0, "lowest point"),
    parent="lower_box_1",
)
P.place(
    "screen_housing",
    "screen_housing_1",
    m12(364.0, "middle of 219.7 and 508.3"),
    0.0,
    m10(51.1, "lowest point"),
    parent="main_case",
    note="x is the middle, y = 0 is the rear edge of the case: the side outline counts from there",
)
P.place(
    "screen_face",
    "screen_face_1",
    q8(FCX, "middle of the plate"),
    q8(FCY, "middle of the plate"),
    round(slope(FCY) - 1.0 / COS + 0.05, 2),
    parent="screen_housing_1",
    axis=LEAN,
)
BZ = 5.5
P.place(
    "screen_bezel",
    "screen_bezel_1",
    q8(364.09, "middle of the opening"),
    q8(16.59 - BZ * SIN, "middle of the opening, moved to its foot"),
    round(slope(16.59) - BZ * COS + 0.1, 2),
    parent="screen_face_1",
    axis=LEAN,
)
P.place(
    "screen",
    "screen_1",
    q8(364.09, "middle of the glass"),
    q8(15.23 - 1.0 * SIN, "middle of the glass"),
    round(slope(16.59) - (BZ + 0.5) * COS, 2),
    parent="screen_bezel_1",
    axis=LEAN,
)
P.control_of(
    ["screen_1"],
    "touch_screen",
    (q8(364.09, "middle"), q8(15.23, "middle")),
    "browse",
    "Touch screen",
    "display",
    w=155.5,
    d=86.8,
    tilt_deg=TILT,
    style="lcd_touch_tilted",
    cap_text=None,
    c="drw",
    src="Q8",
)


# ---- where the controls stand ------------------------------------------------------------------------------------------------------
def ring_at(part, id, x, y, src="M13"):
    h = P.parts[part]["size"]["h"]
    P.place(part, id, drw(x, src, "centre"), drw(y, src, "centre"), H - h, parent="top_plates", note="rim level with the plate")


def at(V_, x, y, w, h=None, dx=0):
    q = C(V_, x, y, w, h)
    return (q.x + dx, q.y)


for s, dx, DK in (("deck_left", 0, "DECK 1"), ("deck_right", DX, "DECK 2")):
    g = lambda n: f"{s}_{n}"
    for n, x, lab, sub in (("loop_in", 28.06, "IN / 4BEAT", "IN ADJUST"), ("loop_out", 53.56, "OUT", "OUT ADJUST")):
        ring_at("bowl_loop", g(n + "_bowl"), x + dx, 91.9)
        P.put("key_loop", g(n), at(K, x, 91.9, 12.8, dx=dx), s, f"LOOP {lab} key", label=lab, sublabel=sub, group_label="LOOP")
    for n, x, y, part, lab, V_, w in (
        ("reloop", 84.06, 91.9, "key_reloop", "RELOOP/EXIT", K, 8.27),
        ("slip", 53.56, 133.08, "key_slip", "SLIP", K, 8.27),
        ("delete", 174.6, 91.9, "key_delete", "DELETE", T, 8.09),
    ):
        ring_at("bowl_small", g(n + "_bowl"), x + dx, y)
        P.put(part, g(n), at(V_, x, y, w, dx=dx), s, f"{lab} key", label=lab)
    P.put(
        "key_small",
        g("call_prev"),
        at(T, 130.1, 91.9, 9.23, dx=dx),
        s,
        "CUE/LOOP CALL, back key",
        cap_text="\u25c4",
        label="CALL",
        sublabel="1/2X",
        group_label="CUE/LOOP",
    )
    P.put(
        "key_small",
        g("call_next"),
        at(T, 151.1, 91.9, 9.23, dx=dx),
        s,
        "CUE/LOOP CALL, forward key",
        cap_text="\u25ba",
        label="CALL",
        sublabel="2X",
        group_label="CUE/LOOP",
    )
    P.put("key_small", g("memory"), at(T, 194.6, 91.9, 9.23, dx=dx), s, "MEMORY key", label="MEMORY")
    P.put(
        "knob_small",
        g("vinyl_speed"),
        at(K, 232.08, 91.9, 15.0, dx=dx),
        s,
        "VINYL SPEED ADJUST knob",
        label="VINYL SPEED ADJUST",
        rot_deg=0,
    )
    ring_at("well_rev", g("rev_bowl"), 28.07 + dx, 133.08)
    P.put(
        "key_rev",
        g("rev"),
        (m13(28.07, "centre") + dx, m13(133.08, "centre")),
        s,
        "DIRECTION REV key",
        label="DIRECTION",
        cap_text="REV",
    )
    ring_at("well_rev", g("vinyl_bowl"), 232.08 + dx, 133.08)
    P.put(
        "key_vinyl",
        g("vinyl"),
        at(K, 232.08, 133.08, 11.9, 6.11, dx=dx),
        s,
        "JOG MODE VINYL key",
        label="JOG MODE",
        cap_text="VINYL",
    )
    ring_at("well_sync", g("sync_bowl"), 232.08 + dx, 164.48)
    P.put(
        "key_sync",
        g("beat_sync"),
        at(K, 223.18, 164.5, 12.79, dx=dx),
        s,
        "BEAT SYNC key",
        label="BEAT SYNC",
        sublabel="INST.DOUBLES",
        cap_text="SYNC",
    )
    P.put(
        "key_master",
        g("master"),
        at(K, 240.98, 164.5, 12.79, dx=dx),
        s,
        "BEAT SYNC MASTER key",
        label="BEAT SYNC",
        cap_text="MASTER",
    )
    for n, y, lab, a, b in (
        ("track_search", 181.1, "TRACK SEARCH", "|\u25c4\u25c4", "\u25ba\u25ba|"),
        ("search", 211.1, "SEARCH", "\u25c4\u25c4", "\u25ba\u25ba"),
    ):
        ring_at("well_search", g(n + "_bowl"), 28.06 + dx, y)
        P.put("key_search", g(n + "_back"), at(K, 19.56, y, 12.79, dx=dx), s, f"{lab} back key", label=lab, cap_text=a)
        P.put("key_search", g(n + "_fwd"), at(K, 36.56, y, 12.79, dx=dx), s, f"{lab} forward key", label=lab, cap_text=b)
    ring_at("well_shift", g("shift_bowl"), 28.07 + dx, 247.1)
    P.put("key_shift", g("shift"), at(K, 28.05, 247.09, 11.78, 3.85, dx=dx), s, "SHIFT key", cap_text="SHIFT")
    P.put(
        "key_tempo",
        g("tempo_range"),
        at(K, 232.08, 202.58, 9.23, dx=dx),
        s,
        "TEMPO range key",
        label="TEMPO",
        sublabel="\u00b16/\u00b110/\u00b116/ WIDE",
    )
    P.put("key_master_tempo", g("master_tempo"), at(K, 232.08, 225.09, 9.23, dx=dx), s, "MASTER TEMPO key", label="MASTER TEMPO")
    for n, y, lab, txt, icon in (("cue", 303.1, "CUE", "CUE", None), ("play_pause", 348.1, "PLAY/PAUSE", None, "play_pause")):
        ring_at("bowl_transport", g(n + "_bowl"), 34.56 + dx, y)
        P.put(
            "key_transport",
            g(n),
            at(K, 34.56, y, 28.58, dx=dx),
            s,
            f"{lab} key",
            **({"cap_text": txt, "light": "#ffb52e"} if txt else {"label": lab, "cap_icon": icon, "light": "#b9e02a"}),
        )
    for i, n, x, col in MODE:
        P.put(
            "key_mode_" + i,
            g("mode_" + i),
            at(K, x, 289.9, 24.4, 4.4, dx=dx),
            s,
            f"PAD MODE {n} key",
            cap_text=n,
            light=col,
            group_label="PAD MODE",
            **({"sublabel": "CALL"} if i == "hot_cue" else {}),
        )
    for n in range(8):
        P.put(
            f"pad_{n + 1}",
            g(f"pad_{n + 1}"),
            at(K, (82.07, 114.08, 146.09, 178.1)[n % 4], (318.9, 350.9)[n // 4], 26.68, dx=dx),
            s,
            f"Performance pad {n + 1}",
        )
    P.place(
        "jog_ring",
        g("jog_ring"),
        m13(JX, "centre") + dx,
        m13(JY, "centre"),
        H - 7.0,
        parent="top_plates",
        note="its flat rim is level with the plate",
    )
    P.put("jog_wheel", g("jog"), at(K, JX, JY, 153.42, dx=dx), s, "Jog wheel")
    P.place("jog_plate", g("jog_plate"), m13(JX, "centre") + dx, m13(JY, "centre"), H + 13.8, parent=g("jog"))
    P.place("jog_display", g("jog_display"), m13(JX, "centre") + dx, m13(JY, "centre"), H + 14.4, parent=g("jog"))
    ring_at("well_tempo", g("tempo_well"), TX + dx, 300.59)
    P.put(
        "tempo_cap",
        g("tempo_slider"),
        at(K, TX, TY, 18.0, 20.0, dx=dx),
        s,
        "TEMPO slider",
        label="TEMPO",
        slot=dict(x=TX + dx, y0=250.6, y1=350.6, w=2.0),
    )

XR = 70.0  # CH2 stands 70.0 mm to the right of CH1
mx = "mixer"
P.put(
    "switch_input",
    "aux_level",
    (m27(277.35, "lever"), m27(102.48, "centre")),
    mx,
    "AUX input switch OFF / 0dB / 12dB",
    label="AUX",
    positions=["OFF", "0dB", "12dB"],
)
P.put(
    "knob_level",
    "aux_trim",
    at(X, 281.09, 125.48, 16.0),
    mx,
    "AUX TRIM knob",
    label="TRIM",
    group_label="AUX",
    sublabel="-\u221e +9",
)
for n, dx in ((1, 0), (2, XR)):
    P.put(
        "switch_input",
        f"deck{n}_input",
        (m27(325.35, "lever") + (m27(395.29, "lever") - m27(325.35, "lever") if n == 2 else 0), m27(78.97, "centre")),
        mx,
        f"DECK{n} / LINE / PHONO switch",
        label=f"DECK{n}",
        positions=[f"DECK{n}", "LINE", "PHONO"],
    )
    P.put("knob_trim", f"trim{n}", at(X, 329.09 + dx, 97.98, 14.0), mx, f"CH{n} TRIM knob", label="TRIM", sublabel="-\u221e +9")
    for i, y in (("hi", 125.48), ("mid", 153.98), ("low", 182.48)):
        P.put(
            "knob_eq",
            f"eq_{i}{n}",
            at(X, 329.09 + dx, y, 16.0),
            mx,
            f"CH{n} EQ {i.upper()} knob",
            label=i.upper(),
            group_label="EQ/ ISO",
            sublabel="-26/-\u221e +6",
        )
    P.put(
        "knob_color",
        f"color{n}",
        (m27(329.09, "centre") + dx, m27(216.2, "centre")),
        mx,
        f"CH{n} COLOR knob",
        label="COLOR",
        sublabel="LOW HI",
    )
    P.put(
        "fader_cap",
        f"fader{n}",
        (m27(329.09, "cap outline") + dx, m27(314.1, "cap outline")),
        mx,
        f"CH{n} fader",
        slot=dict(x=329.09 + dx, y0=270.09, y1=314.10, w=3.0),
    )
P.put(
    "knob_level",
    "master_level",
    at(X, 364.09, 97.98, 16.0),
    mx,
    "MASTER LEVEL knob",
    label="LEVEL",
    group_label="MASTER",
    sublabel="-\u221e 0",
)
P.put(
    "knob_level", "booth_level", at(X, 447.10, 97.98, 16.0), mx, "BOOTH MONITOR knob", label="BOOTH MONITOR", sublabel="-\u221e 0"
)
LEDS = ["#ff5a5a"] + ["#ffb040"] * 4 + ["#c4e81c"] * 7
P.put(
    "meter_window",
    "level_window",
    (m12(364.09, "centre"), m12(157.08, "centre")),
    mx,
    "Level window CH1, MASTER, CH2",
    leds=dict(columns=[350.89, 363.2, 365.0, 377.27], count=12, w=1.2, d=4.35, y0=124.33, pitch=6.525, colors=LEDS),
)
for i, x, n in (("1", 329.09, "CH1"), ("master", 364.09, "MASTER"), ("2", 399.09, "CH2")):
    P.put(
        "key_ch_cue",
        f"cue_{i}",
        at(X, x, 240.89, 20.7, 9.7),
        mx,
        f"Headphone CUE key {n}",
        cap_text="CUE",
        label=dict(CH1="1", CH2="2").get(n, n),
    )
for i, x, y, n in (
    ("dub_echo", 272.59, 207.99, "DUB ECHO"),
    ("sweep", 289.58, 207.99, "SWEEP"),
    ("noise", 272.59, 224.59, "NOISE"),
    ("filter", 289.58, 224.59, "FILTER"),
):
    P.put(
        "key_fx",
        f"fx_{i}",
        at(X, x, y, 9.5, 6.49),
        mx,
        f"Sound Color FX {n} key",
        cap_text=n,
        light=WHITE,
        group_label="SOUND COLOR FX",
    )
P.put(
    "knob_level",
    "fx_parameter",
    at(X, 281.09, 248.4, 16.0),
    mx,
    "Sound Color FX PARAMETER knob",
    label="PARAMETER",
    sublabel="MIN MAX",
)
P.put(
    "knob_level",
    "phones_mixing",
    at(X, 281.09, 289.58, 16.0),
    mx,
    "HEADPHONES MIXING knob",
    label="MIXING",
    group_label="HEADPHONES",
    sublabel="CUE MASTER",
)
P.put(
    "knob_level",
    "phones_level",
    at(X, 281.09, 322.0, 16.0),
    mx,
    "HEADPHONES LEVEL knob",
    label="LEVEL",
    group_label="HEADPHONES",
    sublabel="-\u221e 0",
)
P.put(
    "key_beat",
    "beat_prev",
    at(X, 438.8, 134.4, 13.2, 9.25),
    mx,
    "BEAT back key",
    cap_text="\u25c4",
    label="BEAT",
    group_label="BEAT FX",
)
P.put(
    "key_beat",
    "beat_next",
    at(X, 455.3, 134.4, 13.2, 9.25),
    mx,
    "BEAT forward key",
    cap_text="\u25ba",
    label="BEAT",
    group_label="BEAT FX",
)
ring_at("bowl_tap", "tap_bowl", 447.10, 158.88, "M27")
P.put("key_tap", "tap", at(X, 447.1, 158.88, 11.5), mx, "TAP key", cap_text="TAP", light=GREEN, sublabel="AUTO")
P.put(
    "knob_selector",
    "fx_select",
    at(X, 447.1, 196.2, 16.09, 15.97),
    mx,
    "Beat FX select, 8 places",
    rot_deg=165,
    positions=["DELAY", "ECHO", "SPIRAL", "REVERB", "TRANS", "FLANGER", "PITCH", "ROLL"],
)
P.put(
    "knob_selector",
    "ch_select",
    at(X, 447.1, 225.0, 16.09, 15.97),
    mx,
    "Beat FX channel select, 7 places",
    rot_deg=165,
    positions=["CROSS FADER B", "CROSS FADER A", "MIC", "AUX", "1", "2", "MASTER"],
)
P.put("knob_time", "fx_time", at(X, 447.10, 254.8, 16.0), mx, "Beat FX TIME encoder", label="TIME")
P.put(
    "knob_depth",
    "fx_level_depth",
    at(X, 447.10, 289.58, 16.0),
    mx,
    "Beat FX LEVEL/DEPTH knob",
    label="LEVEL/DEPTH",
    sublabel="MIN MAX",
)
ring_at("bowl_fx_on", "fx_on_bowl", 447.10, 322.0, "M27")
P.put("key_fx_on", "fx_on_off", at(X, 447.10, 322.0, 23.6), mx, "Beat FX ON/OFF key", label="ON/OFF")
ring_at("well_curve", "curve_well", 364.09, 292.09, "M27")
P.put(
    "switch_curve",
    "crossfader_curve",
    (m27(364.09, "lever"), m27(292.09, "centre")),
    mx,
    "CROSS FADER CURVE switch",
    label="CROSS FADER CURVE",
    sublabel="THRU",
    positions=["THRU", "slow", "fast"],
    inside="curve_well",
)
P.put(
    "crossfader_cap",
    "crossfader",
    (m27(364.09, "cap outline"), m27(354.8, "cap outline")),
    mx,
    "Crossfader",
    slot=dict(y=354.8, x0=342.1, x1=386.1, w=3.0),
)
# microphone strip and USB strip
ring_at("well_mic", "mic_switch_plate", 52.41, 37.87, "M27m")
P.put(
    "switch_mic",
    "mic_switch",
    (m27m(49.42, "lever"), m27m(38.07, "centre")),
    "mic",
    "MIC switch OFF / ON / TALK OVER",
    positions=["OFF", "ON", "TALK OVER"],
    label="ON",
    sublabel="TALK OVER",
)
P.put("lamp_talkover", "talk_over_lamp", (m27m(66.39, "centre"), m27m(24.25, "centre")), "mic", "TALK OVER lamp")
for i, x, n, g2, sub in (
    ("eq_low", 100.067, "LOW", "EQ", "-12 +12"),
    ("eq_hi", 130.07, "HI", "EQ", "-12 +12"),
    ("level1", 160.073, "MIC 1", "LEVEL", "-\u221e 0"),
    ("level2", 190.075, "MIC 2", "LEVEL", "-\u221e 0"),
):
    P.put("knob_small", "mic_" + i, at(S, x, 38.07, 15.0), "mic", f"MIC {g2} {n} knob", label=n, group_label=g2, sublabel=sub)
for n, x in ((1, 619.12), (2, 662.62)):
    P.put("usb_slot", f"usb{n}_slot", at(U, x, 26.07, 21.0, 19.4), "usb", f"USB {n} slot", label=f"USB {n}", sublabel="5 V 1 A")
    P.put("usb_lamp", f"usb{n}_lamp", (m12u(x - 0.14, "middle of the line"), m12u(41.03, "line")), "usb", f"USB {n} lamp")
    P.put("key_usb_stop", f"usb{n}_stop", at(U, x, 54.57, 9.0), "usb", f"USB STOP {n} key", label="USB STOP")
P.put(
    "key_master_rec",
    "master_rec",
    at(U, 700.126, 26.07, 9.0),
    "usb",
    "MASTER REC / WAKE UP key",
    label="MASTER REC",
    sublabel="WAKE UP",
)
P.put("key_usb_stop", "track_mark", at(U, 700.126, 54.57, 9.0), "usb", "TRACK MARK key", label="TRACK MARK")


# screen housing: placed on the slope
def lean(part, id, x, y, name, **kw):
    """a piece on the sloping face; x, y = its place seen from straight above"""
    P.put(part, id, (q8(x, "centre"), q8(y, "centre")), "browse", name, on="screen", **kw)


for (i, x, y, col), n, part in zip(
    LK, ("rekordbox", "MIDI", "USB 1", "USB 2"), ("key_source_white", "key_source_orange", "key_source_lime", "key_source_lime")
):
    lean(part, "src_" + i, x, y, f"{n} key", light=col, cap_text=n if n != "rekordbox" else None)
for (i, x), n in zip(TK, ("BROWSE", "TAG LIST", "INFO", "MENU")):
    lean(
        "key_browse",
        "nav_" + i,
        x,
        -42.35,
        f"{n} key",
        light=LIME,
        cap_text=n,
        **({"sublabel": "UTILITY"} if i == "menu" else {}),
    )
lean("key_time_mode", "time_mode", 252.28, 37.9, "TIME MODE / AUTO CUE key", label="TIME MODE", sublabel="AUTO CUE")
lean("key_quantize", "quantize", 252.28, 55.36, "QUANTIZE key", label="QUANTIZE", light=RED)
for n, x in ((1, 464.4), (2, 487.5)):
    lean("key_load", f"load{n}", x, 51.0, f"LOAD {n} key", light=WHITE, cap_text=str(n), label="LOAD")
P.place("rotary_dish", "rotary_ring", q8(475.9, "centre"), q8(-0.34, "centre"), 0, on="screen", parent="screen_face_1")
lean("knob_rotary", "rotary_selector", 475.9, -0.47, "Rotary selector, turn and push")
for i, n, a, b in WINGS:
    lean("key_" + i, i, 475.9 + WC[i][0], -0.34 + WC[i][1] * COS, n, label=n.replace(" key", ""))

# ---- printing: each word with the box round its letters, each line with its true ends ---------------------------------------------------
WHT, INK, TAGC = "#dcdcdc", "#141415", "#dcdcdc"
f2 = lambda v: round(float(v), 2)
mv = lambda b, dx=0.0: [f2(b[0] + dx), f2(b[1]), f2(b[2] + dx), f2(b[3])]


def words(src, rows, dx=0.0, color=WHT, **k):
    for t, *b in rows:
        P.text(t, mv(b, dx), src, color=color, **k)


def line(src, pts, mm, dx=0.0, color=WHT, **k):
    A = [[f2(a + dx), f2(b)] for a, b in pts]
    q = mm / 2
    P.print(
        "printed_line",
        [
            f2(min(p[0] for p in A) - (q if A[0][0] == A[-1][0] else 0)),
            f2(min(p[1] for p in A) - (q if A[0][1] == A[-1][1] else 0)),
            f2(max(p[0] for p in A) + (q if A[0][0] == A[-1][0] else 0)),
            f2(max(p[1] for p in A) + (q if A[0][1] == A[-1][1] else 0)),
        ],
        src,
        points=A,
        line_mm=mm,
        color=color,
        **k,
    )


def bar(src, b, dx=0.0, color=WHT, **k):
    """a straight printed line given by its box"""
    x0, y0, x1, y1 = mv(b, dx)
    if x1 - x0 > y1 - y0:
        line(src, [[x0, (y0 + y1) / 2], [x1, (y0 + y1) / 2]], f2(y1 - y0), 0.0, color, **k)
    else:
        line(src, [[(x0 + x1) / 2, y0], [(x0 + x1) / 2, y1]], f2(x1 - x0), 0.0, color, **k)


def sign(V_, ids, what, dx=0.0, color=WHT, face="top", **k):
    """a printed sign: its true outline is read from the drawing"""
    Q_ = [[[f2(a + dx), f2(b)] for a, b in V_.F[i]["pts"]] for i in ids]
    A = [p for q in Q_ for p in q]
    P.print(
        "printed_icon",
        [min(p[0] for p in A), min(p[1] for p in A), max(p[0] for p in A), max(p[1] for p in A)],
        V_.src,
        face=face,
        icon=what,
        outlines=[simplify(q, 0.02) for q in Q_],
        color=color,
        **k,
    )


def tag(src, t, field, r, b, dx=0.0, color=TAGC, **k):
    """light field with rounded corners; the letters are left open in it, so the dark plate shows"""
    P.print("printed_box", mv(field, dx), src, color=color, corner_r=r, note="light field, dark letters on it", **k)
    P.text(t, mv(b, dx), src, color="#3a3a39", **k)


def ring(src, x, y, r=9.8, dot=1.0, mid=None, ends=(7.39, 10.5, 0.5), angles=range(-120, 121, 30), color=WHT, **k):
    """scale of a knob: dots every 30 degrees, a dash at each end (210 and 150 degrees), sometimes a dash at the middle; degrees from the rear edge, clockwise"""
    A = [a for a in angles if a or mid is None]
    P.print(
        "printed_dots",
        [f2(x - r - dot / 2), f2(y - r - dot / 2), f2(x + r + dot / 2), f2(y + r + dot / 2)],
        src,
        centre=[f2(x), f2(y)],
        r_mm=r,
        dot_mm=dot,
        angles_deg=A,
        color=color,
        end_dashes=dict(angles_deg=[-150, 150], r0=ends[0], r1=ends[1], w=ends[2]),
        **k,
    )
    if mid:
        line(src, [[x, y - mid[1]], [x, y - mid[0]]], mid[2], color=color, note="middle mark of the scale", **k)


def dots(src, pts, dia, dx=0.0, color=WHT, **k):
    P.print(
        "printed_dots",
        [
            f2(min(p[0] for p in pts) - dia / 2 + dx),
            f2(min(p[1] for p in pts) - dia / 2),
            f2(max(p[0] for p in pts) + dia / 2 + dx),
            f2(max(p[1] for p in pts) + dia / 2),
        ],
        src,
        points=[[f2(a + dx), f2(b)] for a, b in pts],
        dot_mm=dia,
        color=color,
        **k,
    )


def halftone(b, first, note=""):
    """smooth field with a grid of fine dots"""
    P.print(
        "printed_dots",
        list(b),
        "M27",
        dot_mm=0.3,
        pattern="square grid",
        row_step_mm=1.1,
        dot_step_mm=1.1,
        first_dot=list(first),
        color=WHT,
        note="smooth dark field without hairlines, covered with round dots 0.3 mm wide in a square grid of 1.1 mm; the dots stop about 0.6 mm before letters, scale marks, keys and knobs"
        + note,
    )


# both decks: the right one is the left one moved by DX
D_, OK = "M13", dict(level=None)
for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    g = lambda n: f"{s}_{n}"
    dots(D_, [[17.19, 79.57]], 0.8, dx, note="small square: press shortly", shape="square")
    bar(D_, (24.83, 79.17, 27.83, 79.97), dx, note="dash: hold the key")
    words(
        D_,
        [
            ("IN", 18.72, 78.30, 21.72, 80.81),
            ("/", 22.62, 78.36, 23.94, 80.85),
            ("4BEAT", 28.91, 78.43, 39.32, 80.81),
            ("OUT", 50.01, 78.25, 57.15, 80.88),
            ("RELOOP/EXIT", 72.84, 80.78, 95.33, 83.28),
            ("LOOP", 65.99, 87.73, 74.83, 90.23),
            ("CUE/LOOP", 131.65, 80.78, 149.49, 83.28),
            ("CALL", 136.42, 87.72, 144.72, 90.21),
            ("DELETE", 168.50, 80.84, 180.73, 83.22),
            ("MEMORY", 187.56, 80.78, 202.26, 83.28),
            ("1/2X", 127.34, 98.12, 132.83, 100.12),
            ("2X", 149.55, 98.21, 152.66, 100.11),
            ("VINYL SPEED ADJUST", 214.49, 77.94, 249.71, 80.43),
            ("DIRECTION", 19.32, 121.45, 36.84, 123.94),
            ("SLIP", 49.88, 121.32, 57.24, 123.94),
            ("JOG MODE", 223.26, 121.45, 240.88, 123.95),
            ("BEAT SYNC", 223.03, 151.63, 241.13, 154.12),
            ("INST. DOUBLES", 224.42, 174.85, 246.82, 177.35),
            ("TRACK SEARCH", 15.25, 168.22, 40.87, 170.72),
            ("SEARCH", 21.37, 198.24, 34.75, 200.74),
            ("TEMPO", 226.55, 190.61, 238.19, 193.10),
            ("\u00b16/\u00b110/\u00b116/ WIDE", 220.64, 194.33, 243.54, 196.31),
            ("MASTER", 225.45, 212.88, 238.88, 215.37),
            ("TEMPO", 226.55, 216.33, 238.18, 218.82),
            ("+", 191.94, 260.60, 194.43, 263.10),
            ("REV", 64.13, 265.00, 70.38, 267.38),
            ("FWD", 189.60, 265.01, 196.76, 267.39),
            ("PAD MODE", 121.50, 281.19, 138.64, 283.68),
            ("PLAY/PAUSE", 23.92, 326.66, 45.19, 329.15),
            ("0", 216.30, 299.38, 217.91, 301.81),
            ("+", 215.85, 349.35, 218.35, 351.85),
            ("HOT CUE", 115.54, 368.35, 129.60, 370.84),
            ("DELETE", 131.97, 368.51, 143.66, 370.68),
        ],
        dx,
    )
    for b in (
        (38.41, 91.67, 43.21, 92.07),
        (63.93, 91.67, 76.48, 92.07),
        (135.69, 91.67, 145.49, 92.07),
        (156.69, 91.67, 166.65, 92.07),
        (182.55, 91.67, 189.00, 92.07),
    ):
        bar(D_, b, dx, note="line between the loop keys")
    tag(D_, "IN ADJUST", (19.58, 102.93, 36.58, 106.93), 0.9, (21.48, 103.91, 35.08, 105.96), dx)
    tag(D_, "OUT ADJUST", (43.56, 102.93, 63.56, 106.93), 0.9, (45.28, 103.91, 61.84, 105.96), dx)
    tag(D_, "LOOP", (135.57, 97.12, 145.57, 101.12), 0.9, (137.21, 98.10, 144.33, 100.14), dx)
    tag(D_, "CALL", (76.41, 295.09, 87.71, 298.29), 0.7, (78.73, 295.68, 85.39, 297.70), dx)
    P.print(
        "printed_ticks",
        mv((222.04, 81.86, 242.12, 101.9), dx),
        D_,
        centre=[f2(232.08 + dx), 91.9],
        r0=6.0,
        r1=10.0,
        marks=[[a, 0.35] for a in range(-150, 151, 30)],
        color=WHT,
        note="eleven strokes round the VINYL SPEED knob",
    )
    sign(K, ["F26"], "step curve: sudden stop", dx)
    sign(K, ["F25"], "slope curve: slow stop", dx)
    sign(K, ["F267"], "angle from the SYNC key to INST. DOUBLES", dx)
    bar(D_, (220.43, 175.74, 223.30, 176.48), dx, note="dash: hold the key")
    sign(K, ["F650"], "arrow that follows the jog wheel, its point to the right and down", dx)
    sign(K, ["F651"], "arrow that follows the jog wheel, its point to the left and down", dx)
    bar(D_, (65.72, 261.66, 68.22, 262.02), dx, note="minus")
    bar(D_, (68.37, 282.19, 119.01, 282.69), dx)
    bar(D_, (141.12, 282.19, 191.72, 282.69), dx)
    line(D_, [[68.16, 368.26], [68.16, 369.56], [114.42, 369.56]], 0.4, dx, note="bracket under the pads, round corner 0.6 mm")
    line(D_, [[191.88, 368.28], [191.88, 369.58], [145.66, 369.58]], 0.35, dx, note="bracket under the pads, round corner 0.6 mm")
    P.print(
        "printed_frame",
        mv((131.27, 367.85, 144.36, 371.35), dx),
        D_,
        line_mm=0.35,
        corner_r=0.5,
        color=WHT,
        note="thin frame round DELETE: with SHIFT held the pads delete",
    )
    bar(D_, (215.85, 250.43, 218.35, 250.75), dx, note="minus")
    dots(D_, [[217.1, 254.59 + 2 * i] for i in (*range(22), *range(25, 47))], 0.6, dx, note="a dot every 2 mm, none beside the 0")
    # the floor of the tempo field
    fl = dict(level=-3.45)
    for y in range(11):
        P.print(
            "printed_lines",
            mv((223.10, 250.39 + 10 * y, 241.11, 250.79 + 10 * y), dx),
            D_,
            points=[
                mv((223.10, 250.59 + 10 * y, 231.10, 250.59 + 10 * y), dx),
                mv((233.10, 250.59 + 10 * y, 241.11, 250.59 + 10 * y), dx),
            ],
            line_mm=0.4,
            color="#efefef",
            **fl,
        )
    P.print(
        "printed_lines",
        mv((224.10, 252.49, 240.10, 348.69), dx),
        D_,
        points=[
            mv((a, 250.59 + 2 * i, b, 250.59 + 2 * i), dx)
            for i in range(50)
            if i % 5
            for a, b in ((224.10, 231.10), (233.10, 240.10))
        ],
        line_mm=0.2,
        color="#c8c8c8",
        note="a thin line every 2 mm",
        **fl,
    )
    words(D_, [("TEMPO", 226.30, 357.12, 238.47, 359.76)], dx, **fl)
    # letters and signs on the keys
    sign(K, ["F669"], "triangle to the left", dx, on=g("call_prev"))
    sign(K, ["F670"], "triangle to the right", dx, on=g("call_next"))
    sign(K, ["F293", "F292", "F291"], "bar and two triangles to the left", dx, on=g("track_search_back"))
    sign(K, ["F294", "F295", "F296"], "two triangles to the right and a bar", dx, on=g("track_search_fwd"))
    sign(K, ["F298", "F297"], "two triangles to the left", dx, on=g("search_back"))
    sign(K, ["F299", "F300"], "two triangles to the right", dx, on=g("search_fwd"))
    words(D_, [("REV", 24.94, 131.89, 31.18, 134.27)], dx, "#1a0505", on=g("rev"), note="dark letters on the lit red key")
    words(D_, [("VINYL", 227.33, 131.85, 236.75, 134.24)], dx, "#30a1ff", on=g("vinyl"), glow=True)
    for n, x, t, b, col in (
        ("beat_sync", 223.18, "SYNC", (219.18, 163.36, 227.18, 165.60), "#ffffff"),
        ("master", 240.98, "MASTER", (236.74, 163.49, 245.22, 165.47), "#ffa44c"),
    ):
        P.print(
            "printed_box",
            mv((x - 4.75, 162.7, x + 4.75, 166.3), dx),
            "FLAT",
            on=g(n),
            color=col,
            corner_r=0.3,
            glow=True,
            note="lit label field; its two short sides are arcs that follow the rim of the key",
        )
        words(D_, [(t, *b)], dx, INK, on=g(n))
    words(D_, [("SHIFT", 23.34, 245.78, 32.77, 248.40)], dx, on=g("shift"))
    P.print("printed_frame", mv((22.34, 245.34, 33.76, 248.84), dx), D_, line_mm=0.36, corner_r=0.5, color=WHT, on=g("shift"))
    for n, t, b, col in (
        ("mode_hot_cue", "HOT CUE", (74.84, 288.62, 89.28, 291.17), "#ffffff"),
        ("mode_beat_loop", "BEAT LOOP", (104.88, 288.62, 123.46, 291.17), "#ffb574"),
        ("mode_slip_loop", "SLIP LOOP", (137.52, 288.62, 154.62, 291.17), "#6dabff"),
        ("mode_beat_jump", "BEAT JUMP", (168.82, 288.65, 187.32, 291.14), "#ff7f76"),
    ):
        words(D_, [(t, *b)], dx, col, on=g(n), glow=True)
    words(D_, [("CUE", 30.44, 301.53, 38.68, 304.71)], dx, "#ff9d1e", on=g("cue"), glow=True)
    sign(
        K,
        ["F1507", "F1506", "F1509", "F1508"],
        "play triangle, slash, two pause bars",
        dx,
        "#b4f000",
        on=g("play_pause"),
        glow=True,
    )
words(D_, [("PHONES", 27.80, 370.14, 41.31, 372.64)], note="left deck only: the headphone sockets are in the front wall below it")
sign(K, ["F644"], "line that turns to the front edge and grows wide there: it points at the headphone sockets")

# mixer
X_ = "M27"
for x, a, b in ((257.21, 75.03, 370.40), (304.97, 75.07, 350.27), (423.17, 75.07, 350.27), (471.03, 75.03, 370.40)):
    bar(X_, (x - 0.5, a, x + 0.5, b), color="#d8d8d8", note="upright white line, round ends")
halftone((259.08, 85.94, 303.10, 90.34), (259.64, 86.49))
halftone((342.04, 76.65, 386.06, 81.05), (342.60, 77.20))
halftone((425.09, 118.30, 469.11, 122.69), (425.64, 118.84))
halftone((306.86, 211.27, 421.28, 221.07), (307.42, 211.77), "; the COLOR knobs stand in it")
halftone((259.07, 200.68, 303.09, 262.29), (259.63, 201.23), "; it holds the four effect keys and the PARAMETER knob")
halftone((259.07, 268.17, 303.09, 272.57), (259.63, 268.72))
words(
    X_,
    [
        ("AUX", 277.50, 86.86, 284.67, 89.42),
        ("OFF", 268.94, 93.37, 274.18, 95.43),
        ("0dB", 278.49, 93.42, 283.52, 95.43),
        ("12dB", 286.73, 93.42, 293.25, 95.43),
        ("TRIM", 276.95, 111.47, 285.22, 113.95),
        ("MASTER", 357.15, 77.56, 371.08, 80.14),
        ("LEVEL", 359.25, 83.81, 368.98, 86.18),
        ("BOOTH MONITOR", 432.94, 83.97, 461.44, 86.58),
        ("BEAT FX", 439.88, 119.25, 454.32, 121.74),
        ("BEAT", 442.65, 125.69, 451.55, 128.18),
        ("AUTO", 443.84, 169.68, 453.26, 172.30),
        ("REVERB", 435.34, 181.48, 446.11, 183.44),
        ("TRANS", 448.44, 181.44, 457.63, 183.48),
        ("SPIRAL", 429.35, 186.87, 438.90, 188.91),
        ("FLANGER", 455.32, 186.87, 467.95, 188.91),
        ("ECHO", 428.46, 192.11, 435.89, 194.15),
        ("PITCH", 458.33, 192.07, 466.06, 194.12),
        ("DELAY", 427.26, 198.16, 435.92, 200.11),
        ("ROLL", 458.33, 198.09, 465.23, 200.13),
        ("AUX", 438.82, 211.63, 444.51, 213.66),
        ("1", 449.71, 211.75, 450.52, 213.66),
        ("MIC", 433.96, 215.63, 438.90, 217.71),
        ("2", 455.32, 215.70, 456.63, 217.65),
        ("A", 433.99, 220.92, 435.89, 222.91),
        ("B", 434.29, 226.92, 435.92, 228.91),
        ("MASTER", 458.32, 220.83, 468.95, 222.92),
        ("CROSS", 424.82, 222.39, 431.99, 224.45),
        ("FADER", 425.12, 225.45, 432.00, 227.44),
        ("TIME", 443.09, 242.95, 451.12, 245.39),
        ("LEVEL/DEPTH", 435.48, 275.03, 459.27, 277.59),
        ("MIN", 436.25, 299.79, 441.01, 301.75),
        ("MAX", 453.09, 299.79, 459.02, 301.75),
        ("ON/OFF", 440.24, 306.09, 453.96, 308.70),
        ("SOUND COLOR FX", 346.70, 214.64, 381.49, 217.58),
        ("PARAMETER", 270.69, 233.97, 291.85, 236.46),
        ("MIN", 269.93, 257.76, 274.69, 259.80),
        ("MAX", 287.55, 257.76, 293.48, 259.80),
        ("HEADPHONES", 269.37, 269.08, 292.79, 271.66),
        ("MIXING", 275.19, 275.51, 286.94, 278.06),
        ("CUE", 269.29, 299.74, 274.76, 301.79),
        ("MASTER", 287.26, 299.74, 298.28, 301.79),
        ("LEVEL", 276.28, 307.99, 286.29, 310.43),
        ("MASTER", 355.83, 255.41, 372.36, 258.47),
        ("CROSS FADER CURVE", 346.50, 280.40, 381.71, 282.89),
        ("THRU", 352.95, 303.34, 360.23, 305.33),
        ("DJ SYSTEM", 433.10, 353.96, 461.11, 357.78),
    ],
)
bar(X_, (440.94, 170.48, 443.1, 171.0), note="dash: hold the key")
bar(X_, (445.40, 134.18, 448.80, 134.58), note="line between the two BEAT keys")
for x0, y0, s_ in (
    (270.67, 135.32, 1),
    (318.62, 107.21, 1),
    (388.62, 107.21, 1),
    (352.61, 107.23, 0),
    (436.69, 107.82, 0),
    (268.85, 332.25, 0),
):
    words(X_, [("\u2212\u221e", x0, y0, x0 + 5.47, y0 + 2.0)])
words(
    X_,
    [
        ("+9", 286.63, 135.30, 290.50, 137.34),
        ("+9", 334.41, 107.26, 338.07, 109.20),
        ("+9", 404.40, 107.26, 408.06, 109.20),
        ("0", 370.29, 107.21, 371.62, 109.20),
        ("0", 452.90, 107.72, 454.35, 109.91),
        ("0", 287.43, 332.28, 288.76, 334.28),
    ],
)
for n, dx in ((1, 0.0), (2, XR)):
    words(
        X_,
        [
            (f"DECK{n}", 313.45, 69.82, 321.71, 71.87),
            ("LINE", 326.23, 69.87, 331.95, 71.82),
            ("PHONO", 336.41, 69.83, 346.01, 71.87),
        ],
        dx if n == 1 else 69.94,
    )
    words(
        X_,
        [
            ("TRIM", 325.10, 85.68, 333.04, 88.06),
            ("HI", 327.55, 111.03, 330.45, 113.47),
            ("MID", 326.16, 139.54, 332.24, 141.98),
            ("LOW", 325.56, 167.98, 333.06, 170.54),
            ("COLOR", 323.10, 200.26, 335.07, 202.86),
            ("LOW", 315.50, 227.68, 321.50, 229.72),
            ("HI", 337.77, 227.72, 340.09, 229.67),
        ],
        dx,
    )
    ring(X_, 329.09 + dx, 97.98, 8.53, 0.72, None, (6.13, 9.28, 0.5))
    for y, yw in ((125.48, 135.61), (153.98, 164.12), (182.48, 192.62)):
        ring(X_, 329.09 + dx, y, mid=(7.4, 10.51, 0.5))
        words(X_, [("\u221226/\u2212\u221e", 317.26, yw, 329.57, yw + 2.08), ("+6", 334.48, yw + 0.05, 338.30, yw + 2.08)], dx)
    P.print(
        "printed_arc",
        mv((317.15, 204.26, 341.03, 228.14), dx),
        X_,
        centre=[f2(329.09 + dx), 216.2],
        r_outer=11.93,
        arcs=[dict(a0=-150.1, a1=-2.5, w0=0.8, w1=0.8), dict(a0=2.5, a1=150.1, w0=0.8, w1=0.8)],
        color=WHT,
        note="ring round the COLOR knob, open at the front and for 5 degrees at the rear",
    )
    for i in range(11):
        bar(
            X_,
            (
                316.03 if i in (0, 10) else 316.13,
                270.09 + 4.401 * i - (0.25 if i in (0, 10) else 0.15),
                342.02 if i in (0, 10) else 341.92,
                270.09 + 4.401 * i + (0.25 if i in (0, 10) else 0.15),
            ),
            dx,
            note="scale of the fader; the slot runs through it",
        )
words(X_, [("1", 326.33, 251.89, 329.98, 260.50), ("2", 396.15, 252.55, 402.04, 261.33)], note="large channel number")
for x, w_ in ((309.72, 1), (412.98, -1)):
    words(
        X_,
        [
            ("EQ/", x if w_ == 1 else 412.97, 150.63, f2((x if w_ == 1 else 412.97) + 5.96), 153.35),
            ("ISO", x + 0.05 if w_ == 1 else 413.08, 154.32, f2((x + 0.05 if w_ == 1 else 413.08) + 5.5), 156.94),
        ],
    )
for sx, x in ((1, 312.34), (-1, 415.85)):
    line(X_, [[x + 3.52 * sx, 125.41], [x, 125.41], [x, 149.19]], 0.3, note="bracket HI, EQ/ISO, LOW; round corner 0.45 mm")
    line(X_, [[x, 158.64], [x, 182.41], [x + 3.52 * sx, 182.41]], 0.3, note="bracket HI, EQ/ISO, LOW; round corner 0.45 mm")
for i, t in enumerate(range(10, -1, -1)):
    y = 268.96 + 4.4 * i
    w_ = 3.14 if t == 10 else 0.93 if t == 1 else 1.55
    words(
        X_,
        [
            (str(t), 312.52 - w_ / 2 if t != 10 else 310.74, y, 312.52 + w_ / 2 if t != 10 else 313.88, y + 2.25),
            (str(t), 415.46 - w_ / 2 if t != 10 else 413.69, y, 415.46 + w_ / 2 if t != 10 else 416.83, y + 2.25),
        ],
    )
ring(X_, 281.09, 125.48, 9.5, 0.8, None, (6.78, 10.3, 0.57))
ring(X_, 447.10, 97.98, 9.5, 0.8, None, (6.78, 10.3, 0.57))
ring(X_, 281.09, 248.4, 9.8, 1.0, (5.1, 10.45, 0.5))
ring(X_, 281.09, 289.58, mid=(7.39, 10.5, 0.5))
ring(X_, 447.10, 289.58, mid=(7.39, 10.5, 0.5))
ring(X_, 281.09, 322.0)
ring(X_, 364.09, 97.98, angles=range(-120, 31, 30), note="from 59 to 121 degrees an arc takes the place of the dots")
P.print(
    "printed_arc",
    [353.99, 87.88, 374.19, 108.08],
    X_,
    centre=[364.09, 97.98],
    r_outer=10.1,
    arcs=[dict(a0=58.6, a1=121.5, w0=0.8, w1=0.8)],
    color=WHT,
    note="loud end of the MASTER scale",
)
P.print(
    "printed_ticks",
    [353.29, 87.18, 374.89, 108.78],
    X_,
    centre=[364.09, 97.98],
    r0=10.1,
    r1=10.8,
    marks=[[60, 0.5], [90, 0.5], [120, 0.5]],
    color=WHT,
    note="three short teeth on the outside of the arc",
)
P.print(
    "printed_ticks",
    [435.4, 184.5, 458.8, 207.9],
    X_,
    centre=[447.10, 196.2],
    r0=7.2,
    r1=10.55,
    marks=[[a, 0.31] for a in (-105, -75, -45, 45, 75, 105)],
    color=WHT,
    note="marks of the effect selector",
)
P.print(
    "printed_ticks",
    [435.4, 184.5, 458.8, 207.9],
    X_,
    centre=[447.10, 196.2],
    r0=7.28,
    r1=11.67,
    marks=[[-15, 0.31], [15, 0.31]],
    color=WHT,
    note="the two marks at the rear are longer",
)
P.print(
    "printed_ticks",
    [436.5, 214.4, 457.7, 235.6],
    X_,
    centre=[447.10, 225.0],
    r0=7.2,
    r1=10.6,
    marks=[[a, 0.31] for a in range(-105, 76, 30)],
    color=WHT,
    note="marks of the channel selector",
)


def bracket(src, x0, x1, y0, y1, p, dia, y, dx=0.0, **k):
    """two thin angles and three dots between them, over or under a slide switch"""
    line(src, [[x0, y0], [x0, y1], [p[0] - 0.9 - dia / 2, y1]], 0.3, dx, note="angle of the switch scale", **k)
    line(src, [[x1, y0], [x1, y1], [p[-1] + 0.9 + dia / 2, y1]], 0.3, dx, note="angle of the switch scale", **k)
    dots(src, [[v, y] for v in p], dia, dx, **k)


bracket(X_, 321.53, 336.58, 72.48, 73.42, (326.05, 329.05, 332.05), 1.2, 73.42)
bracket(X_, 321.53, 336.58, 72.48, 73.42, (326.05, 329.05, 332.05), 1.2, 73.42, 70.05)
bracket(X_, 273.49, 288.29, 95.98, 96.91, (277.95, 280.90, 283.85), 1.18, 96.91)
bracket(X_, 356.59, 371.64, 302.34, 301.4, (361.11, 364.11, 367.11), 1.2, 301.4)
sign(X, ["F3469"], "crossed curves: slow cut")
sign(X, ["F3468"], "two slopes under a bar: sharp cut")
sign(X, ["F3537"], "angle bracket to the left")
words(X_, [("A", 323.30, 352.83, 327.09, 356.80), ("B", 401.58, 352.83, 404.84, 356.80)])
sign(X, ["F3534"], "angle bracket to the right")
for i in range(11):
    for a in (342.63, 355.73):
        w_ = 0.55 if i in (0, 5, 10) else 0.36
        x = 342.045 + 4.4 * i
        bar(X_, (x - w_ / 2, a, x + w_ / 2, a + 11.1), note="scale of the crossfader")
P.brand([336.57, 326.29, 391.58, 333.83], X_, "maker logo in white, 55 mm wide")
P.brand(
    [433.10, 359.48, 461.11, 364.32], X_, "product name in white letters 4.8 mm high: write the neutral name of your model here"
)
# level window: figures under the clear face
lw = dict(color="#ffffff", on="level_window", level=0.1)
words(
    X_,
    [
        ("CH1", 348.39, 113.25, 353.35, 115.36),
        ("MASTER", 358.79, 113.16, 369.53, 115.15),
        ("CH2", 374.56, 113.00, 379.99, 115.11),
        ("dB", 355.41, 200.08, 358.72, 202.02),
        ("dB", 369.65, 200.08, 372.96, 202.02),
    ],
    **lw,
)
words(X_, [("CLIP", 361.04, 117.41, 366.65, 119.35)], **dict(lw, color="#ee3a3a"))
for i, (t, a, b, c_, d_) in enumerate(
    (
        ("12", 356.33, 358.97, 370.29, 372.93),
        ("9", 357.02, 358.28, 370.98, 372.24),
        ("6", 357.02, 358.28, 370.98, 372.24),
        ("3", 357.01, 358.29, 370.97, 372.25),
        ("0", 357.02, 358.27, 370.98, 372.23),
        ("\u22123", 355.66, 358.29, 369.62, 372.25),
        ("\u22126", 355.66, 358.28, 369.62, 372.24),
        ("\u22129", 355.66, 358.28, 369.62, 372.24),
        ("\u221212", 355.33, 358.97, 369.29, 372.93),
        ("\u221215", 355.08, 358.86, 369.32, 373.10),
        ("\u221218", 355.32, 358.97, 369.28, 372.93),
        ("\u221224", 355.10, 358.87, 369.34, 373.12),
    )
):
    y = 123.37 + 6.51 * i
    words(X_, [(t, a, y, b, y + 1.87), (t, c_, y, d_, y + 1.87)], **lw)
# letters on the mixer keys
for i, x in (("cue_1", 329.09), ("cue_master", 364.09), ("cue_2", 399.09)):
    words(X_, [("CUE", x - 3.51, 239.58, x + 3.51, 242.20)], 0.0, "#1d130a", on=i, note="dark letters on the lit key")
for i, rows in (
    ("fx_dub_echo", [("DUB", 270.03, 205.79, 275.15, 207.68), ("ECHO", 269.21, 208.25, 276.04, 210.18)]),
    ("fx_sweep", [("SWEEP", 285.49, 207.02, 293.73, 208.95)]),
    ("fx_noise", [("NOISE", 268.89, 223.63, 276.28, 225.56)]),
    ("fx_filter", [("FILTER", 285.45, 223.68, 293.70, 225.52)]),
):
    words(X_, rows, 0.0, "#ffffff", on=i, glow=True)
words(X_, [("TAP", 443.89, 157.68, 450.71, 160.09)], 0.0, "#f4ff50", on="tap", glow=True)
sign(X, ["F3837"], "triangle to the left", on="beat_prev")
sign(X, ["F3838"], "triangle to the right", on="beat_next")

# the two gloss strips: everything is printed on the back of the clear sheet, 1.5 mm below its face
S_, U_, dn = "M27m", "M12u", dict(level=-1.5)
P.print(
    "printed_icon",
    [104.47, 5.65, 108.06, 9.65],
    "FLAT",
    icon="power sign: ring open at the rear with an upright bar in the gap",
    color=WHT,
    **dn,
)
line("FLAT", [[109.6, 7.95], [114.6, 7.95]], 0.4, **dn)
bar(
    "FLAT",
    (114.5, 4.2, 115.5, 8.15),
    note="the line grows to 1 mm and runs to the rear edge: the power switch is behind it",
    **dn,
)
bar(S_, (39.46, 15.08, 114.73, 15.38), note="line, round ends", **dn)
bar(S_, (125.05, 15.08, 200.32, 15.38), note="line, round ends", **dn)
words(
    S_,
    [
        ("MIC", 116.93, 13.98, 122.85, 16.48),
        ("OFF", 40.07, 24.65, 45.09, 26.64),
        ("ON", 50.73, 24.64, 54.39, 26.64),
        ("TALK", 56.94, 21.94, 63.81, 23.84),
        ("OVER", 56.90, 24.61, 63.95, 26.60),
        ("EQ", 112.91, 21.79, 117.16, 24.44),
        ("LEVEL", 170.15, 21.79, 179.92, 24.17),
        ("LOW", 97.31, 24.39, 103.89, 26.63),
        ("HI", 128.74, 24.44, 131.29, 26.58),
        ("MIC 1", 156.41, 24.38, 163.73, 26.63),
        ("MIC 2", 186.14, 24.39, 193.97, 26.63),
        ("\u221212", 89.61, 47.95, 94.49, 49.85),
        ("+12", 104.28, 47.95, 108.61, 49.85),
        ("\u221212", 119.59, 47.95, 124.48, 49.85),
        ("+12", 134.26, 47.95, 138.60, 49.85),
        ("\u2212\u221e", 149.65, 47.92, 155.10, 49.91),
        ("0", 165.86, 47.82, 167.31, 50.00),
        ("\u2212\u221e", 179.65, 47.92, 185.10, 49.91),
        ("0", 195.87, 47.82, 197.32, 50.00),
    ],
    **dn,
)
bracket(S_, 42.64, 66.38, 27.83, 28.77, (49.57, 52.57, 55.57), 1.2, 28.77, **dn)
for x in (100.067, 130.07):
    ring(S_, x, 38.07, 9.5, 0.8, (6.98, 10.49, 0.57), (6.9, 10.43, 0.57), **dn)
for x in (160.073, 190.075):
    ring(S_, x, 38.07, 9.5, 0.8, None, (6.8, 10.31, 0.57), **dn)
bar(S_, (111.24, 37.87, 118.83, 38.27), note="line between two knobs", **dn)
bar(S_, (171.27, 37.87, 178.87, 38.27), note="line between two knobs", **dn)
for dx, n, f_ in ((0.0, 1, "F7"), (43.39, 2, "F14")):
    sign(U, [f_], "USB trident", **dn)
    words(U_, [(f"USB {n}", 617.65, 8.49, 627.67 + (0.68 if n == 2 else 0), 11.38)], dx, **dn)
    words(U_, [("5 V", 612.87, 12.82, 616.91, 14.87), ("1 A", 621.42, 12.82, 625.37, 14.83)], 43.52 if n == 2 else 0.0, **dn)
    P.print(
        "printed_icon",
        mv((617.55, 13.23, 620.63, 14.63), 43.52 if n == 2 else 0.0),
        U_,
        icon="direct current sign: a line over three dashes",
        outlines=[
            [[f2(a + (43.52 if n == 2 else 0.0)), b] for a, b in q]
            for q in (
                [[617.55, 13.23], [620.63, 13.23], [620.63, 13.6], [617.55, 13.6]],
                *[[[v, 14.13], [v + 0.83, 14.13], [v + 0.83, 14.63], [v, 14.63]] for v in (617.55, 618.68, 619.81)],
            )
        ],
        color=WHT,
        **dn,
    )
    bar(U_, (608.51, 46.79, 611.52, 47.59), 43.49 if n == 2 else 0.0, note="dash: hold the key", **dn)
    words(U_, [("USB STOP", 613.28, 45.94, 629.76, 48.44)], 43.49 if n == 2 else 0.0, **dn)
words(U_, [("MASTER REC", 689.55, 17.44, 710.71, 19.93), ("TRACK MARK", 689.14, 45.94, 711.11, 48.44)], **dn)
tag(U_, "WAKE UP", (693.18, 32.22, 707.08, 35.57), 0.9, (694.06, 32.97, 706.24, 34.97), **dn)
bar(U_, (676.26, 25.85, 692.34, 26.25), note="line from the slots to the key", **dn)
bar(U_, (699.93, 36.87, 700.33, 44.69), note="line between the two keys", **dn)
P.brand([537.3, 28.3, 577.5, 35.4], "FLAT", "software partner logo in white and red", **dn)
words("FLAT", [("MP3/AAC/WAV/AIFF", 540.4, 38.75, 574.8, 41.85)], italic=True, note="slanted letters", **dn)

# the sloping face: x and y were read from straight above; the kit gets the place on the face itself, worked out for the height of the print
SP = P.planes["screen"]


def lay(b, h):
    return [f2(v) for v in (*SP.uv(b[0], b[1], h), *SP.uv(b[2], b[3], h))]


def swords(rows, h=-1.5, color=WHT, **k):
    for t, *b in rows:
        P.text(t, None, "Q8", on="screen", uv=lay(b, h), level=h, color=color, **k)


def sprint(kind, b, h=-1.5, color=WHT, src="Q8", **k):
    P.print(kind, None, src, on="screen", uv=lay(b, h), level=h, color=color, **k)


swords(
    [
        ("UTILITY", 413.10, -50.27, 425.89, -47.76),
        ("TAG TRACK", 476.90, -39.30, 492.64, -37.25),
        ("/ REMOVE", 476.92, -36.88, 490.58, -34.83),
        ("BACK", 464.76, -36.87, 472.40, -34.83),
        ("TRACK FILTER", 460.62, 33.76, 474.91, 35.80),
        ("EDIT", 465.24, 36.26, 470.80, 38.20),
        ("SHORT", 478.47, 33.77, 487.94, 35.81),
        ("CUT", 480.40, 36.20, 486.00, 38.24),
        ("TIME", 238.96, 36.47, 245.58, 38.43),
        ("MODE", 238.29, 39.20, 246.46, 41.24),
        ("AUTO", 258.28, 36.44, 265.93, 38.48),
        ("CUE", 259.15, 39.19, 264.81, 41.23),
        ("QUANTIZE", 245.12, 47.93, 259.04, 50.11),
        ("LOAD", 471.99, 42.35, 479.72, 44.53),
    ]
)
sprint("printed_box", (409.10, -49.41, 412.10, -48.64), note="dash: hold the key")
sprint("printed_box", (461.80, 36.88, 464.38, 37.60), note="dash: hold the key")
sprint("printed_box", (260.38, 34.00, 263.38, 34.78), note="dash: hold the key")
sprint("printed_box", (241.86, 34.01, 242.66, 34.79), note="small square: press shortly")
sprint("printed_box", (457.97, 34.42, 458.71, 35.14), note="small square: press shortly")
sprint("printed_icon", (466.61, -40.22, 470.93, -37.51), icon="arrow that turns back to the left")
KT = 1.5
for t, b, col in (
    ("BROWSE", (303.31, -43.26, 318.07, -40.72), "#c8e63c"),
    ("TAG LIST", (338.90, -43.26, 353.68, -40.72), "#c8e63c"),
    ("INFO", (378.02, -43.26, 385.77, -40.72), "#c8e63c"),
    ("MENU", (412.62, -43.21, 422.37, -40.72), "#c8e63c"),
    ("MIDI", (248.90, -13.96, 255.66, -11.60), "#ffae5a"),
    ("USB 1", (247.98, 1.51, 256.58, 3.98), "#c8e63c"),
    ("USB 2", (247.55, 17.04, 257.01, 19.50), "#c8e63c"),
    ("1", (463.58, 50.02, 464.78, 52.70), "#ffffff"),
    ("2", (486.45, 49.97, 488.35, 52.70), "#ffffff"),
):
    swords([(t, *b)], KT, col, glow=True, note="lit letters on the black top of the key")
P.brand(
    None, "Q8", "software partner logo on the white lit key", on="screen", uv=lay((243.71, -30.00, 260.85, -27.48), KT), level=KT
)

# ---- spare parts with pictures ----------------------------------------------------------------------------------------------------------
BC = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
IP = "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/pioneer-xdj-rx2-spare-parts-xdjrx2/"
P.spare(
    "key_transport",
    "DAC3018",
    BC + "371593/114011/play-cue-button-cluster-pioneer-7__63259.1556868518.jpg",
    IP,
    "CUE and PLAY/PAUSE as one piece: two spun metal caps with a bevelled rim on a clear plastic frame, letters cut through the metal",
)
P.spare(
    "knob_small",
    "DAA1284",
    BC + "371143/113888/rotary-knob-l-black-5__64765.1556868472.jpg",
    IP,
    "the black knob from the front: the white line runs from the middle of the top over the edge and down the whole side to the flange",
)
P.spare(
    "stud",
    "VEB1349",
    BC + "374247/114748/foot-rubber-11__68547.1556868808.jpg",
    IP,
    "rubber piece of the parts list; it is square there, while the rear drawing shows a small turned dome",
)

# ---- proof: solved cameras ---------------------------------------------------------------------------------------------------------
for src, f, note in (
    ("HERO", "hero", None),
    ("FRONT", "front", None),
    ("HEROW", "herow", "white twin of the first one: shows the edges that are black on black there"),
    ("FRONTW", "frontw", "white twin"),
    ("REAR", "rear", "a view from 3.8 m straight behind: use it for x and z, not for depths"),
    ("LEFT", "left", "only 1200 px wide: use it to see shapes, not to measure"),
):
    P.camera_file(src, f"work/cams/{f}.json", note=note)

P.gaps = [
    "No bottom picture (the unit from below) was found, neither from the maker nor in 17 photos of a used unit: the front end and the underside of the lower box, its vents and screws are not known; its depth is an estimate.",
    "No straight picture of the left or the right end was found. Both ends are seen at an angle: left end on LEFT and on two photos of a used unit, right end on HERO.",
    "No picture of the inside with the case open was found. The exploded view of the service sheet names every piece; single boards are shown by a parts shop.",
    'The screen housing with its keys stands out 65.8 mm behind the rear edge of the top: the message "reaches outside the top face" is true for these pieces.',
    "How deep the keys, bowls and collars go down under the panel can not be seen; these numbers are estimates.",
    "Lights: the pictures of the maker show them brighter and more orange than two photos of a used unit that is switched on; there the TAP key is green and the LOOP keys are yellow-orange.",
    "www.audiolights.gr sells spare parts but turns the download tool away; www.thomann.de answered with a bot check. Both were left alone.",
]
P.brief = dict(
    summary="All-in-one DJ system 728 mm wide: a flat case with leaning walls on four large metal-look feet, two brushed black deck plates and a mixer plate, two gloss black strips at the rear, and in the middle a raised gloss screen housing that leans 13.9 degrees toward the player and stands out 66 mm behind the case.",
    start_from="The deck pieces (jog wheel with 20 finger hollows and 60 raised dots, bowls, round keys, metal transport keys, pads) are the same family as on the XDJ-RX and the DDJ-RX. Knobs and mixer keys are those of the DJM-900NXS2 family.",
    new_shapes=[
        "Screen housing: gloss shell with two thin side plates, a satin cover with two facets under it, a sloping gloss face.",
        "Jog wheel: leaning side with 20 round hollows and 20 rows of three raised dots; a lit display 3 mm deep under its window.",
        "Bowls and wells flush with the plate round nearly every key.",
        "Foot: brushed sleeve between two black rubber or plastic cones.",
        "Four keys that share one ring round the rotary selector.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE: transport. BEAT SYNC, MASTER: tempo and beat lock; hold SYNC for instant doubles.",
    "Jog wheel: scratch on the plate when VINYL is lit, bend on the side; its display shows the play position.",
    "TEMPO slider, TEMPO range, MASTER TEMPO: speed and key lock. VINYL SPEED ADJUST: how fast the record starts and stops.",
    "LOOP IN, OUT, RELOOP/EXIT, CUE/LOOP CALL, DELETE, MEMORY: loops and stored cue points.",
    "SLIP, DIRECTION REV: play on silently; play backwards.",
    "HOT CUE, BEAT LOOP, SLIP LOOP, BEAT JUMP choose what the eight pads do; SHIFT with a pad deletes.",
    "Mixer: input switch, TRIM, HI, MID, LOW, COLOR, CUE and a fader for each channel, crossfader with three curves.",
    "SOUND COLOR FX: DUB ECHO, SWEEP, NOISE, FILTER with PARAMETER. BEAT FX: effect, channel, TIME, LEVEL/DEPTH, ON/OFF, BEAT keys and TAP.",
    "Screen with BROWSE, TAG LIST, INFO, MENU, source keys, rotary selector (turn and push), BACK, TAG TRACK, TRACK FILTER, SHORT CUT, LOAD 1 and 2.",
    "Two USB slots for sticks, MASTER REC records the mix to the second one.",
    "Front: headphones 6.35 mm and 3.5 mm. Rear: two microphones, two LINE, two PHONO, AUX in; MASTER 1 and 2, BOOTH out; USB to a computer.",
]

# ---- write -------------------------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")) else 1
    )
