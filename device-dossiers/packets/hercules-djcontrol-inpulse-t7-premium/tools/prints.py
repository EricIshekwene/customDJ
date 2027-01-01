# ---------------------------------------------------------------- 6. printing
INK, BLK = "#e6e6e6", "#0d0d0d"
# ---- surfaces that differ from the plain housing (areas, not prints)
for x0, x1 in ((7.3, 255.3), (396.9, 644.7)):
    P.print("printed_fill", [x0, 1.6, x1, 220.9], "S_TOP", color="#222224", what="surface of the brushed deck plate, not a print")
    P.print("printed_fill", [x0, 220.9, x1, 231.7], "S_TOP", color="#08080a", what="surface of the gloss deck strip, not a print")
P.print(
    "printed_fill", [256.8, 156.05, 395.6, 192.95], "P_TOP", color="#050506", what="surface of the gloss FX strip, not a print"
)
P.print(
    "printed_fill",
    [257.1, 193.2, 395.1, 313.2],
    "F_PLATE",
    color="#c9a052",
    corner_r=0.8,
    what="surface of the gold fader plate, not a print",
)
for x in (256.1, 396.3):
    P.print("recess", [x - 0.4, 1.1, x + 0.4, 315.3], "P_KEYS", what="seam between two housings, 0.8 wide")
for x0, x1 in ((7.3, 255.3), (396.9, 644.7)):
    P.print("recess", [x0, 313.3, x1, 313.9], "P_KEYS", what="groove behind the front rim, 0.6 wide")
for pl, x, y in TOPSCREWS:
    P.print(
        "recess",
        [round(x - 2.85, 2), round(y - 2.85, 2), round(x + 2.85, 2), round(y + 2.85, 2)],
        "F_PLATE",
        corner_r=2.85,
        what="screw hole 5.7 mm",
    )


def on_piece(on):
    return dict(on=on, level=round(TOPS[on] + 0.02, 2)) if on else {}


def w(text, x0, y0, x1, y1, on=None, color=INK, src="S_TOP", tol=0.3, **kw):
    if on:  # read on the top picture, moved back by the parallax of its key top
        (x0, y0), (x1, y1) = fl(x0, y0, TOPS[on]), fl(x1, y1, TOPS[on])
    P.text(text, box(round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2), src, tol=tol), color=color, **on_piece(on), **kw)


