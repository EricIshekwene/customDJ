# ---- 15. printing ------------------------------------------------------------------------------------------------------------
WH, DIM, DARK, GREY, CYAN = "#e9e9ea", "#a4a4a6", "#19191b", "#a9acad", "#3f9fe0"
r2 = lambda *v: [round(float(q), 2) for q in v]


def say(t, x0, y0, x1, y1, color=WH, src="TOP", **k):
    P.print("printed_text", r2(x0, y0, x1, y1), src, text=t, size_mm=round(y1 - y0, 2), color=color, **k)


def frame(x0, y0, x1, y1, color="#c9c9cb", src="TOP", **k):
    P.print("printed_frame", r2(x0, y0, x1, y1), src, color=color, line_mm=k.pop("line_mm", 0.25), corner_r=0.2, **k)


def plate(t, x0, y0, x1, y1, words, color="#ececee", src="TOP", **k):
    """white field with dark letters"""
    P.print("printed_fill", r2(x0, y0, x1, y1), src, color=color, corner_r=0.2, **k)
    if t:
        say(t, *words, color=DARK, src=src, **k)


def bar(x0, y0, x1, y1, color=WH, src="TOP", **k):
    P.print("printed_line", r2(x0, y0, x1, y1), src, color=color, line_mm=round(min(x1 - x0, y1 - y0), 2), **k)


def lines(pts, w, color=WH, src="TOP", **k):
    P.print(
        "printed_lines",
        [
            round(min(p[0] for p in pts) - w / 2, 2),
            round(min(p[1] for p in pts) - w / 2, 2),
            round(max(p[2] for p in pts) + w / 2, 2),
            round(max(p[3] for p in pts) + w / 2, 2),
        ],
        src,
        points=[r2(*p) for p in pts],
        line_mm=w,
        color=color,
        **k,
    )


def icon(what, outs, x, y, color=WH, src="TOP", line=None, **k):
    outs = [[[round(x + a, 2), round(y + b, 2)] for a, b in o] for o in outs]
    q = [p for o in outs for p in o]
    P.print(
        "printed_icon",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        src,
        icon=what,
        outlines=outs,
        color=color,
        **({"line_mm": line} if line else {}),
        **k,
    )


def circ(r, n=24, a0=0, a1=360):
    return [
        [
            round(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(-r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n if a1 - a0 == 360 else n + 1)
    ]


def dots(points, dia, color=WH, src="TOP", **k):
    pts = [r2(*p) for p in points]
    P.print(
        "printed_dots",
        [
            round(min(p[0] for p in pts) - dia / 2, 2),
            round(min(p[1] for p in pts) - dia / 2, 2),
            round(max(p[0] for p in pts) + dia / 2, 2),
            round(max(p[1] for p in pts) + dia / 2, 2),
        ],
        src,
        points=pts,
        dot_mm=dia,
        color=color,
        **k,
    )


def ring(x, y, r, angles):
    return [(x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))) for a in angles]


