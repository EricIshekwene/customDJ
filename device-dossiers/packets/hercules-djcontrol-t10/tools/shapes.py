# ---------------------------------------------------------------- 5b. real shapes
# Every piece that is more than a plain box or disc gets its body here, out of simple solids in its own axes: x right, y toward the player, z up from its base.
# Pieces on the front and rear: x to the viewer's right, y down, z out of the wall. Pieces on the underside: z downward.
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
    """a rounded rectangle as a list of points"""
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


def pill(w, h, z0, z1, r=None, **k):
    """a flat oval or rounded plate between two heights"""
    return dict(inset=[[0, z0], [0, z1]], w=w, d=h, r=h / 2 if r is None else r, **k)


def flutes(n, r, deep, wide, z0, z1, first=0.0):
    """n round grooves down the side of a knob"""
    q = (wide * wide / 4 + deep * deep) / (2 * deep)
    return [
        cut(
            cyl=[round(2 * q, 2), round(z1 - z0, 2)],
            at=[round((r + q - deep) * sin(first + 360 * i / n), 3), round(-(r + q - deep) * cos(first + 360 * i / n), 3), z0],
        )
        for i in range(n)
    ]


def cross(size, wide, z0, z1, turn=0):
    """cross recess of a Phillips screw"""
    return [
        cut(box=[size, wide, round(z1 - z0 + 0.5, 2)], at=[0, 0, z0], turn=turn),
        cut(box=[size, wide, round(z1 - z0 + 0.5, 2)], at=[0, 0, z0], turn=turn + 90),
    ]


# ---- case
HOLE_AT = [(bx(u), by(v)) for u, v in HOLES]


def underside(id, x0, x1):
    """the screw holes of one block of the bottom case"""
    cx, cy = {"base_deck_l": (185.03, 176.5), "base_deck_r": (764.83, 176.5), "base_mixer": (474.91, 168.3)}[id]
    return [cut(cyl=[9.6, 9.0], at=[round(x - cx, 2), round(y - cy, 2), -1.0]) for x, y in HOLE_AT if x0 <= x < x1]


def block(id, cx, sign, well_x, foot_x, ramp, grip_x, *more):
    f = P.parts[id]["profile"]
    X = lambda x: round(x - cx, 2)
    q = [dict(pts=f["wide"], d=346, within=dict(pts=f["narrow"], d=346, turn=-90))]
    for y, yl in ((65.2, 65.6), (275.15, 274.9)):
        q += [
            cut(box=[dm(id, "leg_well_w"), 53.0, 12.6], r=1.5, at=[X(well_x), round(y - 176.5, 2), -1.0]),
            cut(box=[22.0, 48.0, 22.5], r=1.0, at=[X(foot_x), round(yl - 176.5, 2), -1.0]),
            cut(pts=[[X(ramp[0]), 11.5], [X(ramp[1]), 21.5], [X(ramp[1]), 11.0]], d=48.0, at=[0, round(yl - 176.5, 2), 0]),
        ]
    q += [
        cut(
            pts=[[-76.55, 0], [-77.0, -1.0], [77.0, -1.0], [76.55, 0], [61.5, 31.0], [-61.5, 31.0]],
            d=25.0,
            turn=-90,
            at=[X(grip_x), -1.45, 0],
        )
    ]
    S(id, *q, *underside(id, 0 if sign < 0 else 598, 352 if sign < 0 else 950), *more)


