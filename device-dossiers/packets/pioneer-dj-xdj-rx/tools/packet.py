"""XDJ-RX packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "pioneer-dj-xdj-rx"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, Q = "manual/XDJ-RX_DRI1257_manual.pdf", "manual/XDJ-RX_DRH1292A_quickstart_manual.pdf"
P.source("M9", M, page=9, title="Operating instructions p.9: whole top view", tag="drw", tol=0.1)
P.source("M6", M, page=6, title="Operating instructions p.6: sockets on the rear and the front")
P.source("M10", M, page=10, title="Operating instructions p.10: deck section, names of the controls")
P.source("M17", M, page=17, title="Operating instructions p.17: browse section, names of the controls")
P.source("M18", M, page=18, title="Operating instructions p.18: main unit display")
P.source("M19", M, page=19, title="Operating instructions p.19: jog dial display")
P.source(
    "Q11", Q, page=11, title="Quick start guide p.11: rear elevation and left end of the front elevation", tag="drw", tol=0.15
)
P.source("Q18", Q, page=18, title="Quick start guide p.18: specifications")
P.source("Q20", Q, page=20, title="Quick start guide, last page: year of the print")
P.source("FLAT", "pioneerdj_xdj-rx_1.png", title="Maker render, straight-on top view, 2785 px")
P.source("HERO", "pioneerdj_xdj-rx_2.png", title="Maker render, three-quarter view from the front right, 3165 px")
P.source("REAR", "pioneerdj_xdj-rx_3.png", title="Maker render, straight rear view, 3725 px")
P.source("FRONT", "pioneerdj_xdj-rx_4.png", title="Maker render, high front view, 3300 px")
P.source("MIX", "microcms-assets_2C08AAB4-DD37-4589-83A6-B6A1E717A591.jpg", title="Maker picture: mixer section at an angle")
P.source(
    "CSCREEN",
    "microcms-assets_4A6F30BB-D26D-4472-A56F-9BF1171ACF54.jpg",
    title="Maker close-up: screen housing and upper mixer from above",
)
P.source(
    "CKEYS",
    "microcms-assets_248331B9-A8F7-4500-9E46-858016B384AC.jpg",
    title="Maker close-up: VINYL, SYNC, MASTER, TEMPO and MASTER TEMPO",
)
P.source(
    "CPADS", "microcms-assets_0E9396DD-0CDA-4320-B58D-2C0AF035B798.jpg", title="Maker close-up: mode keys, pads and jog edge"
)
P.source(
    "CUSB",
    "microcms-assets_7B56A778-8632-4D3B-B5DB-42E84C530828.jpg",
    title="Maker close-up: USB 2 lid, light bar and MASTER REC",
)
P.source("CUSBB", "microcms-assets_3C4F9F9A-0054-4F30-A8D1-411C12C15D0C.jpg", title="Maker close-up: USB type B socket")
P.source(
    "BANNER", "microcms-assets_C5B2B9BF-5B2D-44B4-BC0E-1ECBD9B6A440.jpg", title="Maker picture: unit from the front with a laptop"
)
P.source(
    "ANGLE",
    "microcms-assets_072B40E5-617F-4AFF-97FF-4645DD5D143A.jpg",
    title="Maker picture: three-quarter view with a reflection",
)
P.source("VDJ", "virtualdj_Layout.png", title="VirtualDJ hardware page: top, rear and front on one sheet")
P.source("VDECK", "virtualdj_Decks.png", title="VirtualDJ hardware page: numbered deck")
P.source("VMIX", "virtualdj_Mixer.png", title="VirtualDJ hardware page: numbered mixer")
P.source("VMIC", "virtualdj_Master_Mic.png", title="VirtualDJ hardware page: numbered rear strips")
P.source("VPAD", "virtualdj_pads_01_hotcue.png", title="VirtualDJ hardware page: pads and mode keys")
T, R, F = P.drawing("work/top.json", "M9"), P.drawing("work/rear.json", "Q11"), P.drawing("work/front.json", "Q11")


def C(V, x, y, w, h=None, tol=0.3):
    """the drawn shape whose centre and size lie nearest to these numbers (mm)"""
    h = w if h is None else h
    d, i = min(
        (abs(f["x"] - x) + abs(f["y"] - y) + abs(f["w"] - w) + abs(f["h"] - h), i) for i, f in V.F.items() if f["kind"] != "line"
    )
    if d > tol:
        raise SystemExit(f"{V.path}: no shape {w} x {h} at {x}, {y}; the nearest is {i}, {d:.2f} mm off")
    return V[i]


m9 = lambda v, how, tol=0.1: drw(v, "M9", how, tol)
q11 = lambda v, how, tol=0.15: drw(v, "Q11", how, tol)
flat = lambda v, how, tol=0.2: photo(v, "FLAT", how, tol)
rear = lambda v, how, tol=0.2: photo(v, "REAR", how, tol)
hero = lambda v, how, tol=0.3: photo(v, "HERO", how, tol)
front = lambda v, how, tol=0.3: photo(v, "FRONT", how, tol)
rnd = lambda L: [[round(float(a), 2), round(float(b), 2)] for a, b in L]
two = lambda f, w, h, how, tol=0.1: (f(w, how, tol), f(h, how, tol))

# ---- body ----------------------------------------------------------------------------------------------------------------
W = pub(728.2, "Q18", "width; the drawings are scaled to it")
D = m9(364.03, "outer outline, rear edge to front edge")
H = q11(77.6, "top rim of the case", 0.1)
SLAB = q11(37.5, "underside of the case at the ends", 0.1)
DX = round(float(T["F89"].x - T["F88"].x), 2)  # right deck = left deck moved by this: 468.0
JX, JY = 130.10, 201.09  # axis of the left jog wheel
HY1, HY0, HYR = 66.6, -40.1, -47.84  # screen housing: front edge, top rear edge, rear foot
TILT = math.degrees(math.atan(0.25))
SIN, COS = math.sin(math.radians(TILT)), math.cos(math.radians(TILT))
slope = lambda y: 77.55 + 0.25 * (HY1 - float(y))  # level of the screen face at a plan y
LEAN = (0, SIN, COS)  # where a piece on the screen face points
on_face = lambda s, up=0.0: (
    round(HY1 - COS * s + SIN * up, 2),
    round(77.55 + SIN * s + COS * up, 2),
)  # length along the slope from its front edge -> plan y, level

P.identity = dict(
    brand="Pioneer DJ",
    model="XDJ-RX",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=pub(2015, "Q20", "the manuals carry the print year 2014; on sale from early 2015", 1),
    status="discontinued",
    naming='Show as "in the style of a 2-channel all-in-one DJ system"; never as the maker\'s product.',
    colours=["black XDJ-RX (the only version found)"],
)
P.body(
    W,
    D,
    H,
    SLAB,
    corner_r=m9(5.0, "corner of the outer outline", 0.3),
    published=dict(
        width_mm=pub(728.2, "Q18"),
        depth_mm=pub(411.9, "Q18", "screen housing included"),
        height_mm=pub(104.2, "Q18", "desk to the rear edge of the screen housing"),
        weight_kg=pub(8.0, "Q18"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=q11(2.8, "underside of the lower box"),
        overall_height_mm=q11(104.2, "highest line of the elevation"),
        slab_underside_mm=SLAB,
        screen_housing=dict(
            y_rear_mm=m9(HYR, "foot of the rear wall"),
            y_front_mm=m9(HY1, "front edge of the sloping face"),
            x0_mm=m9(231.4, "left side"),
            x1_mm=m9(496.8, "right side"),
            tilt_deg=q11(TILT, "rises 26.65 mm over 106.7 mm", 0.1),
        ),
    ),
    feet=dict(count=4, dia_mm=67.0, note="four large metal-look cylinders; a small stud in the middle ends 1 mm above the desk"),
    engine=dict(
        body_color="#2b2b2c",
        face_color="#2b2b2c",
        top_color="#1c1c1d",
        legend_color="#e2e2e2",
        legend_dim_color="#a8a8a8",
        top_roughness=0.38,
        top_metalness=0.35,
        modules=[
            dict(id="deck_left", x=[3.8, 253.3], finish="brushed black metal look, hairlines along x"),
            dict(id="mixer", x=[255.8, 472.4], finish="brushed black metal look, hairlines along x"),
            dict(id="deck_right", x=[474.8, 724.3], finish="brushed black metal look, hairlines along x"),
        ],
        seams=[dict(x=254.6), dict(x=473.6), dict(y=67.6)],
    ),
)
P.materials = [
    dict(
        part="deck and mixer plates",
        material="sheet with a brushed metal look (est)",
        finish="black, fine hairlines run left to right",
        color="#1c1c1d",
        src="FLAT",
    ),
    dict(
        part="microphone strip, USB strip, screen window, rear panel of the housing",
        material="plastic (est)",
        finish="mirror gloss black",
        color="#060607",
        src="HERO",
    ),
    dict(
        part="case and screen housing",
        material="plastic (est)",
        finish="fine grained dark grey, slightly metallic",
        color="#2b2b2c",
        src="HERO",
    ),
    dict(part="socket panel", material="sheet (est)", finish="black, coarse grain", color="#121213", src="REAR"),
    dict(
        part="jog ring",
        material="plastic with a metal coat (est)",
        finish="bright silver, polished",
        color="#c9c9ca",
        src="CPADS",
    ),
    dict(part="feet", material="metal look sleeve", finish="brushed round, bright nickel", color="#b9b7b2", src="REAR"),
]
P.specs = dict(
    power="AC 110 to 240 V, 50/60 Hz, 35 W, standby 0.4 W",
    audio="24 bit / 44.1 kHz",
    weight_kg=8.0,
    screen="7-inch colour LCD with keys beside it; the manual knows no touch function",
    pads="4 for each deck, lit blue",
    master1="+6 dBu",
    master2="+2 dBu",
)
P.io = [
    dict(panel="rear", what="MASTER1 out, XLR pair", count=1),
    dict(panel="rear", what="MASTER2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS pair", count=1),
    dict(panel="rear", what="LINE/PHONO in CH1 and CH2, RCA pairs, each with a LINE / PHONO switch", count=2),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="rear", what="LINK, RJ45", count=1),
    dict(panel="rear", what="SIGNAL GND", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MIC2 in, 6.35 mm", count=1),
    dict(panel="rear", what="MIC1 in, XLR and 6.35 mm combo", count=1),
    dict(panel="rear", what="AC IN", count=1),
    dict(panel="front", what="PHONES, 6.35 mm and 3.5 mm", count=2),
    dict(panel="top", what="USB type A under a lid", count=2),
]
P.check("overall depth: rear foot of the screen housing to the front edge, both from the drawing", D + 47.84, 411.9, "Q18", 0.3)
P.check("overall height: highest line of the rear elevation", 104.2, 104.2, "Q18", 0.3)
P.check("jog ring diameter: rear elevation against the top drawing", 157.22, C(T, JX, JY, 157.2, tol=0.5).dia, "M9", 0.3)
P.check("height of the small knob in the two solved renders against the elevation", 19.08, 19.1, "Q11", 1)
P.check("height of the tempo cap in the two solved renders against the elevation", 8.55, 8.54, "Q11", 1)

# ---- helpers for the control pieces ----------------------------------------------------------------------------------------
TRAVEL = lambda: est(0.4, "tact switch under the key", 0.3)
FACE = "heights count from the top face; minus = below it, down in the opening"
RED, ORANGE, BLUE, LIME, WHITE, AMBER, DARK = "#ff3030", "#ff9a45", "#1f6dff", "#c3e01e", "#f2f2f2", "#ffa52e", "#2b2b2c"
MILK = "Switched off the plastic is milky white; the colour comes from the light under it."


def rkey(
    id,
    name,
    hole,
    dia,
    rz,
    h,
    colour,
    refs,
    light=None,
    lens=None,
    down=-3.0,
    style="round_unlit",
    dims=None,
    detail=(),
    build=(),
    extra=(),
    **kw,
):
    """round key. rz: [[radius, height], ...] of what can be seen, from the widest place up to the top"""
    o = [[0, down], [rz[0][0], down], *rz] + ([] if rz[-1][0] == 0 else [[0, float(h)]])
    dims = dict(
        opening_dia=hole, **(dims or {}), body_below_face=est(-down, "the wall goes down into the opening, its foot is hidden", 1)
    )
    prof = dict(kind="revolve", rz=rnd(o), base=FACE, c=h.c, src=h.src, tol=h.tol)
    if lens or extra:
        sol = [dict(rz=prof["rz"], **({"colour": light, "glow": 0.5} if light and not lens else {}))]
        if lens:
            sol.append(dict(cyl=[plain(lens), 0.45], at=[0, 0, round(float(h) - 0.43, 2)], colour=light, glow=1.0))
            dims["led_window_dia"] = lens
        prof = dict(kind="solids", solids=sol + list(extra), base=FACE, c=h.c, src=h.src, tol=h.tol)
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dims,
        profile=prof,
        look=dict(type="button", style=style, hole_dia=plain(hole), **({"light": light} if light else {})),
        colour=colour,
        material=kw.pop("material", "plastic"),
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
        refs=refs,
        detail=list(detail),
        light=dict(colour=light, where=kw.pop("where", "the whole key glows")) if light else None,
        build=["Revolve the profile.", *build],
        **kw,
    )


def fkey(
    id,
    name,
    opening,
    foot,
    shoulder,
    top,
    prnt,
    h,
    colour,
    refs,
    light=None,
    src="M9",
    sh=0.9,
    down=-3.0,
    style=None,
    kind="button",
    type="button",
    detail=(),
    build=(),
    solids=(),
    r=None,
    glow=0.6,
    **kw,
):
    """rectangular key with leaning sides. opening (w, d, r), foot, shoulder, top, prnt = the printed field on the top: (w, d) of the nested outlines"""
    q = lambda v, how, tol=0.1: drw(v, src, how, tol)
    (ow, od, hr), (w, d), (sw, sd), (tw, td) = opening, foot, shoulder, top
    r = max(0.4, hr - 0.3) if r is None else r
    sol = [
        dict(
            inset=[[0, down], [0, 0], [round((w - sw) / 2, 2), sh], [round((w - tw) / 2, 2), round(float(h), 2)]],
            w=w,
            d=d,
            r=round(r, 2),
            **({"colour": light, "glow": glow} if light else {}),
        )
    ]
    dims = dict(
        opening_w=q(ow, "outline of the opening"),
        opening_d=q(od, "outline of the opening"),
        opening_corner_r=q(hr, "corner of the opening", 0.2),
        shoulder_w=q(sw, "second outline of the key"),
        shoulder_d=q(sd, "second outline of the key"),
        shoulder_h=est(sh, "the elevation shows this step only on the pads and the search keys", 0.3),
        top_w=q(tw, "flat top"),
        top_d=q(td, "flat top"),
    )
    if prnt:
        sol.append(dict(box=[prnt[0], prnt[1], 0.1], r=0.3, at=[0, 0, round(float(h) - 0.07, 2)], colour="#070708"))
        dims.update(print_w=q(prnt[0], "black printed field"), print_d=q(prnt[1], "black printed field"))
    dims["body_below_face"] = est(-down, "the wall goes down into the opening, its foot is hidden", 1)
    style = style or ("framed" if prnt and light else "plain_text")
    P.part(
        id,
        name,
        kind,
        dict(w=q(w, "outer outline of the key"), d=q(d, "outer outline of the key"), h=h),
        dims={**dims, **kw.pop("dims", {})},
        profile=dict(kind="solids", solids=sol + list(solids), base=FACE, c=h.c, src=h.src, tol=h.tol),
        look=dict(type=type, style=style, corner_r=round(r, 2), **({"light": light} if light else {})),
        colour=colour,
        material=kw.pop("material", "translucent plastic with a printed top" if light else "hard plastic"),
        motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
        refs=refs,
        light=(
            dict(colour=light, where=kw.pop("where", "the leaning sides and the letters; the black print stays dark"))
            if light
            else None
        ),
        detail=[*detail, *([MILK] if light else [])],
        build=[
            "Rounded box with leaning sides, a narrow second bevel and a flat top.",
            *(["Black printed field on the top, the letters are left open and glow."] if prnt and light else []),
            *build,
        ],
        **kw,
    )


def bowl(id, name, outer, steps, hole, depth, refs, **kw):
    """ring let into the panel round a key: flat rim flush with the panel, a hollow slope down to a small floor"""
    o, i = float(outer) / 2, float(hole) / 2
    s = [float(v) / 2 for v in steps]
    h = depth + est(1.2, "thickness under the floor, hidden", 0.8)
    top, dep = round(float(h), 2), float(depth)
    rz = [
        [o, 0],
        [o, top],
        [s[0], top],
        *[[a, top - dep * f] for a, f in zip(s[1:], (0.75, 1.0) if len(s) > 2 else (0.9,))],
        [i, top - dep],
        [i, 0],
        [o, 0],
    ]
    P.part(
        id,
        name,
        "ring",
        dict(dia=outer, h=h),
        dims=dict(opening_dia=outer, hole_dia=hole, bowl_depth=depth, **{f"step_{n + 1}_dia": v for n, v in enumerate(steps)}),
        profile=dict(
            kind="revolve",
            rz=rnd(rz),
            base="its own underside; the rim is flush with the panel",
            c=outer.c,
            src=outer.src,
            tol=0.1,
        ),
        look=dict(type="ring"),
        material="plastic",
        colour="#1d1d1e",
        finish="satin black, the hollow side shines a little",
        refs=refs,
        build=["Ring flush with the panel; its inner side curves down to the floor round the key."],
        **kw,
    )


def well(id, name, w, d, r, rim, mid, floor, depth, holes, refs, kind="panel", **kw):
    """rounded bowl let into the panel: flush rim, sloping sides, a floor with the openings in it. holes: solids to cut"""
    h = depth + est(1.2, "thickness under the floor, hidden", 0.8)
    top, dep = round(float(h), 2), float(depth)
    ins = lambda q: round((float(w) - float(q[0])) / 2, 2)
    sol = [
        dict(inset=[[0, 0], [0, top]], w=plain(w), d=plain(d), r=plain(r)),
        dict(
            inset=[[ins(floor), round(top - dep, 2)], [ins(mid), round(top - dep * 0.55, 2)], [ins(rim), round(top + 0.02, 2)]],
            w=plain(w),
            d=plain(d),
            r=plain(r),
            cut=True,
        ),
    ] + [dict(q, cut=True) for q in holes]
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h, corner_r=r),
        dims=dict(
            opening_w=w,
            opening_d=d,
            opening_corner_r=r,
            rim_inner_w=rim[0],
            rim_inner_d=rim[1],
            slope_w=mid[0],
            slope_d=mid[1],
            floor_w=floor[0],
            floor_d=floor[1],
            bowl_depth=depth,
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="solids", solids=sol, base="its own underside; the rim is flush with the panel", c=w.c, src=w.src, tol=0.15
        ),
        look=dict(type="panel"),
        material="plastic",
        colour="#232324",
        finish="satin dark grey, black outer line",
        refs=refs,
        build=[
            "Rounded plate flush with the panel.",
            "Sloping sides lead down to the floor.",
            "Cut the openings of the keys into the floor.",
        ],
        **kw,
    )


rect_hole = lambda w, d, r, x=0, y=0: dict(box=[w, d, 30], at=[x, y, -5], r=r)
round_hole = lambda dia, x, y=0: dict(cyl=[dia, 30], at=[x, y, -5])
TOPV = lambda what="plan": ("M9", what)
BEHIND = lambda what="side view from behind": ("Q11", what)
BD = lambda why="as deep as the REV bowl; the depth of a round bowl can not be read", tol=0.5: est(1.1, why, tol)

# ---- deck: round keys --------------------------------------------------------------------------------------------------------
K = lambda x, y, w, h=None, tol=0.3: C(T, x, y, w, h, tol)
rkey(
    "key_loop",
    "LOOP IN / OUT key",
    K(28.10, 91.9, 13.5).dia,
    K(28.10, 91.9, 13.5).dia,
    [[6.75, 0], [6.27, 0.4], [6.27, 0.72], [5.88, 1.2], [4.2, 1.55], [2.2, 1.8], [0, 1.9]],
    q11(1.9, "highest point of the dome"),
    "orange, lit",
    [
        TOPV("three plan circles"),
        BEHIND("foot, step and dome"),
        ("HERO", "both keys glow in their black bowls"),
        ("FLAT", "from above"),
        ("VDECK", "numbers 1 and 2"),
    ],
    ORANGE,
    style="round_lit",
    dims=dict(step_dia=K(28.10, 91.9, 12.52).dia, crown_dia=K(28.10, 91.9, 11.75).dia),
    material="translucent plastic",
    finish="satin",
    detail=["Soft dome; the light is a little brighter in the middle.", MILK],
)
rkey(
    "key_reloop",
    "RELOOP/EXIT key",
    K(84.10, 91.9, 9.0).dia,
    K(84.10, 91.9, 8.02).dia,
    [[4.01, -0.26], [3.69, 0.19], [3.0, 0.5], [1.55, 0.78], [0, 0.79]],
    q11(0.79, "highest point: the small window"),
    "#262627",
    [TOPV("plan circles"), BEHIND("rim and window"), ("HERO", "dark key with an orange window"), ("FLAT", "from above")],
    ORANGE,
    lens=K(84.10, 91.9, 3.1).dia,
    style="round_unlit_led_dot",
    dims=dict(crown_dia=K(84.10, 91.9, 7.39).dia, window_inner_dia=K(84.10, 91.9, 2.6).dia),
    where="only the small round window in the middle",
    finish="satin dark grey, low dome",
)
RL = [[4.01, 0.24], [3.70, 0.69], [2.9, 1.05], [1.55, 1.28], [0, 1.4]]
rkey(
    "key_slip",
    "SLIP key",
    K(63.60, 131.1, 9.0).dia,
    K(63.60, 131.1, 8.02).dia,
    RL,
    q11(1.4, "highest point of the window, same circles as MASTER REC", 0.2),
    "#262627",
    [TOPV("plan circles"), BEHIND("the same key at MASTER REC"), ("HERO", "dark key with a red window"), ("FLAT", "from above")],
    RED,
    lens=K(63.60, 131.1, 3.1).dia,
    style="round_unlit_led_dot",
    dims=dict(crown_dia=K(63.60, 131.1, 7.39).dia, window_inner_dia=K(63.60, 131.1, 2.6).dia),
    where="only the small round window in the middle",
    finish="satin dark grey, low dome",
)
rkey(
    "key_delete",
    "DELETE key",
    K(164.10, 91.9, 9.0).dia,
    K(164.10, 91.9, 9.0, tol=0.2).dia - 0.4,
    [[4.3, -1.25], [3.65, -0.8], [0, -0.7]],
    hero(-0.7, "the flat top lies below the panel in both solved renders", 0.3),
    "#262627",
    [TOPV("plan circles"), ("HERO", "dark key sunk in its bowl, no window"), ("FLAT", "from above"), ("FRONT", "from the front")],
    None,
    dims=dict(crown_dia=K(164.10, 91.9, 7.3).dia),
    finish="satin dark grey, flat",
    detail=["It stands lower than the panel, so that it is not pressed by accident."],
)
rkey(
    "key_call",
    "CUE/LOOP CALL and MEMORY key",
    K(119.60, 91.9, 9.6).dia,
    K(119.60, 91.9, 7.95).dia,
    [[3.98, 0.19], [3.75, 0.52], [2.8, 1.02], [1.5, 1.32], [0, 1.4]],
    q11(1.4, "highest point of the dome"),
    "#262627",
    [TOPV("plan circles"), BEHIND("rim and dome"), ("HERO", "dark domed keys"), ("FLAT", "from above")],
    None,
    dims=dict(hole_dia=K(119.60, 91.9, 9.0).dia, crown_dia=K(119.60, 91.9, 7.5).dia),
    finish="satin dark grey",
    detail=["The hole has a 0.3 mm wide edge: 9.6 mm at the panel, 9.0 mm below."],
)
rkey(
    "key_tempo",
    "TEMPO range key",
    K(232.10, 184.6, 9.6).dia,
    K(232.10, 184.6, 8.02).dia,
    [[4.01, 0.24], [3.70, 0.69], [2.8, 1.08], [1.5, 1.33], [0, 1.4]],
    q11(1.4, "as MASTER REC, same circles", 0.2),
    "#262627",
    [TOPV("plan circles"), ("CKEYS", "close up"), ("HERO", "dark domed key"), ("FLAT", "from above")],
    None,
    dims=dict(hole_dia=K(232.10, 184.6, 9.0).dia, crown_dia=K(232.10, 184.6, 7.39).dia),
    finish="satin dark grey",
)
rkey(
    "key_master_tempo",
    "MASTER TEMPO key",
    K(232.10, 207.1, 9.6).dia,
    K(232.10, 207.1, 8.02).dia,
    RL,
    q11(1.4, "as MASTER REC, same circles", 0.2),
    "#262627",
    [TOPV("plan circles"), ("CKEYS", "close up"), ("HERO", "dark key with a red window")],
    RED,
    lens=K(232.10, 207.1, 3.1).dia,
    style="round_unlit_led_dot",
    dims=dict(
        hole_dia=K(232.10, 207.1, 9.0).dia, crown_dia=K(232.10, 207.1, 7.39).dia, window_inner_dia=K(232.10, 207.1, 2.6).dia
    ),
    where="only the small round window in the middle",
    finish="satin dark grey, low dome",
)
SK = [[6.26, 0], [6.26, 0.9], [5.76, 1.4]]
rkey(
    "key_search",
    "TRACK SEARCH / SEARCH key",
    K(19.60, 168.4, 13.5, tol=0.6).dia,
    K(19.60, 168.4, 12.5, tol=0.6).dia,
    SK,
    q11(1.4, "flat top"),
    "#1b1b1c",
    [
        TOPV("plan circles and the printed sign"),
        BEHIND("straight wall, bevel and flat top"),
        ("HERO", "pairs of dark keys in capsule bowls"),
        ("FLAT", "spun top with two light fans"),
    ],
    None,
    style="round_icon_metal",
    dims=dict(crown_dia=K(19.60, 168.4, 11.5, tol=0.6).dia, bevel_h=q11(0.5, "from 0.9 to 1.4 above the panel")),
    finish="black, the flat top spun, white sign",
)
WINDOW = lambda w, d, col: dict(box=[w, d, 0.1], r=0.35, at=[0, 0, 1.33], colour=col, glow=1.0)
rkey(
    "key_sync",
    "SYNC key",
    K(223.20, 156.5, 13.5, tol=0.6).dia,
    K(223.20, 156.5, 12.5, tol=0.6).dia,
    SK,
    q11(1.4, "flat top"),
    DARK,
    [
        TOPV("plan circles and the label field"),
        BEHIND("straight wall, bevel and flat top"),
        ("CKEYS", "close up"),
        ("HERO", "dark key with a white lit label"),
    ],
    WHITE,
    style="round_lit_label",
    dims=dict(
        crown_dia=K(223.20, 156.5, 11.5, tol=0.6).dia,
        label_w=flat(9.7, "lit field 218.3 to 228.0"),
        label_d=flat(3.7, "lit field 154.6 to 158.3"),
    ),
    extra=[WINDOW(9.7, 3.7, WHITE)],
    where="only the label field across the middle, black letters",
    finish="satin dark grey",
)
rkey(
    "key_master",
    "BEAT SYNC MASTER key",
    K(241.00, 156.5, 13.5, tol=0.6).dia,
    K(241.00, 156.5, 12.5, tol=0.6).dia,
    SK,
    q11(1.4, "flat top"),
    DARK,
    [
        TOPV("plan circles and the label field"),
        BEHIND("straight wall, bevel and flat top"),
        ("CKEYS", "close up"),
        ("HERO", "dark key with an orange lit label"),
    ],
    ORANGE,
    style="round_lit_label",
    dims=dict(
        crown_dia=K(241.00, 156.5, 11.5, tol=0.6).dia,
        label_w=flat(10.0, "lit field 236.0 to 246.0"),
        label_d=flat(4.1, "lit field 154.4 to 158.5"),
    ),
    extra=[WINDOW(10.0, 4.1, ORANGE)],
    where="only the label field across the middle, black letters",
    finish="satin dark grey",
)
rkey(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    m9(29.2, "inner edge of the black ring: cap plus a thin gap", 0.4),
    K(34.60, 279.1, 28.58, tol=0.6).dia,
    [[14.29, -0.2], [14.0, 0.4], [13.0, 1.4]],
    q11(1.4, "flat top"),
    "#b9b9ba",
    [
        TOPV("plan circles"),
        BEHIND("bevel and flat top"),
        ("FLAT", "spun faces with fans of light and lit letters"),
        ("HERO", "two metal keys in black rings"),
    ],
    None,
    down=-3.5,
    style="transport_metal_cap",
    dims=dict(face_dia=q11(26.0, "flat top"), bevel_h=q11(1.0, "from 0.4 to 1.4 above the panel")),
    material="spun metal cap on a clear plastic base",
    finish="spun metal, circular hairlines; bright bevel",
    detail=[
        "Only the letters light: orange CUE, lime play and pause sign.",
        "The spare part shows the metal cap glued on a clear base that spreads the light.",
    ],
    build=["Radial anisotropic finish on the top.", "Letters cut through the cap, emissive."],
)

# ---- deck: rectangular keys and pads ------------------------------------------------------------------------------------------
KH = lambda how="lettered keys read 1.5 in the solved render, where the round keys drawn at 1.4 read 1.5 as well", tol=0.2: hero(
    1.4, how, tol
)
fkey(
    "key_rev",
    "DIRECTION REV key",
    (15.1, 9.1, 0.6),
    (14.5, 8.51),
    (13.55, 7.53),
    (12.55, 6.74),
    None,
    hero(0.45, "top edge in two solved renders", 0.3),
    "red, lit",
    [TOPV("nested outlines"), ("FLAT", "red key in a rounded bowl"), ("HERO", "at an angle")],
    RED,
    sh=0.1,
    style="lit_full",
    where="the whole key glows, black letters",
    material="translucent plastic",
    finish="satin",
    r=0.5,
)
fkey(
    "key_vinyl",
    "JOG MODE VINYL key",
    (15.1, 9.1, 0.6),
    (14.5, 8.51),
    (13.55, 7.53),
    (12.55, 6.74),
    (11.9, 6.11),
    hero(0.45, "top edge in two solved renders", 0.3),
    "blue sides, black top",
    [TOPV("nested outlines"), ("CKEYS", "close up"), ("HERO", "blue key with a black top in a rounded bowl")],
    BLUE,
    sh=0.1,
    r=0.5,
    finish="gloss print, blue letters",
)
MODE = (
    ("hot_cue", "HOT CUE", 82.10, "CALL"),
    ("auto_beat_loop", "AUTO BEAT LOOP", 114.10, None),
    ("loop_slice", "LOOP SLICE", 146.11, "EXIT"),
    ("shift", "SHIFT", 178.11, None),
)
fkey(
    "key_mode",
    "Pad mode key (HOT CUE, AUTO BEAT LOOP, LOOP SLICE)",
    (27.6, 9.1, 1.21),
    (27.0, 8.51),
    (26.0, 7.51),
    (25.01, 6.49),
    (24.0, 5.5),
    KH(),
    "lime sides, black top",
    [TOPV("nested outlines"), ("CPADS", "close up from above"), ("HERO", "at an angle"), ("VPAD", "lit and unlit")],
    LIME,
    finish="gloss print, lime letters",
)
fkey(
    "key_shift",
    "SHIFT key",
    (27.6, 9.1, 1.21),
    (27.0, 8.51),
    (26.0, 7.51),
    (25.01, 6.49),
    (24.0, 5.5),
    KH(),
    "blue sides, black top",
    [TOPV("nested outlines"), ("CPADS", "close up from above"), ("HERO", "at an angle")],
    BLUE,
    finish="gloss print, blue letters and a thin blue frame line",
    detail=["The same key as the other three, with blue light and one more thin frame line inside the print."],
    dims=dict(
        frame_line_w=flat(23.0, "thin line inside the black print", 0.4),
        frame_line_d=flat(4.5, "thin line inside the black print", 0.4),
    ),
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=m9(27.0, "outer outline of the pad"), d=m9(18.0, "outer outline of the pad"), h=q11(1.9, "flat top")),
    dims=dict(
        opening_w=T["F24"].w,
        opening_d=T["F24"].h,
        opening_corner_r=m9(2.21, "corner of the opening", 0.2),
        shoulder_w=m9(26.03, "second outline"),
        shoulder_d=m9(17.03, "second outline"),
        shoulder_h=q11(1.42, "step below the top"),
        top_w=m9(25.03, "flat top"),
        top_d=m9(16.03, "flat top"),
        body_below_face=est(3, "the wall goes down into the opening, its foot is hidden", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[[0, -3], [0, 0.3], [0.48, 1.42], [0.75, 1.75], [0.98, 1.9]],
                w=27.0,
                d=18.0,
                r=1.9,
                colour="#2f86ff",
                glow=0.9,
            )
        ],
        base=FACE,
        c="drw",
        src="Q11",
        tol=0.15,
    ),
    look=dict(type="performance_pad", style="lit_full", corner_r=1.9, light=BLUE, photo_color="#3a90ff"),
    material="translucent rubber or soft plastic (est)",
    colour="blue, lit",
    finish="satin",
    light=dict(colour=BLUE, where="the whole pad glows, brightest in the middle, darker blue along the edge"),
    motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
    refs=[
        TOPV("nested outlines"),
        BEHIND("step and flat top"),
        ("CPADS", "close up from above"),
        ("HERO", "four pads at an angle"),
        ("VPAD", "lit and unlit"),
    ],
    detail=["No print on the pad; its words stand above it on the plate.", MILK],
    build=["Rounded box with a step 0.5 mm below the flat top.", "Emissive with a soft fall to the edge."],
)
bowl(
    "bowl_loop",
    "Bowl round LOOP IN / OUT",
    T["F9"].w,
    [K(28.10, 91.9, d).dia for d in (17.7, 16.77, 16.27)],
    m9(13.9, "key outline 13.5 plus a thin gap", 0.3),
    BD(),
    [TOPV("plan circles"), ("FLAT", "black bowl round each orange key"), ("HERO", "at an angle")],
)
bowl(
    "bowl_reloop",
    "Bowl round RELOOP/EXIT",
    T["F11"].w,
    [K(84.10, 91.9, d).dia for d in (12.2, 11.27, 10.77)],
    K(84.10, 91.9, 9.0).dia,
    BD(),
    [TOPV("plan circles"), ("FLAT", "black bowl"), ("HERO", "at an angle")],
)
bowl(
    "bowl_slip",
    "Bowl round SLIP",
    K(63.60, 131.1, 12.6).dia,
    [K(63.60, 131.1, 11.2).dia],
    K(63.60, 131.1, 9.0).dia,
    BD(),
    [TOPV("plan circles"), ("FLAT", "black bowl"), ("HERO", "at an angle")],
)
bowl(
    "bowl_delete",
    "Bowl round DELETE",
    K(164.10, 91.9, 14.3).dia,
    [K(164.10, 91.9, d).dia for d in (12.9, 11.97, 11.47)],
    K(164.10, 91.9, 9.0).dia,
    BD("it must reach below the sunk key", 0.6) + 0.6,
    [TOPV("plan circles"), ("FLAT", "black bowl"), ("HERO", "at an angle")],
)
bowl(
    "bowl_transport",
    "Black ring round CUE and PLAY/PAUSE",
    K(34.60, 279.1, 34.27).dia,
    [K(34.60, 279.1, 32.2).dia],
    m9(29.2, "cap plus a thin gap", 0.4),
    BD(),
    [TOPV("plan circles"), ("FLAT", "black hollow ring round each metal key"), ("HERO", "at an angle")],
)
well(
    "well_rev",
    "Bowl round REV and VINYL",
    *two(m9, 24.37, 16.4, "outer outline"),
    m9(3.31, "corner"),
    two(m9, 23.0, 15.0, "inner edge of the rim"),
    two(m9, 21.75, 13.74, "line on the slope"),
    two(m9, 20.0, 12.0, "floor outline"),
    hero(1.1, "floor level in the solved render", 0.4),
    [rect_hole(15.1, 9.1, 0.6)],
    [TOPV("nested outlines"), ("CKEYS", "close up"), ("HERO", "dark rounded bowl")],
)
for i, n, w, p, kx, ky in (
    ("search", "TRACK SEARCH and SEARCH", 34.83, 17.0, 28.12, 168.4),
    ("sync", "BEAT SYNC", 35.6, 17.8, 232.10, 156.5),
):
    well(
        "well_" + i,
        f"Capsule bowl for the {n} pair",
        m9(w, "capsule outline"),
        m9(17.81, "capsule outline"),
        m9(8.9, "round ends"),
        two(m9, w - 1.4, 16.41, "inner edge of the rim"),
        two(m9, w - 2.3, 15.5, "line on the slope"),
        two(m9, w - 2.57, 15.24, "floor outline"),
        BD(),
        [round_hole(13.6, -p / 2), round_hole(13.6, p / 2)],
        [
            TOPV("nested outlines"),
            ("CKEYS" if i == "sync" else "FLAT", "dark capsule with two round keys"),
            ("HERO", "at an angle"),
        ],
        dims=dict(key_hole_dia=m9(13.6, "key outline 13.5 plus a thin gap", 0.2), key_pitch=m9(p, "between the two keys")),
    )

# ---- deck: jog wheel -------------------------------------------------------------------------------------------------------------
J = lambda d, tol=0.4: C(T, JX, JY, d, tol=tol).dia
P.part(
    "jog_ring",
    "Bright ring round the jog wheel",
    "ring",
    dict(dia=J(157.22), h=q11(1.4, "flat crest")),
    dims=dict(
        opening_dia=m9(150.6, "just inside the ring: the hole in the plate is hidden under it", 0.6),
        wall_h=q11(0.7, "straight outer edge"),
        crest_outer_dia=J(153.03),
        crest_inner_dia=J(151.03),
    ),
    profile=dict(
        kind="revolve",
        rz=[[75.51, 0], [78.61, 0], [78.58, 0.7], [76.53, 1.4], [75.51, 1.4], [75.51, 0]],
        base="the plate",
        c="drw",
        src="Q11",
        tol=0.1,
    ),
    look=dict(type="ring"),
    material="plastic with a metal coat (est)",
    colour="#c9c9ca",
    finish="bright silver, polished",
    refs=[TOPV("three circles"), BEHIND("edge, chamfer and flat crest"), ("CPADS", "close up"), ("FRONT", "ring from the front")],
    build=[
        "Turned ring: a 0.7 mm straight edge, a 2 mm wide chamfer and a 1 mm wide flat crest.",
        "A black gap of 1.2 mm stays between the ring and the wheel.",
    ],
)
SCOOPS, RAMP = 23, (0.9161, 0.4007)  # hollows; direction of the cutting cone in the plane of the axis (outward, up)


def scoops():
    """each hollow is a ramp from the foot (r 74.15, h 2.1) up to r 68.1, h 9.8, hollow across; a blunt cone cuts it"""
    out = []
    for n in range(SCOOPS):
        a = math.radians(180 + 360 * n / SCOOPS)
        s, c = math.sin(a), -math.cos(a)
        out.append(
            dict(
                rz=[[0, 0], [28, 7], [0, 7]],
                at=[round(66.37 * s, 2), round(66.37 * c, 2), 12.17],
                axis=[round(RAMP[0] * s, 4), round(RAMP[0] * c, 4), RAMP[1]],
                cut=True,
            )
        )
    return out


JB = [
    [60, -4],
    [74.33, -4],
    [74.33, 2.2],
    [74.15, 3.08],
    [66.61, 14.48],
    [66.26, 14.79],
    [65.8, 14.9],
    [63.51, 14.9],
    [63.51, 14.4],
    [63.05, 14.4],
    [63.05, 11],
    [60, 11],
    [60, -4],
]
JC = [
    [60.5, -3.5],
    [68.06, -3.5],
    [68.06, 12.14],
    [67.82, 12.55],
    [66.59, 14.46],
    [66.24, 14.77],
    [65.8, 14.88],
    [63.53, 14.88],
    [63.53, 11],
    [60.5, 11],
    [60.5, -3.5],
]
P.part(
    "jog_wheel",
    "Jog wheel, scalloped side ring",
    "jog",
    dict(dia=q11(148.66, "foot of the wheel, the widest place"), h=q11(14.9, "top of the rim")),
    dims=dict(
        rim_top_outer_dia=q11(131.6, "start of the flat rim top"),
        rim_edge_dia=q11(133.22, "side meets the rounded edge at 14.48"),
        side_foot_dia=q11(148.3, "side starts at 3.08"),
        plate_seat_dia=J(127.02),
        groove_dia=J(126.62),
        hollow_count=m9(23, "hollows counted", 0),
        hollow_pitch_deg=m9(15.652, "360 / 23", 0.01),
        first_hollow_deg=m9(180, "one hollow points straight to the player", 0.3),
        hollow_w_top=m9(8.7, "width at the upper edge", 0.2),
        hollow_w_foot=m9(13.9, "width at the foot", 0.2),
        hollow_top_h=q11(12.6, "straight upper edge"),
        hollow_wall_foot_h=q11(9.8, "the ramp meets the upright wall in the middle of a hollow"),
        hollow_wall_r=m9(68.06, "upright wall under the upper edge"),
        hollow_foot_h=q11(2.1, "lowest point of the lower edge, 1.0 lower than between two hollows"),
        body_below_face=est(4, "the wheel runs down into its opening, its foot is hidden", 1.5),
    ),
    profile=dict(kind="solids", solids=[dict(rz=JB), *scoops(), dict(rz=JC)], base=FACE, c="drw", src="Q11", tol=0.15),
    look=dict(
        type="jog_wheel",
        style="jog_scalloped_display",
        top_finish="metal",
        top_color="#4a4a4b",
        rim_color="#262627",
        hub_color="#0a0a0b",
        scallops=23,
    ),
    material="plastic",
    colour="#262627",
    finish="satin black",
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=None,
        touch_press_mm=est(0.4, "the manual says that the top has a switch in it; it moves only a little", 0.4),
    ),
    detail=[
        "The side is one straight cone from 148.3 mm at 3.1 up to 133.2 mm at 14.5, then a small round edge and a flat rim 1.1 mm wide.",
        "23 finger hollows, one every 15.65 degrees. Each is a ramp, hollow across, that ends at a short upright wall under a straight upper edge; toward the foot it gets wider and flatter.",
    ],
    refs=[
        TOPV("plan with 23 hollows"),
        BEHIND("cone, hollows and their walls"),
        ("FRONT", "hollows from the front"),
        ("HERO", "hollows at an angle"),
        ("CPADS", "from above"),
    ],
    build=[
        "Revolve the side ring.",
        "Cut 23 ramps with a blunt cone (tip at r 66.4, height 12.2, half angle 76 degrees, axis 23.6 degrees above the level).",
        "Put the inner core back (r 68.06, up to the rim): it is the upright wall at the top of each hollow.",
    ],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate",
    "jog",
    dict(dia=J(126.1), h=est(0.8, "metal sheet let into the rim", 0.4)),
    dims=dict(
        display_dia=J(60.0),
        groove_w=m9(0.26, "gap between plate and rim"),
        level_above_face=q11(14.6, "just under the top of the rim", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[[30.0, 0], [63.05, 0], [63.05, 0.8], [30.0, 0.8], [30.0, 0]],
        base="its underside",
        c="drw",
        src="M9",
        tol=0.1,
    ),
    look=dict(type="jog_plate"),
    material="metal sheet: the manual calls it a metal part",
    colour="#4a4a4b",
    finish="spun, circular hairlines, wide fans of light",
    refs=[
        TOPV("plate edge and display disc"),
        ("HERO", "spun plate at an angle"),
        ("FLAT", "from above"),
        ("M10", "the manual on the metal part of the top"),
    ],
    build=["Flat ring with a radial anisotropic finish.", "The display window sits in its middle."],
    unknown=["thickness"],
)
P.part(
    "jog_display",
    "Jog wheel, display behind its window",
    "display",
    dict(dia=J(60.0), h=est(2.9, "window and the display under it", 0.8)),
    dims=dict(
        field_dia=flat(50.3, "dark grey field with the marks inside the black edge of the window"),
        picture_below_top=hero(2.4, "the lit marks shift against the rim in two solved renders", 0.5),
        tick_count=m9(36, "groups of marks, one every 10 degrees", 0),
        tick_inner_r0=m9(15.86, "inner block"),
        tick_inner_r1=m9(19.33, "inner block"),
        tick_pair_r0=m9(19.74, "inner row of pairs"),
        tick_pair_r1=m9(23.2, "outer row of pairs"),
        blue_ring_r0=m9(12.0, "inner edge"),
        blue_ring_r1=m9(13.0, "outer edge"),
        grey_ring_r0=m9(7.9, "inner edge"),
        grey_ring_r1=m9(9.47, "outer edge"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[59.9, 0.4], colour="#020202"),
            dict(cyl=[50.3, 0.45], colour="#141415"),
            dict(cyl=[59.96, 0.5], at=[0, 0, 2.4], colour="#0b0b0c", alpha=0.16),
        ],
        base="its underside",
        c="photo",
        src="HERO",
        tol=0.5,
    ),
    look=dict(type="display", style="jog display"),
    material="smoked acrylic window over a display (est)",
    colour="#0b0b0c",
    finish="gloss black, white, blue and grey light",
    light=dict(colour="white marks, blue ring, grey inner ring", where="36 groups of marks and two rings of 8 arcs"),
    refs=[
        TOPV("graphic in the middle"),
        ("M19", "what each part of the display means"),
        ("HERO", "lit display at an angle"),
        ("FLAT", "from above"),
    ],
    detail=[
        "The marks count the turn: one full circle is 1.8 seconds; the groups at 30 and 40 degrees are dark and show the playback place.",
        "The blue ring lights when the top is touched in VINYL mode.",
    ],
    build=[
        "Black disc 2.4 mm under a clear window.",
        "Emissive graphic on the disc: see the printed_dots and printed_arc entries at level 12.5.",
    ],
)

# ---- deck: tempo slider ------------------------------------------------------------------------------------------------------------
TX, TY = 232.10, 282.60
well(
    "well_tempo",
    "Sunken field of the TEMPO slider",
    m9(24.6, "outer outline"),
    m9(127.3, "outer outline"),
    m9(3.38, "corner"),
    two(m9, 23.2, 125.63, "inner edge of the rim"),
    two(m9, 21.4, 124.9, "middle of the slope", 0.4),
    two(m9, 20.2, 124.21, "floor outline"),
    hero(3.35, "floor print against the plate print in two solved renders", 0.3),
    [rect_hole(2.8, 107.0, 0.9)],
    [TOPV("nested outlines, slot and scale"), ("HERO", "long sunken field"), ("FRONT", "from the front")],
    dims=dict(slot_w=m9(2.8, "slot 230.7 to 233.5"), slot_len=m9(107.0, "slot 229.4 to 336.4")),
    detail=["The floor carries the scale: a line every 2 mm, a longer and thicker one every 10 mm."],
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F115"].w,
            d=T["F115"].h,
            h=q11(8.54, "top edge of the cap"),
            color="#2a2a2b",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="pitch_fader", style="pitch_100"),
    dims=dict(
        line_w=m9(16.4, "white line between the side edges", 0.2),
        line_d=m9(1.0, "white line across the ridge"),
        ridge_w=m9(7.0, "ridge between its two outer lines, 6.0 between the inner ones"),
        end_h=q11(5.55, "upper edge of the low ends"),
        edge_round=q11(0.55, "round upper edges"),
        base_above_panel=est(0.6, "the keys in front hide the lower edge", 0.5),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-9.0, 0.6], [9.0, 0.6], [9.0, 7.99], [8.84, 8.38], [8.45, 8.54], [-8.45, 8.54], [-8.84, 8.38], [-9.0, 7.99]],
        narrow=[
            [-10.0, 0.6],
            [10.0, 0.6],
            [10.0, 5.3],
            [9.7, 5.55],
            [8.0, 5.75],
            [6.0, 6.35],
            [4.5, 7.15],
            [3.5, 7.81],
            [3.35, 8.36],
            [3.0, 8.54],
            [-3.0, 8.54],
            [-3.35, 8.36],
            [-3.5, 7.81],
            [-4.5, 7.15],
            [-6.0, 6.35],
            [-8.0, 5.75],
            [-9.7, 5.55],
            [-10.0, 5.3],
        ],
        base="the panel face",
        c="drw",
        src="Q11",
        tol=0.3,
    ),
    material="plastic",
    colour="#2a2a2b",
    finish="satin dark grey, white line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=m9(100.0, "scale 232.59 to 332.59")),
    refs=[
        TOPV("plan with the ridge lines"),
        BEHIND("cap seen along the slide"),
        ("HERO", "cap in its field"),
        ("FRONT", "cap from the front"),
    ],
    build=[
        "Low saddle: a ridge 7 mm deep across the middle, hollow slopes down to both ends.",
        "White line 1 mm wide on the ridge.",
        "Thin stem through the slot.",
    ],
    unknown=["exact hollow of the two slopes: the drawings show only their ends"],
)


# ---- knobs ----------------------------------------------------------------------------------------------------------------------
def knob(
    id,
    name,
    src,
    skirt,
    rows,
    h,
    colour,
    skirt_colour,
    refs,
    flutes=12,
    first=0.0,
    cut=None,
    pointer=(1.1, 4.31, 0.5),
    pointer_colour="#f4f4f4",
    collar=(4.51, 3.01),
    dims=None,
    detail=(),
    build=(),
    kind="knob",
    style="knob_pointer_metal",
    motion=None,
    spin="#8f8f90",
    body_look=None,
    **kw,
):
    """fluted knob, every height counted from the panel. rows: [[radius, height], ...] of the body between two flutes, from the skirt up to the flat top.
    cut: (cutter radius, axis radius at the foot, its height, axis radius at the crown, its height, height where a flute starts). pointer: (width, end radius, height)
    """
    q = lambda v, how, tol=0.1: drw(v, src, how, tol)
    top = rows[-1]
    sol = [dict(rz=[[0, rows[0][1]], *rows, [0, top[1]]], **(body_look or {}))]
    if cut:
        cr, r0, z0, r1, z1, zs = cut
        tilt = (r1 - r0) / (z1 - z0)
        for n in range(flutes):
            a = math.radians(first + 360 * n / flutes)
            s, c = math.sin(a), -math.cos(a)
            r = r0 + tilt * (zs - z0)
            sol.append(
                dict(
                    rz=[[0, 0], [cr * 0.6, 0.15], [cr * 0.9, 0.5], [cr, 1.0], [cr, 25], [0, 25]],
                    at=[round(r * s, 3), round(r * c, 3), zs],
                    axis=[round(tilt * s, 4), round(tilt * c, 4), 1],
                    cut=True,
                )
            )
    if spin:
        sol.append(dict(cyl=[2 * (top[0] - 0.12), 0.06], at=[0, 0, round(top[1] - 0.01, 2)], colour=spin, metal=True))
    if skirt:
        R0 = float(skirt) / 2
        sol += [
            dict(rz=[[0, 0], [collar[0], 0], [collar[0], 1.0], [collar[1], 1.0], [collar[1], 1.12], [0, 1.12]], colour="#141415"),
            dict(
                rz=[
                    [0, 1.1],
                    [R0 - 0.1, 1.1],
                    [R0, 1.25],
                    [R0, 1.95],
                    [R0 - 0.12, 2.1],
                    [rows[0][0] + 0.05, rows[0][1] + 0.02],
                    [0, rows[0][1] + 0.02],
                ],
                colour=skirt_colour,
            ),
        ]
    if pointer:
        pw, pr, ph = pointer
        sol.append(
            dict(
                box=[pw, pr, round(ph + 0.3, 2)],
                r=round(pw / 2 - 0.03, 2),
                at=[0, round(-pr / 2, 3), round(top[1] - 0.3, 2)],
                colour=pointer_colour,
            )
        )
        run = [[r, z] for r, z in rows if z > top[1] - 1.2]
        sol.append(
            dict(
                box=[pw, 0.7, round(top[1] - run[0][1] + ph * 0.6, 2)],
                r=0.2,
                at=[0, round(-pr - 0.1, 3), round(run[0][1], 2)],
                colour=pointer_colour,
            )
        )
    d = dict(
        body_foot_dia=q(2 * rows[0][0], "lobes at the foot of the body"),
        crown_dia=q(2 * rows[-2][0], "edge of the crown"),
        top_dia=q(2 * top[0], "flat top"),
        body_z0=q11(rows[0][1], "foot of the body, top of the skirt slope", 0.3),
    )
    if cut:
        d.update(
            flute_count=q(flutes, "counted on the plan", 0),
            first_flute_deg=q(first, "plan; a flute lies under the pointer" if first == 0 else "plan", 1),
            flute_cutter_r=q(cut[0], "radius of the hollow", 0.15),
            flute_bottom_r_foot=q(cut[1] - cut[0], "bottom of a flute at the foot"),
            flute_bottom_r_crown=q(cut[3] - cut[0], "bottom of a flute at the crown"),
            flute_start_h=q11(cut[5], "round lower end of a flute", 0.5),
        )
    if skirt:
        d.update(
            skirt_dia=skirt,
            skirt_z0=q11(1.1, "underside of the skirt; same on all knobs with a skirt (est)", 0.3),
            skirt_z1=q11(2.1, "upper edge of the skirt", 0.3),
            collar_dia=q11(2 * collar[0], "collar on the panel", 0.3),
        )
    if pointer:
        d.update(
            pointer_w=q(pointer[0], "white pointer"),
            pointer_end_r=q(pointer[1], "from the middle to the edge of the crown"),
            pointer_h=q11(pointer[2], "stands this much above the flat top", 0.2),
        )
    d.update(dims or {})
    P.part(
        id,
        name,
        kind,
        dict(dia=skirt or q(2 * rows[0][0], "lobes at the foot"), h=h, **({"skirt_dia": skirt} if skirt else {})),
        dims=d,
        profile=dict(kind="solids", solids=sol, base="the panel face", c=h.c, src=h.src, tol=h.tol),
        look=dict(
            type="encoder" if kind == "encoder" else "knob",
            style=style,
            cap_color=hexof(colour),
            body_color=hexof(colour),
            ribs=flutes,
            **({"skirt_color": skirt_colour} if skirt else {}),
        ),
        material=kw.pop("material", "plastic, spun metal look disc on the top"),
        colour=colour,
        finish=kw.pop("finish", "satin sides, spun top with two fans of light"),
        motion=motion or dict(kind="rotate", axis="z", range_deg=q(300, "end marks at 210 and 150 degrees", 3)),
        mount="push fit on a shaft (est)",
        refs=refs,
        detail=list(detail),
        build=[
            "Revolve the body, let it get narrower toward the top.",
            *([f"Cut {flutes} round flutes with a leaning cutter; they end in a round foot above the skirt."] if cut else []),
            *(["Skirt ring on a narrow collar."] if skirt else []),
            *(["White pointer rib from the middle of the top to its edge and a little over it."] if pointer else []),
            *build,
        ],
        **kw,
    )


def hexof(s):
    import re

    m = re.search(r"#[0-9a-fA-F]{6}", s)
    return m.group(0) if m else "#2b2b2c"


LBK = [[6.16, 2.9], [6.01, 5.1], [5.69, 9.0], [5.48, 13.3], [5.27, 18.0], [4.65, 18.6]]
knob(
    "knob_small",
    "Small rotary knob (MIC 1, MIC 2, EQ HI, EQ LOW, BOOTH MONITOR, MASTER LEVEL, VINYL SPEED ADJUST)",
    "M9",
    K(100.11, 40.8, 15.0).dia,
    LBK,
    q11(19.1, "highest point: the pointer"),
    "#1c1c1d",
    "#1c1c1d",
    [
        TOPV("plan with 12 flutes"),
        BEHIND("eight of them stand on the skyline"),
        ("HERO", "black knobs of the microphone strip"),
        ("FRONT", "the same from the front"),
    ],
    cut=(2.38, 8.07, 5.1, 7.35, 18.0, 4.1),
    dims=dict(flute_half_width_deg=m9(10.5, "half the opening of one flute at the crown", 0.5)),
    detail=[
        "The body gets slimmer in a soft curve: 12.0 mm at 5 mm, 11.4 at 9 mm, 10.5 at 18 mm.",
        "On every picture the pointer points to the rear.",
    ],
)
BIG = lambda foot: [[foot, 2.9], [foot - 0.1, 4.0], [6.05, 13.0], [5.71, 19.0], [5.2, 19.6]]
BH = hero(20.1, "top of the pointer in two solved renders", 0.4)
BC = (2.26, 8.49, 4.0, 7.62, 19.0, 4.0)
knob(
    "knob_level",
    "Level knob (MIXING, LEVEL, LEVEL/DEPTH)",
    "M9",
    K(277.08, 255.28, 16.0).dia,
    BIG(6.74),
    BH,
    "#2a2a2b",
    "#1c1c1d",
    [TOPV("plan with 12 flutes"), ("HERO", "dark knobs with a dark ring"), ("FLAT", "from above"), ("MIX", "at an angle")],
    cut=BC,
    pointer=(1.24, 5.11, 0.5),
    detail=["The same knob as on the EQ with a black ring."],
)
knob(
    "knob_eq",
    "EQ knob (HI, MID, LOW)",
    "M9",
    K(321.10, 132.5, 16.0).dia,
    BIG(6.9),
    BH,
    "#2a2a2b",
    "#ececec",
    [
        TOPV("plan with 12 flutes and the ring"),
        ("HERO", "dark knobs with a bright white ring"),
        ("MIX", "close, at an angle"),
        ("FLAT", "from above"),
    ],
    cut=BC,
    pointer=(1.24, 5.11, 0.5),
    detail=["The ring at the foot is glossy white, the body dark grey."],
)
knob(
    "knob_time",
    "BEAT EFFECTS TIME rotary knob",
    "M9",
    K(451.10, 255.34, 16.0).dia,
    BIG(6.74),
    hero(19.6, "flat top in two solved renders", 0.4),
    "#2a2a2b",
    "#1c1c1d",
    [TOPV("plan: the same knob without a pointer"), ("HERO", "knob without a pointer"), ("FLAT", "from above")],
    cut=BC,
    pointer=None,
    kind="encoder",
    style="knob_knurled_no_pointer",
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end; the manual says turn it, no marks are printed"),
    detail=["No pointer and no scale: it turns without end."],
)
knob(
    "knob_trim",
    "TRIM knob",
    "M9",
    K(321.10, 105.1, 14.0).dia,
    [[5.51, 2.9], [5.42, 4.0], [5.05, 11.0], [4.75, 17.1], [4.32, 17.6]],
    hero(18.1, "top of the pointer in two solved renders", 0.4),
    "#a6a6a7",
    "#a6a6a7",
    [
        TOPV("plan with 12 narrow flutes"),
        ("HERO", "light grey knobs above the EQ"),
        ("MIX", "close, at an angle"),
        ("FLAT", "from above"),
    ],
    cut=(0.42, 5.53, 4.0, 4.85, 17.1, 3.8),
    pointer=(1.14, 4.2, 0.5),
    spin="#bdbdbe",
    finish="satin light grey sides, spun top",
    dims=dict(flute_w=m9(0.83, "width of a flute")),
)
COL = [[7.2, 0.4], [7.2, 0.9], [6.95, 6.0], [6.40, 16.6], [5.44, 17.5]]
knob(
    "knob_color",
    "Sound COLOR knob",
    "M9",
    None,
    COL,
    hero(17.85, "highest point: the pointer rib in two solved renders", 0.5),
    "#c6c6c7",
    None,
    [
        TOPV("plan with 12 lobes"),
        ("HERO", "two silver knobs with a black pointer line"),
        ("MIX", "close, at an angle"),
        ("FLAT", "spun top from above"),
    ],
    cut=(1.5, 8.24, 0.9, 7.42, 16.6, -0.5),
    first=15.0,
    pointer=(1.35, 6.3, 0.35),
    pointer_colour="#131314",
    spin="#d6d6d7",
    body_look=dict(colour="#c6c6c7", metal=True),
    material="plastic with a metal coat (est)",
    finish="bright silver sides, spun top",
    style="knob_pointer_metal",
    dims=dict(
        lobe_half_width_deg=m9(7, "flat outer face of a lobe", 1),
        pointer_top_w=m9(0.65, "upper face of the pointer rib", 0.15),
        spun_disc_dia=m9(10.88, "spun disc on the top"),
    ),
    detail=[
        "12 lobes at 0, 30, 60 ... degrees with round hollows between them; the pointer stands on a lobe.",
        "No skirt: the metal side goes down to the panel.",
    ],
)
SEL = [
    [8.0, 0.4],
    [8.05, 0.8],
    [8.05, 1.9],
    [7.75, 2.4],
    [7.25, 2.5],
    [7.2, 3.2],
    [6.9, 9.0],
    [6.5, 17.0],
    [6.1, 19.0],
    [5.6, 19.6],
]


def selector(id, name, x, y, marks, words, refs):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=m9(14.4, "outer line of the body"),
            skirt_dia=m9(16.1, "skirt"),
            h=hero(20.1, "top of the pointer in two solved renders", 0.4),
        ),
        dims=dict(
            skirt_h=hero(2.4, "top of the skirt", 0.4),
            bar_w=m9(5.9, "grip bar between its two long lines", 0.2),
            pointer_w=m9(1.14, "white pointer"),
            positions=m9(marks, "printed marks counted", 0),
            step_deg=m9(30, "angle between two marks", 0.5),
            first_mark_deg=m9(-15 - 30 * (marks / 2 - 1), "left end mark, clockwise from the rear", 0.5),
            rest_deg=flat(15, "every picture shows it at +15 degrees", 1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, 0.4], *SEL, [0, 19.6]]),
                *[
                    dict(inset=[[3.4, 0], [1.2, 3.8], [0, 17.5]], w=9.0, d=17.6, r=4.0, at=[k * (2.95 + 4.5), 0, 3.6], cut=True)
                    for k in (-1, 1)
                ],
                dict(box=[1.14, 6.4, 0.9], r=0.5, at=[0, -3.2, 19.2], colour="#f4f4f4"),
            ],
            base="the panel face; the grip bar and its pointer run to the rear edge, rot_deg turns them clockwise",
            c="photo",
            src="HERO",
            tol=0.6,
        ),
        look=dict(type="rotary_switch", style="selector_pointer", cap_color="#151516", body_color="#151516"),
        material="plastic",
        colour="#151516",
        finish="satin black, white pointer",
        motion=dict(kind="rotate", axis="z", range_deg=m9(30 * (marks - 1), f"{marks} marks 30 degrees apart", 1), detents=marks),
        mount="push fit on a shaft (est)",
        refs=refs,
        detail=[
            "A round body with two hollow finger sides; the bar between them carries a white pointer that runs over its edge.",
            words,
        ],
        build=[
            "Revolve the body.",
            "Scoop out both sides so that a 5.9 mm bar stays.",
            "White pointer rib from the middle to the end of the bar.",
        ],
    )


selector(
    "knob_fx_select",
    "BEAT EFFECTS effect selector",
    451.05,
    195.51,
    8,
    "Marks clockwise: DELAY, ECHO, SPIRAL, REVERB, TRANS, FLANGER, PITCH, ROLL.",
    [TOPV("plan with the grip bar"), ("HERO", "black selector at an angle"), ("FLAT", "from above"), ("VMIX", "numbered mixer")],
)
selector(
    "knob_ch_select",
    "BEAT EFFECTS channel selector",
    451.03,
    225.06,
    6,
    "Marks clockwise: 1, 2, MIC, CF.1, CF.2, MASTER.",
    [TOPV("plan with the grip bar"), ("HERO", "black selector at an angle"), ("FLAT", "from above"), ("VMIX", "numbered mixer")],
)
P.part(
    "encoder_dish",
    "Spun dish round the rotary selector",
    "ring",
    dict(dia=m9(36.98, "outer circle"), h=est(2.6, "dish depth and the hidden floor under it", 1)),
    dims=dict(
        opening_dia=m9(36.98, "outer circle"),
        rim_dia=m9(36.2, "second circle"),
        slope_outer_dia=m9(35.0, "upper end of the slope"),
        slope_inner_dia=m9(24.0, "edge of the dark hole"),
        dish_depth=hero(0.9, "inner edge against the panel in the solved render", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[18.49, 0], [18.49, 2.45], [18.1, 2.6], [17.5, 2.6], [12.0, 1.7], [12.0, 0], [18.49, 0]],
                colour="#2f2e2b",
                metal=True,
            ),
            dict(cyl=[24.02, 0.5], colour="#030303"),
        ],
        base="its own underside; the rim is flush with the panel",
        c="drw",
        src="M9",
        tol=0.15,
    ),
    look=dict(type="ring"),
    material="metal look (est)",
    colour="#2f2e2b",
    finish="spun, dark warm grey with wide fans of light, black outer line",
    refs=[TOPV("nested circles"), ("HERO", "dark spun dish"), ("MIX", "close, at an angle")],
    build=["Turned ring with a slope to the middle.", "Dark hole round the foot of the knob."],
)
ENC = [[8.9, -0.8], [9.06, -0.4], [9.06, 1.0], [8.79, 11.9], [8.3, 12.6], [7.51, 12.9]]
P.part(
    "knob_rotary",
    "Rotary selector (turn and push)",
    "encoder",
    dict(dia=m9(18.12, "lobes at the foot"), h=hero(12.9, "flat top in two solved renders", 0.4)),
    dims=dict(
        crown_dia=m9(17.58, "lobes under the bevel"),
        top_dia=m9(15.02, "spun disc"),
        flute_count=m9(12, "hollows counted", 0),
        first_flute_deg=m9(0, "a hollow points to the rear, the lobes stand at 15, 45, 75 ...", 1),
        flute_bottom_r=m9(8.34, "bottom of a hollow"),
        flute_cutter_r=m9(2.7, "radius of a hollow", 0.4),
        bevel_h=hero(1.0, "bright bevel under the disc", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -0.8], *ENC, [0, 12.9]]),
            *[
                dict(
                    cyl=[5.4, 30],
                    at=[round(11.04 * math.sin(math.radians(30 * n)), 3), round(-11.04 * math.cos(math.radians(30 * n)), 3), 0.6],
                    cut=True,
                )
                for n in range(12)
            ],
            dict(cyl=[14.9, 0.08], at=[0, 0, 12.86], colour="#a9a9aa", metal=True),
        ],
        base=FACE,
        c="photo",
        src="HERO",
        tol=0.4,
    ),
    look=dict(type="encoder", style="encoder_large_ring", cap_color="#8a8a8b", body_color="#1a1a1b", ribs=12),
    material="plastic with a gloss dark coat, metal disc on the top (est)",
    colour="#1a1a1b",
    finish="gloss black fluted sides, bright bevel, spun metal top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[
        TOPV("plan with 12 hollows"),
        ("HERO", "dark knob with a spun top in its dish"),
        ("MIX", "close, at an angle"),
        ("M17", "turn and push"),
    ],
    build=["Revolve the profile, cut 12 hollows.", "Bright bevel between the sides and the spun disc."],
    unknown=["steps for each turn"],
)

# ---- mixer keys ---------------------------------------------------------------------------------------------------------------------
fkey(
    "key_browse",
    "Key under the screen (BROWSE, TAG LIST, INFO, MENU)",
    (26.1, 9.11, 1.2),
    (25.5, 8.51),
    (24.53, 7.54),
    (23.47, 6.48),
    (22.9, 5.9),
    KH(),
    "lime sides, black top",
    [TOPV("nested outlines"), ("CSCREEN", "close up from above"), ("HERO", "at an angle"), ("MIX", "close, at an angle")],
    LIME,
    finish="gloss print, lime letters",
)
fkey(
    "key_load",
    "LOAD key",
    (15.7, 9.3, 1.22),
    (15.1, 8.81),
    (14.0, 7.66),
    (13.0, 6.66),
    (12.4, 6.05),
    KH(),
    "white sides, black top",
    [
        TOPV("nested outlines"),
        ("HERO", "white keys with a black top and a white triangle"),
        ("MIX", "close, at an angle"),
        ("FLAT", "from above"),
    ],
    WHITE,
    finish="gloss print, white triangle",
)
fkey(
    "key_fx",
    "SOUND COLOR FX key (NOISE, GATE/COMP, CRUSH, FILTER)",
    (21.5, 8.51, 1.2),
    (21.0, 8.01),
    (20.0, 7.01),
    (19.0, 6.01),
    (18.4, 5.4),
    KH(),
    "blue sides, black top",
    [TOPV("nested outlines"), ("HERO", "four blue keys"), ("FLAT", "from above"), ("VMIX", "numbered mixer")],
    BLUE,
    finish="gloss print, blue letters",
)
fkey(
    "key_beat",
    "BEAT arrow key",
    (13.3, 9.3, 1.2),
    (12.8, 8.91),
    (11.6, 7.66),
    (10.6, 6.66),
    None,
    KH(),
    "#262627",
    [TOPV("nested outlines"), ("HERO", "two dark keys with white triangles"), ("FLAT", "from above")],
    None,
    finish="satin dark grey, white print",
)
fkey(
    "key_ch_cue",
    "Headphone CUE key (CH1, CH2)",
    (13.3, 9.3, 1.2),
    (12.8, 8.91),
    (11.6, 7.66),
    (10.6, 6.66),
    None,
    KH(),
    "orange, lit",
    [TOPV("nested outlines"), ("HERO", "orange keys with black letters"), ("FLAT", "from above")],
    ORANGE,
    style="lit_full",
    where="the whole key glows, black letters",
    finish="satin",
    material="translucent plastic",
)
rkey(
    "key_tag_track",
    "TAG TRACK / REMOVE key",
    K(374.50, 113.69, 9.6).dia,
    K(374.50, 113.69, 8.02).dia,
    [[4.01, 0.24], [3.70, 0.69], [2.8, 1.08], [1.5, 1.33], [0, 1.4]],
    q11(1.4, "as MASTER REC, same circles", 0.2),
    "#262627",
    [TOPV("plan circles"), ("HERO", "small dark domed key"), ("MIX", "close, at an angle")],
    None,
    dims=dict(hole_dia=K(374.50, 113.69, 9.0).dia, crown_dia=K(374.50, 113.69, 7.39).dia),
    finish="gloss black",
)
P.part(
    "key_back",
    "BACK key",
    "button",
    dict(w=m9(15.0, "cap"), d=m9(8.0, "cap"), h=hero(1.3, "top of the dome in two solved renders", 0.5)),
    dims=dict(
        opening_w=m9(15.6, "opening"),
        opening_d=m9(8.6, "opening"),
        opening_corner_r=m9(4.3, "round ends"),
        top_w=m9(14.0, "flat top"),
        top_d=m9(7.0, "flat top"),
        bar_w=m9(7.0, "raised bar"),
        bar_d=m9(0.98, "raised bar"),
        body_below_face=est(3, "the wall goes down into the opening, its foot is hidden", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -3], [0, 0.1], [0.15, 0.55], [0.5, 0.95], [1.2, 1.2], [2.0, 1.3]], w=15.0, d=8.0, r=3.98),
            dict(inset=[[0, 1.1], [0, 1.45], [0.15, 1.55]], w=7.0, d=0.98, r=0.45),
        ],
        base=FACE,
        c="photo",
        src="HERO",
        tol=0.5,
    ),
    look=dict(type="button", style="rubber", corner_r=4.0),
    material="plastic",
    colour="#0c0c0d",
    finish="gloss black, soft dome",
    motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
    refs=[
        TOPV("capsule with a raised bar"),
        ("HERO", "gloss black capsule in a white ring"),
        ("MIX", "close, at an angle"),
        ("CSCREEN", "from above"),
    ],
    detail=["A small raised bar in the middle marks the key for the finger.", "A white line is printed round it."],
    build=["Capsule with soft edges.", "Small raised bar 7 x 1 mm."],
)
rkey(
    "key_tap",
    "TAP key",
    m9(13.4, "key outline plus a thin gap", 0.3),
    K(451.11, 161.0, 13.0).dia,
    [[6.5, 0], [6.4, 0.6], [6.0, 0.95], [5.75, 1.05]],
    hero(1.05, "flat top in two solved renders", 0.3),
    "lime side, black top",
    [TOPV("plan circles"), ("HERO", "lime ring and a dark top"), ("FLAT", "from above"), ("VMIX", "numbered mixer")],
    LIME,
    style="round_lit_ring",
    material="translucent plastic with a printed top",
    finish="gloss print",
    dims=dict(crown_dia=K(451.11, 161.0, 12.0).dia, top_print_dia=K(451.11, 161.0, 11.5).dia),
    extra=[dict(cyl=[11.5, 0.1], at=[0, 0, 0.98], colour="#070708")],
    where="the side wall, the ring round the print and the letters",
)
rkey(
    "key_fx_on",
    "BEAT EFFECTS ON/OFF key",
    m9(18.4, "key outline plus a thin gap", 0.3),
    K(451.10, 317.49, 18.0).dia,
    [[9.0, 0], [8.9, 0.8], [8.52, 1.3], [7.71, 1.7], [5.0, 1.85], [0, 1.9]],
    hero(1.9, "top of the dome in two solved renders", 0.4),
    "orange, lit",
    [TOPV("plan circles"), ("HERO", "large orange key glows as a whole"), ("FLAT", "from above"), ("VMIX", "numbered mixer")],
    ORANGE,
    down=-3.5,
    style="round_lit",
    material="translucent plastic",
    finish="satin",
    dims=dict(step_dia=K(451.10, 317.49, 17.04).dia, crown_dia=K(451.10, 317.49, 15.42).dia),
)
bowl(
    "bowl_tap",
    "Bowl round TAP",
    K(451.11, 161.0, 18.64).dia,
    [K(451.11, 161.0, d).dia for d in (17.2, 16.27, 15.77)],
    m9(13.4, "key outline plus a thin gap", 0.3),
    BD(),
    [TOPV("plan circles"), ("HERO", "dark bowl"), ("FLAT", "from above")],
)
bowl(
    "bowl_fx_on",
    "Bowl round ON/OFF",
    K(451.10, 317.49, 23.6).dia,
    [K(451.10, 317.49, d).dia for d in (22.2, 21.27, 20.77)],
    m9(18.4, "key outline plus a thin gap", 0.3),
    BD(),
    [TOPV("plan circles"), ("HERO", "dark bowl"), ("FLAT", "from above")],
)


# ---- switches, faders, level window ----------------------------------------------------------------------------------------------------
def lever(id, name, size, h, opening, travel, positions, solids, refs, dims=None, finish="satin black", **kw):
    (w, d), (ow, od, r) = size, opening
    P.part(
        id,
        name,
        "switch",
        dict(w=w, d=d, h=h),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=r,
            travel_mm=travel,
            lever_below_face=est(3, "the lever goes down into the window", 1),
            **(dims or {}),
        ),
        profile=dict(kind="solids", solids=solids, base=FACE, c=h.c, src=h.src, tol=h.tol),
        look=dict(type="switch", style="slide_3pos", cap_color="#1d1d1e", positions=positions),
        material="plastic",
        colour="#1d1d1e",
        finish=finish,
        motion=dict(kind="slide", axis="x", positions=positions, travel_mm=travel),
        refs=refs,
        **kw,
    )


lever(
    "switch_input",
    "DECK / PHONO/LINE slide switch",
    (m9(8.2, "lever at the panel", 0.3), m9(5.6, "lever at the panel", 0.3)),
    hero(4.5, "ridge in two solved renders", 0.4),
    (m9(14.6, "window"), m9(7.8, "window"), m9(1.0, "corner of the window", 0.2)),
    m9(3.0, "ridge drawn at x 284.3 and, as a second outline, at 287.3", 0.1),
    2,
    [
        dict(
            pts=[
                [-4.1, -3],
                [4.1, -3],
                [4.1, 0],
                [3.4, 2.9],
                [3.05, 3.3],
                [0.6, 4.45],
                [-0.6, 4.45],
                [-3.05, 3.3],
                [-3.4, 2.9],
                [-4.1, 0],
            ],
            d=5.8,
            within=dict(inset=[[0, -4], [0, 0], [0.3, 3.1], [0.8, 4.5]], w=9.0, d=5.6, r=0.5),
        )
    ],
    [
        TOPV("window and lever, drawn at DECK"),
        ("HERO", "house-shaped black lever"),
        ("MIX", "close, at an angle"),
        ("FLAT", "from above"),
    ],
    dims=dict(
        shoulder_w=m9(6.44, "roof edges", 0.2),
        shoulder_d=m9(5.1, "roof edges", 0.2),
        shoulder_h=hero(3.2, "lower edges of the roof", 0.4),
        ridge_w=m9(1.0, "flat ridge", 0.2),
        ridge_d=m9(4.0, "flat ridge", 0.2),
    ),
    detail=["House shape: steep sides, a roof with a narrow flat ridge that runs from the rear to the front."],
    build=[
        "Prism with a roof, ends and edges a little rounded.",
        "Cut the window; the dark floor lies about 3 mm below the panel.",
    ],
)
lever(
    "switch_mic",
    "MIC switch lever OFF / ON / TALK OVER",
    (m9(8.8, "foot of the lever", 0.3), m9(5.3, "foot of the lever", 0.3)),
    q11(4.2, "top of the lever", 0.3),
    (m9(17.8, "window in the sunken plate"), m9(7.6, "window in the sunken plate"), m9(1.5, "corner of the window", 0.2)),
    m9(6.0, "three printed dots 3 mm apart", 0.3),
    3,
    [
        dict(
            pts=[[-4.4, -3], [4.4, -3], [4.4, 0.5], [2.17, 3.8], [1.46, 4.15], [-1.46, 4.15], [-2.17, 3.8], [-4.4, 0.5]],
            d=5.4,
            within=dict(inset=[[0, -4], [0, 0.3], [0.05, 3.7], [0.55, 4.15]], w=9.4, d=5.25, r=0.45),
        ),
        dict(box=[0.8, 3.6, 0.1], at=[0, 0, 4.1], colour="#f0f0f0"),
    ],
    [
        TOPV("plate, window and lever"),
        BEHIND("lever from behind"),
        ("HERO", "black lever with a white line"),
        ("FLAT", "from above"),
    ],
    dims=dict(
        edge_w=m9(4.33, "upper edges of the two slopes"),
        edge_d=m9(5.22, "front and rear edge"),
        top_w=m9(2.92, "flat top"),
        top_d=m9(4.15, "flat top"),
        line_w=m9(0.8, "white line: 1.0 at its foot, 0.6 on top", 0.2),
        line_d=m9(3.6, "white line"),
    ),
    detail=[
        "A flat top with a white line, two long slopes to the left and the right.",
        "Every picture shows it in the middle place (ON).",
    ],
    build=["Prism with a trapezium outline, front and rear a little hollow.", "White line across the top."],
)
lever(
    "switch_curve",
    "CROSS FADER CURVE switch lever",
    (m9(5.3, "lever outline", 0.2), m9(6.3, "lever outline", 0.2)),
    hero(-0.3, "the lever ends just under the panel in two solved renders", 0.4),
    (m9(14.0, "window in the sunken plate"), m9(7.4, "window in the sunken plate"), m9(1.5, "corner of the window", 0.2)),
    m9(6.0, "three printed dots 3 mm apart", 0.3),
    3,
    [
        dict(inset=[[-0.9, -4], [-0.9, -2.4], [0, -1.0], [0.3, -0.6], [1.0, -0.3]], w=5.3, d=6.3, r=0.6),
        dict(box=[0.8, 4.8, 0.1], at=[0, 0, -0.36], colour="#f0f0f0"),
    ],
    [
        TOPV("sunken plate, window and lever"),
        ("HERO", "small lever with a white line in a sunken plate"),
        ("FRONT", "from the front"),
        ("FLAT", "from above"),
    ],
    dims=dict(line_w=m9(0.8, "white line: 1.0 at its foot", 0.2), line_d=m9(5.0, "white line")),
    detail=["The lever stays below the panel. Every picture shows it in the middle place."],
    build=["Small block with round edges and a white line across it."],
)
well(
    "well_curve",
    "Sunken plate of the CROSS FADER CURVE switch",
    *two(m9, 25.15, 15.4, "outer outline"),
    m9(2.61, "corner"),
    two(m9, 24.0, 14.0, "inner edge of the rim"),
    two(m9, 23.4, 13.4, "middle of the short slope", 0.4),
    two(m9, 23.0, 13.0, "floor outline"),
    hero(1.1, "floor level in the solved render", 0.4),
    [rect_hole(14.0, 7.4, 1.5)],
    [TOPV("nested outlines"), ("HERO", "sunken dark plate with a thin bright edge"), ("FRONT", "from the front")],
)
well(
    "well_mic",
    "Sunken plate of the MIC switch",
    *two(m9, 25.6, 14.6, "outer outline"),
    m9(2.91, "corner"),
    two(m9, 25.0, 14.0, "inner edge of the rim"),
    two(m9, 23.8, 13.4, "middle of the short slope", 0.4),
    two(m9, 23.0, 13.0, "floor outline"),
    hero(1.1, "floor level in the solved render", 0.4),
    [rect_hole(17.8, 7.6, 1.5)],
    [TOPV("nested outlines"), ("HERO", "grey plate with a bright raised edge line"), ("FLAT", "from above")],
)
CW = [[-10.41, 0.8], [10.41, 0.8], [9.31, 14.2], [9.0, 14.85], [8.31, 15.2], [-8.31, 15.2], [-9.0, 14.85], [-9.31, 14.2]]
CN = [[-4.45, 0.8], [4.45, 0.8], [3.13, 14.2], [2.95, 14.85], [2.51, 15.2], [-2.51, 15.2], [-2.95, 14.85], [-3.13, 14.2]]
shrink = lambda L, by: [[round(x - math.copysign(by, x), 2), round(z - (by if z > 10 else 0), 2)] for x, z in L]
FH = hero(15.2, "top face in two solved renders", 0.5)
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(cap=dict(w=T["F57"].w, d=T["F57"].h, h=FH, color="#1f1f20", finish="satin", line=True, line_color="#f0f0f0")),
    look=dict(type="channel_fader", style="fader_flat"),
    dims=dict(
        corner_r=m9(1.28, "corner of the foot outline", 0.2),
        top_w=m9(16.62, "top face"),
        top_d=m9(5.01, "top face"),
        edge_w=m9(18.62, "line where the round upper edge begins", 0.2),
        edge_d=m9(6.26, "line where the round upper edge begins", 0.2),
        edge_h=est(14.2, "the upper edge is a round of about 1 mm", 0.4),
        groove_w=m9(1.73, "groove of the white line"),
        line_w_top=front(1.33, "white line on the top, against the top face", 0.15),
        line_w_foot=front(0.8, "white line at the lower end", 0.15),
        base_above_panel=est(0.8, "thin dark gap under the cap on the renders", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=CW, d=10, within=dict(pts=CN, d=22, turn=90)),
            dict(box=[30, 1.73, 40], at=[0, 0, 0], cut=True),
            dict(pts=shrink(CW, 0.6), d=1.74, colour="#050506"),
            dict(
                pts=shrink(CW, 0.15),
                d=2.0,
                colour="#f2f2f2",
                within=dict(
                    pts=[[-0.4, 0.8], [0.4, 0.8], [0.665, 14.2], [0.665, 15.3], [-0.665, 15.3], [-0.665, 14.2]], d=24, turn=90
                ),
            ),
        ],
        base="the panel face",
        c="photo",
        src="HERO",
        tol=0.5,
    ),
    material="plastic",
    colour="#1f1f20",
    finish="satin black, white line over the top and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=m9(44.0, "scale 257.99 to 301.99")),
    refs=[
        TOPV("three nested outlines and the white line"),
        ("HERO", "tall wedge-shaped caps"),
        ("FRONT", "from the front"),
        ("FLAT", "from above"),
        ("MIX", "close, at an angle"),
    ],
    detail=[
        "The crossfader carries the same cap turned by 90 degrees: all its drawn edges are equal.",
        "A white blade lies in a groove 1.7 mm wide; it gets narrower toward the foot.",
    ],
    build=[
        "Wedge from 20.8 x 8.9 mm at the foot to 16.6 x 5.0 mm at the top, upper edges round 1 mm.",
        "Cut the groove, set the white blade into it.",
        "Stem 1.5 mm thick through the slot.",
    ],
)
P.part(
    "meter_window",
    "Level window",
    "lens",
    dict(
        w=m9(37.2, "outer outline"), d=m9(94.4, "outer outline"), h=hero(0.1, "flush with the panel: its edge shows no step", 0.2)
    ),
    look=dict(type="led_meter", style="led_bar_4col"),
    dims=dict(
        opening_w=m9(37.2, "outer outline"),
        opening_d=m9(94.4, "outer outline"),
        window_w=m9(36.6, "inner outline 345.8 to 382.4"),
        window_d=m9(91.9, "inner outline 199.29 to 291.19"),
        led_rows=m9(12, "rows counted, OVER to -24 dB", 0),
        led_pitch=m9(6.5145, "row to row", 0.01),
        leds_below_window_top=hero(1.0, "the lit bars shift against the window edge in the solved renders", 0.4),
        master_bar_w=m9(1.3, "one of the two bars", 0.05),
        master_bar_d=m9(4.35, "one bar", 0.05),
        channel_bar_w=m9(1.0, "four small lights in one row", 0.05),
        channel_bar_d=m9(4.35, "four small lights in one row", 0.05),
    ),
    light=dict(colour="red for OVER, orange for 9, 5, 3 and 1 dB, lime for 0 to -24 dB", count=120),
    material="smoked acrylic (est)",
    colour="#050505",
    finish="gloss black, white figures",
    refs=[TOPV("window with every light"), ("HERO", "lit window"), ("FLAT", "lit window from above"), ("MIX", "at an angle")],
    detail=[
        "MASTER has two bars side by side, one block for each row.",
        "CH1 and CH2 have one bar; each row of it is made of four small lights 0.94, 0.78, 0.79 and 0.94 mm long.",
    ],
    build=["Gloss plate flush with the panel.", "Emissive bars 1 mm below its face at the places of the leds list."],
)

# ---- USB strip, lamps -----------------------------------------------------------------------------------------------------------------
SMALL = [[4.135, -0.1], [4.01, 0.24], [3.70, 0.69], [2.8, 1.08], [1.5, 1.33], [0, 1.4]]
rkey(
    "key_strip",
    "TRACK MARK, USB1 STOP and USB2 STOP key",
    K(663.10, 54.6, 9.0).dia,
    K(663.10, 54.6, 8.27).dia,
    SMALL,
    q11(1.4, "highest point of the dome"),
    "#262627",
    [TOPV("plan circles"), BEHIND("foot and dome"), ("HERO", "dark domed keys on the gloss strip"), ("CUSB", "close up")],
    None,
    dims=dict(
        hole_edge_dia=m9(9.3, "edge of the hole at the panel"),
        shoulder_dia=K(663.10, 54.6, 8.02).dia,
        crown_dia=K(663.10, 54.6, 7.39).dia,
    ),
    finish="satin dark grey",
)
rkey(
    "key_master_rec",
    "MASTER REC / WAKE UP key",
    K(663.10, 26.1, 9.0).dia,
    K(663.10, 26.1, 8.27).dia,
    SMALL[:3] + [[2.9, 1.05], [1.55, 1.28], [0, 1.4]],
    q11(1.4, "highest point: the small window"),
    "#262627",
    [TOPV("plan circles"), BEHIND("foot, dome and window"), ("CUSB", "close up"), ("HERO", "dark key with a red window")],
    RED,
    lens=K(663.10, 26.1, 3.1).dia,
    style="round_unlit_led_dot",
    dims=dict(
        hole_edge_dia=m9(9.3, "edge of the hole at the panel"),
        shoulder_dia=K(663.10, 26.1, 8.02).dia,
        crown_dia=K(663.10, 26.1, 7.39).dia,
        window_inner_dia=K(663.10, 26.1, 2.6).dia,
    ),
    where="only the small round window in the middle",
    finish="satin dark grey, low dome",
)


def lid_outline(w, y0, y1, r):
    """lid seen from above: round corners at the rear, square ones at the front"""
    arc = lambda cx, cy, a0: [
        [round(cx + r * math.sin(math.radians(a)), 2), round(cy - r * math.cos(math.radians(a)), 2)]
        for a in range(a0, a0 + 91, 15)
    ]
    return [[-w / 2, y1], *arc(-w / 2 + r, y0 + r, -90), *arc(w / 2 - r, y0 + r, 0), [w / 2, y1]]


P.part(
    "usb_lid",
    "USB type A slot with its flap",
    "socket",
    dict(
        w=m9(22.0, "outer edge of the frame"),
        d=m9(20.1, "outer edge of the frame"),
        h=q11(2.3, "finger dome on the flap: highest point at z 79.92"),
    ),
    look=dict(type="socket", style="usb_a_flap"),
    dims=dict(
        opening_w=m9(22.8, "outer black line"),
        opening_d=m9(20.9, "outer black line"),
        opening_corner_r=m9(4.42, "corner of the outer line"),
        frame_inner_w=m9(19.8, "inner edge of the frame"),
        frame_inner_d=m9(17.9, "inner edge of the frame"),
        flap_w=m9(18.4, "flap"),
        flap_d=m9(12.9, "flap: from 8.22 mm behind the middle to 4.68 mm in front of it"),
        dome_w=m9(10.9, "finger dome at the front edge of the flap", 0.3),
        dome_d=m9(3.5, "finger dome", 0.3),
        ledge_d=m9(4.23, "ledge in front of the flap with the raised words 5V 1A"),
        ledge_below_face=est(1.3, "the ledge lies in the shadow of the flap", 0.7),
        socket_below_face=est(3.0, "the USB socket stands under the flap, no picture shows it open", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -3], [0, -0.05], [0.15, 0.1]], w=22.0, d=20.1, r=4.0, colour="#39393a"),
            dict(inset=[[0, 0], [0, 6]], w=19.8, d=17.9, r=3.0, at=[0, 0, -1.3], cut=True),
            dict(xy=lid_outline(18.6, -8.4, 4.68, 2.4), h=1.3, at=[0, 0, -1.3], colour="#2c2c2d"),
            dict(ball=15.6, at=[0, 7.17, -12.79], colour="#2c2c2d", within=dict(box=[14, 8, 12], at=[0, 0.68, -1.3])),
        ],
        base=FACE,
        c="drw",
        src="M9",
        tol=0.3,
    ),
    material="plastic",
    colour="#2c2c2d",
    finish="satin dark grey, fine grain",
    refs=[
        TOPV("frame, flap, dome and raised words"),
        BEHIND("the dome stands out over the skyline"),
        ("CUSB", "close up from above"),
        ("HERO", "at an angle"),
    ],
    standard="usb_a_receptacle",
    detail=[
        "A hinged flap closes the slot; at its front edge a half-round dome gives the finger a grip. The dome is cut off flat at the front edge.",
        "In front of the flap lies a lower ledge with raised words 5V 1A in the same dark grey.",
    ],
    build=[
        "Frame, pocket, flap, ledge.",
        "Finger dome: part of a ball of 7.8 mm radius, cut flat at the front edge of the flap.",
        "Raised words on the ledge, 0.2 mm high.",
    ],
    unknown=["socket under the flap", "level of the ledge"],
)
P.part(
    "usb_lamp",
    "USB light bar",
    "lamp",
    dict(
        w=flat(16.0, "lit length, fading out at both ends", 0.5),
        d=flat(1.7, "lit depth 38.25 to 39.95", 0.2),
        h=est(0.05, "light behind the gloss face, flush", 0.05),
    ),
    look=dict(type="lamp", style="line"),
    dims=dict(
        guide_w=m9(15.0, "light guide drawn under the strip"),
        guide_d=m9(3.0, "light guide drawn under the strip, 39.59 to 42.59"),
        full_light_w=flat(8.0, "evenly bright middle", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.0, 1.7, 0.05], colour="#ff2a1c", glow=1.0),
            dict(box=[12.0, 1.7, 0.04], colour="#c4200f", glow=0.6),
            dict(box=[16.0, 1.7, 0.03], colour="#5c1008", glow=0.3),
        ],
        base="the panel face",
        c="photo",
        src="FLAT",
        tol=0.5,
    ),
    light=dict(colour="red", where="bright in the middle, fades out over 4 mm at both ends"),
    material="window in the gloss strip",
    colour="#ff2a1c",
    finish="glows through the black gloss",
    refs=[TOPV("light guide under the strip"), ("CUSB", "close up"), ("HERO", "at an angle")],
    detail=[
        "The drawing shows the light guide 2 mm nearer to the player than the renders show the light; the place here is that of the renders."
    ],
    build=["Emissive bar flush with the strip, brightness falling to both ends."],
)
P.part(
    "lamp_talkover",
    "TALK OVER lamp",
    "lamp",
    dict(
        w=flat(2.4, "lit field 213.8 to 216.2", 0.2),
        d=flat(1.7, "lit field 26.0 to 27.7", 0.2),
        h=est(0.05, "flush light window", 0.05),
    ),
    look=dict(type="lamp", style="window"),
    light=dict(colour="red", where="whole window"),
    material="window in the gloss strip",
    colour="#da0701",
    finish="glows through the black gloss",
    refs=[("FLAT", "red window beside the words TALK OVER"), ("HERO", "at an angle"), ("VMIC", "numbered strip")],
    build=["Emissive rectangle flush with the strip."],
)

# ---- screen housing: everything on it stands at right angles to the sloping face ------------------------------------------------------------
HX, HYM = 364.1, 35.25  # middle of its bay in the case; the housing sticks out behind it
YZ = lambda L: [
    [round(float(y) - HYM, 2), round(float(z) - 51.0, 2)] for y, z in L
]  # side outline: first number toward the player (turn 90)
WALL = lambda z: -47.84 + (z - 73.9) * 7.74 / 30.3  # rear wall: plan y at a level z
GLOSS = [(66.6, 77.45), (-39.55, 103.98), (WALL(103.6), 103.6), (WALL(75.4), 75.4), (66.6, 70.0)]  # gloss shell, side view
BASE = [
    (WALL(75.4), 75.4),
    (-47.84, 73.9),
    (-47.6, 71.3),
    (-34.5, 60.6),
    (-30.6, 59.3),
    (2.1, 51.0),
    (2.1, 60.0),
    (66.6, 70.0),
]  # grained base under it
CR = 5.7  # round rear corners
RIM = 1.3  # painted rim round the gloss sheet
SF = (261.4, 108.7)  # sheet along x and along the slope
sx = lambda x: round(x - 364.1, 2)
sy = lambda s: round(SF[1] / 2 - s, 2)  # local place on the sheet: + toward the player; s counts from the front edge
LKS = [
    ("rekordbox", "rekordbox", -14.33, WHITE, "white"),
    ("midi", "MIDI", 4.59, ORANGE, "orange"),
    ("usb1", "USB1", 23.52, LIME, "lime"),
    ("usb2", "USB2", 42.43, LIME, "lime"),
]
RKS = [("quantize", "QUANTIZE", -13.76), ("deck12", "DECK1/2", 5.15), ("time_mode", "TIME MODE", 24.07)]
sof = lambda y: (HY1 - float(y)) / COS  # plan y on the sheet -> length along the slope


def frame_hole(x, y, w, d):
    return [[round(sx(x) + u * w / 2, 2), round(sy(sof(y)) + v * d / 2, 2)] for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


SHEET = est(1.5, "thickness of the clear sheet, only its edge is seen", 0.5)


def sheet_outline(r=5.0):
    w, d = SF[0] / 2, SF[1] / 2
    arc = lambda cx, a0: [
        [round(cx + r * math.sin(math.radians(a)), 2), round(-d + r - r * math.cos(math.radians(a)), 2)]
        for a in range(a0, a0 + 91, 15)
    ]
    return [[-w, d], *arc(-w + r, -90), *arc(w - r, 0), [w, d]]


KEYL, KEYR = (25.85, 8.85, 1.1), (22.85, 8.35, 1.1)
HOLES = [frame_hole(259.55, y, KEYL[0], KEYL[1]) for _, _, y, _, _ in LKS] + [
    frame_hole(468.85, y, KEYR[0], KEYR[1]) for _, _, y in RKS
]
key_cut = lambda x, y, k: dict(box=[k[0], k[1], 12.0], r=k[2], at=[sx(x), 0, 0], cut=True)


def across(x, y, s_up, w, d, h, r=0.6):
    """a box that stands at right angles to the slope, as a solid of the housing: its middle lies s_up above the face"""
    py, pz = on_face(sof(y), s_up)
    return dict(box=[w, d, h], r=r, at=[sx(x), round(py - HYM, 2), round(pz - 51.0, 2)], axis=[0, SIN, COS], cut=True)


def housing_body(outline, colour, lean):
    """one side outline pulled across the width with two round rear corners: a narrow full block, a wide block without the corners, two round posts"""
    prism = lambda pts, d: dict(pts=YZ(pts), d=d, turn=90)
    sides = dict(inset=[[0, 0], [0, 22], [0.28, 28.5], [0.75, 53.4]], w=265.4, d=230, r=0.3, at=[0, 0, -0.1])
    off = CR * (1.0321 if lean else 1.0)
    wall = lambda z: (WALL(z) if lean else -47.84) + off
    box = [(66.6, 200), (wall(200), 200), (wall(40), 40), (66.6, 40)]
    post = dict(
        rz=[[0, -30], [CR, -30], [CR, 60], [0, 60]],
        axis=[0, 0.2475, 0.9689] if lean else [0, 0, 1],
        colour=colour,
        within=[prism(outline, 265.4), sides],
    )
    return [
        dict(prism(outline, 265.4 - 2 * CR), colour=colour),
        dict(prism(outline, 265.4), colour=colour, within=[prism(box, 266), sides]),
        *[dict(post, at=[sg * (132.7 - CR), round(wall(75.4) - HYM, 2), 24.4]) for sg in (-1, 1)],
    ]


P.part(
    "screen_housing",
    "Screen housing",
    "chassis",
    dict(
        w=m9(265.4, "foot 231.4 to 496.8"),
        d=m9(114.44, "rear foot -47.84 to front edge 66.6"),
        h=q11(53.2, "underside 51.0 to the top edge 104.2"),
    ),
    dims=dict(
        top_w=m9(263.0, "rim 232.1 to 495.1", 0.2),
        opening_w=m9(267.6, "bay in the case 230.3 to 497.9"),
        opening_d=est(63.7, "bay in the case, from its rear wall to the front edge of the housing", 0.8),
        tilt_deg=q11(TILT, "rises 26.65 mm over 106.7 mm", 0.1),
        rear_top_y=m9(HY0, "top rear edge"),
        rear_foot_y=m9(HYR, "foot of the rear wall"),
        rear_wall_z0=q11(73.6, "dark line under the gloss field"),
        screw_hole_dia=q11(
            8.4,
            "three round holes in the steep underside at x 254.1, 364.1 and 474.1; two of 8.73 in the flat one at x 304.09 and 424.09",
            0.2,
        ),
        underside_steps=rear(40.0, "underside rises to the rear in two steps: 14 degrees, then 40 to 46 degrees", 4),
        side_lean=m9(0.7, "each side leans in from the foot to the rim", 0.2),
        corner_r=m9(5.0, "rear corners", 0.7),
        rim_w=m9(1.3, "painted rim round the gloss sheet"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            *housing_body(GLOSS, "#0a0a0b", True),
            *housing_body(BASE, "#2b2b2c", False),
            across(364.1, HY1 - COS * 54.35, 0.02 - float(SHEET), SF[0] + 0.1, SF[1] + 0.1, 4.0, r=0.3),
            *[across(259.55, y, -5.0, KEYL[0] - 0.1, KEYL[1] - 0.1, 6.0) for _, _, y, _, _ in LKS],
            *[across(468.85, y, -5.0, KEYR[0] - 0.1, KEYR[1] - 0.1, 6.0) for _, _, y in RKS],
            *[
                dict(
                    cyl=[8.4, 9],
                    at=[sx(x), round(-43.4 - HYM + 0.633 * 4, 2), round(67.85 - 51.0 + 0.7745 * 4, 2)],
                    axis=[0, -0.633, -0.7745],
                    cut=True,
                )
                for x in (254.1, 364.1, 474.1)
            ],
            *[
                dict(
                    cyl=[8.73, 9],
                    at=[sx(x), round(-22.2 - HYM + 0.246 * 4, 2), round(57.17 - 51.0 + 0.969 * 4, 2)],
                    axis=[0, -0.246, -0.969],
                    cut=True,
                )
                for x in (304.09, 424.09)
            ],
        ],
        base="its lowest point, 51.0 mm above the desk",
        c="drw",
        src="Q11",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="plastic (est)",
    colour="#0a0a0b",
    finish="mirror gloss black on the rear wall, the round corners, both sides and the rim; the base below the line at 75.4 mm is fine grained dark grey #2b2b2c",
    refs=[
        BEHIND("rear wall, underside and side outline"),
        TOPV("plan"),
        ("HERO", "gloss right side and the overhang behind the case"),
        ("REAR", "gloss rear wall, grained underside with its holes"),
        ("ANGLE", "from the front left"),
    ],
    detail=[
        "x and y of this piece name the middle of its bay in the case (364.1, 35.25); the body itself reaches 83 mm behind that point.",
        "It overhangs the case by 47.8 mm at the rear. Five deep round holes for screws open in its underside.",
        "The maker shows its name on the rear wall: that zone stays blank.",
    ],
    build=[
        "Pull the side outline across the width, let the two sides lean in by 0.7 mm.",
        "Round the two rear corners, 5.7 mm, along the leaning wall.",
        "Two materials: gloss shell above, grained base below.",
        "Cut the seat of the gloss sheet 1.5 mm deep into the slope.",
        "Cut the screw holes into the underside.",
    ],
    unknown=["the hidden front part under the plates", "inside"],
)
P.part(
    "screen_window",
    "Gloss sheet over the screen",
    "lens",
    dict(w=m9(SF[0], "sheet 233.4 to 494.8"), d=m9(SF[1], "along the slope: plan 105.47 / cos 14 degrees", 0.2), h=SHEET),
    dims=dict(
        corner_r=m9(5.0, "two rear corners round, the two front corners square", 0.6),
        clear_w=m9(159.0, "clear field in the back print, 284.6 to 443.6"),
        clear_d=m9(87.82 / COS, "clear field along the slope", 0.2),
        left_key_opening_w=m9(KEYL[0], "four openings"),
        left_key_opening_d=m9(KEYL[1], "along the slope"),
        right_key_opening_w=m9(KEYR[0], "three openings"),
        right_key_opening_d=m9(KEYR[1], "along the slope"),
        key_opening_r=m9(1.1, "corners of the openings", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=sheet_outline(),
                h=round(float(SHEET), 2),
                holes=[*HOLES, frame_hole(364.1, HY1 - COS * 51.0, 159.0, 87.82 / COS)],
                colour="#060607",
            ),
            dict(box=[159.0, round(87.82 / COS, 2), round(float(SHEET), 2)], at=[0, sy(51.0), 0], colour="#101114", alpha=0.12),
        ],
        base="its underside",
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="panel"),
    material="clear acrylic sheet, printed black on its back (seen on the spare part)",
    colour="#060607",
    finish="mirror gloss black, clear over the screen",
    refs=[
        TOPV("outline, clear field and seven openings"),
        ("CSCREEN", "close up from above"),
        ("HERO", "one level gloss face at an angle"),
        ("FLAT", "from above"),
    ],
    detail=[
        "One sheet covers the whole face: no step and no bezel round the screen.",
        "The words - DECK and - AUTO CUE are printed on the sheet beside the right keys.",
    ],
    build=["Outline with two round rear corners.", "Seven openings for the keys.", "Leave the print open over the screen."],
)
P.part(
    "screen",
    "Colour screen, 7 inch",
    "display",
    dict(
        w=m9(157.0, "second outline of the clear field"),
        d=m9(85.88 / COS, "second outline of the clear field, along the slope", 0.2),
        h=est(3.0, "thickness of the panel", 1.5),
    ),
    dims=dict(
        diagonal_inch=pub(7.0, "Q18", "7-inch class"),
        picture_w=m9(155.4, "picture 286.4 to 441.8"),
        picture_d=m9(84.33 / COS, "picture along the slope", 0.2),
        below_face=SHEET,
    ),
    look=dict(type="display", style="lcd_tilted"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[157.0, round(85.88 / COS, 2), 2.95], colour="#1c1d20"),
            dict(box=[155.4, round(84.33 / COS, 2), 0.05], at=[0, 0, 2.95], colour="#0a1018", glow=0.6),
        ],
        base="its underside",
        c="drw",
        src="M9",
        tol=0.3,
    ),
    material="glass",
    colour="#0a1018",
    finish="colour picture behind the gloss sheet",
    light=dict(colour="colour picture", where="whole glass"),
    refs=[
        TOPV("clear field and picture edge"),
        ("CSCREEN", "close up with a picture"),
        ("M18", "what each part of the picture means"),
        ("HERO", "at an angle"),
    ],
    detail=[
        "The manual names no touch function: all input runs over keys and the rotary selector.",
        "Example picture: top row AUTO PLAY, ZOOM and GRID, QUANTIZE; left column with both decks; two blue waveforms; box BEAT EFFECTS at the right; two deck fields below with track name, time, TEMPO, BPM and an overview wave.",
    ],
    build=["Glass plate right under the sheet, parallel to the slope.", "Emissive picture."],
)
KU = hero(1.45, "top of the keys above the sheet in two solved renders", 0.15)
SREF = [
    TOPV("nested outlines"),
    ("CSCREEN", "close up from above"),
    ("HERO", "keys beside the screen at an angle"),
    ("MIX", "close, at an angle"),
]
for col, n, light in (("white", "rekordbox", WHITE), ("orange", "MIDI", ORANGE), ("lime", "USB1, USB2", LIME)):
    fkey(
        "key_source_" + col,
        f"Key left of the screen ({n})",
        KEYL,
        (24.8, 7.85),
        (24.55, 7.52),
        (23.5, 6.47),
        (22.49, 5.49),
        KU,
        f"{col} sides, black top",
        SREF,
        light,
        sh=0.6,
        finish="gloss print",
        down=-2.5,
    )
fkey(
    "key_screen",
    "Key right of the screen (QUANTIZE, DECK1/2, TIME MODE)",
    KEYR,
    (21.82, 7.92),
    (21.52, 7.02),
    (20.48, 5.98),
    None,
    KU,
    "#1d1d1e",
    SREF,
    None,
    sh=0.6,
    finish="satin black, white letters",
    down=-2.5,
)

# ---- case, lower box, feet ------------------------------------------------------------------------------------------------------------------
CXM, CYM = 364.1, 182.015
RCX0, RCX1 = 81.33, 646.87  # recess for the socket panel in the rear wall
FAC = dict(x0=31.95, x1=90.26, z1=66.7, y=362.66)  # flat field for the headphone sockets in the front wall
FACET = [
    [FAC["x0"], 36],
    [FAC["x0"], 39],
    [33.2, 60.0],
    [34.3, 63.6],
    [36.6, 65.8],
    [40.0, 66.7],
    [82.0, 66.7],
    [85.4, 65.8],
    [87.6, 63.6],
    [88.8, 60.0],
    [FAC["x1"], 39],
    [FAC["x1"], 36],
]
P.part(
    "case",
    "Main case",
    "chassis",
    dict(w=W, d=D, h=H - SLAB),
    dims=dict(
        corner_r=m9(5.0, "vertical corners", 0.3),
        side_lean=m9(2.1, "each wall leans in from the lower edge to the rim"),
        lower_edge=q11(0.33, "small bevel at the lower edge"),
        rim_edge=m9(1.0, "rim between the outer top line at 2.1 and the plate at 3.1 mm", 0.1),
        cover_pocket_w=m9(721.6, "inner edge of the rim"),
        cover_pocket_d=m9(357.4, "inner edge of the rim"),
        rear_recess_x0=q11(RCX0, "recess in the rear wall, mirrored from the other end", 0.5),
        rear_recess_x1=q11(RCX1, "recess in the rear wall"),
        rear_recess_top_z=q11(51.0, "recess in the rear wall"),
        rear_recess_corner_r=q11(4.0, "its two upper corners", 0.3),
        housing_bay_x0=m9(230.3, "bay for the screen housing"),
        housing_bay_x1=m9(497.9, "bay for the screen housing"),
        housing_bay_y1=m9(67.1, "bay for the screen housing"),
        phones_field_x0=q11(31.95, "flat field in the front wall, lower end"),
        phones_field_x1=front(90.26, "flat field in the front wall, lower end", 0.3),
        phones_field_top_z=q11(66.7, "upper edge of the flat field"),
        phones_field_depth=m9(1.37, "the field stands upright at y 362.66 while the wall leans: deepest at its lower edge"),
        front_lower_edge_r=q11(3.0, "the front wall turns under in a small curve, lines at 38.0 to 40.5", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.33, 0], [0, 0.33], [2.1, 40.1]], w=728.2, d=364.03, r=5.0),
            dict(box=[721.6, 357.4, 60], r=4.0, at=[0, 0, 4.0], cut=True),
            dict(box=[267.6, 87.1, 60], at=[0, round(23.55 - CYM, 3), 13.5], cut=True),
            dict(
                pts=[
                    [RCX0 - CXM, -1],
                    [RCX0 - CXM, 9.5],
                    [RCX0 - CXM + 1.2, 12.3],
                    [RCX0 - CXM + 4, 13.5],
                    [RCX1 - CXM - 4, 13.5],
                    [RCX1 - CXM - 1.2, 12.3],
                    [RCX1 - CXM, 9.5],
                    [RCX1 - CXM, -1],
                ],
                d=60,
                at=[0, -CYM, 0],
                cut=True,
            ),
            dict(
                pts=[[round(x - CXM, 2), round(z - 37.5, 2)] for x, z in FACET],
                d=10,
                at=[0, round(FAC["y"] + 5 - CYM, 3), 0],
                cut=True,
            ),
        ],
        base="underside of the case, 37.5 mm above the desk",
        c="drw",
        src="M9",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour="#2b2b2c",
    finish="fine grained dark grey, slightly metallic",
    refs=[
        TOPV("outer outline, rim and bay"),
        BEHIND("walls, underside and recess"),
        ("HERO", "front wall and right end"),
        ("REAR", "rear wall"),
        ("BANNER", "front wall and the headphone field"),
        ("ANGLE", "front wall and left end"),
    ],
    detail=[
        "All four walls lean in by 2.1 mm toward the top.",
        "Only the rim, 1 mm wide, shows round the plates.",
        "The headphone field is a flat upright cut into the leaning front wall: 1.4 mm deep below, nothing at its upper edge.",
        "The rear wall is cut away where the screen housing stands.",
    ],
    build=[
        "Rounded box with leaning walls.",
        "Hollow it from above, 3.3 mm walls at the rim.",
        "Cut the bay for the screen housing, the recess for the socket panel and the flat headphone field.",
        "Let the plates into the top.",
    ],
    unknown=["wall thickness", "inside", "maker logo on the left end wall: no picture shows that end"],
)
SCR = [609.5, 530.7, 501.4, 474.1, 404.1, 324.1, 254.1, 226.7, 196.6, 134.6]
SPX0, SPX1, SPZ0, SPZ1 = 82.67, 645.5, 6.77, 50.0
YF, YP = est(1.3, "rear face of the lower box: it lies a little behind the edge of the recess", 0.8), est(
    2.3, "the panel lies in a shadow line inside its frame; no picture shows the depth", 1.0
)
LBD = est(300.0, "its front end is hidden on every picture; it has to end behind the front edge", 40)
LBC = 1.3 + 150.0  # middle of the lower box along y
lx, lz, ly = (lambda x: round(x - CXM, 2)), (lambda z: round(z - 2.8, 2)), (lambda y: round(y - LBC, 2))
P.part(
    "lower_box",
    "Lower box between the feet, with the frame for the socket panel",
    "chassis",
    dict(
        w=q11(579.32, "at the top 74.44 to 653.76", 0.3), d=LBD, h=q11(48.2, "z 2.8 to 51.0 at the rear; 37.5 further in front")
    ),
    dims=dict(
        w_bottom=q11(564.8, "z 2.8, 81.69 to 646.5"),
        corner_r=q11(4.0, "lower edges", 0.5),
        side_lean=q11(3.28, "from 74.44 at the top to 77.72 at z 6.38"),
        rear_block_h=q11(13.5, "part that stands in the recess of the case"),
        middle_w=q11(608.8, "between the front and the rear feet it is wider: 59.7 to 668.5", 1.5),
        panel_opening_w=q11(563.6, "opening for the socket panel", 0.4),
        panel_opening_d=q11(43.9, "opening for the socket panel", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[
                    [lx(74.44), 34.7],
                    [lx(77.72), 3.58],
                    [lx(78.4), 1.6],
                    [lx(79.7), 0.5],
                    [lx(81.69), 0],
                    [lx(646.51), 0],
                    [lx(648.5), 0.5],
                    [lx(649.8), 1.6],
                    [lx(650.48), 3.58],
                    [lx(653.76), 34.7],
                ],
                d=300,
            ),
            dict(
                pts=[[lx(59.7), 34.7], [lx(59.7), 0.6], [lx(62.0), 0], [lx(666.2), 0], [lx(668.5), 0.6], [lx(668.5), 34.7]],
                d=211,
                at=[0, ly(181.5), 0],
            ),
            dict(box=[565.0, 12.0, 14.0], r=0.3, at=[0, ly(1.3 + 6.0), 34.1]),
            dict(box=[552.0, 292.0, 60.0], at=[0, 0, 3.0], cut=True),
            dict(box=[563.6, 20.0, 43.9], at=[lx((SPX0 + SPX1) / 2), ly(4.0), lz(6.35)], cut=True),
            *[
                dict(
                    pts=[
                        [lx(x) - 4.2, 47.4],
                        [lx(x) - 4.2, 43.0],
                        [lx(x) - 3.0, 40.0],
                        [lx(x), 38.9],
                        [lx(x) + 3.0, 40.0],
                        [lx(x) + 4.2, 43.0],
                        [lx(x) + 4.2, 47.4],
                    ],
                    d=2.0,
                    at=[0, ly(2.5), 0],
                )
                for x in SCR
            ],
        ],
        base="its underside, 2.8 mm above the desk",
        c="drw",
        src="Q11",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour="#2b2b2c",
    finish="fine grained dark grey",
    refs=[
        BEHIND("outline between the feet, panel frame and screw tabs"),
        ("REAR", "grey frame round the socket panel"),
        ("HERO", "dark box in the shade under the front edge"),
    ],
    detail=[
        "Its rear face is the grey frame round the socket panel; ten tabs with round ends hang from its upper edge, each with a cross-head screw.",
        "Beside the feet it is 579 mm wide, between the front and rear feet 609 mm.",
    ],
    build=[
        "Pull the outline along the depth, add the wider middle and the higher rear block.",
        "Hollow it, open the rear for the panel.",
        "Ten screw tabs at the upper edge of the opening.",
    ],
    unknown=["front end and underside: no picture shows them", "openings for air"],
)
P.part(
    "foot",
    "Foot: metal-look cylinder on a rubber pad",
    "foot",
    dict(dia=q11(67.0, "cylinder"), h=SLAB),
    dims=dict(
        sleeve_z0=q11(7.5, "lower end of the sleeve"),
        sleeve_z1=q11(30.5, "upper end of the sleeve"),
        upper_ring_dia=q11(65.0, "plastic ring above and below the sleeve"),
        seat_dia_low=q11(58.0, "z 31.5"),
        seat_dia_top=q11(64.9, "z 37.5"),
        lower_cone_dia_top=q11(48.0, "z 7.0"),
        lower_cone_dia_low=q11(35.6, "z 0.8"),
        pad_dia=q11(18.0, "rubber pad"),
        pad_h=q11(0.8, "rubber pad"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [9.0, 0], [9.0, 0.8], [0, 0.8]], colour="#8a8a88"),
            dict(rz=[[0, 0.8], [17.8, 0.8], [24.0, 7.0], [32.5, 7.0], [33.2, 7.5], [0, 7.5]], colour="#19191a"),
            dict(rz=[[0, 7.5], [33.2, 7.5], [33.5, 7.8], [33.5, 30.2], [33.2, 30.5], [0, 30.5]], colour="#b9b7b2", metal=True),
            dict(
                rz=[[0, 30.5], [33.0, 30.5], [32.5, 31.0], [23.0, 31.0], [23.0, 31.5], [29.0, 31.5], [32.45, 37.5], [0, 37.5]],
                colour="#19191a",
            ),
        ],
        base="the desk",
        c="drw",
        src="Q11",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="metal look sleeve on plastic, rubber pad",
    colour="#b9b7b2",
    finish="brushed round, bright nickel",
    refs=[
        BEHIND("two feet from behind"),
        ("REAR", "bright sleeve"),
        ("HERO", "two feet under the front edge"),
        ("BANNER", "feet from the front"),
    ],
    build=["Revolve the four stacked pieces.", "Brushed finish round the sleeve."],
    detail=["The upper cone fills the gap between the sleeve and the case."],
)
P.part(
    "stud",
    "Small stud in the middle of the underside",
    "foot",
    dict(dia=q11(10.6, "flange 358.8 to 369.4", 0.3), h=q11(1.8, "z 1.0 to 2.8")),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2.33, 0], [4.0, 0.4], [4.5, 0.5], [4.7, 1.14], [5.3, 1.5], [5.3, 1.8], [0, 1.8]],
        base="its lowest point, 1.0 mm above the desk",
        c="drw",
        src="Q11",
        tol=0.15,
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0f0f10",
    finish="matt",
    refs=[BEHIND("small dome in the middle of the lower edge"), ("REAR", "the same place")],
    build=["Low turned dome."],
    detail=["It ends 1 mm above the desk: it only touches when the case bends."],
    unknown=["place along the depth"],
)
P.part(
    "top_cover",
    "Top plates (two deck plates, mixer plate, two gloss strips)",
    "plate",
    dict(
        w=m9(721.4, "plate edges 3.4 to 724.8"),
        d=m9(357.2, "plate edges 3.4 to 360.6", 0.2),
        h=est(1.5, "sheet and cover together, hidden", 0.8),
    ),
    dims=dict(
        deck_left_x0=m9(3.8, "plate edge"),
        deck_left_x1=m9(253.3, "plate edge"),
        mixer_x0=m9(255.8, "plate edge"),
        mixer_x1=m9(472.4, "plate edge"),
        deck_right_x0=m9(474.8, "plate edge"),
        deck_right_x1=m9(724.3, "plate edge"),
        plates_y0=m9(68.8, "rear edge of the three brushed plates"),
        plates_y1=m9(360.39, "front edge of the three brushed plates"),
        strip_left_x0=m9(3.4, "gloss strip"),
        strip_left_x1=m9(229.8, "gloss strip"),
        strip_right_x0=m9(498.4, "gloss strip"),
        strip_right_x1=m9(724.8, "gloss strip"),
        strips_y0=m9(3.4, "rear edge of the gloss strips"),
        strips_y1=m9(66.8, "front edge of the gloss strips"),
        seam_w=m9(2.4, "between two plates 253.3 to 255.8: a rib 1.0 mm wide with a gap on both sides", 0.2),
        corner_r=m9(3.5, "outer corners", 0.4),
    ),
    look=dict(type="plate"),
    material="brushed metal look sheets and gloss plastic (est)",
    colour="#1c1c1d",
    finish="decks and mixer brushed black, hairlines left to right; the two strips at the rear mirror gloss black",
    refs=[
        TOPV("plan with every seam and opening"),
        ("FLAT", "brushed plates and gloss strips"),
        ("HERO", "seams at an angle"),
        ("CPADS", "close up of the brushed plate"),
    ],
    detail=[
        "Five plates lie side by side: left deck, mixer, right deck, the microphone strip at the rear left and the USB strip at the rear right.",
        "A thin raised rib runs in the gap between two plates.",
    ],
    build=[
        "Flat sheet at the level of the rim with every opening.",
        "Cut it into five plates along the seams of the drawing.",
        "Brushed finish on three plates, mirror gloss on two.",
    ],
    unknown=["thickness"],
)

# ---- rear pieces: x runs to the right as seen from behind, y down, height outward ---------------------------------------------------------------
RS = lambda what: ("REAR", what)
sxr = lambda x: round((SPX0 + SPX1) / 2 - x, 2)
szr = lambda z: round((SPZ0 + SPZ1) / 2 - z, 2)
hole_r = lambda x, z, dia: dict(cyl=[dia, 4], at=[sxr(x), szr(z), -1], cut=True)
hole_b = lambda x0, x1, z0, z1, r: dict(
    box=[round(x1 - x0, 2), round(z1 - z0, 2), 4], r=r, at=[sxr((x0 + x1) / 2), szr((z0 + z1) / 2), -1], cut=True
)
RCAX = [("master2", 569.4), ("ch2", 511.0), ("ch1", 218.59)]
PANEL_CUTS = [
    *[hole_r(x, 45.75, 9.2) for x in SCR],
    *[hole_b(x - 4.6, x + 4.6, 45.75, 52, 0) for x in SCR],
    *[hole_r(x, 25.7, 22.3) for x in (622.6, 596.6)],
    *[hole_b(x - 4.0, x + 4.0, 34, 38.8, 0.4) for x in (622.6, 596.6)],
    *[hole_r(x, z, 14.7) for _, x in RCAX for z in (33.7, 19.7)],
    *[hole_b(x - 4.1, x + 4.1, 20, 33, 0) for _, x in RCAX],
    *[hole_r(x, 19.7, 13.6) for x in (549.7, 530.7, 196.59)],
    hole_r(167.59, 28.2, 26.4),
    hole_r(364.09, 32.0, 16.4),
    hole_b(483.4, 494.6, 14.0, 22.1, 1.8),
    hole_b(234.9, 246.1, 14.2, 22.1, 1.8),
    hole_b(471.3, 476.85, 26.9, 36.1, 0.5),
    hole_b(425.7, 445.4, 22.3, 37.6, 0.5),
    hole_b(282.5, 296.6, 22.3, 35.5, 0.8),
    hole_r(289.55, 37.0, 8.3),
    hole_b(97.0, 128.1, 16.7, 39.7, 2.5),
]
P.part(
    "socket_panel",
    "Socket panel on the rear",
    "panel",
    dict(w=q11(562.83, "x 82.67 to 645.5"), d=q11(43.23, "z 6.77 to 50.0"), h=est(1.0, "sheet thickness, hidden", 0.5)),
    dims=dict(
        corner_r=q11(3.0, "corners", 0.3), below_rear_edge=YP, notch_w=rear(9.2, "round notch for each of the ten screws", 0.3)
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[562.83, 43.23, 1.0], r=3.0), *PANEL_CUTS],
        base="its inner face",
        c="drw",
        src="Q11",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="sheet (est)",
    colour="#121213",
    finish="black, coarse grain that glitters",
    refs=[
        BEHIND("outline and every opening"),
        RS("grained black panel"),
        ("M6", "sockets with their names"),
        ("VDJ", "numbered rear"),
    ],
    build=["Rounded plate, cut the openings and the ten notches at the upper edge.", "Coarse grain in the bump map."],
)
P.part(
    "panel_screw",
    "Cross-head screw of the socket panel",
    "screw",
    dict(dia=rear(6.1, "head", 0.2), h=est(1.4, "low round head", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.05, 0], [2.9, 0.5], [2.2, 1.05], [1.0, 1.35], [0, 1.4]]),
            dict(box=[3.4, 0.75, 2], at=[0, 0, 0.7], cut=True),
            dict(box=[0.75, 3.4, 2], at=[0, 0, 0.7], cut=True),
        ],
        base="under the head",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8c8c8c",
    finish="bright",
    refs=[RS("ten screws along the upper edge"), ("Q11", "round heads")],
    build=["Low round head with a cross."],
)


def socket(id, name, size, dims, solids, refs, type="socket", style=None, kind="socket", **kw):
    P.part(
        id,
        name,
        kind,
        size,
        dims=dims,
        profile=dict(
            kind="solids",
            solids=solids,
            base="the face of the socket panel; minus = into the panel",
            c="photo",
            src="REAR",
            tol=0.6,
        ),
        look=dict(type=type, style=style),
        refs=refs,
        **kw,
    )


DEPTH = lambda v, tol=2.0: est(v, "usual depth of such a socket; straight views show no depth", tol)
socket(
    "xlr_out",
    "XLR plug socket (MASTER1)",
    dict(dia=q11(22.0, "round flange"), h=est(0.2, "flush with the panel", 0.4)),
    dict(
        opening_dia=q11(15.0, "round opening"),
        latch_w=rear(7.8, "notch for the latch above"),
        latch_h=rear(2.2, "notch for the latch above"),
        pin_dia=rear(2.2, "gold pins", 0.3),
        pin_pitch_r=rear(4.0, "each pin from the middle"),
        depth=DEPTH(14.0),
    ),
    [
        dict(rz=[[7.5, -14], [11.0, -14], [11.0, 0.05], [10.8, 0.2], [7.7, 0.2], [7.5, 0], [7.5, -14]], colour="#3a3a3b"),
        dict(cyl=[15.2, 1.0], at=[0, 0, -14.5], colour="#050506"),
        dict(box=[7.8, 3.6, 9.0], r=0.4, at=[0, -11.2, -9.0], colour="#1b1b1c"),
        *[
            dict(rz=[[0, 0], [1.15, 0], [1.15, 9.0], [0.7, 9.6], [0, 9.8]], at=[x, y, -13.6], colour="#e6bd62", metal=True)
            for x, y in ((-4, 0), (4, 0), (0, 4))
        ],
    ],
    [BEHIND("two circles, latch notch and pins"), RS("grey ring, black inside, three gold pins"), ("VMIC", "numbered rear")],
    style="xlr_male",
    standard="xlr_male_pcb_neutrik_a",
    material="plastic, gold pins",
    colour="#3a3a3b",
    finish="satin dark grey ring, black inside",
    build=["Ring flush with the panel, hollow inside.", "Three pins: left, right and below.", "Notch for the latch at the top."],
)


def rca(col, y):
    return [
        dict(
            rz=[
                [0, -7.6],
                [6.3, -7.6],
                [6.3, -7.1],
                [5.4, -6.7],
                [4.6, -5.8],
                [4.15, -4.6],
                [4.15, -0.5],
                [3.95, -0.3],
                [3.65, -0.3],
                [3.65, -1.0],
                [0, -1.0],
            ],
            at=[0, y, 0],
            colour="#b8b8b6",
            metal=True,
        ),
        dict(
            rz=[[1.6, -2.5], [3.66, -2.5], [3.66, -0.55], [3.2, -0.45], [2.2, -0.75], [1.6, -1.4], [1.6, -2.5]],
            at=[0, y, 0],
            colour=col,
        ),
        dict(cyl=[3.3, 0.1], at=[0, y, -1.0], colour="#040404"),
    ]


socket(
    "rca_pair",
    "RCA socket pair, white above red",
    dict(
        w=q11(14.6, "lobe of the figure-eight opening", 0.2),
        d=q11(28.6, "two lobes 14.0 apart", 0.2),
        h=est(0.2, "the barrels end about level with the panel: nothing sticks out in the top view", 0.8),
    ),
    dict(
        pitch=q11(14.0, "z 33.70 and 19.70"),
        neck_w=rear(8.1, "narrow place between the lobes"),
        barrel_dia=q11(8.3, "metal barrel"),
        flange_dia=q11(12.6, "flange at its foot"),
        insulator_dia=q11(7.3, "coloured ring"),
        hole_dia=rear(3.2, "middle hole"),
        depth=DEPTH(7.6),
    ),
    [dict(cyl=[14.6, 0.6], at=[0, y, -8.2], colour="#1a1a1b") for y in (-7, 7)]
    + [dict(box=[8.1, 14.0, 6.2], at=[0, 0, -8.2], colour="#2c2c2d")]
    + rca("#f0efe9", -7)
    + rca("#d3141b", 7),
    [BEHIND("figure-eight opening and circles"), RS("white above red"), ("VMIC", "numbered rear")],
    style="rca_white",
    standard="rca_jack_pcb_stacked_pair_rcj22",
    material="nickel barrel, coloured plastic",
    colour="white above, red below",
    finish="bright metal",
    build=["Figure-eight opening.", "Two barrels on their flanges, each with a coloured ring and a hole."],
    detail=["Used three times: MASTER2, CH2 and CH1."],
)


def jack(gold):
    return [
        dict(rz=[[3.2, -12], [6.5, -12], [6.5, -0.6], [6.2, -0.3], [4.6, -0.3], [3.2, -1.0], [3.2, -12]], colour="#161617"),
        dict(rz=[[3.2, -8], [4.6, -8], [4.6, -0.2], [4.2, 0], [3.5, -0.9], [3.2, -2.0], [3.2, -8]], colour=gold, metal=True),
        dict(cyl=[6.6, 0.5], at=[0, 0, -12.2], colour="#030303"),
    ]


socket(
    "trs_jack",
    "6.35 mm jack (BOOTH OUT, MIC2)",
    dict(dia=q11(13.2, "opening in the panel", 0.3), h=est(0.1, "flush", 0.4)),
    dict(
        bush_dia=rear(9.2, "gold bush", 0.3), hole_dia=q11(6.43, "hole; the ring in front of it is 7.03 wide"), depth=DEPTH(12.0)
    ),
    jack("#d8ac52"),
    [BEHIND("nested circles"), RS("gold bush in a black ring"), ("VMIC", "numbered rear")],
    style="jack_6_35",
    standard="jack_6_35_thread_rean_nrj6hf",
    material="plastic, gold bush",
    colour="#161617",
    finish="black ring, bright gold bush",
    build=["Black ring, gold bush with a hollow edge, dark hole."],
)
socket(
    "combo_jack",
    "Combo socket XLR and 6.35 mm (MIC1)",
    dict(dia=q11(26.2, "round flange"), h=est(0.2, "flush", 0.4)),
    dict(
        ring_outer_dia=q11(23.4, "second circle"),
        ring_inner_dia=q11(21.4, "third circle"),
        gap_outer_dia=q11(19.5, "dark ring round the core"),
        core_dia=q11(15.8, "core"),
        hole_dia=rear(6.5, "middle hole", 0.3),
        side_hole_dia=rear(3.2, "left, right and below", 0.4),
        depth=DEPTH(12.0),
    ),
    [
        dict(
            rz=[[9.75, -12], [13.1, -12], [13.1, -0.2], [12.9, 0], [11.7, 0.2], [10.7, 0.1], [9.75, -0.8], [9.75, -12]],
            colour="#3a3a3b",
        ),
        dict(cyl=[19.6, 0.6], at=[0, 0, -12.2], colour="#040404"),
        dict(cyl=[15.8, 11.6], at=[0, 0, -12.0], colour="#353536"),
        dict(cyl=[6.5, 14], at=[0, 0, -11.5], cut=True),
        *[dict(cyl=[3.2, 14], at=[x, y, -11.5], cut=True) for x, y in ((-3.9, 0), (3.9, 0), (0, 3.9))],
    ],
    [BEHIND("nested circles"), RS("grey ring, black gap, grey core with a hole that has three ears"), ("VMIC", "numbered rear")],
    style="combo",
    standard="combo_neutrik_ncj6fi_ncj10fi",
    material="plastic",
    colour="#353536",
    finish="satin dark grey, black gap",
    build=["Ring, dark gap, core.", "Middle hole with three smaller holes at its edge."],
)
socket(
    "gnd_post",
    "SIGNAL GND screw",
    dict(dia=q11(16.0, "opening"), h=est(5.0, "usual knurled nut; straight views show no depth", 2)),
    dict(
        plate_dia=q11(14.0, "plate behind the nut"),
        nut_dia=rear(8.6, "knurled nut", 0.5),
        face_dia=rear(5.0, "bright turned face", 0.3),
    ),
    [
        dict(cyl=[15.9, 0.6], at=[0, 0, -0.8], colour="#77777a", metal=True),
        dict(rz=[[0, -0.3], [4.1, -0.3], [4.1, 3.4], [3.6, 4.0], [0, 4.0]], colour="#6e6e70", metal=True),
        *[
            dict(
                cyl=[0.5, 5],
                at=[round(4.3 * math.sin(math.radians(15 * n)), 2), round(4.3 * math.cos(math.radians(15 * n)), 2), -0.4],
                cut=True,
            )
            for n in range(24)
        ],
        dict(rz=[[0, 3.9], [2.5, 3.9], [2.5, 4.8], [2.3, 5.0], [0, 5.0]], colour="#c9c9c9", metal=True),
    ],
    [BEHIND("nested circles"), RS("knurled nut on a grey plate"), ("M6", "name of the socket")],
    type="terminal",
    style="ground",
    kind="terminal",
    standard="ground_terminal_knurled_din464_m4",
    material="nickel (est)",
    colour="#8f8f91",
    finish="bright turned face, knurled edge",
    build=["Plate, knurled nut with 24 teeth, turned face."],
)
socket(
    "switch_line",
    "LINE / PHONO slide switch",
    dict(
        w=rear(11.0, "window 483.5 to 494.5", 0.3),
        d=rear(7.9, "window z 14.1 to 22.0", 0.3),
        h=est(1.0, "the knob ends about level with the panel", 1),
    ),
    dict(
        opening_w=q11(10.68, "window"),
        opening_d=q11(7.86, "window"),
        inner_w=q11(9.0, "floor"),
        inner_d=q11(5.0, "floor"),
        knob_w=rear(2.6, "ribbed part of the knob", 0.3),
        knob_d=rear(4.3, "ribbed part of the knob", 0.3),
        travel_mm=rear(2.0, "two printed dots", 0.4),
    ),
    [
        dict(box=[10.9, 7.9, 3.0], r=1.8, at=[0, 0, -3.2], colour="#1d1d1e"),
        dict(inset=[[0.95, -2.0], [0, 0.1]], w=10.4, d=7.4, r=1.4, cut=True),
        dict(box=[6.6, 4.9, 1.0], r=0.4, at=[0.1, 0, -2.2], colour="#232324"),
        dict(box=[2.7, 4.3, 2.8], r=0.3, at=[1.1, 0, -2.0], colour="#2f2f30"),
        *[dict(box=[0.25, 5, 1], at=[1.1 + k, 0, 0.5], cut=True) for k in (-0.75, 0, 0.75)],
    ],
    [BEHIND("window and knob"), RS("ribbed knob in a hollow window"), ("VMIC", "numbered rear")],
    type="switch",
    style="slide_3pos",
    kind="switch",
    material="plastic",
    colour="#2f2f30",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=["LINE", "PHONO"], travel_mm=2.0),
    detail=["Every picture shows it at PHONO, to the right as seen from behind."],
    build=["Hollow window, flat slide, ribbed knob."],
)
socket(
    "lock_slot",
    "Lock slot",
    dict(
        w=rear(5.35, "raised frame 471.4 to 476.75", 0.2),
        d=rear(9.0, "raised frame z 27.0 to 36.0", 0.2),
        h=est(0.4, "thin raised frame", 0.3),
    ),
    dict(slot_w=q11(3.1, "slot"), slot_d=q11(7.0, "slot"), depth=DEPTH(6.0)),
    [
        dict(box=[5.35, 9.0, 1.2], r=0.5, at=[0, 0, -0.8], colour="#2a2a2b"),
        dict(box=[3.1, 7.0, 4], r=0.3, at=[0, 0, -2], cut=True),
        dict(box=[3.4, 7.3, 0.3], at=[0, 0, -1.6], colour="#030303"),
    ],
    [BEHIND("upright slot"), RS("grey frame with a dark slot"), ("M6", "name of the slot")],
    style="kensington",
    standard="kensington_slot",
    material="plastic",
    colour="#2a2a2b",
    finish="satin dark grey",
    build=["Thin frame, slot cut through it."],
)
socket(
    "rj45",
    "LINK socket (RJ45)",
    dict(
        w=q11(19.08, "opening in the panel"),
        d=q11(15.02, "opening in the panel"),
        h=est(-0.8, "the metal shell lies behind the panel edge, in its shadow", 0.7),
    ),
    dict(
        shell_w=rear(16.05, "bright shell 427.55 to 443.6", 0.3),
        shell_d=rear(13.6, "bright shell z 23.0 to 36.6", 0.3),
        plug_w=rear(12.5, "opening for the plug", 0.3),
        plug_d=rear(7.5, "opening for the plug, z 26.9 to 34.4", 0.3),
        step1_w=rear(7.1, "first step, down to z 25.4", 0.3),
        step2_w=rear(3.7, "second step, down to z 23.7", 0.3),
        depth=DEPTH(12.0),
    ),
    [
        dict(box=[19.0, 15.0, 0.5], at=[0, 0, -12.6], colour="#050505"),
        dict(box=[16.05, 13.6, 11.4], r=0.3, at=[0, 0.15, -12.2], colour="#cfcfcf", metal=True),
        dict(box=[12.5, 7.5, 12], at=[0, -0.7, -11.6], cut=True),
        dict(box=[7.1, 3.2, 12], at=[0, 3.2, -11.6], cut=True),
        dict(box=[3.7, 5.2, 12], at=[0, 3.65, -11.6], cut=True),
        dict(box=[12.6, 9.4, 0.3], at=[0, 0.6, -11.7], colour="#0a0a0b"),
        *[dict(box=[0.5, 2.2, 6.0], at=[round(-3.57 + 1.02 * n, 2), -3.2, -8.0], colour="#c89b3c", metal=True) for n in range(8)],
    ],
    [BEHIND("nested outlines"), RS("bright shell with a stepped opening"), ("M6", "name of the socket")],
    style="rj45",
    standard="rj45_jack_bare",
    material="metal shell",
    colour="#cfcfcf",
    finish="bright nickel",
    build=["Shell with a stepped opening; the latch side points down.", "Eight gold contacts at the top of the opening."],
)
socket(
    "usb_b",
    "USB type B socket",
    dict(
        w=q11(13.9, "opening 282.6 to 296.5", 0.3),
        d=q11(18.6, "opening z 22.4 to 41.0 with the round tab", 0.3),
        h=est(-0.6, "the socket lies behind the panel edge", 0.6),
    ),
    dict(
        shell_w=q11(9.05, "metal shell"),
        shell_d=q11(8.38, "metal shell"),
        tongue_w=rear(5.6, "tongue", 0.3),
        tongue_d=rear(3.2, "tongue", 0.3),
        screw_dia=rear(6.4, "screw above the shell", 0.3),
        depth=DEPTH(9.0),
    ),
    [
        dict(box=[13.9, 13.0, 1.0], r=0.8, at=[0, 2.8, -2.0], colour="#8f8f8f", metal=True),
        dict(cyl=[8.2, 1.0], at=[0, -5.3, -2.0], colour="#8f8f8f", metal=True),
        dict(
            xy=[[-5.4, -4.6 + 2.8], [-5.4, 4.9 + 2.8], [5.4, 4.9 + 2.8], [5.4, -4.6 + 2.8]],
            h=1.4,
            at=[0, 0, -2.0],
            colour="#d8d8d8",
        ),
        dict(
            xy=[
                [-4.3, 4.2 + 2.8],
                [4.3, 4.2 + 2.8],
                [4.3, -1.8 + 2.8],
                [2.6, -4.2 + 2.8],
                [-2.6, -4.2 + 2.8],
                [-4.3, -1.8 + 2.8],
            ],
            h=10,
            at=[0, 0, -9.0],
            cut=True,
        ),
        dict(box=[9.4, 9.2, 0.3], at=[0, 2.8, -9.2], colour="#040404"),
        dict(box=[5.6, 3.2, 7.0], r=0.2, at=[0, 2.9, -9.0], colour="#2b2b2c"),
        dict(rz=[[0, -1.2], [3.2, -1.2], [3.0, -0.6], [2.0, -0.1], [0, 0.1]], at=[0, -5.3, 0], colour="#1a1a1b", metal=True),
    ],
    [
        BEHIND("nested outlines"),
        RS("bright shell with a tongue, screw above it"),
        ("CUSBB", "close up"),
        ("M6", "name of the socket"),
    ],
    style="usb_b",
    standard="usb_b_receptacle",
    material="metal shell",
    colour="#d8d8d8",
    finish="bright nickel, black inside",
    build=["Opening with a round tab for the screw.", "Shell with two cut upper corners, tongue in the middle."],
)
socket(
    "ac_inlet",
    "AC IN inlet",
    dict(w=q11(50.0, "flange 87.6 to 137.6", 0.3), d=q11(24.5, "flange z 16.0 to 40.5", 0.3), h=est(2.0, "raised collar", 1)),
    dict(
        collar_w=q11(30.5, "collar"),
        collar_d=q11(22.5, "collar"),
        opening_w=rear(24.5, "opening for the plug", 0.4),
        opening_d=rear(17.0, "opening for the plug", 0.4),
        pin_w=rear(2.0, "three flat pins", 0.3),
        pin_d=rear(4.2, "three flat pins", 0.3),
        pin_pitch=rear(14.0, "the two outer pins", 0.4),
        screw_pitch=rear(39.5, "two screws in the flange", 0.4),
        depth=DEPTH(15.0),
    ),
    [
        dict(
            xy=[
                [-15.3, -12.2],
                [15.3, -12.2],
                [23.2, -5.0],
                [24.7, -2.6],
                [25.0, 0],
                [24.7, 2.6],
                [23.2, 5.0],
                [15.3, 12.2],
                [-15.3, 12.2],
                [-23.2, 5.0],
                [-24.7, 2.6],
                [-25.0, 0],
                [-24.7, -2.6],
                [-23.2, -5.0],
            ],
            h=1.2,
            colour="#2b2b2c",
        ),
        dict(box=[30.5, 22.4, 17.0], r=2.5, at=[0, 0, -15.0], colour="#3a3a3b"),
        dict(
            xy=[[-12.25, -8.5], [12.25, -8.5], [12.25, 4.0], [7.8, 8.5], [-7.8, 8.5], [-12.25, 4.0]],
            h=20,
            at=[0, 0, -14.0],
            cut=True,
        ),
        *[
            dict(box=[2.0, 4.2, 9.5], r=0.2, at=[x, y, -14.0], colour="#d0d0d0", metal=True)
            for x, y in ((-7, -2), (7, -2), (0, 2))
        ],
        *[
            dict(rz=[[0, 1.1], [2.9, 1.1], [2.7, 1.6], [1.6, 2.1], [0, 2.3]], at=[x, 0, 0], colour="#8c8c8c", metal=True)
            for x in (-19.75, 19.75)
        ],
    ],
    [BEHIND("flange and nested outlines"), RS("inlet with three pins and two screws"), ("M6", "name of the socket")],
    style="iec",
    standard="iec_c14_schurter_6100_3",
    material="plastic",
    colour="#2b2b2c",
    finish="satin dark grey, black inside",
    build=[
        "Six-sided flange with two round ends and two screws.",
        "Collar with a deep opening whose lower corners are cut.",
        "Three flat pins.",
    ],
    unknown=["depth"],
)
P.part(
    "power_switch",
    "Power switch with its guard",
    "switch",
    dict(
        w=q11(20.3, "guard x 134.7 to 155.0", 0.2),
        d=q11(18.7, "guard z 55.2 to 73.9", 0.2),
        h=m9(3.5, "guard ends at y -2.10; the wall stands at 1.4 there", 0.3),
    ),
    dims=dict(
        button_w=q11(15.1, "x 137.1 to 152.2", 0.2),
        button_d=q11(11.2, "z 61.6 to 72.8", 0.2),
        button_h=m9(3.3, "ends at y -1.90", 0.3),
        cheek_w=rear(1.6, "raised wall left and right of the button", 0.3),
        apron_d=rear(5.8, "plate below the button with the raised sign", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[20.3, 18.7, 1.2], r=1.6),
            *[dict(box=[1.7, 13.0, 3.5], r=0.7, at=[x, -2.85, 0]) for x in (-9.3, 9.3)],
            dict(box=[20.3, 5.7, 1.9], r=1.4, at=[0, 6.5, 0]),
            dict(inset=[[0, 0.5], [0, 2.7], [0.5, 3.3]], w=15.1, d=11.2, r=0.8, at=[-0.1, -2.65, 0], colour="#3c3c3d"),
        ],
        base="the rear wall of the case",
        c="drw",
        src="Q11",
        tol=0.3,
    ),
    look=dict(type="switch", style="rocker", cap_color="#3c3c3d"),
    material="plastic",
    colour="#2b2b2c",
    finish="satin dark grey",
    motion=dict(kind="press", axis="z", positions=["off", "on"], travel_mm=est(1.5, "usual push switch", 1)),
    refs=[
        BEHIND("guard, button and raised sign"),
        TOPV("it stands out behind the rear edge"),
        RS("grey button between two cheeks"),
        ("M6", "name of the switch"),
    ],
    detail=["The power sign below the button is raised in the same dark grey."],
    build=[
        "Base plate, two cheeks left and right, apron below with the raised sign.",
        "Button with soft edges between the cheeks.",
    ],
)
P.part(
    "phones_jack",
    "6.35 mm headphone jack",
    "socket",
    dict(dia=q11(11.2, "gap round the sleeve"), h=m9(0.63, "the sleeve ends at y 363.29")),
    dims=dict(
        sleeve_dia=q11(10.6, "sleeve"),
        bush_dia=q11(10.0, "edge of the bush"),
        hole_dia=q11(6.43, "hole; the ring in front of it is 7.03 wide"),
        depth=DEPTH(12.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.2, 0.2], at=[0, 0, -0.15], colour="#040404"),
            dict(rz=[[3.2, -12], [5.3, -12], [5.3, 0.5], [5.15, 0.63], [4.7, 0.63], [3.2, -0.4], [3.2, -12]], colour="#161617"),
            dict(
                rz=[[3.2, -8], [4.75, -8], [4.75, 0.5], [4.5, 0.6], [3.6, -0.3], [3.2, -1.6], [3.2, -8]],
                colour="#d8ac52",
                metal=True,
            ),
            dict(cyl=[6.6, 0.5], at=[0, 0, -12.2], colour="#030303"),
        ],
        base="the flat field in the front wall",
        c="drw",
        src="Q11",
        tol=0.2,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="plastic, gold bush",
    colour="#161617",
    finish="black, bright gold bush",
    refs=[
        ("Q11", "left end of the front elevation"),
        ("BANNER", "two sockets at the front left"),
        ("ANGLE", "front left"),
        ("VDJ", "numbered front"),
    ],
    standard="jack_6_35_thread_rean_nrj6hf",
    build=["Black sleeve, gold bush, dark hole."],
)
P.part(
    "phones_jack_mini",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=q11(7.6, "opening"), h=m9(0.13, "the sleeve ends at y 362.79", 0.1)),
    dims=dict(
        sleeve_dia=q11(7.0, "sleeve"), bush_dia=q11(6.0, "edge of the bevel"), hole_dia=q11(3.6, "hole"), depth=DEPTH(10.0)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.6, 0.2], at=[0, 0, -0.15], colour="#040404"),
            dict(rz=[[1.8, -10], [3.5, -10], [3.5, 0.05], [3.4, 0.13], [3.0, 0.13], [1.8, -0.9], [1.8, -10]], colour="#161617"),
            dict(cyl=[3.7, 0.5], at=[0, 0, -10.2], colour="#030303"),
        ],
        base="the flat field in the front wall",
        c="drw",
        src="Q11",
        tol=0.2,
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="plastic",
    colour="#161617",
    finish="black",
    refs=[
        ("Q11", "left end of the front elevation"),
        ("BANNER", "two sockets at the front left"),
        ("ANGLE", "front left"),
        ("VDJ", "numbered front"),
    ],
    standard="jack_3_5_plain_samesky_sj1_353",
    build=["Black sleeve with a bevel, dark hole."],
)

# ---- where everything stands: body -------------------------------------------------------------------------------------------------------------
P.place(
    "case",
    "main_case",
    m9(CXM, "middle of the outline"),
    m9(CYM, "middle of the outline"),
    SLAB,
    note="x and y are the centre of the outline",
)
P.place(
    "lower_box",
    "lower_box_1",
    m9(CXM, "middle of the outline"),
    est(LBC, "its rear face at y 1.3, its depth a guess", 20),
    q11(2.8, "underside"),
    parent="main_case",
)
P.place(
    "top_cover",
    "top_plates",
    m9(CXM, "middle of the plates"),
    m9(CYM, "middle of the plates"),
    H - P.parts["top_cover"]["size"]["h"],
    parent="main_case",
    note="upper face level with the rim of the case",
)
for s, x in (("left", q11(39.89, "axis")), ("right", q11(688.31, "axis"))):
    for e, y in (
        ("rear", hero(38.6, "sleeve edge in the solved render", 1.0)),
        ("front", hero(324.0, "sleeve edge in two solved renders", 0.4)),
    ):
        P.place("foot", f"foot_{e}_{s}", x, y, 0, parent="main_case")
P.place(
    "stud",
    "stud_1",
    q11(364.1, "axis"),
    est(182.0, "no picture shows the underside; middle of the case", 150),
    q11(1.0, "lowest point"),
    parent="lower_box_1",
)
P.place(
    "screen_housing",
    "screen_housing_1",
    m9(HX, "middle of the bay"),
    m9(HYM, "middle of the bay"),
    q11(51.0, "lowest point"),
    parent="main_case",
    note="x and y name the middle of its bay in the case; the body reaches from y -47.84 to 66.6",
)
P.plane(
    "screen",
    (
        m9(233.4, "left edge of the gloss sheet"),
        m9(on_face(SF[1])[0], "rear edge of the gloss sheet", 0.2),
        q11(on_face(SF[1])[1], "level of the rear edge of the sheet", 0.2),
    ),
    TILT,
    SF,
    "Q11",
    "upper face of the gloss sheet on the screen housing; u from its left edge, v down the slope from its rear edge",
    tol=0.2,
)
P.plane(
    "screen_keys",
    (
        m9(233.4, "left edge of the gloss sheet"),
        m9(on_face(SF[1], 1.45)[0], "as the sheet, 1.45 higher", 0.2),
        hero(on_face(SF[1], 1.45)[1], "tops of the keys beside the screen, 1.45 above the sheet", 0.2),
    ),
    TILT,
    SF,
    "HERO",
    "level of the key tops beside the screen, 1.45 above the sheet: only for the words printed on them",
    tol=0.2,
)
SHEET_T = float(SHEET)
P.place(
    "screen_window",
    "screen_window_1",
    None,
    None,
    -SHEET_T,
    parent="screen_housing_1",
    on="screen",
    uv=(SF[0] / 2, SF[1] / 2),
    note="its face lies 0.05 mm under the rim of the housing",
)
P.put(
    "screen",
    "screen",
    None,
    "browse",
    "Colour screen, 7 inch, no touch function",
    on="screen",
    uv=(SF[0] / 2, SF[1] - 51.0),
    h_seat=-SHEET_T - 3.0,
)
for i, n, y, col, c in LKS:
    P.put(
        "key_source_" + c,
        "src_" + i,
        (m9(259.55, "centre"), m9(y, "centre in plan")),
        "browse",
        f"{n} key",
        on="screen",
        light=col,
        **({"cap_text": n} if i != "rekordbox" else {}),
    )
for i, n, y in RKS:
    P.put(
        "key_screen",
        i,
        (m9(468.85, "centre"), m9(y, "centre in plan")),
        "browse",
        f"{n} key",
        on="screen",
        cap_text=n,
        **({"sublabel": "DECK"} if i == "quantize" else {"sublabel": "AUTO CUE"} if i == "time_mode" else {}),
    )


# ---- decks ---------------------------------------------------------------------------------------------------------------------------------------
def ring_at(part, id, x, y):
    P.place(
        part,
        id,
        m9(x, "centre"),
        m9(y, "centre"),
        H - P.parts[part]["size"]["h"],
        parent="top_plates",
        note="rim level with the plate",
    )


def at(x, y, w, h=None, tol=0.3):
    q = K(x, y, w, h, tol)
    return (q.x, q.y)


for s, dx in (("deck_left", 0), ("deck_right", DX)):
    g = lambda n: f"{s}_{n}"
    for n, x, lab, sub, grp in (("loop_in", 28.10, "IN", "IN ADJUST", "4BEAT"), ("loop_out", 53.59, "OUT", "OUT ADJUST", "LOOP")):
        ring_at("bowl_loop", g(n + "_bowl"), x + dx, 91.9)
        P.put("key_loop", g(n), at(x + dx, 91.9, 13.5), s, f"LOOP {lab} key", label=lab, sublabel=sub, group_label=grp)
    for n, x, y, lab, dia in (
        ("reloop", 84.10, 91.9, "RELOOP/EXIT", 9.0),
        ("slip", 63.60, 131.1, "SLIP", 9.0),
        ("delete", 164.10, 91.9, "DELETE", 9.0),
    ):
        ring_at("bowl_" + n, g(n + "_bowl"), x + dx, y)
        P.put("key_" + n, g(n), at(x + dx, y, dia), s, f"{lab} key", label=lab)
    P.put(
        "key_call",
        g("call_prev"),
        at(119.60 + dx, 91.9, 9.6),
        s,
        "CUE/LOOP CALL, back key",
        cap_text="\u25c4",
        label="CALL",
        sublabel="1/2X",
        group_label="CUE/LOOP",
    )
    P.put(
        "key_call",
        g("call_next"),
        at(140.60 + dx, 91.9, 9.6),
        s,
        "CUE/LOOP CALL, forward key",
        cap_text="\u25ba",
        label="CALL",
        sublabel="2X",
        group_label="CUE/LOOP",
    )
    P.put("key_call", g("memory"), at(184.10 + dx, 91.9, 9.6), s, "MEMORY key", label="MEMORY", group_label="CUE/LOOP")
    P.put(
        "knob_small",
        g("vinyl_speed"),
        at(232.10 + dx, 91.9, 15.0),
        s,
        "VINYL SPEED ADJUST knob (TOUCH/RELEASE)",
        label="VINYL SPEED ADJUST",
        sublabel="TOUCH/RELEASE",
        rot_deg=0,
    )
    ring_at("well_rev", g("rev_bowl"), 28.09 + dx, 131.10)
    P.put("key_rev", g("rev"), at(28.09 + dx, 131.10, 24.37, 16.4), s, "DIRECTION REV key", label="DIRECTION", cap_text="REV")
    ring_at("well_rev", g("vinyl_bowl"), 232.10 + dx, 127.10)
    P.put(
        "key_vinyl", g("vinyl"), at(232.10 + dx, 127.10, 24.37, 16.4), s, "JOG MODE VINYL key", label="JOG MODE", cap_text="VINYL"
    )
    ring_at("well_sync", g("sync_bowl"), 232.10 + dx, 156.50)
    P.put("key_sync", g("beat_sync"), at(223.20 + dx, 156.5, 13.5), s, "BEAT SYNC key", label="BEAT SYNC", cap_text="SYNC")
    P.put(
        "key_master", g("master"), at(241.00 + dx, 156.5, 13.5), s, "BEAT SYNC MASTER key", label="BEAT SYNC", cap_text="MASTER"
    )
    for n, y, lab, a, b in (
        ("track_search", 168.40, "TRACK SEARCH", "|\u25c4\u25c4", "\u25ba\u25ba|"),
        ("search", 198.40, "SEARCH", "\u25c4\u25c4", "\u25ba\u25ba"),
    ):
        ring_at("well_search", g(n + "_bowl"), 28.12 + dx, y)
        P.put("key_search", g(n + "_back"), at(19.60 + dx, y, 13.5), s, f"{lab} back key", label=lab, cap_text=a)
        P.put("key_search", g(n + "_fwd"), at(36.60 + dx, y, 13.5), s, f"{lab} forward key", label=lab, cap_text=b)
    P.put(
        "key_tempo",
        g("tempo_range"),
        at(232.10 + dx, 184.60, 9.6),
        s,
        "TEMPO range key",
        label="TEMPO",
        sublabel="\u00b16/\u00b110/\u00b116/WIDE",
    )
    P.put("key_master_tempo", g("master_tempo"), at(232.10 + dx, 207.09, 9.6), s, "MASTER TEMPO key", label="MASTER TEMPO")
    for n, y, lab, kw in (
        ("cue", 279.10, "CUE", dict(cap_text="CUE", light=AMBER)),
        ("play_pause", 324.10, "PLAY/PAUSE", dict(label="PLAY/PAUSE", cap_icon="play_pause", light=LIME)),
    ):
        ring_at("bowl_transport", g(n + "_bowl"), 34.60 + dx, y)
        P.put("key_transport", g(n), at(34.60 + dx, y, 34.27), s, f"{lab} key", **kw)
    for i, n, x, sub in MODE:
        P.put(
            "key_shift" if i == "shift" else "key_mode",
            g("mode_" + i),
            at(x + dx, 300.5, 27.6, 9.1),
            s,
            f"{n} key",
            cap_text=n,
            **({"sublabel": sub} if sub else {}),
        )
    for n, x, a, b in (
        (1, 82.10, "A", "1 1/16"),
        (2, 114.10, "B", "2 1/8"),
        (3, 146.11, "C", "4 1/4"),
        (4, 178.11, "D", "8 1/2"),
    ):
        P.put("pad", g(f"pad_{n}"), at(x + dx, 328.59, 27.6, 18.6), s, f"Performance pad {n}", label=a, sublabel=b)
    jx, jy = at(JX + dx, JY, 157.22)
    P.place("jog_ring", g("jog_ring"), jx, jy, H, parent="top_plates")
    P.put("jog_wheel", g("jog"), (jx, jy), s, "Jog wheel")
    P.place("jog_plate", g("jog_plate"), jx, jy, H + 13.8, parent=g("jog"))
    P.place(
        "jog_display",
        g("jog_display"),
        jx,
        jy,
        H + 14.6 - 2.9,
        parent=g("jog"),
        note="upper face of its window level with the metal plate",
    )
    ring_at("well_tempo", g("tempo_well"), TX + dx, TY)
    P.put(
        "tempo_cap",
        g("tempo_slider"),
        at(TX + dx, 282.58, 18.0, 20.0),
        s,
        "TEMPO slider",
        label="TEMPO",
        slot=dict(x=TX + dx, y0=229.4, y1=336.4, w=2.8),
    )

# ---- mixer, microphone strip, USB strip --------------------------------------------------------------------------------------------------------------
mx = "mixer"
for i, n, x in (
    ("browse", "BROWSE", 299.60),
    ("tag_list", "TAG LIST", 342.60),
    ("info", "INFO", 385.60),
    ("menu", "MENU", 428.59),
):
    P.put(
        "key_browse",
        i,
        at(x, 79.09, 22.9, 5.9),
        "browse",
        f"{n} key",
        cap_text=n,
        **({"sublabel": "UTILITY"} if i == "menu" else {}),
    )
P.put("key_back", "back", at(354.98, 113.70, 17.64, 10.59, 3.5), "browse", "BACK key", label="BACK")
P.put(
    "key_tag_track",
    "tag_track",
    at(374.50, 113.69, 9.6),
    "browse",
    "TAG TRACK / REMOVE key",
    label="TAG TRACK",
    sublabel="REMOVE",
)
ring_at("encoder_dish", "rotary_dish", 364.10, 146.68)
P.put("knob_rotary", "rotary_selector", (T["F107"].x, T["F107"].y), "browse", "Rotary selector, turn and push")
for n, x, c in ((1, 351.10, "\u25c4"), (2, 377.10, "\u25ba")):
    P.put(
        "key_load",
        f"load_{n}",
        (T[("F108", "F109")[n - 1]].x, T[("F108", "F109")[n - 1]].y),
        "browse",
        f"LOAD key for deck {n}",
        cap_text=c,
        label="LOAD",
    )
for n, x, knobs, slot in ((1, 321.11, 321.10, "F45"), (2, 407.00, 407.08, "F52")):
    P.put(
        "switch_input",
        f"ch{n}_input",
        (m9(T[slot].x - 1.5, "ridge of the lever, 1.5 mm left of the middle of the window"), T[slot].y),
        mx,
        f"DECK{n} / PHONO{n}/LINE{n} switch",
        label=f"DECK{n}",
        sublabel=f"PHONO{n} /LINE{n}",
        positions=[f"DECK{n}", f"PHONO{n}/LINE{n}"],
        slot=dict(y=T[slot].y, x0=T[slot].x0, x1=T[slot].x1, w=T[slot].h),
    )
    P.put("knob_trim", f"ch{n}_trim", at(knobs, 105.10, 14.0), mx, f"CH{n} TRIM knob", label="TRIM", sublabel="-\u221e +9")
    for i, y in (("hi", 132.50), ("mid", 161.00), ("low", 189.50)):
        P.put(
            "knob_eq",
            f"ch{n}_eq_{i}",
            at(knobs, y, 16.0),
            mx,
            f"CH{n} EQ {i.upper()} knob",
            label=i.upper(),
            group_label="EQ/ ISO",
            sublabel="-26/-\u221e +6",
        )
    P.put(
        "knob_color",
        f"ch{n}_color",
        (m9(knobs, "centre of the lobes"), m9(225.09, "centre of the lobes")),
        mx,
        f"CH{n} COLOR knob",
        label="COLOR",
        sublabel="LOW HI",
    )
    P.put(
        "fader_cap",
        f"ch{n}_fader",
        at(x, 279.93, 20.82, 8.89),
        mx,
        f"CH{n} fader",
        label=f"CH{n}",
        slot=dict(x=x, y0=255.3, y1=304.6, w=2.93),
    )
    P.put(
        "key_ch_cue",
        f"ch{n}_cue",
        (T[("F43", "F44")[n - 1]].x, T[("F43", "F44")[n - 1]].y),
        mx,
        f"Headphone CUE key CH{n}",
        cap_text=f"CH{n}",
        label="CUE",
    )
for i, n, y in (
    ("noise", "NOISE", 170.80),
    ("gate_comp", "GATE/COMP", 186.79),
    ("crush", "CRUSH", 202.79),
    ("filter", "FILTER", 218.79),
):
    P.put(
        "key_fx",
        f"color_fx_{i}",
        at(277.10, y, 18.4, 5.4),
        mx,
        f"SOUND COLOR FX {n} key",
        cap_text=n,
        group_label="SOUND COLOR FX",
    )
P.put(
    "knob_level",
    "phones_mixing",
    at(277.08, 255.28, 16.0),
    mx,
    "HEADPHONES MIXING knob",
    label="MIXING",
    group_label="HEADPHONES",
    sublabel="CUE MASTER",
)
P.put(
    "knob_level",
    "phones_level",
    at(277.08, 287.44, 16.0),
    mx,
    "HEADPHONES LEVEL knob",
    label="LEVEL",
    group_label="HEADPHONES",
    sublabel="-\u221e 0",
)
LEDS = ["#ff4a30"] + ["#ffbe40"] * 4 + ["#c8f000"] * 7
P.put(
    "meter_window",
    "level_window",
    (T["F236"].x, T["F236"].y),
    mx,
    "Level window CH1, MASTER, CH2",
    label="LEVEL",
    leds=dict(columns=[350.9, 363.205, 365.0, 377.27], count=12, w=1.2, d=4.35, y0=207.935, pitch=6.5145, colors=LEDS),
)
ring_at("well_curve", "curve_well", 364.10, 309.59)
P.put(
    "switch_curve",
    "crossfader_curve",
    (m9(364.10, "middle place"), m9(309.59, "centre")),
    mx,
    "CROSS FADER CURVE switch",
    label="CROSS FADER CURVE",
    sublabel="THRU",
    positions=["THRU", "slow rise", "fast rise"],
    inside="curve_well",
)
XC = P.parts["fader_cap"]["size"]["cap"]  # the crossfader wears the same cap, turned by 90 degrees
P.put(
    "fader_cap",
    "crossfader",
    at(364.14, 343.30, 8.95, 20.82),
    mx,
    "Crossfader",
    cap=dict(XC, w=XC["d"], d=XC["w"]),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=343.4, x0=337.7, x1=390.6, w=3.0),
)
for i, x, c in (("beat_back", 442.80, "\u25c4"), ("beat_forward", 459.40, "\u25ba")):
    P.put(
        "key_beat",
        i,
        (T[dict(beat_back="F97", beat_forward="F98")[i]].x, T[dict(beat_back="F97", beat_forward="F98")[i]].y),
        "effects",
        f"BEAT {c} key",
        cap_text=c,
        label="BEAT",
        group_label="BEAT EFFECTS",
    )
ring_at("bowl_tap", "tap_bowl", 451.11, 161.0)
P.put("key_tap", "tap", at(451.11, 161.0, 13.0), "effects", "TAP / AUTO key", cap_text="TAP", sublabel="AUTO")
P.put(
    "knob_fx_select",
    "fx_select",
    (m9(451.05, "axis"), m9(195.51, "axis")),
    "effects",
    "BEAT EFFECTS effect selector, 8 places",
    rot_deg=15,
    positions=["DELAY", "ECHO", "SPIRAL", "REVERB", "TRANS", "FLANGER", "PITCH", "ROLL"],
)
P.put(
    "knob_ch_select",
    "fx_channel",
    (m9(451.03, "axis"), m9(225.06, "axis")),
    "effects",
    "BEAT EFFECTS channel selector, 6 places",
    rot_deg=15,
    positions=["1", "2", "MIC", "CF.1", "CF.2", "MASTER"],
)
P.put("knob_time", "fx_time", at(451.10, 255.34, 16.0), "effects", "BEAT EFFECTS TIME knob", label="TIME")
P.put(
    "knob_level",
    "fx_level_depth",
    at(451.10, 287.50, 16.0),
    "effects",
    "BEAT EFFECTS LEVEL/DEPTH knob",
    label="LEVEL/DEPTH",
    sublabel="MIN MAX",
)
ring_at("bowl_fx_on", "fx_on_bowl", 451.10, 317.49)
P.put("key_fx_on", "fx_on_off", at(451.10, 317.49, 18.0), "effects", "BEAT EFFECTS ON/OFF key", label="ON/OFF")
ring_at("well_mic", "mic_switch_well", 201.10, 40.80)
P.put(
    "switch_mic",
    "mic_switch",
    (m9(201.10, "middle place"), m9(40.80, "centre")),
    "mic",
    "MIC switch OFF / ON / TALK OVER",
    positions=["OFF", "ON", "TALK OVER"],
    label="ON",
    sublabel="OFF",
    group_label="TALK OVER",
    inside="mic_switch_well",
)
P.put(
    "lamp_talkover", "talk_over_lamp", (flat(214.95, "centre"), flat(26.75, "centre")), "mic", "TALK OVER lamp", label="TALK OVER"
)
for i, x, n, g2, sub in (
    ("mic1_level", 70.10, "MIC 1", "LEVEL", "-\u221e 0"),
    ("mic2_level", 100.11, "MIC 2", "LEVEL", "-\u221e 0"),
    ("mic_eq_hi", 130.10, "HI", "EQ", "-12 +12"),
    ("mic_eq_low", 160.10, "LOW", "EQ", "-12 +12"),
):
    P.put("knob_small", i, at(x, 40.80, 15.0), "mic", f"MIC {g2} {n} knob", label=n, group_label=g2, sublabel=sub)
P.put(
    "knob_small", "booth_level", at(576.70, 40.80, 15.0), "usb", "BOOTH MONITOR knob", label="BOOTH MONITOR", sublabel="-\u221e 0"
)
P.put(
    "knob_small", "master_level", at(619.52, 40.80, 15.0), "usb", "MASTER LEVEL knob", label="MASTER LEVEL", sublabel="-\u221e 0"
)
P.put(
    "key_master_rec",
    "master_rec",
    at(663.10, 26.10, 9.0),
    "usb",
    "MASTER REC / WAKE UP key",
    label="MASTER REC",
    sublabel="WAKE UP",
)
P.put("key_strip", "track_mark", at(663.10, 54.60, 9.0), "usb", "TRACK MARK key", label="TRACK MARK")
for n, x, lx0 in ((1, 28.10, 28.5), (2, 700.10, 700.9)):
    P.put(
        "usb_lid",
        f"usb{n}_slot",
        (T[("F1", "F95")[n - 1]].x, T[("F1", "F95")[n - 1]].y),
        "usb",
        f"USB {n} slot with flap",
        label=f"USB {n}",
        sublabel="5V 1A",
    )
    P.put(
        "usb_lamp",
        f"usb{n}_lamp",
        (flat(lx0, "middle of the lit bar", 0.5), flat(39.1, "middle of the lit bar")),
        "usb",
        f"USB {n} light bar",
    )
    P.put("key_strip", f"usb{n}_stop", at(x, 54.60, 9.0), "usb", f"USB{n} STOP key", label=f"USB{n} STOP")

# ---- rear and front ----------------------------------------------------------------------------------------------------------------------------------------
re_ = lambda part, id, x, z, name, **kw: P.put(
    part, id, (q11(x, "centre"), q11(z, "centre")), "rear", name, face="rear", face_y=YP, **kw
)
P.place(
    "socket_panel",
    "socket_panel_1",
    q11((SPX0 + SPX1) / 2, "middle of the panel"),
    YP + 1.0,
    q11((SPZ0 + SPZ1) / 2, "middle of the panel"),
    face="rear",
    parent="lower_box_1",
)
for n, x in enumerate(SCR):
    P.place(
        "panel_screw",
        f"panel_screw_{n + 1}",
        q11(x, "centre"),
        est(1.55, "on the tab of the panel frame", 0.8),
        q11(45.75, "centre"),
        face="rear",
        parent="lower_box_1",
    )
P.put(
    "power_switch",
    "power",
    (q11(144.85, "middle of the guard"), q11(64.55, "middle of the guard")),
    "rear",
    "Power switch",
    face="rear",
    face_y=q11(1.4, "the leaning rear wall at this height", 0.3),
)
for i, x, lab in (("r", 622.6, "R"), ("l", 596.6, "L")):
    re_("xlr_out", f"master1_{i}", x, 25.7, f"MASTER1 out, {lab}", label=lab, group_label="MASTER1")
for i, x, lab in (("master2", 569.4, "MASTER2"), ("ch2_in", 511.0, "CH2"), ("ch1_in", 218.59, "CH1")):
    re_("rca_pair", i, x, 26.7, f"{lab}, RCA pair, L above R", label="L", sublabel="R", group_label=lab)
for i, x, lab, g2 in (
    ("booth_r", 549.7, "R", "BOOTH OUT"),
    ("booth_l", 530.7, "L", "BOOTH OUT"),
    ("mic2_in", 196.59, "MIC2", None),
):
    re_("trs_jack", i, x, 19.7, f"{g2 or lab} 6.35 mm jack", label=lab, **({"group_label": g2, "sublabel": "TRS"} if g2 else {}))
re_("combo_jack", "mic1_in", 167.59, 28.2, "MIC1 in, XLR and 6.35 mm", label="MIC1")
re_("gnd_post", "signal_gnd", 364.09, 32.0, "SIGNAL GND screw", label="SIGNAL GND")
for i, x, lab in (("ch2_line_phono", 489.0, "CH2"), ("ch1_line_phono", 240.5, "CH1")):
    re_(
        "switch_line",
        i,
        x,
        18.1,
        f"{lab} LINE / PHONO switch",
        label="LINE",
        sublabel="PHONO",
        group_label=lab,
        positions=["LINE", "PHONO"],
    )
re_("lock_slot", "lock", 474.08, 31.5, "Lock slot")
re_("rj45", "link", 435.55, 29.95, "LINK socket", label="LINK")
re_("usb_b", "usb_b_in", 289.55, 31.7, "USB type B socket", label="USB")
re_("ac_inlet", "ac_in", 112.6, 28.25, "AC IN inlet", label="AC IN")
for part, i, x, n in (("phones_jack", "phones_635", 48.59, "6.35 mm"), ("phones_jack_mini", "phones_35", 73.58, "3.5 mm")):
    P.put(part, i, (q11(x, "centre"), q11(53.5, "centre")), "front", f"PHONES {n} jack", face="front", face_y=FAC["y"])

# ==== PRINTING ====================================================================================================================================
# Boxes of the letters and outlines of the signs come from the drawing M9 (same place on the maker's straight picture within 0.1 mm); the words were read
# on that picture. Colours and the halftone fields were measured on it (FLAT).
WHT, INK, DIMP = "#f2f2f2", "#0b0b0c", "#b0b0b0"
r2 = lambda v: round(float(v), 2)
mv = lambda b, dx: [r2(b[0] + dx), r2(b[1]), r2(b[2] + dx), r2(b[3])]
ROUND = set("OCSGQ03689&")


def capital(t, h):
    """height of a flat capital in a word whose letter box is h high: round letters stand out 2.3 percent above and below"""
    return r2(h / (1.047 if set(t) & ROUND else 1.02 if set(t) & set("UJ") else 1.0))


def word(t, b, dx=0.0, color=WHT, src="M9", face="top", cap=None, **k):
    b = mv(b, dx)
    P.print("printed_text", b, src, face=face, text=t, size_mm=cap or capital(t, b[3] - b[1]), color=color, **k)


def words(rows, dx=0.0, color=WHT, **k):
    for t, *b in rows:
        word(t, b, dx, color, **k)


def bar(b, dx=0.0, color=WHT, src="M9", face="top", **k):
    """a straight printed line given by its box"""
    x0, y0, x1, y1 = mv(b, dx)
    level_ = x1 - x0 >= y1 - y0
    P.print(
        "printed_line",
        [x0, y0, x1, y1],
        src,
        face=face,
        points=(
            [[x0, r2((y0 + y1) / 2)], [x1, r2((y0 + y1) / 2)]] if level_ else [[r2((x0 + x1) / 2), y0], [r2((x0 + x1) / 2), y1]]
        ),
        line_mm=r2(min(y1 - y0, x1 - x0)),
        color=color,
        **k,
    )


def stroke(pts, mm, color=WHT, src="M9", face="top", **k):
    P.print(
        "printed_line",
        [r2(min(p[0] for p in pts)), r2(min(p[1] for p in pts)), r2(max(p[0] for p in pts)), r2(max(p[1] for p in pts))],
        src,
        face=face,
        points=[[r2(a), r2(b)] for a, b in pts],
        line_mm=mm,
        color=color,
        **k,
    )


def sign(ids, what, dx=0.0, color=WHT, V=None, src="M9", face="top", **k):
    """a printed sign whose true outline is in the drawing"""
    V = V or T
    Q_ = [[[r2(a + dx), r2(b)] for a, b in V.F[i]["pts"]] for i in ids.split()]
    A = [p for q in Q_ for p in q]
    P.print(
        "printed_icon",
        [min(p[0] for p in A), min(p[1] for p in A), max(p[0] for p in A), max(p[1] for p in A)],
        src,
        face=face,
        icon=what,
        outlines=[simplify(q, 0.02) for q in Q_],
        color=color,
        **k,
    )


def dots(pts, mm, color=WHT, src="M9", face="top", **k):
    P.print(
        "printed_dots",
        [
            r2(min(p[0] for p in pts) - mm / 2),
            r2(min(p[1] for p in pts) - mm / 2),
            r2(max(p[0] for p in pts) + mm / 2),
            r2(max(p[1] for p in pts) + mm / 2),
        ],
        src,
        face=face,
        points=[[r2(a), r2(b)] for a, b in pts],
        dot_mm=mm,
        color=color,
        **k,
    )


def scale_dots(cx, cy, r=9.5, dot=0.8, angles=range(-120, 121, 30), ends=(7.0, 10.3, 0.56), top=None, **k):
    """printed scale of a knob: dots on a circle, a dash at -150 and +150 degrees, sometimes a dash instead of the dot at 0"""
    a_ = [v for v in angles if v or not top]
    P.print(
        "printed_dots",
        [r2(cx - r - dot / 2), r2(cy - r - dot / 2), r2(cx + r + dot / 2), r2(cy + r + dot / 2)],
        "M9",
        centre=[r2(cx), r2(cy)],
        r_mm=r,
        dot_mm=dot,
        angles_deg=a_,
        color=WHT,
        end_dashes=dict(angles_deg=[-150, 150], r0=ends[0], r1=ends[1], w=ends[2]),
        **k,
    )
    if top:
        bar([cx - ends[2] / 2, cy - top[1], cx + ends[2] / 2, cy - top[0]], note="dash of the scale at 0 degrees")


def tag(t, box, letters, dx=0.0, note="white field with dark letters: what the key does together with SHIFT", **k):
    P.print("printed_box", mv(box, dx), "M9", color=WHT, corner_r=0.9, note=note, **k)
    word(t, letters, dx, INK)


def halftone(b, note="", what="#bdbdbd", **k):
    P.print(
        "printed_dots",
        b,
        "FLAT",
        dot_mm=0.31,
        pattern="halftone",
        row_step_mm=0.4,
        dot_step_mm=0.8,
        color=what,
        note="field of round dots: rows 0.4 mm apart, dots 0.8 mm apart in a row, every second row moved by 0.4 mm; looks dark grey from afar"
        + note,
        **k,
    )


# ---- both decks: the right one is the left one moved by 468.0 mm (191 of 192 drawn groups match)
for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    g = lambda n: f"{s}_{n}"
    words(
        (
            ("VINYL SPEED ADJUST", 214.49, 74.51, 249.71, 77.0),
            ("TOUCH/RELEASE", 220.45, 78.46, 243.5, 80.45),
            ("IN", 18.52, 78.32, 21.51, 80.84),
            ("/", 22.41, 78.39, 23.73, 80.88),
            ("4BEAT", 28.7, 78.46, 39.12, 80.84),
            ("OUT", 49.98, 78.27, 57.12, 80.9),
            ("RELOOP/EXIT", 72.86, 80.81, 95.35, 83.3),
            ("CUE/LOOP", 121.18, 80.81, 139.02, 83.3),
            ("DELETE", 157.99, 80.86, 170.21, 83.24),
            ("MEMORY", 176.75, 80.81, 191.45, 83.3),
            ("LOOP", 66.01, 87.76, 74.84, 90.25),
            ("CALL", 125.96, 87.74, 134.25, 90.23),
            ("1/2X", 116.85, 98.14, 122.34, 100.14),
            ("2X", 139.06, 98.23, 142.17, 100.14),
            ("JOG MODE", 223.28, 114.96, 240.9, 117.45),
            ("DIRECTION", 19.34, 118.97, 36.86, 121.46),
            ("SLIP", 59.96, 118.84, 67.31, 121.46),
            ("BEAT SYNC", 223.04, 143.64, 241.15, 146.13),
            ("TRACK SEARCH", 15.3, 155.53, 40.91, 158.03),
            ("SEARCH", 21.41, 185.55, 34.79, 188.04),
            ("TEMPO", 226.57, 172.63, 238.2, 175.13),
            ("\u00b16/\u00b110/\u00b116/WIDE", 220.66, 176.35, 243.55, 178.33),
            ("MASTER", 225.46, 194.91, 238.9, 197.4),
            ("TEMPO", 226.56, 198.35, 238.19, 200.85),
            ("REV", 64.29, 269.92, 70.53, 272.3),
            ("FWD", 189.41, 269.92, 196.56, 272.3),
            ("PLAY/PAUSE", 23.97, 302.65, 45.24, 305.15),
            ("0", 216.3, 281.38, 217.91, 283.81),
            ("A", 71.0, 314.38, 74.25, 317.78),
            ("1/", 81.33, 314.38, 85.28, 317.81),
            ("1/16", 86.86, 314.96, 92.65, 317.21),
            ("B", 103.0, 314.38, 105.81, 317.78),
            ("2/", 114.06, 314.38, 118.86, 317.79),
            ("1/8", 120.38, 314.98, 124.52, 317.22),
            ("C", 134.91, 314.31, 137.99, 317.86),
            ("4/", 146.44, 314.38, 151.05, 317.8),
            ("1/4", 152.49, 314.95, 156.62, 317.2),
            ("D", 167.0, 314.39, 169.91, 317.79),
            ("8/", 178.47, 314.38, 183.0, 317.79),
            ("1/2", 184.45, 314.93, 188.56, 317.17),
            ("HOT CUE", 116.56, 342.89, 129.47, 345.14),
            ("DELETE", 131.72, 342.95, 142.69, 345.09),
        ),
        dx,
    )
    P.print(
        "printed_box", mv([16.59, 79.2, 17.39, 80.0], dx), "M9", color=WHT, corner_r=0, note="small square: press shortly for IN"
    )
    bar([24.62, 79.2, 27.62, 80.0], dx, note="long dash: hold the key for 4BEAT")
    for x0, x1 in ((38.65, 43.05), (64.15, 76.3), (125.4, 134.8), (146.4, 155.95), (172.25, 178.3)):
        bar([x0, 91.7, x1, 92.1], dx, note="line that joins the keys")
    tag("LOOP", [125.1, 97.14, 135.1, 101.14], [126.74, 98.12, 133.86, 100.16], dx)
    tag("IN ADJUST", [19.6, 102.95, 36.6, 106.95], [21.5, 103.93, 35.1, 105.97], dx)
    tag("OUT ADJUST", [43.6, 102.95, 63.6, 106.95], [45.32, 103.93, 61.88, 105.97], dx)
    tag("CALL", [76.45, 306.54, 87.75, 309.74], [78.78, 307.13, 85.43, 309.15], dx)
    tag("EXIT", [140.6, 306.53, 151.39, 309.75], [143.23, 307.16, 148.77, 309.12], dx)
    cx = 232.10 + dx
    P.print(
        "printed_ticks",
        [r2(cx - 10), 81.89, r2(cx + 10), 100.58],
        "M9",
        centre=[r2(cx), 91.89],
        r0=6.0,
        r1=10.0,
        marks=[[a, 0.35] for a in range(-120, 121, 30)],
        color=WHT,
        note="scale of VINYL SPEED ADJUST: nine thin dashes",
    )
    P.print(
        "printed_ticks",
        [r2(cx - 5.14), 97.05, r2(cx + 5.14), 100.58],
        "M9",
        centre=[r2(cx), 91.89],
        r0=6.15,
        r1=9.85,
        marks=[[-150, 0.56], [150, 0.56]],
        color=WHT,
        note="the two thicker end dashes",
    )
    sign("F25804 F25803 F25805", "short steps down and up with a slash between: the sound stops and starts at once", dx)
    sign("F25802 F25800 F25801", "long slopes down and up with a slash between: the sound stops and starts slowly", dx)
    # signs beside the jog wheel
    sign("F26092", "arrow bent along the edge of the jog wheel, its point to the upper left", dx)
    bar([65.88, 266.58, 68.38, 266.93], dx, note="minus sign")
    sign("F26094", "arrow bent along the edge of the jog wheel, its point to the upper right", dx)
    sign("F26093", "plus sign", dx)
    # TEMPO slider: scale on the sunk floor, dots on the plate
    for x0, x1 in ((223.1, 231.1), (233.1, 241.1)):
        a, b = (1.0, 0) if x0 < 230 else (0, 1.0)
        P.print(
            "printed_lines",
            mv([x0, 232.39, x1, 332.79], dx),
            "M9",
            points=[[r2(x0 + dx), r2(232.59 + 10 * i), r2(x1 + dx), r2(232.59 + 10 * i)] for i in range(11)],
            line_mm=0.4,
            color="#e2e2e2",
            level=-3.35,
            note="long lines of the TEMPO scale, every 10 mm, on the sunk floor",
        )
        P.print(
            "printed_lines",
            mv([x0 + a, 234.49, x1 - b, 330.69], dx),
            "M9",
            points=[[r2(x0 + a + dx), r2(232.59 + 2 * i), r2(x1 - b + dx), r2(232.59 + 2 * i)] for i in range(51) if i % 5],
            line_mm=0.2,
            color=DIMP,
            level=-3.35,
            note="short lines of the TEMPO scale, every 2 mm, on the sunk floor",
        )
    word("TEMPO", [226.27, 339.11, 238.44, 341.75], dx, cap=2.5, level=-3.35, note="on the sunk floor, in front of the slot")
    bar([215.85, 232.43, 218.35, 232.75], dx, note="minus sign at the rear end of the scale")
    sign("F25830", "plus sign at the front end of the scale", dx)
    dots([[217.1 + dx, 236.59 + 2 * i] for i in range(22)] + [[217.1 + dx, 286.59 + 2 * i] for i in range(22)], 0.7, src="FLAT")
    # pads
    for b in (
        [86.11, 314.38, 93.2, 317.78],
        [119.7, 314.4, 125.2, 317.8],
        [151.88, 314.39, 157.22, 317.79],
        [183.83, 314.37, 189.17, 317.77],
    ):
        P.print(
            "printed_frame",
            mv(b, dx),
            "M9",
            line_mm=0.35,
            corner_r=0.5,
            color=WHT,
            note="thin frame round the second value: with SHIFT",
        )
    P.print(
        "printed_frame",
        mv([130.91, 342.24, 143.39, 345.8], dx),
        "M9",
        line_mm=0.35,
        corner_r=0.5,
        color=WHT,
        note="thin frame round DELETE: with SHIFT",
    )
    sign("F27682", "line under pads A and B, its left end turned up", dx)
    sign("F27683", "line under pads C and D, its right end turned up", dx)
    # letters and signs on the keys
    sign("F27996", "triangle to the left", dx, on=g("call_prev"))
    sign("F27997", "triangle to the right", dx, on=g("call_next"))
    word("REV", [24.98, 129.91, 31.22, 132.28], dx, INK, on=g("rev"), note="black letters on the lit key")
    word("VINYL", [227.35, 125.87, 236.77, 128.25], dx, "#2494ff", on=g("vinyl"), note="lit letters")
    word("SYNC", [219.2, 155.37, 227.2, 157.62], dx, INK, on=g("beat_sync"), note="black letters on the lit label")
    word("MASTER", [236.76, 155.5, 245.24, 157.49], dx, INK, on=g("master"), note="black letters on the lit label")
    sign("F28000 F27999 F27998", "bar and two triangles to the left: previous track", dx, on=g("track_search_back"))
    sign("F28001 F28002 F28003", "two triangles to the right and a bar: next track", dx, on=g("track_search_fwd"))
    sign("F28005 F28004", "two triangles to the left", dx, on=g("search_back"))
    sign("F28006 F28007", "two triangles to the right", dx, on=g("search_fwd"))
    word("CUE", [30.48, 277.55, 38.72, 280.71], dx, "#febe5a", on=g("cue"), note="letters cut through the metal cap, lit orange")
    P.print(
        "printed_icon",
        mv([29.62, 322.52, 39.68, 325.67], dx),
        "M9",
        icon="play triangle, slash and two pause bars, cut through the metal cap, lit lime",
        color="#c0ff2e",
        on=g("play_pause"),
        outlines=[
            [[r2(a + dx), b] for a, b in q]
            for q in (
                [[29.62, 322.52], [33.55, 324.09], [29.62, 325.67]],
                [[33.74, 325.55], [35.21, 322.59], [35.46, 322.65], [33.99, 325.59]],
                [[36.53, 322.52], [37.77, 322.52], [37.77, 325.67], [36.53, 325.67]],
                [[38.44, 322.52], [39.68, 322.52], [39.68, 325.67], [38.44, 325.67]],
            )
        ],
    )
    for t, k_, b in (
        ("HOT CUE", "mode_hot_cue", [74.88, 299.21, 89.32, 301.76]),
        ("AUTO BEAT LOOP", "mode_auto_beat_loop", [103.45, 299.33, 124.58, 301.66]),
        ("LOOP SLICE", "mode_loop_slice", [136.47, 299.24, 155.75, 301.75]),
    ):
        word(t, b, dx, "#e8f544", on=g(k_), note="lit letters in the black print")
    word("SHIFT", [173.44, 299.24, 182.77, 301.75], dx, "#2793ff", on=g("mode_shift"), note="lit letters in the black print")
    P.print(
        "printed_frame",
        mv([166.61, 298.25, 189.61, 302.73], dx),
        "M9",
        line_mm=0.35,
        corner_r=0.1,
        color="#2793ff",
        on=g("mode_shift"),
        note="thin lit frame inside the black print",
    )
    # display in the jog wheel: a lit picture 2.4 mm under the window
    jx_ = JX + dx
    JL = dict(level=12.2)
    JD = 201.29  # the lit picture lies 0.2 mm nearer to the player than the axis of the wheel, in the drawing and on the picture
    lit = [a for a in range(0, 360, 10) if a not in (30, 40)]
    for deg_, col, nt in (
        (lit, WHT, "lit marks"),
        (
            [30, 40],
            "#1c1c1e",
            "the two dark groups: they show the playback place and turn with the track, one round in 1.8 seconds",
        ),
    ):
        P.print(
            "printed_ticks",
            [r2(jx_ - 23.13), r2(JD - 23.13), r2(jx_ + 23.13), r2(JD + 23.13)],
            "M9",
            centre=[r2(jx_), JD],
            r0=15.87,
            r1=19.31,
            marks=[[a, 1.63] for a in deg_],
            color=col,
            note=nt + ", inner blocks 1.63 x 3.44 mm",
            **JL,
        )
        P.print(
            "printed_ticks",
            [r2(jx_ - 23.13), r2(JD - 23.13), r2(jx_ + 23.13), r2(JD + 23.13)],
            "M9",
            centre=[r2(jx_), JD],
            r0=19.70,
            r1=21.12,
            marks=[[r2(a + v), 0.76] for a in deg_ for v in (-1.65, 1.65)],
            color=col,
            note=nt + ", inner row of pairs, blocks 0.76 x 1.42 mm",
            **JL,
        )
        P.print(
            "printed_ticks",
            [r2(jx_ - 23.13), r2(JD - 23.13), r2(jx_ + 23.13), r2(JD + 23.13)],
            "M9",
            centre=[r2(jx_), JD],
            r0=21.51,
            r1=23.13,
            marks=[[r2(a + v), 0.83] for a in deg_ for v in (-1.62, 1.62)],
            color=col,
            note=nt + ", outer row of pairs, blocks 0.83 x 1.62 mm",
            **JL,
        )
    P.print(
        "printed_arc",
        [r2(jx_ - 13), r2(JD - 13), r2(jx_ + 13), r2(JD + 13)],
        "M9",
        centre=[r2(jx_), JD],
        r_outer=13.0,
        arcs=[dict(a0=q + a, a1=q + b, w0=1.0, w1=1.0) for q in (0, 90, 180, 270) for a, b in ((2.64, 44.35), (45.66, 87.37))],
        color="#0a7dff",
        note="blue ring: eight arcs, wide gaps at 0, 90, 180 and 270 degrees, hair gaps between; it lights when the top is touched in VINYL mode",
        **JL,
    )
    P.print(
        "printed_arc",
        [r2(jx_ - 9.5), r2(JD - 9.5), r2(jx_ + 9.5), r2(JD + 9.5)],
        "M9",
        centre=[r2(jx_), JD],
        r_outer=9.5,
        arcs=[dict(a0=q + a, a1=q + b, w0=1.5, w1=1.5) for q in (0, 90, 180, 270) for a, b in ((3.61, 44.11), (45.91, 86.4))],
        color="#7d7d7d",
        note="grey ring: eight arcs",
        **JL,
    )
word("PHONES", [55.22, 356.1, 68.73, 358.6])
sign("F25799", "line that turns to the front edge: it points at the sockets in the front wall")

# ---- mixer plate
bar([256.7, 74.7, 257.7, 356.38], note="white line, round ends")
bar([470.5, 74.7, 471.5, 356.38], note="white line, round ends")
bar([296.5, 119.3, 297.0, 331.13], color=DIMP, note="thin grey line, round ends")
bar([431.12, 116.76, 431.62, 330.49], color=DIMP, note="thin grey line, round ends")
halftone([258.52, 154.88, 295.8, 228.24], "; the four key bowls lie in it")
halftone([343.86, 100.71, 384.43, 174.77], "; round the BACK, TAG TRACK keys and the rotary selector")
halftone([359.05, 174.77, 369.33, 183.65], "; short tongue of the same field behind the word LOAD")
halftone([432.46, 116.66, 469.84, 121.25])
TONE = "; on the maker's render these bars are a third as bright as the other fields, on photos of used units they look the same"
halftone([258.52, 232.87, 295.8, 237.4], TONE)
halftone([297.8, 222.09, 345.89, 228.25], TONE + "; it runs behind the COLOR knob", what="#a8a8a8")
halftone([382.31, 222.09, 430.42, 228.25], TONE + "; it runs behind the COLOR knob", what="#a8a8a8")
words(
    (
        ("UTILITY", 425.81, 85.14, 435.46, 87.08),
        ("DECK1", 274.14, 95.72, 282.52, 97.72),
        ("PHONO1", 289.27, 93.21, 299.82, 95.2),
        ("/LINE1", 289.17, 95.74, 297.61, 97.74),
        ("DECK2", 430.14, 95.7, 439.02, 97.7),
        ("PHONO2", 445.61, 93.19, 456.69, 95.19),
        ("/LINE2", 445.77, 95.73, 454.67, 97.72),
        ("BACK", 351.81, 102.27, 359.46, 104.38),
        ("TAG TRACK", 366.6, 102.27, 382.34, 104.38),
        ("/ REMOVE", 367.63, 105.33, 381.3, 107.44),
        ("LOAD", 360.38, 178.31, 368.12, 180.56),
        ("SOUND COLOR FX", 262.43, 159.78, 291.93, 162.28),
        ("HEADPHONES", 265.84, 233.84, 288.43, 236.34),
        ("MIXING", 271.37, 241.4, 282.83, 243.89),
        ("CUE", 265.66, 265.28, 271.0, 267.27),
        ("MASTER", 282.85, 265.31, 293.59, 267.3),
        ("LEVEL", 272.37, 274.16, 282.13, 276.54),
        ("\u2212\u221e", 267.0, 297.56, 272.49, 299.56),
        ("0", 282.8, 297.45, 284.25, 299.63),
        ("CUE", 273.41, 307.6, 280.42, 310.22),
        ("CROSS FADER CURVE", 346.48, 297.91, 381.78, 300.4),
        ("THRU", 351.54, 320.73, 359.06, 322.79),
        ("DJ SYSTEM", 439.05, 340.37, 463.24, 343.69),
        ("BEAT EFFECTS", 439.12, 117.69, 463.0, 120.18),
        ("BEAT", 446.92, 128.56, 455.28, 130.94),
        ("AUTO", 448.66, 171.74, 457.69, 174.23),
        ("REVERB", 438.62, 183.15, 448.93, 185.06),
        ("TRANS", 452.96, 183.15, 461.74, 185.15),
        ("SPIRAL", 433.29, 187.17, 442.64, 189.17),
        ("FLANGER", 459.47, 187.19, 469.12, 189.17),
        ("ECHO", 433.29, 191.93, 440.53, 193.92),
        ("PITCH", 461.47, 191.92, 469.05, 193.92),
        ("DELAY", 433.29, 197.17, 441.21, 199.01),
        ("ROLL", 461.47, 197.02, 468.2, 199.01),
        ("MIC", 445.19, 212.74, 449.92, 214.74),
        ("CF.1", 451.73, 212.78, 456.46, 214.77),
        ("2", 441.79, 216.03, 443.06, 217.94),
        ("CF.2", 458.43, 215.94, 463.71, 217.94),
        ("1", 439.4, 221.37, 440.19, 223.24),
        ("MASTER", 461.42, 221.26, 469.86, 223.24),
        ("TIME", 447.18, 243.46, 455.0, 245.83),
        ("LEVEL/DEPTH", 439.94, 273.37, 462.3, 275.86),
        ("MIN", 441.3, 297.34, 445.94, 299.24),
        ("MAX", 456.49, 297.34, 462.17, 299.24),
        ("ON/OFF", 444.68, 301.76, 457.46, 304.25),
    )
)
P.brand(
    [438.94, 345.39, 463.25, 350.26],
    "M9",
    "product name in white letters, capitals 4.86 mm high: write the neutral name of your model here",
)
for b in ([421.74, 85.66, 424.36, 86.36], [444.53, 172.56, 447.53, 173.36]):
    bar(b, note="long dash: hold the key")
bar([448.11, 136.89, 454.11, 137.29], note="line between the two BEAT keys")
sign("F25463", "arrow that turns back to the left")
sign("F26860", "arrow bent along the front left edge of the rotary dish")
sign("F26862", "arrow bent along the front right edge of the rotary dish")
for a in ([[350.92, 165.39], [354.06, 166.33], [351.32, 164.81]], [[377.31, 165.39], [374.16, 166.33], [376.91, 164.81]]):
    P.print(
        "printed_icon",
        [min(p[0] for p in a), 164.81, max(p[0] for p in a), 166.33],
        "M9",
        icon="point of that arrow",
        outlines=[a],
        color=WHT,
    )
for l_, d1, d2, r_ in (("F26566", 284.3, 287.3, "F26567"), ("F26591", 440.89, 443.9, "F26592")):
    sign(l_, "bracket of the switch: line that turns down to its left place")
    sign(r_, "bracket of the switch: line that turns down to its right place")
    dots([[d1, 99.51], [d2, 99.51]], 1.0)
for n, dx in ((1, 0.0), (2, 86.0)):  # channel columns: the knobs of CH2 stand 86.0 mm further to the right
    kx = 321.10 + dx
    words(
        (
            ("TRIM", 317.1, 92.8, 325.03, 95.18),
            ("\u2212\u221e", 310.62, 114.07, 316.11, 116.07),
            ("+9", 326.4, 114.13, 330.06, 116.07),
            ("HI", 319.83, 118.63, 322.66, 121.01),
            ("MID", 318.16, 147.13, 324.08, 149.51),
            ("LOW", 317.44, 175.57, 324.76, 178.06),
            ("COLOR", 315.32, 211.71, 326.84, 214.2),
            ("LOW", 310.53, 236.0, 316.38, 237.99),
            ("HI", 328.05, 236.04, 330.31, 237.94),
        ),
        dx,
    )
    for y0 in (142.95, 171.45, 199.95):
        word("-26/\u2212\u221e", [310.21, y0, 320.27, y0 + 2.02], dx, cap=1.9)
        word("+6", [326.4, y0 + 0.02, 330.07, y0 + 1.96], dx)
    scale_dots(kx, 105.10, 8.55, 0.72, ends=(6.15, 9.14, 0.5))
    for y in (132.50, 161.00, 189.50):
        scale_dots(kx, y, top=(6.98, 10.49))
    sign(
        "F25371" if n == 1 else "F26354",
        "left half of the ring round the COLOR knob: thin at the rear, growing wide toward its front end",
    )
    sign(
        "F25372" if n == 1 else "F26355",
        "right half of the ring round the COLOR knob: thin at the rear, growing wide toward its front end",
    )
for t, *b in (("EQ/", 302.73, 158.0, 308.45, 160.65), ("EQ/", 420.19, 158.02, 425.92, 160.68)):
    word(t, b, cap=2.38)
words(
    (
        ("ISO", 302.73, 161.41, 307.98, 163.91),
        ("ISO", 420.19, 161.43, 425.44, 163.93),
        ("CH1", 316.42, 244.2, 325.78, 248.19),
        ("CH2", 401.97, 244.2, 412.23, 248.19),
    )
)
for a, c in ((307.75, 309.31), (420.42, 418.86)):
    stroke([[c, 132.5], [a, 132.5], [a, 156.56]], 0.37, note="bracket HI, EQ/ISO, LOW: upper half")
    stroke([[a, 165.35], [a, 189.5], [c, 189.5]], 0.37, note="bracket HI, EQ/ISO, LOW: lower half")
for x0, x1, xa, xb, xc, xd in ((308.19, 333.98, 303.21, 305.94, 303.9, 305.2), (394.18, 419.98, 422.31, 425.03, 423.0, 424.3)):
    P.print(
        "printed_lines",
        [x0, 257.49, x1, 302.49],
        "M9",
        points=[[x0, r2(257.99 + 4.4 * i), x1, r2(257.99 + 4.4 * i)] for i in (0, 10)],
        line_mm=1.0,
        color=WHT,
        note="first and last line of the fader scale; the slot cuts them",
    )
    P.print(
        "printed_lines",
        [x0, 262.14, x1, 297.84],
        "M9",
        points=[[x0, r2(257.99 + 4.4 * i), x1, r2(257.99 + 4.4 * i)] for i in range(1, 10)],
        line_mm=0.5,
        color=WHT,
        note="nine thin lines of the fader scale, one every 4.4 mm; the slot cuts them",
    )
    for i in range(11):
        word(str(10 - i), [xa if i == 0 else xc, 257.02 + 4.4 * i, xb if i == 0 else xd, 258.96 + 4.4 * i])
scale_dots(277.08, 255.28, top=(6.97, 10.49))
scale_dots(277.08, 287.44)
scale_dots(451.10, 287.50, top=(7.18, 10.69))
for i in ("F26983", "F26990", "F26984", "F26989", "F26985", "F26988", "F26986", "F26987"):
    sign(i, "tick of the effect selector, points to its axis")
for i in ("F26421", "F26426", "F26422", "F26425", "F26423", "F26424"):
    sign(i, "tick of the channel selector, points to its axis")
sign("F25424", "bracket of the switch: line that turns down to its left place")
sign("F25426", "bracket of the switch: line that turns down to its right place")
dots([[361.09, 319.0], [364.1, 319.0], [367.09, 319.0]], 1.0)
sign("F25423", "two curves that cross: the sound rises slowly")
sign("F25425", "two slopes under a bar: the sound rises fast")
for i, w_ in enumerate((1.0, 0.5, 0.5, 0.5, 0.5, 1.0, 0.5, 0.5, 0.5, 0.5, 1.0)):
    bar(
        [342.6 + 4.3 * i - w_ / 2, 330.4, 342.6 + 4.3 * i + w_ / 2, 356.19], note="line of the crossfader scale; the slot cuts it"
    )
sign("F25276", "arrow head to the left")
sign("F25275", "arrow head to the right")
# level window: words on the black window
for t, *b in (
    ("CH1", 348.4, 200.86, 353.36, 202.97),
    ("MASTER", 358.8, 200.77, 369.54, 202.76),
    ("CH2", 374.57, 200.61, 380.0, 202.72),
    ("LEVEL", 359.31, 287.51, 369.08, 289.89),
):
    word(t, b, on="level_window", note="on the black window")
for dx in (0.0, 14.24):
    for t, *b in (
        ("OVER", 353.47, 206.94, 360.51, 208.93),
        ("9", 356.32, 213.5, 357.62, 215.43),
        ("5", 356.32, 220.04, 357.62, 221.94),
        ("3", 356.31, 226.51, 357.63, 228.45),
        ("1", 356.37, 233.06, 357.17, 234.92),
        ("0", 356.33, 239.53, 357.62, 241.47),
        ("- 1", 355.1, 246.08, 357.68, 247.94),
        ("- 3", 355.1, 252.55, 358.15, 254.49),
        ("- 6", 355.1, 259.06, 358.14, 260.99),
        ("- 9", 355.1, 265.56, 358.14, 267.5),
        ("-15", 355.1, 272.11, 358.88, 274.01),
        ("-24", 355.1, 278.58, 358.88, 280.48),
        ("dB", 355.42, 283.69, 358.73, 285.62),
    ):
        word(t, b, dx, "#dcdcdc", on="level_window", note="on the black window")
# letters and signs on the keys of the mixer
for t, i, *b in (
    ("BROWSE", "browse", 292.46, 77.82, 306.74, 80.34),
    ("TAG LIST", "tag_list", 335.3, 77.83, 349.89, 80.35),
    ("INFO", "info", 381.86, 77.83, 389.34, 80.35),
    ("MENU", "menu", 423.89, 77.86, 433.31, 80.32),
    ("TAP", "tap", 447.88, 159.78, 454.7, 162.28),
):
    word(t, b, 0, "#fffb60", on=i, note="lit letters in the black print" if i != "tap" else "lit letters")
for t, i, *b in (
    ("NOISE", "color_fx_noise", 272.2, 169.54, 282.0, 172.06),
    ("GATE/COMP", "color_fx_gate_comp", 268.83, 185.61, 285.61, 187.9),
    ("CRUSH", "color_fx_crush", 271.26, 201.53, 282.63, 204.04),
    ("FILTER", "color_fx_filter", 271.52, 217.59, 282.46, 220.0),
):
    word(t, b, 0, "#2c9cff", on=i, note="lit letters in the black print")
word("CH1", [265.73, 316.19, 271.87, 318.8], 0, INK, on="ch1_cue", note="black letters on the lit key")
word("CH2", [282.03, 316.26, 288.76, 318.87], 0, INK, on="ch2_cue", note="black letters on the lit key")
sign("F27945", "triangle to the left", on="load_1")
sign("F27947", "triangle to the right", on="load_2")
sign("F28020", "triangle to the left", on="beat_back")
sign("F28021", "triangle to the right", on="beat_forward")

# ---- gloss strips: microphone and USB 1 at the left, USB 2 and recording at the right
halftone([60.35, 15.81, 216.49, 20.37])
sign("F25673 F25674", "power sign: ring open at the rear with a bar in the gap")
sign("F25672", "bent line that runs to the rear edge: it points at the power switch behind it")
sign("F25499", "USB sign")
sign("F25506", "USB sign")
words(
    (
        ("USB 1", 26.65, 11.16, 36.67, 14.06),
        ("MIC", 135.12, 16.84, 141.04, 19.33),
        ("LEVEL", 80.33, 23.91, 90.09, 26.29),
        ("TALK", 205.46, 24.86, 212.33, 26.76),
        ("OVER", 205.43, 27.53, 212.47, 29.52),
        ("OFF", 188.6, 27.57, 193.62, 29.56),
        ("ON", 199.26, 27.56, 202.92, 29.56),
        ("MIC 1", 66.44, 27.14, 73.77, 29.38),
        ("MIC 2", 96.17, 27.13, 104.0, 29.37),
        ("HI", 128.83, 27.19, 131.38, 29.33),
        ("LOW", 156.77, 27.13, 163.35, 29.37),
        ("\u2212\u221e", 59.68, 50.63, 65.13, 52.63),
        ("0", 75.89, 50.54, 77.35, 52.72),
        ("\u2212\u221e", 89.68, 50.63, 95.13, 52.63),
        ("0", 105.9, 50.54, 107.35, 52.72),
        ("\u221212", 119.63, 50.67, 124.52, 52.57),
        ("+12", 134.3, 50.67, 138.63, 52.57),
        ("\u221212", 149.65, 50.66, 154.54, 52.56),
        ("+12", 164.32, 50.66, 168.65, 52.56),
        ("USB1 STOP", 21.2, 46.01, 39.77, 48.51),
        ("USB 2", 698.66, 11.16, 709.33, 14.06),
        ("MASTER REC", 652.58, 17.52, 673.74, 20.01),
        ("BOOTH MONITOR", 562.83, 23.85, 590.88, 26.34),
        ("MASTER LEVEL", 607.15, 23.85, 631.61, 26.34),
        ("TRACK MARK", 652.09, 46.01, 674.05, 48.51),
        ("USB2 STOP", 692.94, 46.02, 711.37, 48.51),
        ("\u2212\u221e", 566.02, 50.63, 571.47, 52.63),
        ("0", 582.27, 50.6, 583.64, 52.66),
        ("\u2212\u221e", 608.88, 50.63, 614.33, 52.63),
        ("0", 625.14, 50.6, 626.5, 52.66),
    )
)
word("EQ", [142.93, 23.91, 147.18, 26.57], cap=2.38)
word("MP3/AAC/WAV/AIFF", [510.92, 38.12, 544.92, 41.07], cap=2.9, note="narrow letters that lean to the right")
P.brand([507.76, 27.76, 547.75, 34.55], "M9", "software partner logo: white sign at the left, red and white word")
for b in ([16.43, 46.86, 19.43, 47.66], [688.17, 46.88, 691.17, 47.68]):
    bar(b, note="long dash: hold the key")
for b in ([81.5, 40.58, 88.7, 40.98], [141.51, 40.59, 148.7, 40.99]):
    bar(b, note="line between the two knobs that belong together")
bar([671.08, 25.89, 685.11, 26.29], note="line from MASTER REC to the USB 2 slot")
bar([662.9, 37.1, 663.3, 44.57], note="line from WAKE UP to TRACK MARK")
tag(
    "WAKE UP",
    [656.15, 32.25, 670.05, 35.6],
    [657.03, 33.0, 669.21, 35.0],
    note="white field with dark letters: the key also wakes the unit up",
)
for x in (70.10, 100.10):
    scale_dots(x, 40.79, ends=(6.8, 10.17, 0.56))
for x in (130.10, 160.10):
    scale_dots(x, 40.79, ends=(6.8, 10.17, 0.56), top=(6.98, 10.49))
scale_dots(576.70, 40.79, ends=(6.8, 10.17, 0.56))
scale_dots(619.38, 40.79, ends=(6.8, 10.17, 0.56), angles=range(-120, 31, 30))
sign(
    "F25698",
    "thick white arc from 60 to 120 degrees, its ends turned inwards, a short dash outwards at 90 degrees: the loud range",
)
sign("F25475", "bracket of the switch: line that turns up to OFF")
sign("F25476", "bracket of the switch: line that turns up to TALK OVER")
dots([[198.1, 31.7], [201.09, 31.7], [204.09, 31.7]], 1.0)
for dx in (0.0, 672.0):
    for t, *b in (("5V", 22.9, 31.88, 26.52, 33.83), ("1A", 29.87, 31.92, 33.28, 33.83)):
        word(
            t,
            b,
            dx,
            "#343435",
            level=-1.1,
            raised_mm=est(0.2, "raised letters in the colour of the ledge", 0.1),
            note="raised letters on the ledge in front of the flap, not printed",
        )
    P.print(
        "printed_lines",
        mv([27.22, 32.72, 29.02, 33.13], dx),
        "M9",
        points=[[r2(27.22 + dx), 32.79, r2(29.02 + dx), 32.79]]
        + [[r2(27.22 + v + dx), 33.06, r2(27.68 + v + dx), 33.06] for v in (0, 0.67, 1.34)],
        line_mm=0.15,
        color="#343435",
        level=-1.1,
        note="sign for direct current, raised: a line over three dashes",
    )

# ---- gloss sheet of the screen: the print film of the drawing is flat, so its y counts along the slope (v = y + 40.05); the seven key openings prove it within 0.02 mm
film = lambda b: [r2(b[0] - 233.4), r2(b[1] + 40.05), r2(b[2] - 233.4), r2(b[3] + 40.05)]


def sword(t, b, on="screen", color=WHT, **k):
    P.print("printed_text", None, "M9", text=t, size_mm=capital(t, b[3] - b[1]), color=color, on=on, uv=film(b), **k)


P.brand(None, "M9", "maker logo, white, in the middle above the screen", on="screen", uv=film([338.73, -35.24, 387.51, -28.32]))
sword("DECK", [466.55, -8.57, 473.75, -6.57])
sword("AUTO CUE", [463.31, 30.42, 476.81, 32.41])
for b in ([462.55, -7.9, 465.18, -7.2], [459.49, 31.05, 462.12, 31.75]):
    q = film(b)
    P.print(
        "printed_line",
        None,
        "M9",
        on="screen",
        uv=q,
        points_uv=[[q[0], r2((q[1] + q[3]) / 2)], [q[2], r2((q[1] + q[3]) / 2)]],
        line_mm=0.7,
        color=WHT,
        note="long dash: hold the key",
    )
P.brand(
    None,
    "M9",
    "name of the partner software in white letters on the key",
    on="screen_keys",
    uv=film([250.31, -16.5, 268.76, -13.7]),
)
for t, *b in (
    ("MIDI", 256.15, 3.5, 262.92, 5.93),
    ("USB1", 255.59, 22.94, 263.48, 25.48),
    ("USB2", 255.31, 42.44, 263.76, 44.98),
):
    sword(t, b, "screen_keys", "#ffee9f", note="lit letters in the black print of the key")
for t, *b in (
    ("QUANTIZE", 460.77, -15.31, 475.55, -12.93),
    ("DECK1/2", 460.5, 4.03, 475.81, 6.52),
    ("TIME MODE", 459.7, 23.67, 476.57, 25.91),
):
    sword(t, b, "screen_keys", note="white letters on the key")

P.gaps = [
    "First version of 31 December: body, pieces and places are in; the printed words and lines, the spare parts and the views from below and from both ends follow."
]

for k_, f_ in (("HERO", "hero"), ("FRONT", "front"), ("MIX", "mixer")):
    P.camera_file(k_, f"work/cam-{f_}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