# general
say("POWER", 179.62, 6.1, 189.38, 8.25)
bar(184.35, 2.8, 184.85, 5.3)
P.brand([62.6, 17.9, 138.0, 30.0], "TOP", "maker logo, white frame with letters")
P.brand([545.3, 15.7, 601.0, 27.7], "TOP", "model name in the maker's lettering")
say("HIGH PERFORMANCE", 603.0, 21.8, 637.4, 23.9)
say("HYBRID CONTROLLER", 603.0, 25.1, 637.6, 27.3)
P.brand([241.5, 344.0, 284.3, 353.5], "TOP", "software partner logo, left")
P.brand([377.6, 344.2, 411.5, 352.8], "TOP", "software partner logo, right")
say("EFFECT UNIT ONE", 117.75, 34.0, 146.12, 36.75)
say("EFFECT UNIT TWO", 510.4, 34.1, 538.9, 36.9)
FXW = (("1", 77.85, 78.72), ("2", 113.48, 114.72), ("3", 149.35, 150.72), ("BEATS / PARAM.", 175.6, 196.22))
SUB = (("SELECT", 64.92, 73.68), ("SELECT", 100.92, 109.68), ("SELECT", 136.8, 145.55), ("MODE", 172.68, 179.42))
MOD = (("CUE LOOP", 71.1, 85.35), ("SAVED LOOPS", 104.22, 124.1), ("PITCH PLAY", 141.6, 157.85), ("SLICER LOOP", 176.72, 195.35))
for right in (False, True):
    dx, s = (FXD if right else 0.0), ("deck_right" if right else "deck_left")
    X = (lambda x: R_(x)) if right else (lambda x: x)
    for a, b in ((63.0, 110.6), (153.3, 201.0)):
        bar(a + dx, 34.9, b + dx, 36.3)
    for i in range(4):
        x = PADX[i] + dx
        if i == 3:
            dots(ring(x, 53.8, 12.57, [22.5 * k for k in range(16)]), 1.3)
        else:
            dots(ring(x, 53.8, 12.57, [-135 + 22.5 * k for k in range(13)]), 1.3)
        t, a, b = FXW[i]
        plate(t, x - 15.3, 68.7, x + 15.3, 72.7, (a + dx, 69.75, b + dx, 71.9))
        frame(x - 15.2, 85.2, x + 15.1, 88.7)
        t, a, b = SUB[i]
        say(t, a + dx, 86.1, b + dx, 88.1)
        k = f"{s}.fx_key{i + 1}"
        say("TAP" if i == 3 else "ON", x - 13.6, 76.6, x + (-6.9 if i == 3 else -8.7), 79.3, color="#6f9bff", on=k)
        t, a, b = MOD[i]
        plate(t, x - 15.1, 281.3, x + 15.1, 284.9, (a + dx, 282.2, b + dx, 284.2), color="#9d9fa2" if i == 2 else "#c4c6c8")
        m, w = (("HOT CUE", 8.6), ("LOOP ROLL", 10.1), ("SAMPLER", 9.0), ("SLICER", 7.1))[i]
        say(m, x - w, 273.8, x + w, 276.9, color="#ffb347", on=f"{s}.mode_{MODES[i][0]}")
    for i, t in ((0, "QUANTIZE"), (2, "VELOCITY")):
        x = PADX[i] + dx
        say(t, x + 6.6, 285.35, x + 14.8, 287.0, color=DIM)
        bar(x + 5.2, 285.35, x + 6.4, 285.65, color=DIM)
    for a, b in ((63.0, 110.7), (153.4, 201.0)):
        bar(a + dx, 265.8, b + dx, 267.2)
    say("PERFORMANCE MODES", 113.5 + dx, 265.1, 150.5 + dx, 267.85)
    # side keys: the frames are mirrored in place, the words keep their order
    kx = X(27.0)
    fx0 = kx - 7.6
    for y0, y1, t, a, b in (
        (134.8, 138.4, "VINYL", 0.9, 7.8),
        (156.3, 159.9, "PITCH RNG.", 0.8, 14.3),
        (177.9, 181.4, "CENSOR", 2.55, 12.55),
    ):
        frame(fx0, y0, fx0 + 15.3, y1)
        say(t, fx0 + a, y0 + 0.85, fx0 + b, y1 - 0.75)
    P.print(
        "printed_frame",
        r2(kx - 9.1, 164.45, kx + 9.1, 177.55),
        "TOP",
        color="#b9bbbc",
        line_mm=1.2,
        corner_r=0.8,
        note="light grey field that shows as a rim round the key",
    )
    for key_, y, words in (
        ("slip", 128.1, (("SLIP", -6.6, 2.3, -1.0, 4.3),)),
        ("lock", 149.6, (("LOCK", -6.7, 0.5, 0.7, 2.7), ("PITCH RESET", -6.4, 3.2, 3.2, 4.2))),
        ("key_sync", 171.0, (("SYNC", -6.7, 0.6, 0.7, 2.9), ("RESET", -5.2, 3.3, -0.7, 4.3))),
    ):
        for t, a, b, c, d in words:
            say(t, kx + a, y + b, kx + c, y + d, color="#ffb347", on=f"{s}.{key_}")
    NOTE = [[-5.9, -3.2], [-3.0, -4.3], [-3.0, -3.2], [-5.0, -2.4], [-5.0, -0.4], [-6.2, 0.3], [-6.4, -0.8], [-5.9, -1.0]]
    icon(
        "record tip: a filled and an open triangle",
        [[[-6.5, -4.1], [-3.6, -4.1], [-4.6, -0.8], [-5.0, -0.8]]],
        kx,
        128.1,
        color="#ffb347",
        on=f"{s}.slip",
    )
    icon(
        "open triangle",
        [[[-3.3, -4.0], [-1.6, -4.0], [-3.9, -0.9], [-4.3, -0.9]]],
        kx,
        128.1,
        color="#ffb347",
        line=0.3,
        on=f"{s}.slip",
    )
    icon("music note", [NOTE], kx, 149.6, color="#ffb347", on=f"{s}.lock")
    icon(
        "two joined notes",
        [NOTE, [[-3.4, -3.8], [-3.0, -3.9], [-3.0, -0.9], [-4.2, -0.2], [-4.3, -1.2], [-3.4, -1.4]]],
        kx,
        171.0,
        color="#ffb347",
        on=f"{s}.key_sync",
    )
    lx = X(26.8)
    tx = 623.5 if right else 20.42
    say("LOOP", tx, 183.6, tx + 9.0, 185.95)
    frame(tx + 9.65, 183.6, tx + 14.6, 185.9)
    say("SHIFT", tx + 10.1, 184.1, tx + 14.1, 185.4)
    P.print(
        "printed_arc",
        r2(lx - 10.9, 187.0, lx + 10.9, 201.0),
        "TOP",
        centre=r2(lx, 198.0),
        r_outer=10.9,
        arcs=[dict(a0=-100, a1=100, w0=0.5, w1=0.5)],
        color=WH,
        note="white arc with an arrow head at each end",
    )
    for q in (-1, 1):
        icon("arrow head", [[[q * 10.1, 1.2], [q * 11.4, 1.0], [q * 10.3, 3.0]]], lx, 198.0)
    bar(lx - 10.4, 202.65, lx - 8.8, 203.15)
    lines([[lx + 8.5, 203.0, lx + 10.3, 203.0], [lx + 9.4, 202.1, lx + 9.4, 203.9]], 0.45)
    c5 = 587.05 if right else 0.0
    for t, a, b in (("1", 20.3, 21.18), ("2", 27.05, 28.3), ("4", 34.05, 35.17), ("8", 41.05, 42.3), ("16", 47.42, 49.9)):
        say(t, a + c5, 209.35, b + c5, 211.15, color="#cfcfd1")
    for t, a, b in (
        ("1/32", 18.7, 22.95),
        ("1/16", 25.7, 29.82),
        ("1/8", 33.08, 36.33),
        ("1/4", 40.2, 43.08),
        ("1/2", 47.2, 50.32),
    ):
        say(t, a + c5, 219.35, b + c5, 221.2, color="#cfcfd1")
    bar(50.9 + c5, 209.8, 53.4 + c5, 210.9, color="#cfcfd1")
    for a in (50.9, 52.3):
        bar(a + c5, 219.8, a + 1.1 + c5, 220.8, color="#cfcfd1")
    ax = X(31.5)
    frame(ax - 15.2, 236.9, ax + 15.1, 240.3)
    say("LOOP ACTIVE", ax - 13.35, 237.55, ax + 2.7, 239.45)
    k = f"{s}.auto_loop"
    say("AUTO", ax - 13.7, 228.3, ax - 6.3, 230.6, color="#ffb347", on=k)
    say("LOOP", ax - 13.8, 231.4, ax - 6.4, 233.7, color="#ffb347", on=k)
    for i, px_ in enumerate((611.3, 633.1) if right else (23.9, 45.7)):
        frame(px_ - 7.65, 261.9, px_ + 7.6, 265.5)
        say("PARAM 2+" if i else "PARAM 2-", px_ - 6.2, 262.8, px_ + 5.8, 264.65)
        k = f"{s}.param_{'plus' if i else 'minus'}"
        say("PARAM", px_ - 6.6, 251.4, px_ + 2.8, 253.4, color="#ffb347", on=k)
        bar(px_ + 4.1, 252.2, px_ + 5.9, 252.7, color="#ffb347", on=k)
        if i:
            bar(px_ + 4.75, 251.5, px_ + 5.25, 253.4, color="#ffb347", on=k)
            icon("play triangle", [[[-1.2, 1.6], [0.7, 2.5], [-1.2, 3.4]]], px_, 255.3, color="#ffb347", on=k)
        else:
            icon("dot", [[[x - 1.1, y + 2.5] for x, y in circ(1.15)]], px_, 255.3, color="#ffb347", on=k)
        icon("round arrow in a circle", [[[x - 4.9, y + 2.5] for x, y in circ(1.6)]], px_, 255.3, color="#ffb347", line=0.3, on=k)
    hx = X(71.1)
    say("SHIFT", hx - 6.6, 251.3, hx + 0.6, 253.4, color="#fff8f2", on=f"{s}.shift")
    bx = X(34.75)
    for key_, y, t, a, b, c, d, tag, ty, col in (
        ("sync", 275.4, ("SYNC",), 2.7, 1.5, 15.2, 5.2, "SYNC OFF", -4.8, "#ffe860"),
        ("cue", 303.4, ("CUE",), 5.9, 8.9, 15.3, 12.6, "START", -12.2, "#ffb347"),
        ("play", 339.4, ("PLAY/", "PAUSE"), 0.6, 4.1, 15.2, 8.0, "STUTTER", -12.0, "#7be88a"),
    ):
        for n, w in enumerate(t):
            say(w, bx + a + (1.2 if w == "PLAY/" else 0), y + b + 5.0 * n, bx + c, y + d + 5.0 * n, color=col, on=f"{s}.{key_}")
        P.print("printed_fill", r2(bx - 16.6, y + ty, bx - 1.7, y + ty + 3.3), "TOP", color=col, on=f"{s}.{key_}")
        say(
            tag,
            bx - (12.3 if tag == "START" else 15.9),
            y + ty + 0.65,
            bx - (3.8 if tag != "SYNC OFF" else 2.6),
            y + ty + 2.7,
            color=DARK,
            on=f"{s}.{key_}",
        )
        if tag == "START":
            icon(
                "back to start",
                [[[-15.9, 0.7], [-15.4, 0.7], [-15.4, 2.7], [-15.9, 2.7]], [[-15.2, 1.7], [-13.4, 0.8], [-13.4, 2.6]]],
                bx,
                y + ty,
                color=DARK,
                on=f"{s}.{key_}",
            )
    # pitch scale: 13 lines, 5 mm apart
    q = -1 if right else 1
    L13 = [[X(39.8), 41.6 + 5 * i, X(47.5), 41.6 + 5 * i] for i in range(13)]
    lines([p for i, p in enumerate(L13) if i not in (0, 6, 12)], 0.65)
    lines([L13[0], L13[12]], 1.3)
    lines([[X(45.6), 71.6, X(47.5), 71.6]], 1.2)
    for y, plus in ((41.6, False), (101.6, True)):
        cx_ = X(48.5)
        icon("round sign " + ("+" if plus else "-"), [circ(1.95)], cx_, y)
        lines([[cx_ - 0.9, y, cx_ + 0.9, y]] + ([[cx_, y - 0.9, cx_, y + 0.9]] if plus else []), 0.3, color=DARK)
    # SKIP: a bent stripe beside the jog, arrow heads at both ends
    jx = X(128.8)
    a0, a1 = 31.0, 65.0
    P.print(
        "printed_arc",
        r2(min(jx, jx + q * 80), 100, max(jx, jx + q * 80), 142),
        "TOP",
        centre=r2(jx, 174.5),
        r_outer=84.6,
        arcs=[dict(a0=a0 if q > 0 else -a1, a1=a1 if q > 0 else -a0, w0=0.6, w1=0.6)],
        color=GREY,
        note="thin grey arc from the arrow at the rear to the arrow at the side",
    )
    mid = 48.0
    P.print(
        "printed_arc",
        r2(min(jx, jx + q * 80), 110, max(jx, jx + q * 80), 128),
        "TOP",
        centre=r2(jx, 174.5),
        r_outer=86.0,
        arcs=[dict(a0=(mid - 4.6) if q > 0 else -(mid + 4.6), a1=(mid + 4.6) if q > 0 else -(mid - 4.6), w0=3.6, w1=3.6)],
        color=GREY,
        note="grey field of the word SKIP",
    )
    P.print(
        "printed_arc_text",
        r2(min(jx, jx + q * 80), 110, max(jx, jx + q * 80), 128),
        "TOP",
        text="SKIP",
        centre=r2(jx, 174.5),
        r_mm=83.2,
        from_deg=(mid - 3.2) if q > 0 else -(mid + 3.2),
        to_deg=(mid + 3.2) if q > 0 else -(mid - 3.2),
        size_mm=2.1,
        color=DARK,
    )
    for ang, dirn in ((a0, -1), (a1, 1)):
        ra = math.radians(ang)
        ux, uy = q * math.sin(ra), -math.cos(ra)
        vx, vy = q * math.cos(ra) * dirn, math.sin(ra) * dirn
        cx_, cy_ = jx + ux * 84.3, 174.5 + uy * 84.3
        o = [[cx_ - ux * 0.3, cy_ - uy * 0.3], [cx_ + ux * 1.9, cy_ + uy * 1.9], [cx_ + vx * 3.4, cy_ + vy * 3.4]]
        P.print(
            "printed_icon",
            r2(min(p[0] for p in o), min(p[1] for p in o), max(p[0] for p in o), max(p[1] for p in o)),
            "TOP",
            icon="arrow head",
            outlines=[[r2(*p) for p in o]],
            color=GREY,
        )
    say(
        "4" if right else "3",
        X(196.0) - 1.1,
        243.2,
        X(196.0) + 1.1,
        246.3,
        color="#ffb347",
        on=f"{s}.deck_switch",
        rot_deg=40 if not right else -40,
    )