back = lambda x, z, y=9.7, cx=185.03, cy=176.5: [round(x - cx, 2), round(y - cy, 2), z]
block(
    "base_deck_l",
    185.03,
    -1,
    187.2,
    195.6,
    (230.8, 206.6),
    17.5,
    pill(34.8, 10.3, 0, 8, at=back(326.85, 13.07, 11.7), axis=REARWARD, cut=True),
    cut(box=[18.9, 14.7, 12.0], at=back(291.15, 16.54, 17.7), axis=REARWARD),
    cut(box=[11.7, 13.4, 14.0], at=back(265.08, 17.03, 19.7), axis=REARWARD),
    cut(box=[9.1, 5.3, 10.0], at=back(228.75, 18.2, 12.7), axis=REARWARD),
    cut(box=[9.0, 2.3, 10.0], at=back(237.5, 18.2, 12.7), axis=REARWARD),
)
hatch_cut = lambda cx, cy: cut(box=[48.6, 49.0, 23.0], r=1.0, at=[round(615.7 - cx, 2), round(175.3 - cy, 2), -1.0])
block(
    "base_deck_r",
    764.83,
    1,
    766.45,
    754.4,
    (723.4, 743.4),
    932.5,
    hatch_cut(764.83, 176.5),
    cut(box=[12.6, 18.0, 6.0], r=1.5, at=[round(646.2 - 764.83, 2), round(175.3 - 176.5, 2), -1.0]),
)
S(
    "base_mixer",
    dict(
        pts=P.parts["base_mixer"]["profile"]["wide"],
        d=330,
        within=dict(pts=P.parts["base_mixer"]["profile"]["narrow"], d=330, turn=-90),
    ),
    *underside("base_mixer", 352, 598),
    hatch_cut(474.91, 168.3),
    *[
        pill(
            17.4, 13.6, 0, 6, 6.6, at=[round(405.78 - 474.91, 2), round(332.3 - 3.2 - 168.3, 2), 19.25], axis=PLAYERWARD, cut=True
        )
    ],
    cut(cyl=[13.0, 22.0], at=[round(545.19 - 474.91, 2), round(332.3 - 20 - 168.3, 2), 19.0], axis=PLAYERWARD),
    cut(cyl=[6.2, 17.0], at=[round(562.83 - 474.91, 2), round(332.3 - 15 - 168.3, 2), 18.9], axis=PLAYERWARD),
)
f = P.parts["deck_housing"]["profile"]
S(
    "deck_housing",
    dict(pts=f["narrow"], d=347.35, turn=-90, within=dict(inset=[[0, -1], [0, 27]], w=347.35, d=353.34, r=0.9)),
    cut(box=[324.0, 332.0, 40.0], at=[0, 0, -2.0]),
    cut(box=[341.3, 347.3, 30.0], at=[0, 0, 3.0]),
    cut(box=[1.0, 346.0, 2.0], at=[-171.67, 0, -1.0]),
)
WALLX, WALLY = 475.0, 177.28
socket_cut = lambda x, z, dia: cut(cyl=[dia, 9.0], at=[round(x - WALLX, 2), round(7.3 - WALLY, 2), z], axis=REARWARD)
SOCKET_SCREWS = [(534.5, 34.1), (514.7, 14.3), (507.0, 34.1), (487.2, 14.3), (435.9, 38.4), (415.9, 15.1)]
S(
    "mixer_housing",
    dict(
        pts=[[-175.8, 33.1], [-176.07, 49.6], [-174.86, 59.1], [175.9, 59.1], [176.07, 56.1], [176.07, 33.1]],
        d=242.29,
        turn=-90,
        within=dict(inset=[[0, 30], [0, 62]], w=242.29, d=352.14, r=0.9),
    ),
    cut(box=[236.3, 324.5, 40.0], at=[0, -10.25, 31.0]),
    cut(box=[236.3, 346.0, 30.0], at=[0, 0, 36.1]),
    dict(box=[239.15, 3.0, 33.2], at=[0, round(2.8 - WALLY, 2), 0]),
    pill(20.0, 6.5, 30, 40, at=[2.0, round(341.75 - WALLY, 2), 0], cut=True),
    *[
        socket_cut(x, z, d)
        for x, z, d in (
            (572.81, 18.38, 11.2),
            (552.71, 18.38, 11.2),
            (524.6, 24.03, 23.0),
            (497.0, 24.03, 23.0),
            (425.7, 26.6, 23.4),
        )
    ],
    *[socket_cut(x, z, 7.0) for x, z in SOCKET_SCREWS],
    *[
        pill(37.1, 22.7, 0, 9, 8.0, at=[round(x - WALLX, 2), round(7.3 - WALLY, 2), z], axis=REARWARD, cut=True)
        for x, z in ((458.6, 18.1), (381.59, 18.15))
    ],
)
S(
    "end_panel",
    dict(inset=[[0, 0], [0, 5.66], [0.34, 6.0]], w=349.94, d=28.0, r=0.6, at=[3.0, 0, 14.0], axis=LEFTWARD),
    kind="solids",
    base="lower edge of the band",
    note="left panel; the outer face looks to the left; the right panel is the same piece turned by 180 degrees",
    src="TOP",
    tol=0.5,
)
S("end_screw", dict(cyl=[3.6, 1.0], bevel=0.15), *cross(2.0, 0.5, 0.6, 1.0, 45))
S("plate_screw", dict(rz=[[1.4, 0], [2.45, 1.05], [2.45, 1.4]]), *cross(2.8, 0.75, 0.6, 1.4, 45))
S("base_screw", dict(rz=[[3.0, 0], [3.0, 1.2], [2.4, 2.0], [1.2, 2.4]]), *cross(3.3, 0.9, 1.3, 2.4, 45))
S("socket_screw", dict(rz=[[2.45, 0], [2.45, 0.45], [1.9, 0.85], [0.9, 1.0]]), *cross(2.8, 0.7, 0.45, 1.0, 45))
S("rca_screw", dict(rz=[[2.2, 0], [2.2, 0.7], [1.7, 1.35], [0.8, 1.6]]), *cross(2.6, 0.7, 0.8, 1.6, 45))
S(
    "leg",
    dict(pts=LEG_SIDE, d=46.3),
    cut(inset=[[0, 0], [-12.0, 1.35]], w=21.3, d=20.0, r=0.5, at=[-2.85, 0, 18.75]),
    dict(box=[12.0, 46.3, 1.25], at=[-19.55, 0, 18.75]),
    *[
        cut(
            box=[60.0, 1.5, 3.0],
            at=[round(16.25 + t * 10.3 - 0.9 * 0.873, 2), 0, round(t * 18.5 + 0.9 * 0.487, 2)],
            axis=[0.873, 0, -0.487],
        )
        for t in (0.22, 0.42, 0.62, 0.82)
    ],
    kind="solids",
)
S("pip", dict(rz=[[1.5, 0], [1.4, 0.35], [0.9, 0.6]]))
S("hatch", dict(box=[48.0, 48.4, 2.0], r=1.0), dict(box=[11.0, 9.0, 1.6], r=1.0, at=[29.0, 0, 0]))