# ---- decks. Words were read on the left deck and checked on the right one, which is the same print 389.7 to 390.7 further right
for n, dx in DECKS:
    D_ = f"deck_{n}"
    k = lambda s: dict(on=f"{D_}.{s}")
    KD = lambda s: float(T[f"{D_}.{s}"].x) - float(T[f"deck_left.{s}"].x)  # how far this very key moved in the picture
    for t, s, x0, y0, x1, y1 in (
        ("assist/prep", "assist_prep", 225.8, 47.1, 242.5, 50.0),
        ("back", "back", 230.8, 61.0, 237.9, 63.5),
        ("range", "range", 230.2, 80.8, 238.6, 83.6),
        ("shift", "shift", 24.1, 241.5, 30.9, 244.2),
        ("sync", "sync", 42.6, 242.1, 50.0, 244.5),
        ("hot cue 1", "mode_hotcue", 75.0, 241.6, 88.8, 244.4),
        ("loop 2", "mode_loop", 104.6, 241.6, 114.2, 244.5),
        ("stems 3", "mode_stems", 130.9, 241.7, 143.4, 244.2),
        ("sampler 4", "mode_sampler", 157.0, 241.6, 172.4, 244.5),
        ("in", "loop_in", 205.8, 265.5, 208.2, 268.1),
        ("out", "loop_out", 231.9, 265.7, 237.1, 268.1),
        ("instrumental", "instrumental", 197.5, 285.6, 214.5, 288.1),
        ("vocal", "vocal", 230.5, 285.5, 238.8, 288.1),
        ("◀◀", "pitch_bend_minus", 204.4, 298.4, 209.8, 301.4),
        ("▶▶", "pitch_bend_plus", 231.8, 298.2, 237.2, 301.2),
    ):
        w(t, x0 + KD(s), y0, x1 + KD(s), y1, **k(s))
    w("CUE", 28.3 + KD("cue"), 263.9, 39.5 + KD("cue"), 268.1, color="#ff7a2a", src="P_GOLD", tol=0.5, **k("cue"))
    w("▶/II", 27.6 + KD("play"), 289.1, 40.1 + KD("play"), 295.0, color="#22d98a", **k("play"))
    for j in range(8):
        s = f"pad{j + 1}"
        X, Y = float(T[f"{D_}.{s}"].x), float(T[f"{D_}.{s}"].y)
        w(str(j + 1), X + 6.7, Y + 5.0, X + 8.4, Y + 7.6, color="#202020", src="P_KEYS", tol=0.5, **k(s))
    q = dx + (0.6 if n == "right" else 0.0)
    for t, x0, y0, x1, y1, c in (
        ("deck", 18.1, 224.2, 33.5, 229.0, WHITE),
        ("1" if n == "left" else "2", 35.1, 224.2, 37.8, 229.0, WHITE),
        ("beat align", 108.6, 225.8, 123.9, 229.0, GREEN),
        ("mode 5", 76.9, 249.2, 88.4, 251.9, INK),
        ("mode 6", 104.2, 249.2, 115.9, 251.9, INK),
        ("mode 7", 132.0, 249.2, 143.4, 251.9, INK),
        ("mode 8", 159.2, 249.2, 170.9, 251.9, INK),
    ):
        kw = (
            dict(font="very heavy, wide", bold=True)
            if c == WHITE
            else dict(lit="lit from behind, nearly invisible when off") if c == GREEN else {}
        )
        w(t, x0 + q, y0, x1 + q, y1, color=c, **kw)
    for t, x0, y0, x1, y1, c in (
        ("tempo", 229.8, 226.1, 239.9, 229.0, GREEN),
        ("keylock", 228.6, 88.5, 240.2, 91.8, INK),
        ("autoloop", 214.2, 256.1, 228.0, 259.0, INK),
        ("4beat", 202.8, 274.1, 211.6, 276.8, INK),
        ("<", 209.8, 307.6, 211.4, 310.0, INK),
        ("parameter", 213.0, 307.5, 228.6, 310.8, INK),
        (">", 230.0, 307.6, 231.6, 310.0, INK),
        ("−", 247.1, 130.8, 249.4, 131.5, WHITE),
        ("+", 247.2, 178.2, 249.5, 180.6, WHITE),
    ):
        w(t, x0 + dx, y0, x1 + dx, y1, color=c, **(dict(lit="lit from behind") if c == GREEN else {}))
    for pts, what in (
        ([[98.6, 225.6], [104.8, 226.8], [104.8, 228.5]], "arrow left of beat align"),
        ([[134.2, 225.6], [128.1, 226.8], [128.1, 228.5]], "arrow right of beat align"),
    ):
        pts = [[round(a + q, 2), b] for a, b in pts]
        P.print(
            "printed_icon",
            [min(p[0] for p in pts), 225.6, max(p[0] for p in pts), 228.5],
            "S_TOP",
            icon=what,
            outline=pts,
            color=WHITE,
            lit="white, or red on the side to correct",
        )
    for pts, what in (
        ([[247.2, 138.5], [250.3, 143.7], [247.2, 143.4]], "tempo arrow up"),
        ([[247.3, 166.2], [250.3, 165.8], [247.2, 171.3]], "tempo arrow down"),
    ):
        pts = [[round(a + dx, 2), b] for a, b in pts]
        P.print(
            "printed_icon",
            [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
            "S_TOP",
            icon=what,
            outline=pts,
            color="#8a8d92",
            lit="grey, lights red when the tempo must go this way",
        )
    P.print(
        "printed_fill",
        [round(247.4 + dx, 2), 154.0, round(250.6 + dx, 2), 155.8],
        "S_TOP",
        corner_r=0.4,
        color=WHITE,
        what="light bar at the middle of the tempo fader",
    )
    for i in range(25):  # the ticks of the Premium Edition are longer than those of the standard T7
        y, end = 105.3 + i * 4.155, i in (0, 24)
        for x0, x1 in (((225.6, 233.0), (236.5, 243.6)) if end else ((227.7, 232.7), (236.5, 241.6))):
            hh = 0.3 if end else 0.2
            P.print(
                "printed_line",
                [round(x0 + dx, 2), round(y - hh, 2), round(x1 + dx, 2), round(y + hh, 2)],
                "P_MIX",
                color="#dcdcdc",
            )
    c0 = PLX[n]
    P.print(
        "printed_line",
        [round(c0 - 1.45, 2), 5.2, round(c0 - 0.55, 2), 10.6],
        "S_TOP",
        color=INK,
        what="tick at the rear of the platter, 0.9 wide",
    )
    a, b = (106.0, 112.5)
    P.print(
        "printed_line",
        [round(c0 + a * 0.7071, 2), round(PLY - b * 0.7071, 2), round(c0 + b * 0.7071, 2), round(PLY - a * 0.7071, 2)],
        "S_TOP",
        points=[[round(c0 + a * 0.7071, 2), round(PLY - a * 0.7071, 2)], [round(c0 + b * 0.7071, 2), round(PLY - b * 0.7071, 2)]],
        line_mm=0.9,
        color=INK,
        what="tick at 45 degrees",
    )
    # ---- disc label, turned with its cue line
    on, Z = f"{D_}.record_label", round(float(HP) + float(HM) + 1.42, 2)
    cx, cy, A = c0, PLY, CUE[n]
    rot = lambda r, t: [round(cx + r * sin(t), 2), round(cy - r * cos(t), 2)]
    P.print(
        "printed_line",
        [
            min(rot(4, A)[0], rot(40, A)[0]) - 0.4,
            min(rot(4, A)[1], rot(40, A)[1]),
            max(rot(4, A)[0], rot(40, A)[0]) + 0.4,
            max(rot(4, A)[1], rot(40, A)[1]),
        ],
        "S_TOP",
        points=[rot(4, A), rot(40, A)],
        line_mm=1.0,
        color=WHITE,
        on=on,
        level=Z,
        what="cue line on the label",
    )
    for r, d in ((34.95, 1.6), (32.9, 1.2), (31.1, 0.8)):
        angs = [i * 5.0 + 2.5 * (r == 32.9) for i in range(72)]
        P.print(
            "printed_dots",
            [cx - r, cy - r, cx + r, cy + r],
            "S_TOP",
            centre=[cx, cy],
            r_mm=r,
            dot_mm=d,
            angles_deg=angs,
            color=WHITE,
            on=on,
            level=Z,
            shape="triangle, point to the middle",
            what=f"ring of 72 small triangles, r {r}; the pair beside the cue line is left out",
        )
    P.print(
        "printed_arc",
        [cx - 16, cy - 16, cx + 16, cy + 16],
        "S_TOP",
        centre=[cx, cy],
        r_outer=16.1,
        arcs=[dict(a0=0, a1=359.9, w0=0.25, w1=0.25)],
        color="#77777a",
        on=on,
        level=Z,
        what="thin ring on the label",
    )
    # words: read with the cue line at 48 degrees, its parallax taken off; u runs along the cue line, v to its right-hand side
    m = lambda u, v: [round(cx + u * sin(A) + v * cos(A), 2), round(cy - u * cos(A) + v * sin(A), 2)]
    g = [m(-20.3, 11.0), m(21.0, 11.0), m(21.0, 15.0), m(-20.3, 15.0)]
    far_ = m(0.35, 15.0 + 2000)  # a very large circle: the words stand on a straight line
    P.print(
        "printed_arc_text",
        [min(p[0] for p in g), min(p[1] for p in g), max(p[0] for p in g), max(p[1] for p in g)],
        "S_TOP",
        text="Digital core. Analog roots.",
        size_mm=3.6,
        centre=far_,
        r_mm=2000.0,
        from_deg=round(A - 90 - 0.592, 3),
        to_deg=round(A - 90 + 0.592, 3),
        reads="from the middle",
        color=INK,
        on=on,
        level=Z,
        note="one straight line beside the cue line; turns with the disc",
    )
    g = [m(-11.0, -22.0), m(10.0, -22.0), m(10.0, -10.5), m(-11.0, -10.5)]
    P.brand(
        [min(p[0] for p in g), min(p[1] for p in g), max(p[0] for p in g), max(p[1] for p in g)],
        "S_TOP",
        "maker name on the disc label, white, red underline, along the cue line on its other side",
        on=on,
        level=Z,
    )
w("DJCONTROL INPULSE T7", 9.4, 5.8, 80.8, 10.9, color=WHITE, src="P_TOP2", tol=0.7, font="technical, letters with small gaps")
P.print("printed_fill", [52.0, 11.5, 80.5, 14.6], "P_TOP2", color=WHITE, what="white box of the words PREMIUM EDITION")
w("PREMIUM EDITION", 53.2, 12.0, 79.3, 14.1, color=BLK, src="P_TOP2", tol=0.6)

# ---- upper mixer
for c, dx in (("1", 0.0), ("2", 54.0)):
    for t, x0, y0, x1, y1 in (
        ("gain", 296.1, 28.8, 302.2, 31.8),
        ("high", 296.0, 58.2, 302.2, 61.4),
        ("mid", 296.4, 88.0, 301.9, 90.8),
        ("low", 296.4, 118.0, 301.8, 120.8),
        ("filter", 295.5, 149.8, 302.6, 152.5),
    ):
        w(t, x0 + dx, y0, x1 + dx, y1)
for t, x0, y0, x1, y1 in (
    ("mic vol", 265.5, 43.6, 276.6, 46.2),
    ("master", 375.8, 44.0, 386.6, 46.4),
    ("cue", 259.8, 100.4, 264.6, 102.4),
    ("mix", 277.4, 99.8, 282.3, 102.4),
    ("vol", 270.9, 133.2, 275.4, 135.9),
    ("depth", 322.3, 174.9, 330.2, 177.9),
    ("MIC", 268.8, 12.7, 273.6, 15.5),
    ("MASTER", 375.0, 12.7, 387.0, 15.5),
    ("HEADPHONES", 261.1, 67.5, 281.4, 70.4),
):
    w(t, x0, y0, x1, y1, **(dict(color="#b9b9bb") if t == "depth" else {}))


def phones_sign(x0, y0, x1, y1):
    """headphone symbol: a half round band and two ear pads with a gap"""
    X, W2, Y = (x0 + x1) / 2, (x1 - x0) / 2, y0 + (y1 - y0) * 0.62
    ry, t = Y - y0, 0.10 * (x1 - x0)
    band = [[X + W2 * 0.86 * cos(a), Y - ry * sin(a)] for a in range(0, 181, 12)] + [
        [X + (W2 * 0.86 - t) * cos(a), Y - (ry - t) * sin(a)] for a in range(180, -1, -12)
    ]
    pad_ = lambda s: [
        [X + s * W2 * u, y0 + (y1 - y0) * v]
        for u, v in ((1.0, 0.62), (1.0, 0.92), (0.9, 1.0), (0.62, 1.0), (0.62, 0.52), (0.9, 0.52))
    ]
    return [[[round(a, 2), round(b, 2)] for a, b in q] for q in (band, pad_(-1), pad_(1))]


for r, on in (
    ([269.1, 103.1, 272.9, 106.4], None),
    ([265.8, 133.1, 269.3, 136.1], None),
    ([377.9, 121.5, 384.5, 126.4], "mixer.master_cue"),
    ([269.2, 207.6, 276.0, 212.6], "mixer.cue_1"),
    ([376.3, 207.4, 383.1, 212.4], "mixer.cue_2"),
):
    P.print(
        "printed_icon",
        r,
        outlines=phones_sign(*r),
        src="S_TOP" if on in (None, "mixer.master_cue") else "P_MIX",
        icon="headphones",
        color="#8f9194" if on == "mixer.master_cue" else INK,
        **on_piece(on),
    )
for t, y in (
    ("clip", 49.0),
    ("6", 56.65),
    ("3", 64.1),
    ("0", 71.4),
    ("-3", 78.85),
    ("-6", 86.3),
    ("-9", 93.95),
    ("-12", 101.2),
    ("-24", 108.8),
):
    hw = {"clip": 2.75, "6": 0.85, "3": 0.85, "0": 0.85, "-3": 1.5, "-6": 1.5, "-9": 1.5}.get(t, 2.4)
    w(t, 325.9 - hw, y - 1.2, 325.9 + hw, y + 1.2)
for t, y in (("clip", 64.1), ("6", 71.6), ("0", 79.0), ("-6", 86.5), ("-12", 93.95)):
    hw = {"clip": 2.75, "-6": 1.6, "-12": 2.2}.get(t, 0.9)
    w(t, 381.3 - hw, y - 1.2, 381.3 + hw, y + 1.2)
for x in (284.9, 366.5):
    P.print("printed_line", [x - 0.3, 3.3, x + 0.3, 154.6], "S_TOP", color=INK, what="line between the mixer columns")
P.print("printed_line", [259.9, 64.6, 282.0, 65.1], "S_TOP", color=INK, what="line above the headphone section")
for x0, x1, y in (
    (258.0, 268.4, 14.1),
    (274.2, 284.5, 14.1),
    (367.3, 374.3, 14.1),
    (387.7, 394.6, 14.1),
    (258.0, 260.6, 69.0),
    (281.9, 284.5, 69.0),
):
    h_ = 2.0 if y < 60 else 1.6
    P.print(
        "printed_pattern",
        [x0, y - h_, x1, y + h_],
        "S_TOP",
        pattern="fine grid: level lines crossed by upright gaps",
        pitch_mm=0.75,
        line_mm=0.25,
        color="#c9c9c9",
        what="hatched bar beside a heading",
    )
for k_, q in KNOBS.items():
    R, X, Y = q["r"], q["x"], q["y"]
    lined = k_.split(".")[1].split("_")[0] in ("gain", "high", "mid", "low", "filter")
    angs = [round(a) % 360 for a in q["deg"]] + ([0] if k_ == "mixer.fx_depth" else [])
    P.print(
        "printed_dots",
        [X - R, Y - R, X + R, Y + R],
        "S_TOP",
        centre=[round(X, 2), round(Y, 2)],
        r_mm=round(R, 2),
        dot_mm=round(q["dot"], 2),
        angles_deg=sorted(angs),
        color=INK,
        on_plate_round=k_,
    )
    if lined:
        r0, r1 = (10.0, 13.4) if "filter" in k_ else (7.6, 10.6)
        P.print(
            "printed_line",
            [round(X - 0.25, 2), round(Y - r1, 2), round(X + 0.25, 2), round(Y - r0, 2)],
            "S_TOP",
            color=INK,
            what="centre line of " + k_,
        )

# ---- FX strip
for x in (272.6, 379.5):
    w("hold", x - 3.3, 157.0, x + 3.3, 159.8, color="#a9a9ab", src="P_MIX", tol=0.5)
    w("on", x - 1.8, 188.9, x + 1.9, 191.0, color="#8f8f91")
w("−", 305.0, 164.9, 306.9, 165.6, on="mixer.fx_minus")
w("+", 344.9, 164.0, 347.5, 166.8, on="mixer.fx_plus")
for s, x in (("fx1_1", 291.9), ("fx1_2", 305.0), ("fx1_3", 318.4), ("fx2_1", 332.2), ("fx2_2", 345.2), ("fx2_3", 358.8)):
    w(s[-1], x, 182.0, x + 1.7, 184.5, on="mixer." + s)
for t, xm, a, b in (("fx1", 306.05, 288.6, 323.6), ("fx2", 346.3, 329.1, 364.2)):
    w(t, xm - 1.95, 189.1, xm + 1.95, 191.5, color="#c9c9cb")
    for x0, x1 in ((a, xm - 3.9), (xm + 3.9, b)):
        P.print("printed_line", [round(x0, 2), 190.55, round(x1, 2), 190.85], "S_TOP", color="#c9c9cb", what="line beside " + t)

# ---- gold plate: everything in black, read on the plate itself at 21 px per mm
G = lambda *r: [mx(r[0]), my(r[1]), mx(r[2]), my(r[3])]


def gl(x0, y0, x1, y1, **kw):
    P.print("printed_line", G(x0, y0, x1, y1), "F_PLATE", color=BLK, **kw)


w("beatmatch guide", *G(56.4, 23.5, 81.9, 26.7), color=BLK, src="F_PLATE", tol=0.2)
for i in range(9):
    y, end = 46.9 + i * 4.685, i in (0, 8)
    for (a, b), (c, d) in (
        (((1.4, 13.4), (18.3, 30.3)), ((4.5, 13.3), (18.4, 27.25))),
        (((108.25, 120.2), (125.15, 137.1)), ((111.3, 120.2), (125.2, 134.05))),
    ):
        for x0, x1 in ((a, b) if end else (c, d)):
            hh = 0.25 if end else 0.15
            gl(x0, y - hh, x1, y + hh)
for i in range(9):
    x, long_ = 50.5 + i * 4.675, i in (0, 4, 8)
    hh = 0.25 if long_ else 0.15
    for y0, y1 in (((86.3, 98.25), (103.3, 115.25)) if long_ else ((89.4, 98.2), (103.35, 112.2))):
        gl(x - hh, y0, x + hh, y1, what="scale of the crossfader")
for pts, what in (
    ([[65.75, 33.4], [65.75, 32.5], [67.45, 32.5], [67.9, 33.4]], "curve sign, slow"),
    ([[68.4, 33.5], [68.4, 32.4], [70.0, 32.4], [70.0, 33.5]], "curve sign, medium"),
):
    pts = [[mx(u), my(v)] for u, v in pts]
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        "F_PLATE",
        icon=what,
        outline=pts,
        line_mm=0.25,
        color=BLK,
    )