# mixer: long lines, header plates
for x in (218.5, 438.5):
    bar(x - 0.6, 33.4, x + 0.6, 354.7)
for x in (262.3, 394.4):
    bar(x - 0.3, 33.4, x + 0.3, 129.0)
    bar(x - 0.3, 135.5, x + 0.3, 219.2)
for x in (306.4, 350.4):
    bar(x - 0.3, 33.4, x + 0.3, 203.4)
for t, x0, x1, a, b in (
    ("CHANNEL 3", 220.1, 261.2, 233.4, 247.65),
    ("CHANNEL 1", 264.0, 305.0, 277.52, 291.4),
    ("MASTER", 307.9, 348.9, 323.15, 333.52),
    ("CHANNEL 2", 351.8, 392.9, 365.28, 379.52),
    ("CHANNEL 4", 395.8, 436.8, 409.28, 423.52),
):
    plate(t, x0, 33.4, x1, 37.4, (a, 34.25, b, 36.5), color="#b4b6b8" if t == "MASTER" else "#ececee")
TICK = [30 * i for i in (1, 2, 3, 4, 5)]
for n, x in CH:
    for t, y, a, b in (
        ("GAIN", 54.8, -3.9, 4.0),
        ("HIGH", 85.8, -4.0, 4.0),
        ("MID", 116.8, -3.0, 2.95),
        ("LOW", 147.8, -3.5, 3.5),
    ):
        top = {"GAIN": 41.1, "HIGH": 72.15, "MID": 103.1, "LOW": 133.95}[t]
        say(t, x + a, top, x + b, top + 2.28)
        dots(ring(x, y, 9.7, [q * v for v in TICK for q in (-1, 1)]), 1.25)
        icon("small triangle, middle mark", [[[-0.7, -9.1], [0, -10.4], [0.7, -9.1]]], x, y)
        say("min", x - 8.8, y + 9.25, x - 3.85, y + 11.0)
        say("max", x + 3.15, y + 9.45, x + 8.9, y + 10.95)
    left = n in (3, 1)
    ex, q = (x - 14.4, 1) if left else (x + 14.4, -1)
    P.print(
        "printed_path",
        r2(min(ex, ex + 3.2 * q), 85.8, max(ex, ex + 3.2 * q), 114.9),
        "TOP",
        points=[r2(ex + 3.2 * q, 85.8), r2(ex, 85.8), r2(ex, 114.9)],
        line_mm=0.45,
        color=WH,
    )
    P.print(
        "printed_path",
        r2(min(ex, ex + 3.2 * q), 118.5, max(ex, ex + 3.2 * q), 147.8),
        "TOP",
        points=[r2(ex, 118.5), r2(ex, 147.8), r2(ex + 3.2 * q, 147.8)],
        line_mm=0.45,
        color=WH,
    )
    say("EQ", ex - 1.9, 115.65, ex + 1.9, 117.8)
    say("FILTER | FX", x - 8.8, 168.65, x + 8.9, 171.4, color=CYAN)
    P.print(
        "printed_arc",
        r2(x - 12.1, 173.4, x + 12.1, 195.0),
        "TOP",
        centre=r2(x, 185.5),
        r_outer=12.1,
        arcs=[dict(a0=-141, a1=-6, w0=2.2, w1=2.2), dict(a0=6, a1=141, w0=2.2, w1=2.2)],
        color=CYAN,
    )
    say("LPF", x - 11.3, 195.95, x - 5.8, 198.0, color=CYAN)
    say("HPF", x + 5.9, 195.95, x + 11.3, 198.0, color=CYAN)
    say("M1" if left else "M2", x + 14.6 - 1.7, 169.0, x + 14.6 + 1.7, 170.9, color="#eaf2ff", on=f"mixer.macro_{n}")
    plate("INSTANT DOUBLES", x - 18.2, 200.0, x + 18.2, 203.5, (x - 10.9, 201.05, x + 10.4, 202.85), color=GREY)
    for u in (-12.4, -11.6):
        bar(x + u, 201.0, x + u + 0.4, 201.4, color=DARK)
    say("LOAD", x - 5.5, 206.5, x + 5.5, 209.7, color="#fff8f2", on=f"mixer.load_{n}")
    say("CUE", x - 4.15, 221.4, x + 4.15, 224.7, color="#ffb347", on=f"mixer.pfl_{n}")
    t, a, b = {
        3: ("LOAD PREPARE", 230.15, 250.15),
        1: ("OPEN PREPARE", 274.02, 294.27),
        2: ("PANELS", 367.28, 377.4),
        4: ("AREA", 412.65, 419.9),
    }[n]
    frame(x - 18.2, 212.7, x + 18.2, 216.0)
    say(t, a, 213.25, b, 215.35)
    frame(x - 4.2, 230.3, x + 4.2, 233.4)
    say("TAP", x - 2.75, 230.95, x + 2.7, 233.0)
    t, a, b = {3: ("THREE", 235.12, 245.5), 1: ("ONE", 281.25, 287.5), 2: ("TWO", 368.88, 375.88), 4: ("FOUR", 412.38, 420.62)}[n]
    say(t, a, 239.6, b, 242.35)
    bar(x - 14.1, 239.8, x - 7.2, 242.3)
    bar(x + 7.2, 239.8, x + 14.1, 242.3)
    Y11 = [251.7 + 4.5 * i for i in range(11)]
    lines([v for i in range(1, 10) for v in ([x - 14.0, Y11[i], x - 1.3, Y11[i]], [x + 1.4, Y11[i], x + 14.1, Y11[i]])], 0.65)
    lines([v for i in (0, 10) for v in ([x - 13.6, Y11[i], x - 1.8, Y11[i]], [x + 1.9, Y11[i], x + 13.7, Y11[i]])], 1.2)
    frame(x - 14.1, 302.2, x + 14.1, 305.2)
    say("FADER START", x - 9.4, 302.8, x + 9.0, 304.9)
    for u in (-7, 0, 7):
        bar(x + u - 0.6, 322.8, x + u + 0.6, 324.0, color="#c9c9cb")
    for t, a, b in (("A", -8.0, -6.3), ("THRU", -3.7, 3.4), ("B", 6.0, 7.65)):
        say(t, x + a, 325.55, x + b, 327.65, color="#d5d5d7")