# ---- platter
SLOT = [tuple(float(v) for v in q.strip("()").split(",")) for q in KID.split()]
S(
    "platter",
    dict(rz=RZ),
    dict(rz=[[0.1, 14.8], [126.4, 14.8], [126.4, 14.86], [0.1, 14.86], [0.1, 14.8]], colour="#202022"),
    *[
        cut(
            rz=[[9.93, -1.0], [9.93, 14.45], [10.4, 14.9], [10.4, 16.0]],
            at=[round(40.05 * sin(a), 3), round(-40.05 * cos(a), 3), 0],
        )
        for a in (45, 135, 225, 315)
    ],
    *[cut(xy=[[u, -v] for u, v in SLOT], h=18.0, at=[0, 0, -1.0], turn=a) for a in (0, 180)],
    dots=[
        dict(r=round(145.15 - 1.294 * h, 2), count=n, dia=w, z=h, lean_deg=37.7, rise=0.3, shape="triangle", w=w, long=l)
        for n, h, w, l in ((120, 12.1, 2.6, 2.6), (130, 7.65, 5.0, 5.1), (140, 3.2, 2.9, 2.9))
    ],
)
TAB = [
    [
        [round(r * sin(a + b), 2), round(-r * cos(a + b), 2)]
        for r, b in ((146.9, -2), (147.8, -2), (147.8, 0), (147.8, 2), (146.9, 2))
    ]
    for a in (0, 90, 180, 270)
]
S(
    "platter_ring",
    ring(94.0, 147.2, 0, 1.0, glow=1.0),
    *[dict(xy=t, h=1.0, glow=1.0) for t in TAB],
    base="1.15 below the plate top",
    src="S_TOP",
    tol=0.6,
)
S(
    "platter_disc",
    ring(7.0, 19.5, 0, 0.5),
    ring(19.5, 21.0, 0, 0.45, colour="#c4c6c9", metal=True),
    base="0.45 below the platter top",
    src="H_SUZ",
    tol=0.6,
)
S("spindle", dict(rz=P.parts["spindle"]["profile"]["rz"]))

# ---- keys and pads: rounded box with a small round edge on top
for id, b in [
    (k, 0.4)
    for k in (
        "key_256",
        "key_256_bar",
        "key_251_bar",
        "key_251",
        "key_beatmatch",
        "key_214_bar",
        "key_214",
        "key_214_phones",
        "key_9_bar",
        "key_9",
        "key_9_loop",
        "key_tap",
    )
] + [("pad", 0.9)]:
    h, w, d, r = sz(id, "h"), sz(id, "w"), sz(id, "d"), dm(id, "corner_r")
    e = [[0, 0], [0, round(h - 0.6 * b, 2)], [round(0.3 * b, 2), round(h - 0.17 * b, 2)], [b, h]]
    more = (
        [
            dict(
                xy=[[s * u, v] for u, v in ((8.7, -1.6), (3.1, -1.7), (2.1, 1.3))],
                h=0.05,
                at=[0, 0, h - 0.02],
                colour="#f8644c",
                glow=1.0,
            )
            for s in (-1, 1)
        ]
        if id == "key_beatmatch"
        else []
    )
    S(
        id,
        dict(inset=e, w=w, d=d, r=max(r, b + 0.05), **(dict(glow=0.6) if id == "pad" else {})),
        *more,
        base="plate top (the cap goes on below it, down to its switch)",
    )