P.print(
    "printed_arc",
    G(71.9, 32.2, 73.1, 33.4),
    "F_PLATE",
    centre=[mx(72.5), my(32.8)],
    r_outer=0.6,
    arcs=[dict(a0=0, a1=359.9, w0=0.25, w1=0.25)],
    color=BLK,
    what="curve sign, cut",
)
for u in (66.7, 69.2, 72.0):
    gl(u - 0.12, 34.0, u + 0.12, 34.9, what="mark above a position of the curve switch")
P.print("printed_fill", G(11.5, 108.25, 39.1, 117.4), "F_PLATE", color=BLK, what="black box of the badge")
w("PREMIUM", *G(18.3, 109.3, 32.4, 112.0), color=GOLDC, src="F_PLATE", tol=0.3, font="technical, letters with small gaps")
w("FADERS MODULE", *G(13.0, 113.4, 37.6, 116.1), color=GOLDC, src="F_PLATE", tol=0.3, font="technical, letters with small gaps")
P.brand(G(54.1, 55.3, 84.1, 73.1), "F_PLATE", "Hercules logo, black on gold")
P.brand(G(22.9, 98.0, 41.3, 103.3), "F_PLATE", "DJUCED logo, black on gold")
P.brand(G(96.6, 98.0, 114.9, 102.4), "F_PLATE", "Serato logo, black on gold")