for x, a, b in ((262.4, 240.4 + 12.8, 284.4 - 12.8), (394.4, 372.4 + 12.8, 416.4 - 12.8)):
    icon("headphones in a circle", [circ(3.75)], x, 223.0, line=0.6)
    icon(
        "headphones",
        [[[1.9, 1.2]] + [[p[0] * 1.9 / 2.2, p[1] * 1.0 - 0.1] for p in circ(2.2, 12, 85, -85 + 0.001)] + [[-1.9, 1.2]]],
        x,
        223.0,
        line=0.5,
    )
    for u in (-2.1, 0.9):
        icon("ear pad", [[[u, 0.1], [u + 1.2, 0.1], [u + 1.2, 2.2], [u, 2.2]]], x, 223.0)
    lines([[a + 0.6, 222.8, x - 4.1, 222.8], [x + 4.1, 222.8, b - 0.6, 222.8]], 0.5)
    for i in range(11):
        w = {0: 1.25, 9: 0.45}.get(i, 0.7)
        say(str(10 - i), x - w, 250.6 + 4.5 * i, x + w, 252.6 + 4.5 * i, color="#d5d5d7")
for t, y, a, b in (
    ("BOOTH", 68.5, 322.9, 333.9),
    ("CUE VOL", 99.5, 321.4, 335.4),
    ("CUE MIX", 130.45, 321.65, 335.02),
    ("SAMPLER", 161.45, 320.9, 335.9),
):
    say(t, a, y, b, y + 2.3)