for id in ("key_cue", "key_play"):
    h, fw_, fd, cw, cd = sz(id, "h"), dm(id, "frame_w"), dm(id, "frame_d"), dm(id, "cap_w"), dm(id, "cap_d")
    S(
        id,
        dict(inset=[[0, 0], [0, h - 0.25], [0.25, h]], w=fw_, d=fd, r=1.6, colour="#c9bdb9", metal=True),
        cut(box=[cw + 0.2, cd + 0.2, 2.0], r=0.9, at=[0, 0, -0.5]),
        dict(inset=[[0, 0], [0, h - 0.2], [0.2, h - 0.05]], w=cw, d=cd, r=0.8, colour="#0e0e0f"),
        base="plate top",
    )
S("led_bar_w", dict(box=[9.5, 0.8, 0.3], r=0.3, glow=0.8), base="key top, let in")
S("led_bar_s", dict(box=[6.3, 0.9, 0.3], r=0.3), base="key top, let in")

# ---- knobs
ptr = lambda top, side_r, z0: [
    dict(box=[1.3, 6.1, 0.1], at=[0, -3.0, round(top - 0.03, 2)], colour="#f2f2f2"),
    dict(box=[1.3, 1.7, round(top - z0, 2)], at=[0, round(-(side_r + 0.05), 2), z0], colour="#f2f2f2"),
]
rz = P.parts["knob_small"]["profile"]["rz"]
S(
    "knob_small",
    dict(rz=rz),
    *flutes(12, 6.2, 0.5, 2.2, 1.9, 16.4, 15),
    dict(rz=[[4.8, 17.85], [5.72, 17.5], [5.8, 17.62], [4.9, 18.02], [4.8, 17.85]], colour="#474345"),
    *ptr(18.0, 6.15, 0.6),
)
S(
    "knob_front",
    dict(rz=P.parts["knob_front"]["profile"]["rz"]),
    *flutes(12, 6.1, 0.5, 2.2, 1.9, 10.0, 15),
    dict(rz=[[4.95, 11.35], [5.72, 11.0], [5.8, 11.12], [5.05, 11.52], [4.95, 11.35]], colour="#474345"),
    *ptr(11.5, 6.05, 0.6),
)
S(
    "knob_filter",
    dict(rz=[[9.2, 0], [9.21, 12.8], [7.0, 12.85]], colour="#141415"),
    *flutes(20, 9.2, 0.4, 1.7, -0.5, 13.5, 9),
    dict(
        rz=[[6.9, 12.7], [9.12, 12.8], [9.05, 14.8], [8.3, 16.1], [7.1, 16.8], [6.95, 16.7], [6.9, 12.7]],
        colour="#c9a596",
        metal=True,
    ),
    dict(cyl=[14.0, 3.9], at=[0, 0, 12.8], colour="#8a8a8c", metal=True),
    dict(xy=[[-0.45, 0], [-0.7, -7.0], [0.7, -7.0], [0.45, 0]], h=0.08, at=[0, 0, 16.68], colour="#c9b3aa", metal=True),
)
S(
    "enc_autoloop",
    dict(rz=[[7.21, 0], [7.21, 10.3], [5.0, 10.35]], colour="#141415"),
    *flutes(16, 7.21, 0.35, 1.6, -0.5, 11.0),
    dict(
        rz=[[4.9, 10.2], [7.14, 10.3], [7.1, 11.0], [6.5, 11.8], [5.1, 12.2], [4.95, 12.1], [4.9, 10.2]],
        colour="#d8b3a4",
        metal=True,
    ),
    dict(cyl=[10.0, 1.85], at=[0, 0, 10.3], colour="#8a8a8c", metal=True),
)
S(
    "enc_browser",
    dict(rz=[[12.6, 0], [12.6, 0.62]], colour="#101011"),
    dict(rz=[[0.1, 0.6], [12.75, 0.6], [12.75, 11.7], [0.1, 11.7], [0.1, 0.6]], colour="#b9b0ac", metal=True),
    dict(
        rz=[[11.55, 11.3], [12.95, 11.4], [13.0, 11.65], [12.75, 12.1], [12.2, 12.3], [11.6, 12.3], [11.55, 12.2], [11.55, 11.3]],
        colour="#e0d6d2",
        metal=True,
    ),
    dict(cyl=[23.0, 0.06], at=[0, 0, 11.68], colour="#050505"),
    dict(cyl=[21.0, 0.45], bevel=0.2, at=[0, 0, 11.7], colour="#181818"),
    dots=[
        dict(
            r=12.75,
            count=34,
            first_deg=(j % 2) * 360 / 68,
            dia=2.0,
            top_dia=0.5,
            z=round(1.85 + 1.22 * j, 2),
            lean_deg=90,
            rise=0.4,
            shape="diamond",
            w=2.4,
            long=2.44,
            top=0.25,
        )
        for j in range(9)
    ],
)
for id in (
    "knob_ring",
    "knob_light",
    "autoloop_ring",
    "browser_ring",
    "knob_front_ring",
    "slipsheet",
    "slipmat",
    "record",
    "record_label",
):
    S(id, dict(rz=P.parts[id]["profile"]["rz"], **(dict(glow=1.0) if id in ("autoloop_ring", "browser_ring") else {})))
