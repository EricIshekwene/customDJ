# ---------------------------------------------------------------- 5b. real shapes
# Every piece in its own axes: x right, y toward the player, z up from its base. Front and rear pieces: x to the viewer's right, y down, z out of the wall.
sz = lambda id, k: float((P.parts[id]["size"].get("cap") or P.parts[id]["size"])[k])
dm = lambda id, k: float(P.parts[id]["dims"][k])
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
cut = lambda **k: dict(k, cut=True)
ring = lambda r0, r1, z0, z1, **k: dict(rz=[[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]], **k)
circ = lambda x, y, dia, n=72: [
    [round(x + dia / 2 * cos(a * 360 / n), 3), round(y + dia / 2 * sin(a * 360 / n), 3)] for a in range(n)
]
LEFTWARD, RIGHTWARD, REARWARD, PLAYERWARD = [-1, 0, 0], [1, 0, 0], [0, -1, 0], [0, 1, 0]


def rrect(x0, y0, x1, y1, r=0.0, n=8):
    r = min(r, (x1 - x0) / 2 - 1e-3, (y1 - y0) / 2 - 1e-3)
    if r < 0.02:
        return [[round(a, 3), round(b, 3)] for a, b in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    L = [(x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)]
    return [[round(x + r * cos(a + 90 * i / n), 3), round(y + r * sin(a + 90 * i / n), 3)] for x, y, a in L for i in range(n + 1)]


def S(id, *solids, **more):
    f = dict(P.parts[id]["profile"] or {})
    f.update(more)
    f.setdefault("kind", "solids")
    f["solids"] = [q for q in solids if q]
    P.parts[id]["profile"] = f


pill = lambda w, h, z0, z1, r=None, **k: dict(inset=[[0, z0], [0, z1]], w=w, d=h, r=h / 2 if r is None else r, **k)


def flutes(n, r, deep, wide, z0, z1, first=0.0):
    q = (wide * wide / 4 + deep * deep) / (2 * deep)
    return [
        cut(
            cyl=[round(2 * q, 2), round(z1 - z0, 2)],
            at=[round((r + q - deep) * sin(first + 360 * i / n), 3), round(-(r + q - deep) * cos(first + 360 * i / n), 3), z0],
        )
        for i in range(n)
    ]


cross = lambda size, wide, z0, z1, turn=0: [
    cut(box=[size, wide, round(z1 - z0 + 0.5, 2)], at=[0, 0, z0], turn=turn),
    cut(box=[size, wide, round(z1 - z0 + 0.5, 2)], at=[0, 0, z0], turn=turn + 90),
]
star = lambda dia, z0, z1: [
    cut(
        xy=[
            [
                round(dia / 2 * (1.0 if i % 2 == 0 else 0.74) * sin(i * 30), 3),
                round(dia / 2 * (1.0 if i % 2 == 0 else 0.74) * cos(i * 30), 3),
            ]
            for i in range(12)
        ],
        h=round(z1 - z0 + 0.5, 2),
        at=[0, 0, z0],
    )
]
GOLD, NICKEL, GOLDR = dict(colour="#d9a93c", metal=True), dict(colour="#c9cbce", metal=True), dict(colour=GOLDC, metal=True)

# ---- case. The base in its own axes: middle x 326, y 156.4; z from the underside
CX, CY = 326.0, 156.4
at = lambda x, y, z=0.0: [round(x - CX, 2), round(y - CY, 2), round(z, 2)]
hb = 33.2
wells = []
for xm, s in ((95.0, 1), (557.0, -1)):
    for ym in (51.1, 259.85):
        wells += [
            cut(box=[85.4, 51.6, 13.0], r=1.2, at=at(xm, ym, -1.0)),
            cut(box=[24.0, 49.0, 22.0], r=1.0, at=at(xm + s * 14.0, ym, -1.0)),
        ]
grip = [
    cut(pts=[[-74.75, -1.0], [74.75, -1.0], [61.0, 30.0], [-61.0, 30.0]], d=22.6, turn=90, at=at(x, 160.75))
    for x in (14.4, 637.6)
]
zu = lambda z: round(z + float(HB), 2)  # below the deck top -> above the underside
rear_cut = lambda x, z, y, dia, deep=14.0: cut(cyl=[dia, deep], at=at(x, y + deep - 0.5, zu(z)), axis=REARWARD)
S(
    "base",
    dict(
        pts=[[-311.6, 0], [-313.6, hb], [313.6, hb], [311.6, 0]],
        d=310,
        within=dict(
            side=[[13.3 - CY, 0], [11.3 - CY, hb - 3], [11.3 - CY, hb], [308.6 - CY, hb], [308.6 - CY, hb - 3], [306.6 - CY, 0]],
            w=640,
        ),
    ),
    dict(
        side=[
            [5.2 - CY, 0],
            [4.2 - CY, hb],
            [11.25 - CY, hb],
            [11.35 - CY, hb - 0.05],
            [60 - CY, hb - 0.05],
            [60 - CY, 0.05],
            [13.35 - CY, 0.05],
            [13.25 - CY, 0],
        ],
        w=135.8,
        at=[round(327.2 - CX, 2), 0, 0],
    ),
    *wells,
    *grip,
    *[cut(cyl=[8.1, 9.0], at=at(x, y, -1.0)) for x, y in HOLE_AT],
    cut(inset=[[0, 0], [0, 6.0]], w=133.0, d=27.9, r=3.0, at=at(325.9, 4.9 + 0.1, zu(-41.65)), axis=REARWARD),
    cut(inset=[[0, 0], [0, 6.0]], w=99.5, d=27.9, r=3.0, at=at(208.2, 12.4, zu(-41.65)), axis=REARWARD),
    cut(pts=[[-17.35, 0], [17.35, 0], [17.35, 30], [-17.35, 30]], d=2.0, at=at(380.95, 309.0, zu(-54.8))),
    *[rear_cut(x, z, RM, d) for x, z, d in ((379.3, -41.5, 24.0), (349.1, -41.5, 24.0), (274.6, -41.6, 12.7))],
    *[rear_cut(x, z, RM, 8.0, 3.0) for x, z in ((389.2, -31.6), (359.3, -31.7), (369.4, -51.6), (339.3, -51.6))],
    cut(inset=[[0, 0], [0, 9.0]], w=35.4, d=21.9, r=10.0, at=at(309.0, RM + 5.0, zu(-42.15)), axis=REARWARD),
    cut(box=[17.5, 16.8, 14.0], r=1.5, at=at(236.45, RD + 12, zu(-42.5)), axis=REARWARD),
    cut(box=[18.9, 14.6, 14.0], at=at(198.1, RD + 12, zu(-43.3)), axis=REARWARD),
    cut(box=[10.5, 12.3, 14.0], at=at(165.75, RD + 12, zu(-42.35)), axis=REARWARD),
    cut(box=[8.6, 5.5, 8.0], at=at(610.3, 17.0, zu(-40.65)), axis=REARWARD),
    cut(box=[8.6, 2.6, 8.0], at=at(618.4, 17.0, zu(-40.4)), axis=REARWARD),
    cut(cyl=[17.0, 14.0], at=at(373.6, 296.0, zu(-44.0)), axis=PLAYERWARD),
    cut(cyl=[6.2, 14.0], at=at(391.45, 296.0, zu(-44.1)), axis=PLAYERWARD),
    kind="solids",
    base="underside of the case",
    c="photo",
    src="T_BOT",
    tol=1.0,
    note="x from the middle of the unit, y from 156.4 toward the player, z up from the underside",
)
RIM = [[-157.6, 0], [-158.2, 0.6], [-158.2, 26.8], [-157.1, 27.8], [157.1, 27.8], [158.2, 26.8], [158.2, 0.6], [157.6, 0]]
top_open = lambda w: [cut(box=[w, 314.6, 3.0], at=[0, 0, 25.8])]
S(
    "deck_housing",
    dict(side=RIM, w=249.0),
    cut(box=[234.0, 280.0, 4.0], at=[0, 0, -1.2]),
    cut(box=[243.0, 296.0, 24.0], at=[0, 0, 1.8]),
    *top_open(260.0),
    cut(box=[0.7, 330.0, 3.0], at=[-123.3, 0, -1.0]),
    kind="solids",
    base="lower edge of the band",
    c="photo",
    src="T_REAR",
    tol=0.6,
    note="left housing; the light rib beside the end panel lies at its outer end",
)
S(
    "mixer_housing",
    dict(side=RIM, w=139.3),
    cut(box=[133.3, 296.0, 27.0], at=[0, 0, -1.2]),
    cut(box=[135.9, 20.0, 4.0], at=[1.0, -160.0, -3.9]),
    *top_open(150.0),
    kind="solids",
    base="lower edge of the band",
    c="photo",
    src="T_REAR",
    tol=0.6,
)
S(
    "end_panel",
    dict(inset=[[0, 0], [0, 5.6], [0.3, 5.9]], w=315.6, d=27.25, r=0.4, at=[2.95, 0, 13.625], axis=LEFTWARD),
    *[
        cut(rz=[[0.1, 3.9], [1.5, 3.9], [3.05, 6.1], [0.1, 6.1], [0.1, 3.9]], at=[2.95, y - 158.2, 27.25 + z], axis=LEFTWARD)
        for y in (8.0, 309.0)
        for z in (-10.0, -20.0)
    ],
    kind="solids",
    base="lower edge of the panel",
    c="photo",
    src="P_CORNER",
    tol=0.5,
    note="left panel, its outer face looks to the left; the right one is its mirror image",
)
for id in ("end_screw", "plate_screw"):
    S(
        id,
        dict(rz=[[1.5, 0], [2.65, 1.0], [2.7, 1.2], [2.55, 1.4], [0.1, 1.4]]),
        *star(2.6, 0.5, 1.4),
        base="lowest point of the head",
        c="est",
        src=None,
        tol=0.5,
    )
S(
    "base_screw",
    dict(rz=[[3.0, 0], [3.0, 1.2], [2.4, 2.0], [1.2, 2.4], [0.1, 2.4]]),
    *cross(3.3, 0.9, 1.3, 2.4, 45),
    base="under the head",
    c="est",
    src=None,
    tol=1.0,
)
S(
    "socket_screw",
    dict(rz=[[2.45, 0], [2.45, 0.45], [1.9, 0.85], [0.9, 1.0], [0.1, 1.0]]),
    *cross(2.8, 0.7, 0.45, 1.0, 45),
    base="floor of its recess",
    src="T_REAR",
    tol=0.5,
)
S(
    "rca_screw",
    dict(rz=[[2.3, 0], [2.3, 0.7], [1.8, 1.35], [0.8, 1.6], [0.1, 1.6]]),
    *cross(2.7, 0.7, 0.8, 1.6, 45),
    base="floor of the recess",
    src="T_REAR",
    tol=0.5,
)
LX_ = [[round(x - 48.5, 2), z] for x, z in LEG_OUT]
INNER = [
    [round(a - 48.5, 2), b]
    for a, b in ((53.6, -1.0), (57.6, -1.0), (57.6, 3.4), (54.4, 12.4), (66.6, 35.4), (62.6, 35.4), (51.6, 13.2), (54.7, 3.4))
]
S(
    "leg",
    dict(pts=LX_, d=46.3),
    *[cut(pts=INNER, d=0.9, at=[0, y, 0]) for y in (-13.9, -4.6, 4.6, 13.9)],
    cut(
        inset=[[9.0, -1.3], [0.2, 0.05], [0.0, 1.0]],
        w=38.0,
        d=44.0,
        r=0.5,
        at=[round(42.5 - 48.5, 2), 0, 18.0],
        axis=[-0.857, 0, 0.515],
    ),
    kind="solids",
    base="standing face of the foot",
    c="photo",
    src="T_FRONT",
    tol=1.0,
    note="left leg, swung out, seen from the front: x from the middle of the piece; the right legs are its mirror image",
)
S("rating_label", dict(box=[81.0, 50.7, 0.1], r=1.0), base="underside of the case", src="T_BOT", tol=0.8)
S(
    "seal",
    dict(cyl=[19.8, 0.1]),
    dict(cyl=[13.0, 0.02], at=[0, 0, 0.1], colour="#262829"),
    base="underside of the case",
    src="T_BOT",
    tol=0.5,
)
S("qc_sticker", pill(12.0, 8.5, 0, 0.1), base="underside of the case", src="T_BOT", tol=0.6)
S("motor_lid", dict(xy=OCT, h=1.0), base="underside of the lid", c="photo", src="S_TOP", tol=0.5)

# ---- platter
hub = lambda r, w, l, z, n, first: dict(
    r=r, count=n, first_deg=first, dia=w, w=w, long=l, z=z, lean_deg=48.6, rise=0.3, shape="triangle"
)
ROWS = [hub(99.9, 1.7, 2.0, 2.5, 140, 2.05), hub(96.6, 3.2, 3.6, 6.1, 130, 0.86), hub(92.85, 1.6, 2.0, 10.2, 120, 2.48)]
S(
    "platter",
    dict(rz=RZ),
    dict(rz=[[0.1, 12.36], [89.9, 12.36], [89.9, 12.42], [0.1, 12.42], [0.1, 12.36]], colour="#19191a"),
    *[
        cut(
            rz=[[0.1, -1.0], [10.25, -1.0], [10.25, 12.0], [10.6, 12.45], [10.6, 13.5], [0.1, 13.5], [0.1, -1.0]],
            at=[s * 39.8, 0, 0],
        )
        for s in (-1, 1)
    ],
    dots=ROWS,
)
S(
    "platter_disc",
    ring(4.8, 19.5, 0, 0.4),
    ring(19.5, 20.75, 0, 0.2, colour="#4a4a4c"),
    base="0.35 below the platter top",
    src="T_BARE",
    tol=0.6,
)
S("spindle", dict(rz=P.parts["spindle"]["profile"]["rz"]), cut(box=[10.0, 1.2, 1.4], at=[0, 0, 2.6]))
S("slipmat", ring(3.75, 89.0, 0, 1.0), ring(85.8, 87.2, 0.98, 1.02, colour="#e0233a"))
for id in ("record", "record_label", "thin_slipmat", "knob_ring", "motor_pulley"):
    S(id, dict(rz=P.parts[id]["profile"]["rz"]))
for id in ("knob_light", "browser_ring"):
    S(id, dict(rz=P.parts[id]["profile"]["rz"], glow=1.0))

# ---- keys and pads
WHITE_ = dict(colour="#f2f2f2")
for id in (
    "key_21",
    "key_21_tri",
    "key_shift",
    "key_9_tri",
    "key_23_tri",
    "key_23",
    "key_phones",
    "key_beatmatch",
    "key_fx",
    "key_fx_bar",
    "pad",
):
    h, w, d, r, b = sz(id, "h"), sz(id, "w"), sz(id, "d"), dm(id, "corner_r"), 0.4
    e = [[0, 0], [0, round(h - 0.6 * b, 2)], [round(0.3 * b, 2), round(h - 0.17 * b, 2)], [b, h]]
    more = []
    if id.endswith("_tri"):
        X, Y, q = w / 2 - 0.35, d / 2 - 0.35, 3.7
        more = [dict(xy=[[X, Y], [X - q, Y], [X, Y - q]], h=0.04, at=[0, 0, round(h - 0.015, 3)], colour="#cfcfca", glow=0.5)]
    if id == "key_beatmatch":
        more = [
            dict(
                xy=[[s * u, v] for u, v in ((8.4, -1.4), (2.6, -0.4), (2.4, 1.2))],
                h=0.05,
                at=[0, 0, h - 0.02],
                colour="#ff2e4d",
                glow=1.0,
            )
            for s in (-1, 1)
        ]
    if id == "key_fx_bar":
        more = [dict(box=[6.0, 1.1, 0.05], r=0.3, at=[0, 2.5, h - 0.02], colour="#e9e9e6", glow=0.6)]
    S(
        id,
        dict(inset=e, w=w, d=d, r=max(r, b + 0.05), **(dict(glow=0.6) if id == "pad" else {})),
        *more,
        base="surface (the cap goes on below it, down to its switch)",
        c="photo",
        src="S_TOP",
        tol=0.4,
    )
for id, lit in (("key_cue", "#ff4a22"), ("key_play", "#22d98a")):
    h, w, d, cw, cd = sz(id, "h"), sz(id, "w"), sz(id, "d"), dm(id, "cap_w"), dm(id, "cap_d")
    S(
        id,
        dict(inset=[[0, 0], [0, h - 0.3], [0.3, h]], w=w, d=d, r=0.9, **GOLDR),
        cut(box=[cw + 0.8, cd + 0.8, 3.0], r=0.5, at=[0, 0, -0.5]),
        dict(box=[cw + 0.8, cd + 0.8, h - 0.35], r=0.5, colour=lit, glow=1.0),
        dict(inset=[[0, 0], [0, h - 0.25], [0.2, h - 0.05]], w=cw, d=cd, r=0.4, colour="#0e0e0f"),
        base="surface",
        c="photo",
        src="P_GOLD",
        tol=0.5,
    )

# ---- knobs
ptr = lambda top, side_r, z0: [
    dict(box=[1.1, 5.6, 0.1], at=[0, -2.9, round(top - 0.03, 2)], **WHITE_),
    dict(box=[1.1, 1.0, round(top - z0 - 0.4, 2)], at=[0, round(-(side_r - 0.05), 2), z0], **WHITE_),
]
S(
    "knob_small",
    dict(rz=P.parts["knob_small"]["profile"]["rz"] + [[0.1, 16.9]]),
    *flutes(12, 6.2, 0.5, 2.2, 1.9, 15.6, 15),
    dict(rz=[[4.8, 16.75], [5.5, 16.45], [5.6, 16.55], [4.9, 16.93], [4.8, 16.75]], colour="#4a4a4c"),
    *ptr(16.9, 6.1, 0.6),
)
disc = lambda r, z: [dict(cyl=[2 * r, 0.3], at=[0, 0, round(z - 0.35, 2)], colour="#101011")] + [
    ring(a, a + 0.25, z - 0.06, z - 0.01, colour="#38383a") for a in [0.6 + 0.75 * i for i in range(int((r - 0.5) / 0.75))]
]
S(
    "knob_filter",
    dict(rz=[[9.1, 0], [9.25, 13.4], [6.0, 13.5], [0.1, 13.5]], colour="#141415"),
    *flutes(24, 9.2, 0.35, 1.1, -0.5, 13.45, 7.5),
    dict(rz=[[6.65, 13.3], [9.25, 13.4], [9.1, 14.4], [7.4, 16.4], [6.75, 16.5], [6.65, 13.3]], **GOLDR),
    dict(cyl=[13.4, 2.6], at=[0, 0, 13.4], colour="#101011"),
    *disc(6.65, 16.4),
    dict(box=[0.9, 7.2, 0.08], at=[0, -3.3, 16.4], **GOLDR),
    dict(box=[0.9, 1.0, 14.6], at=[0, -9.0, 0.6], **GOLDR),
)
S(
    "enc_autoloop",
    dict(rz=[[7.2, 0], [7.2, 10.5], [5.0, 10.6], [0.1, 10.6]], colour="#141415"),
    *flutes(22, 7.2, 0.35, 0.7, -0.5, 10.55),
    dict(rz=[[4.6, 10.4], [7.2, 10.5], [7.1, 10.9], [5.4, 12.8], [4.7, 12.9], [4.6, 10.4]], **GOLDR),
    dict(cyl=[9.3, 2.0], at=[0, 0, 10.4], colour="#101011"),
    *disc(4.6, 12.75),
)
S(
    "enc_browser",
    dict(rz=[[10.8, 0], [10.8, 17.8], [8.0, 17.9], [0.1, 17.9]], colour="#141415"),
    *flutes(28, 10.8, 0.35, 0.8, -0.5, 17.85),
    dict(rz=[[7.3, 17.7], [10.8, 17.8], [10.6, 18.3], [8.4, 20.7], [7.4, 20.8], [7.3, 17.7]], **GOLDR),
    dict(cyl=[14.7, 2.7], at=[0, 0, 17.8], colour="#101011"),
    *disc(7.3, 20.65),
)

# ---- paddles, faders, switch
S(
    "paddle_well",
    dict(inset=[[0, 0], [0, 0.25], [0.15, 0.4]], w=25.3, d=27.5, r=3.0),
    cut(box=[20.7, 23.2, 2.0], r=0.8, at=[-0.05, -0.05, -0.7]),
    base="FX strip",
    src="S_TOP",
    tol=0.4,
)
f = P.parts["paddle"]["profile"]
S(
    "paddle",
    dict(pts=f["wide"], d=20.0, within=dict(pts=f["narrow"], d=24.0, turn=-90)),
    dict(box=[17.6, 1.8, 0.1], at=[0, 0, 11.15], **GOLDR),
)
S(
    "tempo_frame",
    dict(xy=rrect(-10.6, -57.6, 10.6, 57.6, 0.8, 4), h=1.0, holes=[rrect(-1.3, -50.4, 1.7, 50.1, 0.6, 4)]),
    kind="solids",
    base="underside of the panel",
    src="S_TOP",
    tol=0.5,
)


def fcap(id, foot, line, stem):
    f, w, d = P.parts[id]["profile"], sz(id, "w"), sz(id, "d")
    S(
        id,
        dict(pts=f["wide"], d=d + 2, within=dict(pts=f["narrow"], d=w + 2, turn=-90)),
        *([cut(box=[40, 40, foot + 1.0], at=[0, 0, -1.0])] if foot else []),
        dict(box=[stem[0], stem[1], round(foot + 3.2, 2)], at=[0, 0, -3.0], colour="#0c0c0d"),
        *line,
    )


fcap(
    "cap_tempo",
    0.3,
    [dict(box=[16.4, 1.3, 0.06], at=[0, 0, 12.77], **WHITE_)]
    + [dict(box=[0.12, 1.3, 8.6], at=[s * 8.6, 0, 3.9], **WHITE_) for s in (-1, 1)],
    [6.0, 1.4],
)
G_ENDS = lambda top: [
    dict(pts=[[s * 10.75, 1.2], [s * 11.03, 1.2], [s * 10.8, top - 0.6], [s * 10.45, top], [s * 10.3, top]], d=0.7, **GOLDR)
    for s in (-1, 1)
]
fcap("cap_channel", 0.7, [dict(box=[20.8, 0.7, 0.06], at=[0, 0, 13.47], **GOLDR), *G_ENDS(13.5)], [5.0, 1.4])
fcap(
    "cap_cross",
    1.4,
    [dict(box=[0.7, 20.8, 0.06], at=[0, 0, 14.27], **GOLDR)]
    + [dict(q, turn=90) for q in G_ENDS(14.3)]
    + [dict(box=[12.0, 2.3, 0.3], at=[0, 0, -0.9], colour="#0c0c0d")],
    [1.4, 4.0],
)
S(
    "curve_switch",
    dict(inset=[[0, -1.5], [0, 0.2], [1.2, 0.8]], w=15.8, d=10.0, r=1.0),
    cut(box=[10.4, 5.4, 4.0], r=0.4, at=[0, 0, -0.9]),
    dict(box=[10.4, 5.4, 0.2], at=[0, 0, -1.0], colour="#070708"),
    dict(box=[2.9, 5.0, 1.2], at=[-2.9, 0, -0.9], colour="#55585c"),
    *[dict(box=[0.45, 5.0, 0.25], at=[-2.9 + u, 0, 0.3], colour="#8a8d92") for u in (-0.9, 0, 0.9)],
    base="plate top",
    c="photo",
    src="P_GOLD",
    tol=0.6,
)
for id in ("channel_window", "master_window"):
    n_, p_, c_ = (
        (9, 7.51, ["#ff3a3a", "#ff8a3a", "#ff8a3a"] + ["#23e06a"] * 6)
        if id == "channel_window"
        else (5, 7.52, ["#ff3a3a", "#ff8a3a"] + ["#23e06a"] * 3)
    )
    S(
        id,
        dict(box=[sz(id, "w"), sz(id, "d"), 0.4], r=1.0),
        *[
            dict(
                cyl=[1.6, 0.03], at=[0, round((i - (n_ - 1) / 2) * p_ + (0.14 if n_ == 9 else 0.29), 2), 0.39], colour=c, glow=1.0
            )
            for i, c in enumerate(c_)
        ],
        base="0.35 below the plate top",
        src="S_TOP",
        tol=0.4,
    )
U_ = [[-61.5, -40], [61.5, -40], [61.5, 40], [-61.5, 40]]
fad = (
    lambda x, y, w, d: [dict(box=[w, d, 11.0], r=0.5, at=[x, y, 1.6], colour="#1a1a1c", metal=True)]
    + [
        dict(
            cyl=[2.0, max(w, d) - 4],
            at=[
                x - (max(w, d) / 2 - 2 if w > d else 0) + (0 if w > d else s * 3),
                y - (0 if w > d else max(w, d) / 2 - 2) + (s * 3 if w > d else 0),
                13.2,
            ],
            axis=RIGHTWARD if w > d else PLAYERWARD,
            **NICKEL,
        )
        for s in (-1, 1)
    ]
    + [dict(box=[1.4, 5.0, 11.0] if w > d else [5.0, 1.4, 11.0], at=[x, y, 12.6], colour="#0c0c0d")]
)
S(
    "fader_module",
    dict(xy=U_, h=1.6, holes=[rrect(-34, -36, 34, 20, 2.0, 4)]),
    *fad(-53.5, 8.2, 11.0, 60.0),
    *fad(53.9, 8.2, 11.0, 60.0),
    *[q for q in fad(0.0, 28.0, 60.0, 11.0)],
    kind="solids",
    base="lowest point of the board",
    c="est",
    src=None,
    tol=4.0,
    note="board and three dual rail faders read from angled shop pictures; heights are estimates",
)

# ---- front: y runs down, z toward the player
hexagon = lambda flats, first=0: [
    [round(flats / 2 / cos(30) * sin(first + 30 + 60 * i), 3), round(flats / 2 / cos(30) * cos(first + 30 + 60 * i), 3)]
    for i in range(6)
]
S(
    "jack_635_front",
    ring(8.0, 9.5, -0.5, 0.5, colour="#111112"),
    dict(xy=hexagon(17.0), h=2.6, holes=[circ(0, 0, 12.4)], at=[0, 0, 0.5], **NICKEL),
    ring(4.5, 6.2, -8.0, 3.6, **GOLD),
    dict(cyl=[9.0, 0.5], at=[0, 0, -8.5], colour="#050505"),
    base="front wall",
    c="photo",
    src="T_FRONT",
    tol=0.8,
)
S(
    "jack_35_front",
    dict(rz=[[1.8, -12.0], [3.5, -12.0], [3.5, 0.3], [3.2, 0.5], [2.1, 0.5], [1.8, 0.1], [1.8, -12.0]]),
    ring(2.9, 3.3, 0.35, 0.52, **NICKEL),
    dict(cyl=[5.5, 0.5], at=[0, 0, -12.5], colour="#050505"),
    base="front wall",
    src="T_FRONT",
    tol=0.5,
)

# ---- rear
PINW = 4.2
S(
    "xlr_rear",
    dict(rz=[[8.3, -12.0], [11.15, -12.0], [11.15, 0.4], [10.9, 0.6], [8.6, 0.6], [8.3, 0.3], [8.3, -12.0]]),
    dict(cyl=[17.0, 1.0], at=[0, 0, -13.0], colour="#0a0a0b"),
    dict(box=[4.0, 1.4, 11.0], at=[0, -8.0, -12.0], colour="#1b1b1d"),
    *[
        dict(rz=[[1.2, 0], [1.2, 9.6], [0.6, 10.2], [0.1, 10.2]], at=[x, y, -12.2], colour="#d8b56a", metal=True)
        for x, y in ((-PINW, 0.0), (PINW, 0.0), (0, 4.1))
    ],
    base="socket wall",
    c="photo",
    src="T_REAR",
    tol=0.5,
)
S(
    "rca_recess",
    dict(inset=[[0, -6.0], [0, 0]], w=35.3, d=21.8, r=10.0),
    cut(inset=[[0.7, -5.0], [0.6, -0.8], [0.05, 0.0], [0.05, 1.0]], w=35.3, d=21.8, r=10.0),
    base="socket wall; everything lies behind it",
    c="photo",
    src="T_REAR",
    tol=0.5,
)
for c, col in (("red", "#e0323e"), ("white", "#f2f2f2")):
    S(
        f"rca_{c}",
        ring(3.6, 4.2, 0, 5.0, **GOLD),
        ring(1.65, 3.6, 0, 4.8, colour=col),
        dict(cyl=[3.4, 0.6], colour="#0c0c0d"),
        base="floor of the oval recess, 5 behind the wall",
        src="T_REAR",
        tol=1.0,
    )
S(
    "jack_635_rear",
    ring(3.3, 5.2, -13.0, 0.4, **GOLD),
    ring(5.2, 6.25, -13.0, -0.6, colour="#0c0c0d"),
    dict(cyl=[10.0, 0.5], at=[0, 0, -13.5], colour="#050505"),
    base="socket wall",
    src="T_REAR",
    tol=0.5,
)
S(
    "usb_b_rear",
    dict(box=[17.4, 16.7, 11.5], r=1.5, at=[0, 0, -13.0]),
    dict(
        xy=[[-5.05, 4.8], [5.05, 4.8], [5.05, -2.8], [3.1, -4.8], [-3.1, -4.8], [-5.05, -2.8]],
        h=10.0,
        at=[0, 0.1, -11.4],
        **NICKEL,
    ),
    cut(xy=[[-4.5, 4.25], [4.5, 4.25], [4.5, -2.6], [2.85, -4.2], [-2.85, -4.2], [-4.5, -2.6]], h=9.0, at=[0, 0.1, -9.6]),
    dict(box=[5.6, 3.2, 7.6], at=[0, 0.1, -9.8], colour="#0c0c0d"),
    base="socket wall",
    c="photo",
    src="T_REAR",
    tol=0.6,
)
S(
    "power_button",
    dict(inset=[[0, 0], [0, 1.4], [0.6, 2.0]], w=21.4, d=18.0, r=1.8),
    cut(box=[19.3, 15.0, 6.0], r=0.8, at=[0, 0, -2.0]),
    dict(inset=[[0, -3.0], [0, 1.4], [0.4, 1.8]], w=18.7, d=14.4, r=0.8, colour="#232325"),
    base="socket wall",
    src="T_REAR",
    tol=1.0,
)
S(
    "dc_jack",
    dict(box=[10.4, 12.2, 12.0], r=0.5, at=[0, 0, -11.8]),
    cut(cyl=[6.7, 10.0], at=[0.25, -1.25, -8.6]),
    dict(cyl=[2.1, 8.0], bevel=0.3, at=[0.25, -1.25, -8.8], **GOLD),
    base="socket wall",
    src="T_REAR",
    tol=0.5,
)
S(
    "lock_slot",
    dict(
        xy=[[8.35, -2.75], [8.35, 2.75], [-0.25, 2.75], [-0.25, 1.2], [-8.35, 1.2], [-8.35, -1.4], [-0.25, -1.4], [-0.25, -2.75]],
        h=0.2,
        at=[0, 0, -3.0],
    ),
    base="floor of the slot, 3 behind the wall",
    src="T_REAR",
    tol=0.5,
)
for id in ("bag", "adapter"):
    f = P.parts[id]["profile"]
    S(id, dict(inset=f["inset"], w=sz(id, "w"), d=sz(id, "d"), r=f["r"]))
for id in ("usb_cable", "mains_cable"):
    f = P.parts[id]["profile"]
    S(id, dict(path=f["path"], dia=f["dia"]))

# ---- the let-in plates: outline and every hole, made from the openings and slots of the pieces that stand in them
ITEMS = [(q, P.parts[q["part"]]["dims"]) for q in P.items]


def holes_in(x0, y0, x1, y1):
    out = []
    for q, d in ITEMS:
        if q.get("points") or q["face"] not in (None, "top") or q["part"] in ("plate_screw",):
            continue
        x, y = (float(q["a"]), float(q["b"])) if q["face"] else (float(q["x"]), float(q["y"]))
        s = q["kw"].get("slot") if q["face"] else None
        if s:
            b_, r, dia = (
                (
                    [s["x"] - s["w"] / 2, s["y0"], s["x"] + s["w"] / 2, s["y1"]]
                    if "y0" in s
                    else [s["x0"], s["y"] - s["w"] / 2, s["x1"], s["y"] + s["w"] / 2]
                ),
                s["w"] / 2 - 0.02,
                None,
            )
        elif "opening_dia" in d:
            v = float(d["opening_dia"])
            b_, r, dia = [x - v / 2, y - v / 2, x + v / 2, y + v / 2], 0, v
        elif "opening_w" in d and "opening_d" in d:
            a, b = float(d["opening_w"]), float(d["opening_d"])
            b_, r, dia = [x - a / 2, y - b / 2, x + a / 2, y + b / 2], float(d.get("opening_corner_r", 0.9)), None
        else:
            continue
        if b_[0] > x0 and b_[1] > y0 and b_[2] < x1 and b_[3] < y1:
            out.append((q["id"], circ(x, y, dia, 144 if dia > 60 else 48) if dia else rrect(*b_, r, 5)))
    return out


def plate(id, x0, y0, x1, y1, r, skip=(), more=()):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    H_ = [h for i, h in holes_in(x0, y0, x1, y1) if not i.startswith(tuple(skip) or ("-",))] + list(more)
    move = lambda pts: [[round(u - cx, 2), round(v - cy, 2)] for u, v in pts]
    P.parts[id]["profile"] = dict(
        kind="plate",
        xy=move(rrect(x0, y0, x1, y1, r, 4)),
        holes=[move(h) for h in H_],
        base="underside of the sheet",
        note=f"{len(H_)} holes, each made from the opening of the piece that stands in it",
        src="S_TOP",
        tol=0.6,
    )


plate("mixer_plate", 256.8, 1.7, 395.6, 156.0, 0.5, more=[circ(x, y, 5.7, 32) for p, x, y in TOPSCREWS[:4]])
plate("fx_strip", 256.8, 156.05, 395.6, 192.95, 0.3)
plate("fader_plate", 257.1, 193.2, 395.1, 313.2, 0.8, more=[circ(x, y, 5.7, 32) for p, x, y in TOPSCREWS[4:]])
lid = [[round(41.0 + u * 1.04, 2), round(39.75 + v * 1.04, 2)] for u, v in OCT]
inside = lambda p, poly: all(
    (poly[i][0] - poly[i - 1][0]) * (p[1] - poly[i - 1][1]) - (poly[i][1] - poly[i - 1][1]) * (p[0] - poly[i - 1][0]) >= 0
    for i in range(len(poly))
)
CIR = circ(116.4, 114.5, 208.8, 180)
far = [q for q in lid if math.hypot(q[0] - 116.4, q[1] - 114.5) > 104.4]
k0 = next(i for i in range(len(CIR)) if inside(CIR[i], lid) and not inside(CIR[i - 1], lid))
rest = [q for q in CIR[k0:] + CIR[:k0] if not inside(q, lid)]
start = min(
    range(len(lid)), key=lambda i: math.degrees(math.atan2(lid[i][1] - 114.5, lid[i][0] - 116.4)) % 360 if lid[i] in far else 999
)
walk = [q for q in lid[start:] + lid[:start] if q in far]
OPEN = walk + rest  # platter opening and lid opening in one outline
plate("deck_plate", 7.3, 1.6, 255.3, 220.9, 0.5, skip=("deck_left.platter", "deck_left.pitch", "plate.motor_lid"), more=[OPEN])
plate("deck_strip", 7.3, 220.9, 255.3, 231.7, 0.2)
plate("pad_field", 7.3, 231.7, 255.3, 313.3, 0.5)