for y in (51.4, 82.3, 113.3, 144.4, 175.4):
    dots(ring(MX, y, 9.7, [q * v for v in TICK for q in (-1, 1)]), 1.25)
    icon("small triangle, middle mark", [[[-0.7, -9.1], [0, -10.4], [0.7, -9.1]]], MX, y)
    mix = y == 144.4
    say("cue" if mix else "min", 319.55, y + (9.35 if mix else 9.1), 324.55, y + 10.85)
    say("mst" if mix else "max", 331.7, y + 9.3, 337.2, y + 10.85)
say("CF CURVE", 321.77, 305.0, 334.65, 307.12)
for u in (-7, 0, 7):
    bar(MX + u - 0.6, 322.8, MX + u + 0.6, 324.0, color="#c9c9cb")
lines(
    [
        [320.7, 325.9, 322.1, 327.6],
        [322.1, 325.9, 320.7, 327.6],
        [326.7, 325.9, 327.5, 325.9],
        [327.5, 325.9, 329.6, 327.6],
        [330.1, 325.9, 329.3, 325.9],
        [329.3, 325.9, 327.2, 327.6],
        [334.1, 325.9, 336.7, 325.9],
        [334.9, 325.9, 334.2, 327.6],
        [335.9, 325.9, 336.6, 327.6],
    ],
    0.3,
    color="#c9c9cb",
    note="three fader curve signs: X, flat X, flat top",
)
# grey band with the ring round the browse knob
for a, b in ((219.2, 312.6), (344.2, 437.8)):
    P.print("printed_fill", r2(a, 203.5, b, 212.5), "TOP", color=GREY, note="grey band; the LOAD keys stand in it")
P.print(
    "printed_arc",
    r2(MX - 17, 191.1, MX + 17, 225.1),
    "TOP",
    centre=r2(MX, 208.1),
    r_outer=17.0,
    arcs=[dict(a0=0, a1=360, w0=2.65, w1=2.65)],
    color=GREY,
)
P.print(
    "printed_arc_text",
    r2(MX - 16, 214, MX - 3, 225),
    "TOP",
    text="BROWSE",
    centre=r2(MX, 208.1),
    r_mm=16.65,
    from_deg=235,
    to_deg=198,
    size_mm=1.8,
    reads="from outside",
    color=DARK,
)
P.print(
    "printed_arc_text",
    r2(MX + 3, 214, MX + 16, 225),
    "TOP",
    text="ENTER",
    centre=r2(MX, 208.1),
    r_mm=16.65,
    from_deg=154,
    to_deg=122,
    size_mm=1.8,
    reads="from outside",
    color=DARK,
)
frame(MX - 6.1, 239.3, MX + 6.1, 242.4)
say("VIEW", 325.0, 239.85, 331.6, 241.85)
P.print(
    "printed_path",
    r2(326.0, 231.6, 330.9, 235.9),
    "TOP",
    points=[[327.3, 232.6], [329.2, 232.6], [330.4, 233.3], [330.4, 234.8], [329.2, 235.5], [326.4, 235.5]],
    line_mm=0.7,
    color="#fff8f2",
    on="mixer.back",
    icon="arrow back",
)
icon("arrow head", [[[-2.4, -1.1], [-0.7, -2.1], [-0.7, -0.1]]], MX, 233.7, color="#fff8f2", on="mixer.back")
for x in (253.5, 297.5, 359.6, 403.6):
    for t, y, w in (("CLP", 74.3, 1.9), ("4", 81.3, 0.5), ("0", 88.3, 0.6), ("-6", 95.35, 1.0), ("-18", 102.3, 1.45)):
        say(t, x - w, y - 0.78, x + w, y + 0.78, color=DIM)