S("browser_disc", dict(cyl=[44.3, 0.6]), base="0.5 below the plate top", src="S_TOP", tol=0.4)
S(
    "usb_switch_well",
    pill(13.6, 8.8, 0, 1.0),
    pill(10.9, 5.8, -0.5, 1.5, cut=True),
    pill(10.9, 5.8, 0, 0.1, colour="#0a0a0b"),
    base="0.9 below the plate top",
    src="S_TOP",
    tol=0.4,
)
S("usb_switch", dict(rz=P.parts["usb_switch"]["profile"]["rz"]))

# ---- paddles and faders
S(
    "paddle_well",
    dict(inset=[[0, 0], [0, 0.35], [0.15, 0.5]], w=25.1, d=27.1, r=3.0),
    cut(box=[21.5, 23.15, 2.0], r=0.5, at=[0, 0, -0.7]),
    base="gloss strip",
    src="S_TOP",
    tol=0.4,
)
f = P.parts["paddle"]["profile"]
S(
    "paddle",
    dict(pts=f["wide"], d=20.0, within=dict(pts=f["narrow"], d=24.0, turn=-90)),
    dict(box=[15.4, 0.9, 0.08], at=[0, 0, 11.68], colour="#eafff0", glow=1.0),
    *[
        dict(box=[2.1, 1.35, 0.1], r=0.5, at=[0, s * 8.0, 1.8], axis=[0, s * 0.571, 0.821], colour="#ffffff", glow=1.0)
        for s in (-1, 1)
    ],
    *[dict(box=[0.5, 5.2, 0.12], at=[s * 9.8, 6.8, 2.63], axis=[0, 0.571, 0.821], colour="#3f6bff", glow=1.0) for s in (-1, 1)],
)
S(
    "tempo_frame",
    dict(inset=[[0, 0], [0, 1.25], [0.15, 1.4]], w=26.0, d=120.6, r=2.5, colour="#2c2c2e"),
    cut(box=[21.3, 117.0, 4.0], r=1.5, at=[0, 0.2, -1.0]),
    dict(box=[21.4, 117.1, 0.6], r=1.5, at=[0, 0.2, 0], colour="#202022"),
    cut(box=[2.8, 99.7, 4.0], r=0.3, at=[0.1, 0.15, -2.0]),
    base="1.4 below the plate top",
    src="S_TOP",
    tol=0.5,
)


def cap(id, foot, line, *more):
    f, w, d = P.parts[id]["profile"], sz(id, "w"), sz(id, "d")
    stem = {"cap_tempo": [4.0, 1.2, 3.0], "cap_channel": [5.1, 1.4, 3.0], "cap_cross": [1.4, 3.8, 3.0]}[id]
    S(
        id,
        dict(pts=f["wide"], d=d + 2, within=dict(pts=f["narrow"], d=w + 2, turn=-90)),
        cut(box=[40, 40, foot + 1.0], at=[0, 0, -1.0]),
        dict(box=stem, at=[0, 0, foot - 2.95], colour="#0c0c0d"),
        *line,
        *more,
    )