# ---- front and rear: x0, z low, x1, z high from the desk; z was read below the deck top
zr = lambda x0, zl, x1, zh: [x0, round(Hf + zl, 2), x1, round(Hf + zh, 2)]


def side_text(face, src, text, x0, zl, x1, zh, **kw):
    P.text(text, box(*zr(x0, zl, x1, zh), src, tol=0.6), face=face, color=INK, **kw)


side_text("front", "T_FRONT", "headphones out", 366.0, -25.1, 391.8, -22.3)
P.brand(zr(305.3, -24.9, 342.5, -2.5), "T_FRONT", "Hercules logo on the front band", face="front")
for t, x0, zl, x1, zh in (
    ("XLR master out", 351.5, -21.7, 376.2, -19.0),
    ("(right/left)", 356.9, -25.4, 370.9, -22.8),
    ("RCA master out", 295.9, -22.1, 321.1, -19.4),
    ("(right/left)", 301.4, -26.0, 315.4, -23.4),
    ("mic in", 269.7, -23.9, 279.0, -21.1),
    ("usb", 233.7, -24.1, 239.2, -21.5),
    ("power", 193.3, -24.6, 202.9, -21.7),
    ("dc in", 167.2, -22.2, 174.7, -19.6),
    ("18.5V", 168.2, -26.3, 176.4, -23.6),
    ("2.59A", 153.5, -26.3, 161.7, -23.6),
):
    side_text("rear", "T_REAR", t, x0, zl, x1, zh, **(dict(italic=True) if t.startswith("(") or t[0] in "12" else {}))
for x, zl, zh in ((285.6, -26.0, -19.5), (216.9, -26.1, -19.8)):
    P.print("printed_line", zr(x - 0.2, zl, x + 0.2, zh), "T_REAR", face="rear", color=INK, what="line between two socket names")
P.print("printed_icon", zr(163.0, -25.6, 166.8, -24.2), "T_REAR", face="rear", icon="direct current sign", color=INK)
P.print(
    "printed_icon",
    zr(155.5, -22.9, 165.9, -19.3),
    "T_REAR",
    face="rear",
    icon="centre plus sign: minus in a diamond, ring with a point, plus in a diamond",
    color=INK,
)
for r, what in (
    ((561.5, -17.4, 596.2, -7.0), "DJUCED logo"),
    ((439.3, -16.5, 473.7, -7.7), "Serato logo"),
    ((97.4, -25.2, 134.5, -3.2), "Hercules logo"),
):
    P.brand(zr(*r), "T_REAR", what + " on the rear band", face="rear")