for x in (316.7, 338.8):
    for i, t in enumerate(("CLP", "4", "2", "1", "0", "-1", "-3", "-6", "-12", "-24")):
        w = {1: 0.6, 2: 0.9, 3: 1.9}[len(t)] if t != "CLP" else 2.05
        say(t, x - w, 236.65 + 7 * i, x + w, 238.4 + 7 * i, color=DIM)


# dot fields of the filter row and the master head
def field(x0, x1, y0, y1, keep):
    nx, ny = int((x1 - x0) / 1.3), int((y1 - y0) / 1.3)
    return [
        (round(x0 + 1.3 * i, 2), round(y0 + 1.3 * j, 2))
        for i in range(nx + 1)
        for j in range(ny + 1)
        if keep(x0 + 1.3 * i, y0 + 1.3 * j)
    ]


def clear(x, y):
    for n, c in CH:
        if (
            math.hypot(x - c, y - 185.5) < 12.9
            or math.hypot(x - c - 14.6, y - 169.8) < 4.2
            or math.hypot(x - c + 14.5, y - 169.6) < 2.0
        ):
            return False
        if (
            abs(x - c) < 9.7
            and 168.0 < y < 172.2
            or (5.0 < abs(x - c) < 12.2 and 195.2 < y < 198.9)
            or (abs(x - c) < 18.8 and y > 199.4)
        ):
            return False
    return abs(x - 262.3) > 0.9 and abs(x - 394.4) > 0.9


for a, b in ((219.8, 305.6), (351.6, 437.6)):
    dots(field(a, b, 162.3, 203.0, clear), 0.55, color="#9b9c9e", note="dot screen, 1.3 mm apart, left open round all signs")
dots(
    field(308.3, 348.8, 38.3, 64.6, lambda x, y: math.hypot(x - MX, y - 51.4) > 11.4 and not (abs(x - MX) < 10.2 and y > 59.9)),
    0.55,
    color="#8b8c8e",
    note="dot screen round the MASTER knob",
)
# crossfader marks
lines([[x, a, x, b] for x in (306.0, 351.0) for a, b in ((337.4, 345.4), (352.1, 360.0))], 1.3)
lines([[x, a, x, b] for x in (317.2, 339.7) for a, b in ((339.9, 345.8), (351.8, 357.6))], 0.8)
P.brand([103, 149, 155, 200], "TOP", "maker sign in the hub of the left jog wheel")
P.brand([502, 149, 554, 200], "TOP", "maker sign in the hub of the right jog wheel")

# front wall: x from the left, second number = mm above the desk
F_ = dict(src="FRONT", face="front")
B_ = dict(src="REAR", face="rear")
V = lambda a, b: (WF - b, WF - a)  # places read from behind, counted from the left end as seen there
FIELD = [[7.2, 42.3], [4.9, 39.8], [4.9, 22.3], [25.3, 7.1], [230.6, 7.1], [237.0, 10.5]]
FIELD = FIELD + [[round(WF - x, 2), z] for x, z in reversed(FIELD)]
for a in (F_, B_):
    P.print(
        "printed_path",
        [4.9, 7.1, round(WF - 4.9, 2), 42.3],
        a["src"],
        face=a["face"],
        points=FIELD + [FIELD[0]],
        line_mm=0.35,
        color="#050506",
        note="joint line of the sunk wall field, not print",
    )


def cup(x, z, a):
    """small headphone sign"""
    icon(
        "headphones",
        [[[1.75, -1.0]] + [[p[0] * 0.8, -p[1] * 0.85 - 0.2] for p in circ(2.2, 12, 90, -90)] + [[-1.75, -1.0]]],
        x,
        z,
        line=0.4,
        **a,
    )
    for u in (-2.05, 0.95):
        icon("ear pad", [[[u, -1.9], [u + 1.1, -1.9], [u + 1.1, 0.2], [u, 0.2]]], x, z, **a)


plate("HEADPHONES", 118.2, 30.0, 145.1, 34.2, (123.1, 31.0, 140.4, 33.2), **F_)
cup(130.55, 26.7, F_)
bar(126.0, 22.4, 135.0, 22.9, **F_)
plate("MIC INPUT / VOL", 505.8, 30.0, 537.3, 34.2, (511.2, 31.0, 532.0, 33.2), **F_)
icon(
    "microphone",
    [
        [[p[0] * 0.95, p[1] * 0.95 + 5.1] for p in circ(1.05)],
        [[-0.75, 4.2], [0.75, 4.2], [0.55, 0.9], [0.25, 0.4], [0.25, 0.0], [-0.25, 0.0], [-0.25, 0.4], [-0.55, 0.9]],
    ],
    520.85,
    23.2,
    **F_,
)
bar(516.2, 22.05, 525.1, 22.55, **F_)
say("0", 525.8, 14.1, 526.9, 15.6, color=DIM, **F_)
say("10", 534.4, 14.1, 536.2, 15.6, color=DIM, **F_)
dots([(527.7, 16.4)], 0.9, color=DIM, **F_)
P.brand([202.5, 18.7, 278.6, 31.3], "FRONT", "maker logo, embossed, black on black", face="front")
P.brand([367.8, 15.0, 414.2, 34.0], "FRONT", "software partner logo", face="front")
P.brand([415.3, 19.0, 466.4, 30.0], "FRONT", "model name in the maker's lettering", face="front")