WHITE_ = dict(colour="#f2f2f2")
cap(
    "cap_tempo",
    0.0,
    [dict(box=[16.4, 1.45, 0.06], at=[0, -0.3, 13.07], **WHITE_)]
    + [
        dict(
            pts=[[s * 8.4, 3.8], [s * 8.55, 3.8], [s * 8.55, 12.7], [s * 8.2, 13.13], [s * 8.1, 13.0]],
            d=1.45,
            at=[0, -0.3, 0],
            **WHITE_,
        )
        for s in (-1, 1)
    ],
)
cap(
    "cap_channel",
    0.7,
    [dict(box=[20.4, 1.4, 0.06], at=[0, 0, 13.07], **WHITE_)]
    + [
        dict(pts=[[s * 10.6, 0.8], [s * 10.85, 0.8], [s * 10.6, 12.7], [s * 10.2, 13.13], [s * 10.1, 13.0]], d=1.4, **WHITE_)
        for s in (-1, 1)
    ],
)
cap(
    "cap_cross",
    1.2,
    [dict(box=[1.8, 18.5, 0.06], at=[0, 0.1, 15.87], **WHITE_)],
    *[
        dict(pts=[[-2.1, 6.0], [2.1, 6.0], [0, 9.65]], d=t, at=[0, y, 0], colour="#d8323a")
        for y, t in ((11.22, 0.3), (-11.08, 0.45))
    ],
    dict(box=[20.6, 2.3, 0.3], at=[0, -0.3, -0.9], colour="#0c0c0d"),
)
S(
    "induxfader_module",
    dict(box=[77.5, 13.0, 41.0], r=0.5),
    *[dict(cyl=[3.0, 60.0], at=[-30.0, y, 43.0], axis=RIGHTWARD, colour="#b8babd", metal=True) for y in (-3.5, 3.5)],
    dict(box=[12.0, 11.0, 4.0], at=[0, 0, 41.2], colour="#2a2a2b"),
    dict(box=[1.2, 4.0, 1.9], at=[0, 0, 45.1], colour="#8a8c90", metal=True),
    base="lowest point of the module",
    src=None,
    tol=10.0,
    note="stand-in for the space only: block as large as an Innofader, two rails and a carriage as the maker describes them; not read from a picture",
)

# ---- windows
for id in ("tempo_window", "vu_window"):
    S(id, dict(box=[sz(id, "w"), sz(id, "d"), 0.4], r=sz(id, "corner_r")), base="0.35 below the plate top")
S(
    "align_window",
    dict(box=[25.9, 8.8, 0.4], r=0.4),
    dict(box=[1.2, 8.7, 0.03], at=[12.3, 0, 0.39], colour="#d8d8d8", glow=0.4),
    base="0.35 below the plate top",
)

# ---- front: y runs down, z toward the player
hexagon = lambda flats, first=0: [
    [round(flats / 2 / cos(30) * sin(first + 30 + 60 * i), 3), round(flats / 2 / cos(30) * cos(first + 30 + 60 * i), 3)]
    for i in range(6)
]
GOLD, NICKEL = dict(colour="#d9a93c", metal=True), dict(colour="#c9cbce", metal=True)
S(
    "reverse_well",
    dict(inset=[[0, -3.0], [0, 0]], w=17.3, d=13.5, r=6.6),
    cut(inset=[[2.2, -1.0], [0.6, -0.5], [0.05, 0.1], [0.05, 1.0]], w=17.3, d=13.5, r=6.6),
    pill(12.7, 10.8, -2.9, 1.0, 5.3, cut=True),
    pill(12.8, 10.9, -3.2, -2.85, 5.3, colour="#0c0c0d"),
    base="recess wall; everything lies behind it",
    src="S_FRONT",
    tol=0.6,
)
S("reverse_switch", dict(rz=P.parts["reverse_switch"]["profile"]["rz"]))
S(
    "jack_635_front",
    dict(rz=[[6.45, 0], [9.0, 0], [9.0, 0.9], [8.7, 1.2], [6.45, 1.2], [6.45, 0]], **NICKEL),
    dict(xy=hexagon(13.9), h=2.5, holes=[circ(0, 0, 12.9)], at=[0, 0, 1.2], **NICKEL),
    ring(4.6, 6.45, -8.0, 2.6, colour="#1a1a1b"),
    ring(3.18, 4.55, -14.0, 3.2, **GOLD),
    dict(cyl=[9.0, 0.5], at=[0, 0, -14.5], colour="#050505"),
    base="recess wall",
    src="S_FRONT",
    tol=1.0,
)
S(
    "jack_35_front",
    dict(rz=[[1.8, -12.0], [3.0, -12.0], [3.0, 0.3], [2.8, 0.5], [2.1, 0.5], [1.8, 0.1], [1.8, -12.0]], **NICKEL),
    dict(cyl=[5.5, 0.5], at=[0, 0, -12.5], colour="#050505"),
    base="recess wall",
    src="T_FPAN",
    tol=0.5,
)
S(
    "feeling_wheel",
    dict(cyl=[24.0, 5.0], bevel=0.4),
    *flutes(48, 12.0, 0.4, 0.9, -0.5, 5.5),
    base="its rear face; the axis points to the player",
    src=None,
    tol=5.0,
)

# ---- rear: x to the viewer's right (lower x of the unit), y down, z out of the wall
S(
    "jack_635_rear",
    ring(3.18, 4.7, -13.0, 0.5, **GOLD),
    ring(4.7, 5.6, -13.0, -1.0, colour="#0c0c0d"),
    dict(cyl=[9.0, 0.5], at=[0, 0, -13.5], colour="#050505"),
    base="socket wall",
    src="S_REAR",
    tol=0.4,
)
S(
    "xlr_rear",
    dict(rz=[[8.0, -12.0], [10.7, -12.0], [10.7, 0.4], [10.5, 0.6], [8.3, 0.6], [8.0, 0.3], [8.0, -12.0]]),
    dict(cyl=[16.2, 1.0], at=[0, 0, -13.0]),
    ring(10.7, 11.5, -3.0, -1.2, colour="#0a0a0b"),
    *[
        dict(rz=[[1.2, 0], [1.2, 9.6], [0.6, 10.2]], at=[x, y, -12.2], colour="#d8c9a8", metal=True)
        for x, y in ((-4.05, -0.2), (4.05, -0.2), (0, 3.95))
    ],
    base="socket wall",
    src="S_REAR",
    tol=0.5,
)
for c, col in (("red", "#e0525e"), ("white", "#f2f2f2")):
    S(
        f"rca_{c}",
        ring(3.55, 4.15, 0, 5.0, colour="#e4e4e2", metal=True),
        ring(2.75, 3.6, 0, 4.7, colour="#f0f0ee"),
        ring(1.65, 2.75, 0, 4.75, colour=col),
        ring(4.15, 4.9, 0, 0.6, colour="#e4e4e2", metal=True),
        dict(cyl=[3.4, 0.6], colour="#0c0c0d"),
        base="floor of the oval recess, 5.0 behind the wall",
        src="V_REAR",
        tol=0.5,
    )
S(
    "rca_recess",
    dict(inset=[[0, -6.0], [0, 0]], w=37.0, d=22.6, r=8.0),
    cut(inset=[[0.7, -5.0], [0.6, -0.6], [0.05, 0.0], [0.05, 1.0]], w=37.0, d=22.6, r=8.0),
    base="socket wall; everything lies behind it",
    src="S_REAR",
    tol=0.5,
)
S(
    "combo_rear",
    dict(rz=[[8.5, -4.0], [9.75, -4.0], [9.75, 0.4], [9.5, 0.6], [8.7, 0.6], [8.5, 0.3], [8.5, -4.0]]),
    ring(9.75, 11.7, -4.0, -1.0, colour="#141415"),
    dict(cyl=[17.0, 1.0], at=[0, 0, -5.0], colour="#050505"),
    dict(cyl=[14.2, 13.0], at=[0, 0, -13.0]),
    cut(cyl=[6.35, 12.0], at=[0, 0, -11.0]),
    *[cut(cyl=[3.0, 12.0], at=[x, y, -11.0]) for x, y in ((-4.6, 0), (4.6, 0), (0, 4.6))],
    dict(cyl=[16.0, 0.5], at=[0, 0, -11.2], colour="#050505"),
    base="socket wall",
    src="S_REAR",
    tol=0.5,
)
S(
    "usb_recess",
    dict(inset=[[0, -3.0], [0, 0]], w=34.7, d=10.2, r=5.0),
    cut(inset=[[0.5, -2.0], [0.4, -0.4], [0.05, 0.0], [0.05, 1.0]], w=34.7, d=10.2, r=5.0),
    *[pill(9.0, 3.2, -4.0, 0.5, at=[x, 0, 0], cut=True) for x in (-7.45, 7.55)],
    base="rear wall of the left deck; everything lies behind it",
    src="S_REAR",
    tol=0.5,
)
S(
    "usb_c_rear",
    pill(9.6, 3.7, -1.0, 0.4),
    pill(8.34, 2.56, -7.0, 1.0, cut=True),
    dict(box=[6.7, 0.7, 5.6], at=[0, 0, -5.8], colour="#0c0c0d"),
    pill(9.0, 3.2, -6.2, -5.7, colour="#0c0c0d"),
    base="floor of the pocket",
    src="S_REAR",
    tol=0.5,
)
S(
    "power_rocker",
    dict(inset=[[0, 0], [0, 1.4], [0.6, 2.0]], w=22.5, d=18.4, r=3.0),
    cut(box=[18.9, 14.7, 6.0], r=1.0, at=[0, 0, -2.0]),
    dict(pts=[[-9.4, -2.0], [9.4, -2.0], [9.4, 0.6], [0, 1.5], [-9.4, 3.0]], d=14.6),
    base="rear wall of the left deck",
    src="S_REAR",
    tol=1.0,
    note="which side of the rocker is pressed in is not known",
)
S(
    "dc_jack",
    dict(box=[11.4, 13.1, 14.4], r=0.5, at=[0, 0, -14.0]),
    cut(cyl=[6.3, 10.0], at=[0, -1.04, -8.6]),
    dict(cyl=[2.0, 8.0], bevel=0.3, at=[0, -1.04, -8.8], **NICKEL),
    base="rear wall of the left deck",
    src="S_REAR",
    tol=0.5,
)
S(
    "lock_slot",
    dict(
        xy=[[8.9, -2.65], [8.9, 2.65], [-0.2, 2.65], [-0.2, 1.15], [-8.9, 1.15], [-8.9, -1.15], [-0.2, -1.15], [-0.2, -2.65]],
        h=0.2,
        at=[0, 0, -3.0],
    ),
    base="floor of the slot, 3 behind the wall",
    src="S_REAR",
    tol=0.5,
)