# rear wall
def rplate(t, a, b, z0, z1, c, d, zt0, zt1):
    (x0, x1), (u0, u1) = V(a, b), V(c, d)
    plate(t, x0, z0, x1, z1, (u0, zt0, u1, zt1), **B_)


def rsay(t, a, b, z0, z1, **k):
    x0, x1 = V(a, b)
    say(t, x0, z0, x1, z1, **{**B_, **k})


for q in (
    ("KENSINGTON", 56.2, 73.9, 34.8, 39.0, 57.0, 73.3, 35.8, 38.0),
    ("MASTER OUT 1 (XLR)", 91.0, 152.3, 9.9, 13.8, 108.4, 135.0, 10.8, 13.0),
    ("MASTER OUT 2 (RCA)", 169.3, 202.6, 34.6, 38.8, 172.5, 199.3, 35.6, 37.8),
    ("BOOTH OUT (TRS)", 209.2, 242.5, 34.6, 38.8, 214.8, 236.8, 35.6, 37.8),
    ("iOS", 415.0, 425.7, 34.8, 39.0, 418.3, 422.4, 35.8, 38.0),
    ("USB", 440.1, 450.9, 34.8, 39.0, 442.8, 448.0, 35.8, 38.0),
    ("PSU", 497.0, 511.6, 36.1, 40.3, 501.7, 506.8, 37.1, 39.3),
):
    rplate(*q)
for q in (
    ("R", 177.4, 179.3, 30.3, 32.8),
    ("L", 192.6, 194.2, 30.3, 32.8),
    ("R", 216.8, 218.9, 30.3, 32.8),
    ("L", 233.0, 234.5, 30.3, 32.8),
    ("1 GND", 67.9, 73.7, 25.1, 26.9),
    ("2 HOT", 86.5, 92.3, 25.1, 26.9),
    ("3 COLD", 76.9, 84.0, 18.3, 20.1),
):
    rsay(*q)
rsay(
    "12V / 3A",
    497.4,
    511.1,
    32.4,
    34.9,
    note="the maker's rear picture (early print) says 12V / 2.5A; the reviewed unit and the rating label say 3 A",
)
pcx = WF - 80.1
P.print(
    "printed_arc",
    r2(pcx - 4.7, 21.3, pcx + 4.7, 30.7),
    "REAR",
    face="rear",
    centre=r2(pcx, 26.0),
    r_outer=4.9,
    arcs=[dict(a0=0, a1=360, w0=0.45, w1=0.45)],
    color=WH,
    note="pin plan of the XLR sockets",
)
for a, z in ((-2.4, 26.2), (2.4, 26.2), (0.0, 23.6)):
    icon("pin", [circ(0.85, 16)], pcx + a, z, line=0.4, **B_)
lines([[pcx - 5.3, 26.2, pcx - 3.2, 26.2], [pcx + 3.2, 26.2, pcx + 5.3, 26.2], [pcx, 20.6, pcx, 22.8]], 0.4, **B_)
icon("padlock body", [[[-1.8, -1.9], [1.8, -1.9], [1.8, 1.0], [-1.8, 1.0]]], WF - 65.0, 18.9, **B_)
icon(
    "padlock bow", [[[-1.1, 1.0], [-1.1, 1.7], [-0.6, 2.2], [0.6, 2.2], [1.1, 1.7], [1.1, 1.0]]], WF - 65.0, 18.9, line=0.5, **B_
)
for what, a, b, z0, z1 in (
    ("radio approval sign FC (plain letters)", 26.0, 33.3, 30.0, 36.8),
    ("conformity sign CE", 35.0, 44.1, 30.0, 36.8),
    ("crossed-out waste bin", 31.5, 38.0, 22.3, 28.7),
):
    x0, x1 = V(a, b)
    P.print("printed_icon", r2(x0, z0, x1, z1), "REAR", face="rear", icon=what, color=WH)
x0, x1 = V(31.9, 37.8)
bar(x0, 19.0, x1, 20.6, **B_)
# polarity: minus - ring with a dot - plus
for v, sign in ((499.4, "-"), (508.6, "+")):
    icon("round sign " + sign, [circ(1.55)], WF - v, 30.5, **B_)
    lines(
        [[WF - v - 0.9, 30.5, WF - v + 0.9, 30.5]] + ([[WF - v, 29.6, WF - v, 31.4]] if sign == "+" else []),
        0.3,
        color=DARK,
        **B_,
    )
icon("ring", [circ(1.35)], WF - 504.3, 30.5, line=0.5, **B_)
icon("dot", [circ(0.65)], WF - 504.3, 30.5, **B_)
lines([[WF - 507.1, 30.5, WF - 505.8, 30.5], [WF - 502.7, 30.5, WF - 500.9, 30.5]], 0.35, **B_)
lines(
    [
        [WF - 507.5, 28.3, WF - 501.2, 28.3],
        [WF - 507.5, 27.3, WF - 505.8, 27.3],
        [WF - 505.1, 27.3, WF - 503.6, 27.3],
        [WF - 502.9, 27.3, WF - 501.2, 27.3],
    ],
    0.5,
    note="direct current sign",
    **B_,
)
P.brand(r2(*V(277.6, 376.0)[:1], 15.7, V(277.6, 376.0)[1], 35.7), "REAR", "model name, embossed, black on black", face="rear")
P.brand(
    r2(V(551, 618.5)[0], 20.0, V(551, 618.5)[1], 31.0),
    "REAR",
    "maker logo; units that were sold carry the model name under it (review photo of the sockets)",
    face="rear",
)

P.spare(
    "crossfader_cap",
    "238868",
    "https://www.fullcompass.com/prod/544345-reloop-238868-crossover-for-mixon-4",
    "https://www.fullcompass.com/prod/544345-reloop-238868-crossover-for-mixon-4",
    "sold as Crossover for Mixon 4: the crossfader; the shop page refused us, so whether the cap is part of it was not seen",
)

CAMS = [
    (s_, f"work/cam-{n_}.json")
    for s_, n_ in (("ANGLE", "AB2"), ("HIGH", "AB9"), ("FRONT", "FR"), ("REAR", "BA"))
    if os.path.exists(f"{P.raw}/work/cam-{n_}.json")
]
GAPS = [
    "The solved cameras FRONT, REAR and ANGLE fit only lens-corrected copies of the maker's pictures, not the files at the URLs: laid over the originals the build is off by about 1 % at both ends, and in ANGLE by hundreds of pixels because of an added margin. The note of each camera in references.json gives the full recipe (formula, centre, coefficient, margin). The camera HIGH fits its original, scaled evenly.",
    "No straight picture of the left end, the right end or the underside (bottom) was found; looked for on the maker's site, in shops, on second-hand sites, in reviews and by web search. The ends are drawn from the front outline and the angled pictures.",
    "No picture of the inside and no exploded view was found, so boards, joints and hidden screws are not described.",
    "Links kept but not opened because the sites refuse: reverb.com items 45159145 and 36562988, ebay item 156935091617, guitarcenter, adorama, zzounds and the spare crossfader 238868 at fullcompass. A person can open them in a browser; the second-hand items may show the underside.",
    "Feet: the front drawing shows two feet with their width and height. How many there are, their depth position and their shape from below were not seen; four round ones are an estimate.",
    "Only estimated: thickness of the top plate, depth of the tablet dock, depth of the pitch fader panel, depth of the wall field, depth of the 28 finger scoops, key travel.",
    "Heights of the keys (1.0 to 1.9 mm) come from printed tops matched in two pictures of the maker; they are good to about 0.4 mm. The solved front and rear pictures agree on the knobs to about 0.7 mm.",
    "The deck switch key and the jog wheel overlap only as boxes; the outline of the key is an arc that follows the wheel.",
    "Two states of print exist. The maker's rear picture says 12V / 2.5A and carries only the maker logo; the reviewed unit and the rating label say 12V / 3A and carry the model name under the logo. This packet describes the second one. The hardware looks the same in both.",
    "An early manual drawing shows extra DVS inputs on the rear. No photo of a sold unit has them; they are left out.",
    "Seen from behind, the socket places of the drawing and of the maker picture differ by up to 1.0 mm at the Kensington end; the drawing is used for left and right, the picture for the height.",
    "The full name on some shop pages, Mixon 4 High Performance Hybrid Controller, is the slogan printed on the plate, not a second version.",
]
BRIEF = dict(
    summary="Four-deck, four-channel controller in matt black: a slim body with both lower ends cut away, two low jog wheels with 28 finger scoops and a silver plate, a rubber tablet dock along the rear edge, 16 pads and framed keys that glow round a black print.",
    start_from="The plate, case outline and jog wheel are new; knobs, framed keys and slab fader caps can start from the Reloop Mixon 8 Pro build, but take every size from this packet. Before you lay a render over the maker pictures FRONT, REAR or ANGLE, correct the lens of the picture first with the recipe in the note of that camera in references.json (one radial term, for ANGLE also a white margin of 706 px left and 654 px on top); those three cameras do not fit the original files.",
    new_shapes=[
        "Case outline with the lower ends cut at about 37 degrees and a raised middle third underneath.",
        "Jog rim with 28 pointed-arch scoops, 6.7 mm high.",
        "Deck switch keys whose inner side is an arc round the wheel.",
        "Framed keys: glowing body, black print on top, lit lettering.",
        "Grey band with a ring round the browse knob.",
        "Tablet dock: rubber-lined trough 320 x 9 mm.",
    ],
)
PLAY = [
    "PLAY/PAUSE, CUE, SYNC: transport of the deck. With SHIFT: STUTTER, START, SYNC OFF.",
    "Jog wheel: scratch with a hand on the silver plate, nudge at the rim. SLIP keeps the track running underneath.",
    "Deck keys 3 and 4: switch the side to the second pair of decks.",
    "Effect knobs 1 to 3 set the amount, ON switches the effect, BEATS / PARAM. sets its length, TAP takes the tempo.",
    "Pad mode keys HOT CUE, LOOP ROLL, SAMPLER, SLICER choose what the eight pads do; SHIFT gives the second name.",
    "LOOP encoder: turn for the length, press to set the loop. AUTO LOOP does the same with one key.",
    "Pitch fader: tempo. LOCK keeps the key, key SYNC matches the key of the other deck.",
    "GAIN, HIGH, MID, LOW, FILTER | FX and the channel fader: one set per channel. M1 and M2 switch the macro effect on the filter knob.",
    "LOAD puts the chosen track on the deck, CUE sends the channel to the headphones.",
    "The switches A / THRU / B put a channel on one side of the crossfader. CF CURVE sets how sharply it cuts.",
    "BROWSE knob: turn through the library, press to enter; the arrow key goes back.",
    "MASTER, BOOTH, CUE VOL, CUE MIX, SAMPLER: levels in the middle row.",
]