# ---- the let-in plates: outline and every hole, made from the openings and slots of the pieces that stand in them
ITEMS = [
    (q, P.parts[q["part"]]["dims"])
    for q in P.items
    if q["id"].startswith(("deck_left.", "mixer.", "fx.", "pads_", "plate.tempo_left", "plate.slip_stems_left"))
]


def holes_in(x0, y0, x1, y1, skip=()):
    out = []
    for q, d in ITEMS:
        if q["part"] in skip or q.get("points") or q["face"] not in (None, "top"):
            continue
        x, y = (float(q["a"]), float(q["b"])) if q["face"] else (float(q["x"]), float(q["y"]))
        s = q["kw"].get("slot") if q["face"] else None
        if s:
            a = (
                [s["x"] - s["w"] / 2, s["y0"], s["x"] + s["w"] / 2, s["y1"]]
                if "y0" in s
                else [s["x0"], s["y"] - s["w"] / 2, s["x1"], s["y"] + s["w"] / 2]
            )
            box_, r, dia = a, 0.3, None
        elif "opening_dia" in d:
            v = float(d["opening_dia"])
            box_, r, dia = [x - v / 2, y - v / 2, x + v / 2, y + v / 2], 0, v
        elif "opening_w" in d and "opening_d" in d:
            a, b = float(d["opening_w"]), float(d["opening_d"])
            box_, r, dia = [x - a / 2, y - b / 2, x + a / 2, y + b / 2], float(d.get("opening_corner_r", 0.9)), None
        else:
            continue
        if box_[0] > x0 and box_[1] > y0 and box_[2] < x1 and box_[3] < y1:
            out.append((q["id"], circ(x, y, dia, 144 if dia > 60 else 48) if dia else rrect(*box_, r, 5)))
    return out


def plate(id, x0, y0, x1, y1, r, skip=(), more=(), **look_):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    H_ = [h for _, h in holes_in(x0, y0, x1, y1, skip)] + list(more)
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


sp = P.parts["slip_stems_panel"]
sx0, sy0, sx1, sy1 = [float(v) for v in moved(T["F428"], LSH).rect]
IN_PANEL = ("deck_left.slip", "deck_left.slip_prev", "deck_left.slip_next", "deck_left.vocal", "deck_left.instrumental")
ALL = ITEMS
ITEMS = [q for q in ALL if q[0]["id"] in IN_PANEL]
m = LX(313.2, "left")
mv = lambda pts: [[round(u - (sx0 + sx1) / 2, 2), round(v - (sy0 + sy1) / 2, 2)] for u, v in pts]
S(
    "slip_stems_panel",
    *[
        dict(xy=mv(rrect(a, sy0, b, sy1, 0.6, 3)), h=1.0, holes=[mv(h) for _, h in holes_in(a, sy0, b, sy1)], colour=c)
        for a, b, c in ((sx0, m, "#090909"), (m, sx1, "#181818"))
    ],
    base="1.0 below the plate top",
    src="S_TOP",
    tol=0.5,
)
ITEMS = [q for q in ALL if q[0]["id"] not in IN_PANEL]
plate("deck_plate", 9.51, 4.49, 350.87, 348.86, 1.2, more=[rrect(sx0 - 0.15, sy0 - 0.15, sx1 + 0.15, sy1 + 0.15, 1.0, 4)])
plate("mixer_plate", 354.37, 4.48, 595.63, 123.84, 0.6)
plate("fx_strip", 354.37, 124.35, 595.63, 165.29, 0.6)
plate("removable_plate", 354.37, 165.78, 595.63, 348.85, 0.6)
