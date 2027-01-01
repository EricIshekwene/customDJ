# lettering of the DDJ-RZX, read by packet.py. Every word: rough middle on a small copy of the straight photo; its true edges are then measured on the photo.
TT = P.drawing("work/all.json", "G7")
MK = json.load(open(f"{P.raw}/work/mk.json"))


def add(t, b, c=WHT, src="TOP", **k):
    P.text(t, [f2(v) for v in b], src=src, color=c, **k)


def line(pts, w=0.35, c=WHT, src="TOP", **k):
    xs, ys = [q_[0] for q_ in pts], [q_[1] for q_ in pts]
    P.print(
        "printed_line",
        [f2(min(xs)), f2(min(ys)), f2(max(xs)), f2(max(ys))],
        src,
        points=[[f2(u), f2(v)] for u, v in pts],
        line_mm=w,
        color=c,
        **k,
    )


def word(v, t, x, y, c=WHT, cap=2.7, dx=0, pd=False, gap=1.0, **k):
    r = (PD if pd else PH)[v].word(t, x, y, cap, gap=gap)
    add(t, [r[0] + dx, r[1], r[2] + dx, r[3]], c, **k)
    return r


def box(v, x, y, w, lines, dx=0, h=3.4):
    r = PH[v].field(x, y, w, h)
    P.print(
        "printed_box",
        [f2(r[0] + dx), r[1], f2(r[2] + dx), r[3]],
        "TOP",
        color=TAGC,
        corner_r=0.15,
        note="filled field, dark letters on it: second use of the key with SHIFT",
    )
    n = len(lines)
    hh = (r[3] - r[1]) / n
    for i, t in enumerate(lines):
        wd = min(len(t) * 1.55, r[2] - r[0] - 0.8)
        cx_, cy_ = (r[0] + r[2]) / 2 + dx, r[1] + hh * (i + 0.5)
        add(t, [cx_ - wd / 2, cy_ - 1.16, cx_ + wd / 2, cy_ + 1.16], INK, note="letter height as on the DDJ-RZ")


def xy(v, x, y, dx=0):
    p_ = at(v, x, y)
    return [float(p_[0]) + dx, float(p_[1])]


KEY = dict(level=1.5, note="on the key")
for s, dx in both:
    dx = float(dx)
    L = s == "deck_left"
    R = -dx if L else 0
    for t, x, y in (
        ("TIME", 910, 526),
        ("BEAT", 910, 632),
        ("RELEASE FX", 769, 658),
        ("1", 368, 631),
        ("2", 502, 631),
        ("3", 636, 631),
        ("JOG FEELING", 894, 747),
        ("ADJUST", 897, 762),
        ("VINYL SPEED ADJUST", 1040, 747),
        ("TOUCH / BRAKE", 1040, 762),
        ("LIGHT", 870, 857),
        ("HEAVY", 919, 857),
        ("DIRECTION", 111, 767),
        ("SLIP REV", 187, 791),
        ("FWD", 187, 819),
        ("FX MODE", 228, 546),
        ("JOG MODE", 1040, 890),
        ("MASTER", 1040, 969),
        ("TEMPO", 1040, 984),
        ("DUAL", 50, 1128),
        ("0", 982, 1304),
        ("−", 982, 1122),
        ("+", 982, 1488),
        ("TEMPO", 937, 1365),
        ("RESET", 937, 1379),
        ("SEQUENCER", 904, 1468),
        ("START", 933, 1484),
        ("CAPTURE", 876, 1564),
        ("BEAT SYNC", 171, 1476),
        ("QUANTIZE", 278, 1476),
        ("REV", 348, 1501),
        ("FWD", 798, 1501),
        ("PAD MODE", 569, 1572),
        ("·· ACTIVE CENSOR", 367, 1642),
        ("·· SEQUENCE CALL", 769, 1642),
        ("LOOP", 996, 1571),
        ("BEAT", 996, 1654),
        ("◄", 950, 1654),
        ("►", 1043, 1654),
        ("PLAY/PAUSE", 171, 1764),
        ("PARAMETER1", 997, 1822),
    ):
        word(
            "a",
            t,
            x,
            y,
            dx=dx,
            cap=2.3 if t in ("START", "LIGHT", "HEAVY", "DUAL", "·· ACTIVE CENSOR", "·· SEQUENCE CALL", "TOUCH / BRAKE") else 2.7,
        )
    for t, x, y in (("GRID", 151, 535.5), ("ADJUST", 151, 556), ("SLIDE", 151, 633)):
        r = PH["c"].word(t, x, y)
        add(t, [r[0] - (0 if not L else float(DX)), r[1], r[2] - (0 if not L else float(DX)), r[3]])
    word("a", "OVERDUB", 876, 1484, "#c0302f", dx=dx, cap=2.3)
    word("a", "— 4 BEAT", 957, 1723, GRY, dx=dx, cap=2.0)
    add("FX1" if L else "FX2", PH["a" if L else "c"].word("FX1", 228 if L else 269, 658, 3.4))
    for x, y, t in ((348, 1487, "−"), (798, 1487, "+")):
        word("a", t, x, y, dx=dx, cap=2.0)
    add("TEMPO", [v_ + (dx if i_ % 2 == 0 else 0) for i_, v_ in enumerate(PH["a"].word("TEMPO", 1041, 1098))], level=-2.9)
    c_ = xy("a", 111, 1128, dx)
    word("a", "DECK", 111, 1128, dx=dx, level=0.5)
    P.print(
        "printed_arc",
        [f2(c_[0] - 7.9), f2(c_[1] - 7.9), f2(c_[0] + 7.9), f2(c_[1] + 7.9)],
        "TOP",
        centre=[f2(c_[0]), f2(c_[1])],
        r_outer=7.9,
        arcs=[dict(a0=0, a1=360, w0=0.35, w1=0.35)],
        color=WHT,
        level=0.5,
    )
    for t, x, y, c in [("ON", x_, 658, "#5ab0ff") for x_ in (368, 502, 636)] + [
        ("TAP", 1040, 570, YEL),
        ("1" if L else "2", 111, 1030, "#5ab0ff"),
        ("3" if L else "4", 111, 1225, WHT),
        ("VINYL", 1040, 925, "#5ab0ff"),
        ("SLIP", 111, 1335, RED),
        ("HOT CUE", 368, 1599, WHT),
        ("PAD FX 1", 502, 1599, "#5a8cff"),
        ("SLICER", 636, 1599, GRN),
        ("SAMPLER", 769, 1599, "#9a80ff"),
        ("AUTO BEAT LOOP", 996, 1599, ORA),
        ("1/2X", 959, 1682, ORA),
        ("2X", 1033, 1682, ORA),
        ("IN", 959, 1746, ORA),
        ("OUT", 1033, 1746, ORA),
        ("◄", 873, 658, WHT),
        ("►", 945, 658, WHT),
        ("◄", 958, 1849, RED),
        ("►", 1034, 1849, RED),
        ("►", 933, 1513, WHT),
        ("CUE", 171, 1674, INK),
    ]:
        w_ = dict(HOT=0).get(t, max(len(t) * 2.0, 2.6))
        p_ = xy("a", x, y, dx)
        h_ = 1.45 if len(t) > 1 or t in "1234" else 1.3
        if t in ("1", "3", "2", "4"):
            w_ = 1.9
        r = [p_[0] - w_ / 2, p_[1] - h_, p_[0] + w_ / 2, p_[1] + h_]
        if t not in ("CUE", "1", "2", "3", "4"):
            q_ = PH["a"].word(t, x, y, 2.8)
            if abs(q_[2] - q_[0] - w_) < 0.45 * w_ + 0.8 and q_[3] - q_[1] < 3.7:
                r = [q_[0] + dx, q_[1], q_[2] + dx, q_[3]]
        add(t, r, c, **KEY)
    for t, x, y in (("SHIFT", 111, 1418), ("SYNC", 135, 1519), ("MASTER", 206, 1519)):
        p_ = xy("a", x, y, dx)
        hw = len(t) * 0.95 + 0.7
        P.print(
            "printed_box",
            [f2(p_[0] - hw), f2(p_[1] - 1.9), f2(p_[0] + hw), f2(p_[1] + 1.9)],
            "TOP",
            color="#ffb020" if t == "MASTER" else WHT,
            corner_r=0.2,
            **KEY,
        )
        add(t, [p_[0] - hw + 0.6, p_[1] - 1.2, p_[0] + hw - 0.6, p_[1] + 1.2], INK, **KEY)
    p_ = xy("a", 171, 1704, dx)
    P.print(
        "printed_icon",
        [f2(p_[0] - 3), f2(p_[1] - 1.5), f2(p_[0] + 3), f2(p_[1] + 1.5)],
        "TOP",
        icon="bar and arrow to the left: back to the start",
        color=INK,
        **KEY,
    )
    p_ = xy("a", 170, 1839, dx)
    P.print(
        "printed_icon",
        [f2(p_[0] - 5.5), f2(p_[1] - 2), f2(p_[0] + 5.5), f2(p_[1] + 2)],
        "TOP",
        icon="play arrow, stroke, two bars",
        color=INK,
        **KEY,
    )
    for x, y in ((111, 580.5), (111, 658), (1040, 1019)):
        p_ = xy("a", x, y, dx)
        line([[p_[0] - 2.2, p_[1]], [p_[0] + 2.2, p_[1]]], 0.95, RED, **KEY)
    for x, y, r_ in ((278, 1519, 1.6), (876, 1513, 1.6)):
        p_ = xy("a", x, y, dx)
        P.print(
            "printed_dots",
            [f2(p_[0] - r_), f2(p_[1] - r_), f2(p_[0] + r_), f2(p_[1] + r_)],
            "TOP",
            points=[[f2(p_[0]), f2(p_[1])]],
            dot_mm=2 * r_,
            color=RED,
            **KEY,
        )
    for x, y, w, l in (
        (1040, 616, 12.5, ["AUTO"]),
        (368, 685, 28, ["FX SELECT"]),
        (502, 685, 28, ["FX SELECT"]),
        (636, 685, 28, ["FX SELECT"]),
        (1040, 1056, 21.5, ["TEMPO RANGE"]),
        (876, 1543, 12.3, ["SAVE"]),
        (933, 1543, 12.3, ["SLOT"]),
        (367, 1627, 28.5, ["BEAT JUMP"]),
        (502, 1627, 28.5, ["PAD FX2"]),
        (636, 1627, 28.5, ["SLICER LOOP"]),
        (769, 1627, 28.5, ["VELOCITY SAMPLER"]),
        (996, 1627, 36, ["ACTIVE LOOP"]),
        (996, 1710, 36, ["◄ LOOP MOVE ►"]),
        (996, 1876, 36, ["◄ PARAMETER2 ►"]),
    ):
        box("a", x, y, w, l, dx)
    for x, y, w, l in (
        (278, 1559.5, 12, ["SEQUENCE", "LOAD"]),
        (876, 1641.5, 14, ["SLICER", "CAPTURE"]),
        (959, 1780.5, 15, ["RE-", "TRIGGER"]),
        (1034, 1780.5, 15, ["RELOOP/", "EXIT"]),
    ):
        box("a", x, y, w, l, dx, h=6.2)
    for x, y, t in ((151, 608.5, "1/2X"), (151, 686, "2X")):
        box("c", x, y, 13.5, [t], -float(DX) if L else 0)
    lx = lambda pts, *a_, **k_: line([xy("a", x, y, dx) for x, y in pts], *a_, **k_)
    a0, a1 = xy("c", 112, 535.5, -float(DX) if L else 0), xy("c", 190, 702, -float(DX) if L else 0)
    P.print(
        "printed_frame",
        [f2(v_) for v_ in a0 + a1],
        "TOP",
        line_mm=0.35,
        corner_r=0.8,
        color="#dcdcdc",
        title="GRID",
        title_gap=[f2(a0[0] + 5.3), f2(a0[1] - 0.2), f2(a0[0] + 16.5), f2(a0[1] + 0.2)],
    )
    a0, a1 = xy("a", 919, 1571, dx), xy("a", 1075, 1806, dx)
    P.print(
        "printed_frame",
        [f2(v_) for v_ in a0 + a1],
        "TOP",
        line_mm=0.4,
        corner_r=0.9,
        color=WHT,
        title="LOOP",
        title_gap=[f2(a0[0] + 14), f2(a0[1] - 0.2), f2(a0[0] + 29), f2(a0[1] + 0.2)],
    )
    for x, c in ((876, "#c0302f"), (933, WHT)):
        p_ = xy("a", x, 1513, dx)
        P.print(
            "printed_frame",
            [f2(p_[0] - 6.3), f2(p_[1] - 5.7), f2(p_[0] + 6.3), f2(p_[1] + 5.7)],
            "TOP",
            line_mm=0.5,
            corner_r=1.1,
            color=c,
        )
    lx([(193, 647), (259, 647), (270, 658.5), (259, 670), (193, 670), (193, 647)], 0.35)
    for p1, p2 in (
        ((421, 658), (450, 658)),
        ((555, 658), (584, 658)),
        ((690, 658), (719, 658)),
        ((819, 658), (848, 658)),
        ((315, 1572), (519, 1572)),
        ((618, 1572), (824, 1572)),
        ((827, 1600), (849, 1600)),
        ((848, 1848), (908, 1848)),
        ((901, 1513), (909, 1513)),
    ):
        lx([p1, p2], 0.5 if p1[1] == 1572 else 0.3)
    lx([(69, 1030), (54, 1030), (54, 1115)], 0.3)
    lx([(54, 1140), (54, 1225), (69, 1225)], 0.3)
    lx([(958, 1304), (936, 1304), (936, 1352)], 0.3)
    lx([(972, 852), (980, 852), (980, 860), (987, 860)], 0.3)
    lx([(1066, 852), (1074, 852), (1081, 860), (1088, 860)], 0.3)
    for c0, c1, e in (((315, 1452), (404, 1504), "l"), ((822, 1452), (733, 1504), "r")):
        jx, jy = float(JX) + dx, float(JY)
        p0, p1 = xy("a", *c0, dx), xy("a", *c1, dx)
        ang = lambda q_: math.atan2(q_[1] - jy, q_[0] - jx)
        r0, r1 = math.hypot(p0[0] - jx, p0[1] - jy), math.hypot(p1[0] - jx, p1[1] - jy)
        line(
            [
                [
                    jx + (r0 + (r1 - r0) * i / 12) * math.cos(ang(p0) + (ang(p1) - ang(p0)) * i / 12),
                    jy + (r0 + (r1 - r0) * i / 12) * math.sin(ang(p0) + (ang(p1) - ang(p0)) * i / 12),
                ]
                for i in range(13)
            ],
            0.35,
        )
        P.print(
            "printed_icon",
            [
                f2(min(p1[0], p1[0] + (-4 if e == "l" else 4))),
                f2(p1[1] - 1.8),
                f2(max(p1[0], p1[0] + (-4 if e == "l" else 4))),
                f2(p1[1] + 0.3),
            ],
            "TOP",
            icon="arrow head",
            outline=[
                [f2(p1[0]), f2(p1[1])],
                [f2(p1[0] + (-4 if e == "l" else 4)), f2(p1[1] - 2.0)],
                [f2(p1[0] + (-3 if e == "l" else 3)), f2(p1[1] - 0.8)],
            ],
            color=WHT,
        )
    o_ = [xy("a", *q_, dx) for q_ in ((238, 862), (307, 794), (317, 801), (322, 812), (257, 879), (244, 872))]
    xs, ys = [q_[0] for q_ in o_], [q_[1] for q_ in o_]
    P.print(
        "printed_icon",
        [f2(min(xs)), f2(min(ys)), f2(max(xs)), f2(max(ys))],
        "TOP",
        icon="grey field behind SEARCH",
        outline=[[f2(u), f2(v_)] for u, v_ in o_],
        color="#8a8a8a",
    )
    p_ = xy("a", 283, 833, dx)
    add(
        "− SEARCH +",
        [p_[0] - 9, p_[1] - 9, p_[0] + 9, p_[1] + 9],
        "#202020",
        rotate_deg=-44,
        height_mm=2.7,
        note="along the grey field",
    )
    lx([(226, 906), (248, 871), (262, 856)], 0.35)
    lx([(312, 808), (330, 793), (355, 780)], 0.35)
    for f_, (kx, ky) in (("F1004", (368.3, 569.5)), ("F1005", (502.3, 569.5)), ("F1006", (636.3, 569.5))):
        h_ = TT[f_]
        rings(P, TT, h_.x, h_.y, 7.6, 12.6, "TOP", WHT, to=tuple(xy("a", kx, ky, dx)), grow=1.03)
    for f_, k_ in (("F1121", "feeling"), ("F1234", "speed")):
        h_ = TT[f_]
        p_ = S("L." + k_)
        rings(P, TT, h_.x, h_.y, 9.2, 12.8, "TOP", WHT, to=(float(p_[0]) + dx, float(p_[1])), grow=1.03)
    n0, n1 = xy("a", 983, 1149, dx), xy("a", 983, 1458, dx)
    P.print(
        "printed_dots",
        [f2(n0[0] - 0.5), f2(n0[1]), f2(n0[0] + 0.5), f2(n1[1])],
        "TOP",
        points=[[f2(n0[0]), f2(n0[1] + (n1[1] - n0[1]) * i / 42)] for i in range(43) if i != 21],
        dot_mm=0.5,
        color=WHT,
    )
    for i in range(21):
        yy = n0[1] and xy("a", 0, 1124 + (1483 - 1124) * i / 20)[1]
        lw = 9.0 if i % 2 == 0 else 7.0
        tx_ = float(tx) - (float(DX) if not L else 0) + (0 if L else float(DX))
        tx_ = float(S("L.tempo")[0]) + dx
        [
            line([[tx_ + a_, yy], [tx_ + b_, yy]], 0.25 if i % 2 else 0.4, WHT if i % 2 == 0 else "#9a9a9a", level=-2.9)
            for a_, b_ in ((-lw, -1.6), (1.6, lw))
        ]
    # picture on the jog display
    jx, jy = float(JX) + dx, float(JY)
    J = dict(level=17.95)
    P.print(
        "printed_arc",
        [f2(jx - 24.9), f2(jy - 24.9), f2(jx + 24.9), f2(jy + 24.9)],
        "TOP",
        centre=[f2(jx), f2(jy)],
        r_outer=24.9,
        arcs=[dict(a0=49, a1=393, w0=9.2, w1=9.2)],
        color="#b8bcc0",
        note="lit picture: fine rows of short dashes, seven rings, open for 16 degrees",
        **J,
    )
    P.print(
        "printed_arc",
        [f2(jx - 10), f2(jy - 10), f2(jx + 10), f2(jy + 10)],
        "TOP",
        centre=[f2(jx), f2(jy)],
        r_outer=9.9,
        arcs=[dict(a0=i * 30 + 3, a1=i * 30 + 27, w0=1.1, w1=1.1) for i in range(12)],
        color=WHT,
        note="lit picture",
        **J,
    )
    P.print(
        "printed_dots",
        [f2(jx - 6), f2(jy - 6), f2(jx + 6), f2(jy + 6)],
        "TOP",
        points=[[f2(jx), f2(jy)]],
        dot_mm=12,
        color="#5f93b4",
        note="lit picture: middle disc, write your own word",
        **J,
    )
    # display housing
    v = "a" if L else "c"
    e = 0 if L else 45.3
    for t, x, y, cap in (
        (f"PAD INFO / DECK{1 if L else 2} VIDEO", 150, 179, 2.4),
        ("— MEMORY CUE", 151, 328, 2.4),
        ("· TIME MODE", 151, 383.5, 2.4),
        ("— AUTO CUE", 152, 429.5, 2.4),
        ("·· FX SETTING", 983, 226.5, 2.4),
        ("XY", 984, 253.5, 3.0),
        ("CONTROL", 984, 270.5, 3.0),
        ("·· FX SETTING", 983, 328.5, 2.4),
    ):
        word(v, t, x + e, y, cap=cap, pd=True, on="screen")
    for t, x, y, c in (
        ("VIEW", 150, 205, WHT),
        ("TRACK INFO", 151, 307, WHT),
        ("COMBO FX", 984.5, 205, "#5ab0ff"),
        ("SAMPLER REPEAT", 984.5, 307, WHT),
    ):
        word(v, t, x + e, y, c, cap=2.6, pd=True, on="screen", level=1.0, note="on the key")
    u0, u1 = PD[v].true(*PD[v].raw(925 + e, 181)), PD[v].true(*PD[v].raw(1042 + e, 337))
    P.print(
        "printed_dots",
        [f2(u0[0]), f2(u0[1]), f2(u1[0]), f2(u1[1])],
        "TOP",
        on="screen",
        dot_mm=0.35,
        pattern="halftone",
        row_step_mm=0.6,
        dot_step_mm=1.1,
        color="#6a6a6a",
        note="field of fine dots behind both keys",
    )
P.print(
    "printed_icon",
    [f2(v_) for v_ in PD["a"].true(*PD["a"].raw(340, 98)) + PD["a"].true(*PD["a"].raw(384, 112))],
    "TOP",
    icon="power sign with a line to the rear edge",
    color=WHT,
    on="screen",
)
# middle display
for t, x, y, cap in (
    ("WAVEFORM / MASTER VIDEO", 165, 179, 2.4),
    ("— ALL VIDEO", 153, 226.5, 2.4),
    ("·· DUAL DISPLAY", 165, 242, 2.4),
    ("— DIRECTION", 153, 346, 2.4),
    ("SOUND", 998, 244, 3.0),
    ("COLOR FX", 998, 260.5, 3.0),
):
    word("b", t, x, y, cap=cap, pd=True, on="screen")
for t, x, y in (("VIEW", 164, 205), ("2DECK/4DECK", 164, 307), ("SINGLE", 997, 205), ("MULTI", 997, 307)):
    word("b", t, x, y, cap=2.6, pd=True, on="screen", level=1.0, note="on the key")
pq = lambda x, y: [f2(v_) for v_ in PD["b"].true(*PD["b"].raw(x, y))]
P.print("printed_box", pq(115, 325) + pq(215, 335), "TOP", on="screen", color=WHT, corner_r=0.1)
add("DISPLAY SW A/B", pq(119, 326.5) + pq(211, 333.5), INK, on="screen")
P.brand(pq(48, 402) + pq(228, 432), "TOP", "software partner logo: sign and word", on="screen")
P.brand(pq(480, 106) + pq(683, 134), "TOP", "maker logo", on="screen")
P.print(
    "printed_dots",
    pq(939, 181) + pq(1056, 327),
    "TOP",
    on="screen",
    dot_mm=0.35,
    pattern="halftone",
    row_step_mm=0.6,
    dot_step_mm=1.1,
    color="#6a6a6a",
    note="field of fine dots behind both keys",
)
# mixer words
W_ = lambda t, x, y, c=WHT, cap=2.7, **k: word("b", t, x, y, c, cap, **k)
q2 = lambda x0, y0, x1, y1: [f2(v_) for v_ in xy("b", x0, y0) + xy("b", x1, y1)]


def dots(x0, y0, x1, y1):
    P.print(
        "printed_dots",
        q2(x0, y0, x1, y1),
        "TOP",
        dot_mm=0.35,
        pattern="halftone",
        row_step_mm=0.55,
        dot_step_mm=1.1,
        color="#5c5c5c",
        note="field of fine dots, every second row moved half a step",
    )


for r_ in (
    (8, 517, 137, 535),
    (0, 1003, 135, 1120),
    (0, 1228, 137, 1590),
    (0, 1605, 135, 1625),
    (163, 731, 282, 783),
    (295, 731, 427, 783),
    (442, 731, 573, 783),
    (589, 731, 720, 783),
    (735, 731, 867, 783),
    (882, 731, 1013, 783),
    (1028, 731, 1160, 783),
    (150, 1228, 280, 1347),
    (292, 1228, 434, 1347),
    (438, 1228, 580, 1347),
    (585, 1228, 727, 1347),
    (731, 1228, 873, 1347),
    (878, 1228, 1017, 1347),
    (1060, 1248, 1155, 1286),
):
    dots(*r_)
for y0, y1 in ((790, 1221), (1352, 1793)):
    P.print("printed_box", q2(149, y0, 280, y1), "TOP", color="#4a4a4b", corner_r=0.2, note="grey field of the sampler column")
for x0, y0, x1, y1 in (
    (141, 518, 141, 1930),
    (287, 731, 287, 1793),
    (874, 808, 874, 1870),
    (1020, 1228, 1020, 1930),
    (1166, 518, 1166, 1930),
):
    line([xy("b", x0, y0), xy("b", x1, y1)], 0.7, "#d8d8d8")
for x in (434, 581, 727):
    line([xy("b", x, 731), xy("b", x, 1480)], 0.35, "#9a9a9a")
    line([xy("b", x, 1678), xy("b", x, 1793)], 0.35, "#9a9a9a")
line([xy("b", 879, 1432), xy("b", 1016, 1432)], 0.35, "#9a9a9a")
for t, x, y in (
    ("MIC", 67, 526),
    ("OFF", 32, 578),
    ("ON", 68, 578),
    ("TALK", 104, 567),
    ("OVER", 104, 578),
    ("MIC1", 17, 690),
    ("MIC2", 17, 752),
    ("HI", 17, 823),
    ("MID", 17, 884),
    ("LOW", 17, 945),
    ("LEVEL", 118, 722),
    ("EQ", 119, 884),
    ("MIC FX", 67, 1057),
    ("PARAMETER", 67, 1140),
    ("LOW", 22, 1215),
    ("HI", 107, 1215),
    ("SOUND", 68, 1257),
    ("COLOR FX", 67, 1276),
    ("PARAMETER", 68, 1501),
    ("MIN", 37, 1584),
    ("MAX", 102, 1584),
    ("HEADPHONES", 67, 1614),
    ("MIXING", 68, 1690),
    ("CUE", 37, 1780),
    ("MASTER", 108, 1780),
    ("LEVEL", 67, 1814),
    ("USB", 213, 829),
    ("CONTROL", 214, 843),
    ("BEAT SYNC", 213, 943),
    ("QUANTIZE", 214, 1034),
    ("TRIM", 214, 1128),
    ("SAMPLER", 214, 1455),
    ("MASTER", 1093, 759),
    ("LEVEL", 1094, 821),
    ("BALANCE", 1093, 972),
    ("BOOTH MONITOR", 1093, 1100),
    ("LEVEL", 1094, 1122),
    ("OSC", 1093, 1259),
    ("SAMPLER", 1093, 1276),
    ("VOLUME", 1093, 1470),
    ("PARAMETER", 1093, 1595),
    ("LOW", 1059, 1684),
    ("HI", 1123, 1684),
    ("SOURCE", 1093, 1730),
    ("UTILITY", 1095, 549),
    ("EQ CURVE", 946, 1463),
    ("CHANNEL", 949, 1574),
    ("FADER CURVE", 947, 1590),
    ("CROSS", 947, 1700),
    ("FADER CURVE", 947, 1716),
    ("CROSS FADER ASSIGN", 580, 1819),
    ("PROFESSIONAL", 1094, 1875),
    ("DJ CONTROLLER", 1094, 1889),
    ("WAKE UP", 1093, 623),
):
    W_(
        t,
        x,
        y,
        cap=(
            2.3
            if t in ("TALK", "OVER", "OFF", "ON", "PROFESSIONAL", "DJ CONTROLLER")
            else 3.2 if t in ("SAMPLER", "HEADPHONES") and y > 1400 else 2.7
        ),
    )
for t, x, y in (
    ("MONO SPLIT", 31, 1633),
    ("STEREO", 92, 1633),
    ("ISOLATOR", 920, 1478),
    ("EQ", 963, 1478),
    ("USB A", 1054, 1809),
    ("INT.", 1094, 1809),
    ("USB B", 1134, 1809),
    ("BACK", 191, 665),
    ("TAG TRACK", 244, 665),
    ("BACK", 924, 665),
    ("TAG TRACK", 977, 665),
):
    W_(t, x, y, cap=2.2)
for x0 in (361, 800):
    for t, o in (("LINE", -39), ("PHONO", 0), ("USB", 37)):
        W_(t, x0 + o, 581, cap=2.2)
for x0 in (484, 631):
    W_("CD", x0, 581, cap=2.2)
    W_("USB", x0 + 46, 581, cap=2.2)
for x0 in (435, 729):
    P.print("printed_icon", q2(x0 - 19, 519, x0 - 8, 529), "TOP", icon="small laptop", color=WHT)
    W_("USB", x0 + 6, 524, cap=2.4)
    line([xy("b", x0, 571), xy("b", x0, 612)], 0.35)
    line([xy("b", x0 - 19, 612), xy("b", x0 + 19, 612)], 0.35)
for x0 in (361, 508, 654, 801):
    W_("·· INST. DOUBLES", x0, 665.5, cap=2.2)
for x0 in (214, 361, 508, 654, 801, 947):
    W_("FX", x0, 739.5)
    W_("COLOR", x0, 1238)
    W_("LOW", x0 - 39, 1335)
    W_("HI", x0 + 35, 1335)
for i, x0 in enumerate((361, 508, 654, 801)):
    W_("TRIM", x0, 827)
    [W_(t, x0, y) for t, y in (("HI", 922), ("MID", 1022), ("LOW", 1123))]
    W_("3124"[i], x0, 1453, cap=7.5)
    for y in (1009, 1110, 1209):
        W_("−∞/−26", x0 - 26, y, cap=2.2)
        W_("+6", x0 + 33, y, cap=2.2)
    W_("−∞", x0 - 27, 901, cap=2.2)
    W_("+9", x0 + 30, 901, cap=2.2)
    W_("ISO", x0 + 54, 1063, cap=2.3)
    W_("/EQ", x0 + 54, 1075, cap=2.3)
    line([xy("b", x0 + 47, 968), xy("b", x0 + 54, 968), xy("b", x0 + 54, 1054)], 0.3)
    line([xy("b", x0 + 54, 1084), xy("b", x0 + 54, 1169), xy("b", x0 + 47, 1169)], 0.3)
    for t, o in (("A", -27), ("THRU", 0), ("B", 26)):
        W_(t, x0 + o, 1727, cap=2.4)
    for n in range(11):
        W_(str(10 - n), x0 + 72, 1499 + 15.8 * n, cap=2.3) if i < 3 else None
    for n in range(15):
        W_(
            str((15, 12, 9, 6, 3, 0, -3, -6, -9, -12, -15, -18, -21, -24, -27)[n]).replace("-", "−"),
            x0 - 48,
            855.5 + 23.36 * n,
            cap=2.0,
        )
    W_("dB", x0 - 62, 1205, cap=2.0)
for n in range(15):
    W_(str((15, 12, 9, 6, 3, 0, -3, -6, -9, -12, -15, -18, -21, -24, -27)[n]).replace("-", "− "), 945, 855.5 + 23.36 * n, cap=2.3)
for t, x in (("L", 920), ("dB", 947), ("R", 974)):
    W_(t, x, 1209, cap=2.2)
for t, x, y in (
    ("−∞", 188, 1203),
    ("+9", 239, 1203),
    ("−∞", 39, 720),
    ("0", 90, 720),
    ("−∞", 39, 780),
    ("0", 90, 780),
    ("−12", 39, 853),
    ("+12", 94, 853),
    ("−12", 39, 913),
    ("+12", 94, 913),
    ("−12", 39, 974),
    ("+12", 94, 974),
    ("−∞", 41, 1903),
    ("0", 93, 1903),
    ("−∞", 1067, 910),
    ("0", 1118, 910),
    ("L", 1067, 1059),
    ("R", 1119, 1059),
    ("−∞", 1067, 1211),
    ("0", 1118, 1211),
    ("−∞", 1060, 1558),
    ("+9", 1122, 1558),
):
    W_(t, x, y, cap=2.2)
W_("〈 A", 420, 1891, cap=3.6)
W_("B 〉", 742, 1891, cap=3.6)
P.brand(q2(1040, 1903, 1148, 1926), "TOP", "product name: write the neutral name of your model here")
for x0, x1, x2, x3 in ((329, 329, 832, 832),):
    line([xy("b", x0, 1811), xy("b", x0, 1819), xy("b", 503, 1819)], 0.3)
    line([xy("b", 657, 1819), xy("b", x2, 1819), xy("b", x2, 1811)], 0.3)
for x0 in (361, 508, 654, 801):
    line([xy("b", x0 - 27, 1733), xy("b", x0 - 27, 1737), xy("b", x0 - 15, 1737)], 0.25)
    line([xy("b", x0 + 15, 1737), xy("b", x0 + 27, 1737), xy("b", x0 + 27, 1733)], 0.25)
    P.print(
        "printed_dots",
        q2(x0 - 12, 1736, x0 + 12, 1739),
        "TOP",
        points=[[f2(xy("b", x0 + o, 1737.5)[0]), f2(xy("b", x0, 1737.5)[1])] for o in (-10, 0, 10)],
        dot_mm=0.8,
        color=WHT,
    )
for y, h_ in ((1607, 7), (1735, 10)):
    for k_, x in enumerate((916, 947, 979)):
        p_ = q2(x - 11, y, x + 11, y + h_)
        P.print(
            "printed_icon",
            p_,
            "TOP",
            icon=(
                ("fader curve: late rise", "fader curve: straight rise", "fader curve: fast rise")
                if y == 1607
                else ("crossfader curve: steep", "crossfader curve: middle", "crossfader curve: soft cross")
            )[k_],
            outlines=(
                [
                    [
                        [p_[0], p_[3]],
                        [p_[2], p_[3]],
                        [p_[2], p_[1]],
                        [f2(p_[0] + (p_[2] - p_[0]) * (0.7, 0.5, 0.2)[k_]), f2(p_[1] + (p_[3] - p_[1]) * (0.6, 0.5, 0.1)[k_])],
                    ]
                ]
                if y == 1607
                else [
                    [
                        [p_[0], p_[3]],
                        [f2(p_[0] + (1, 2.5, 5.9)[k_]), p_[1]],
                        [f2(p_[2] - (1, 2.5, 0.2)[k_]), p_[1] if k_ < 2 else p_[3]],
                        [p_[2], p_[3]],
                    ]
                ]
            ),
            color=WHT,
            **({} if y == 1607 else dict(line_mm=0.35)),
        )
for t, x, y, c in (
    [
        ("LOAD", 361, 690, WHT),
        ("LOAD", 508, 690, "#5ab0ff"),
        ("LOAD", 654, 690, "#5ab0ff"),
        ("LOAD", 801, 690, WHT),
        ("ECHO", 33, 1024, "#5ab0ff"),
        ("REVERB", 102, 1024, "#5ab0ff"),
        ("PITCH", 33, 1091, "#5ab0ff"),
        ("V TUNE", 102, 1091, "#5ab0ff"),
        ("SPACE", 33, 1323, WHT),
        ("DUB ECHO", 102, 1323, WHT),
        ("CRUSH", 33, 1390, WHT),
        ("JET", 102, 1390, WHT),
        ("PITCH", 33, 1457, WHT),
        ("FILTER", 102, 1457, WHT),
        ("SYNC", 180, 968, WHT),
        ("MASTER", 249, 968, "#ffb020"),
        ("NOISE", 1059, 1323, YEL),
        ("SINE", 1128, 1323, YEL),
        ("SIREN", 1059, 1390, YEL),
        ("HORN", 1128, 1390, YEL),
    ]
    + [("CUE", x_, 1390, ORA) for x_ in (214, 361, 508, 654, 801, 947)]
    + [(t_, x_, 554.5, YEL) for t_, x_ in (("A", 404), ("B", 464), ("A", 698), ("B", 757))]
    + [("A", 184, 869, ORA), ("B", 245, 869, ORA)]
    + [(str(n + 1), x_ + o_, 762, "#5ab0ff") for x_ in (214, 361, 508, 654, 801, 947) for n, o_ in enumerate((-29.5, 29.5))]
):
    p_ = xy("b", x, y)
    w_ = {"DUB ECHO": 10.4, "REVERB": 10.0, "V TUNE": 9.5, "MASTER": 11.0}.get(t, len(t) * 2.05)
    add(t, [p_[0] - w_ / 2, p_[1] - 1.4, p_[0] + w_ / 2, p_[1] + 1.4], c, **KEY)
p_ = xy("b", 1094, 585)
line([[p_[0] - 2.2, p_[1]], [p_[0] + 2.2, p_[1]]], 0.95, RED, **KEY)
p_ = xy("b", 214, 1069)
P.print(
    "printed_dots",
    [f2(p_[0] - 1.6), f2(p_[1] - 1.6), f2(p_[0] + 1.6), f2(p_[1] + 1.6)],
    "TOP",
    points=[[f2(p_[0]), f2(p_[1])]],
    dot_mm=3.2,
    color=RED,
    **KEY,
)
for x, t, w in ((361, "TRACK#", 27), (508, "BPM", 27), (654, "TRACK TITLE", 27), (801, "ARTIST", 27)):
    box("b", x, 716, w, [t])
for x in (185, 918):
    box("b", x, 716, 10.5, ["AREA"])
    box("b", x + 59, 716, 15, ["RELATED LIST"])
for x in (214, 361, 508, 654, 801):
    box("b", x, 1417.5, 8, ["TAP"])
for x in (361, 508, 654, 801):
    box("b", x, 1695.5, 25, ["CH FADER START"])
box("b", 287, 524, 8.5, ["ZOOM"])
box("b", 874, 524, 8.5, ["ZOOM"])
box("b", 180, 996, 13.5, ["BPM DOWN"])
box("b", 249, 996, 13.5, ["BPM UP"])
P.print("printed_frame", q2(1064, 614, 1124, 631), "TOP", line_mm=0.35, corner_r=0.5, color=WHT)
line([xy("b", 1062, 549), xy("b", 1069, 549)], 0.4)
for s_, x0 in ((1, 214), (-1, 947)):
    line([xy("b", x0 + s_ * (47 + 24 * math.sin(i * 0.15)), 522 + 4.2 * i) for i in range(9)], 0.35)
line(
    [xy("b", q_[0], q_[1]) for q_ in ((1029, 1228), (1159, 1228), (1159, 1409), (1093, 1443), (1029, 1409), (1029, 1228))],
    0.5,
    note="frame that ends in a point",
)
for y0, y1 in ((1556, 1575), (1683, 1714)):
    line([xy("b", 1093.5, y0), xy("b", 1093.5, y1)], 0.3)
for y0, y1, y2, y3 in ((690, 712, 732, 751), (823, 874, 894, 945)):
    line([xy("b", 110, y0), xy("b", 118, y0), xy("b", 118, y1)], 0.3)
    line([xy("b", 118, y2), xy("b", 118, y3), xy("b", 110, y3)], 0.3)
# scales round the knobs: the drawing's dots, moved to the knob on the photo
for f_, pos in (
    ("F8291", (67.5, 690)),
    ("F8378", (67.5, 750.5)),
    ("F8289", (67.5, 823)),
    ("F8290", (67.5, 884)),
    ("F8425", (67.5, 945)),
    ("F9185", (67.5, 1553)),
    ("F7730", (67.5, 1739)),
    ("F7731", (67.5, 1862)),
    ("F7130", (214, 1169)),
    ("F7011", (361, 867.5)),
    ("F7229", (508, 867.5)),
    ("F7328", (654, 867.5)),
    ("F7427", (801, 867.5)),
    ("F7012", (361, 968.5)),
    ("F7018", (508, 968.5)),
    ("F7009", (654, 968.5)),
    ("F6037", (801, 968.5)),
    ("F7014", (361, 1068.5)),
    ("F7024", (654, 1068.5)),
    ("F6036", (801, 1068.5)),
    ("F7022", (508, 1169.5)),
    ("F7026", (654, 1169.5)),
    ("F6035", (801, 1169.5)),
    ("F5136", (1093.5, 866)),
    ("F7855", (1093.5, 1016.5)),
    ("F5244", (1093.5, 1168)),
    ("F1719", (1093.5, 1517)),
):
    h_ = TT[f_]
    rings(P, TT, h_.x, h_.y, 7.0 if h_.w < 15 else 7.9, 12.4, "TOP", WHT, to=tuple(xy("b", *pos)), grow=1.03)
for f_, pos in (("F7014", (508, 1068.5)), ("F7022", (361, 1169.5))):
    h_ = TT[f_]
    rings(P, TT, h_.x, h_.y, 7.9, 12.4, "TOP", WHT, to=tuple(xy("b", *pos)), grow=1.03)
for x, y, r_ in [(x_, 1289, 12.0) for x_ in (214, 361, 508, 654, 801, 947)] + [
    (67.5, 1187, 10.5),
    (1093.5, 1517, 10.5),
    (1093.5, 1643.5, 10.5),
]:
    p_ = xy("b", x, y)
    P.print(
        "printed_arc",
        [f2(p_[0] - r_), f2(p_[1] - r_), f2(p_[0] + r_), f2(p_[1] + r_)],
        "TOP",
        centre=[f2(p_[0]), f2(p_[1])],
        r_outer=r_,
        arcs=[dict(a0=3, a1=146, w0=0.5, w1=1.3), dict(a0=214, a1=357, w0=1.3, w1=0.5)],
        color=WHT,
        note="grows wider toward both ends",
    )
p_ = xy("b", 1093.5, 866)
P.print(
    "printed_arc",
    [f2(p_[0]), f2(p_[1] - 10.5), f2(p_[0] + 10.5), f2(p_[1] + 10.5)],
    "TOP",
    centre=[f2(p_[0]), f2(p_[1])],
    r_outer=10.4,
    arcs=[dict(a0=62, a1=118, w0=0.5, w1=0.5)],
    color=WHT,
)
# front
P.text("PHONES", [358.5, 57.3, 372.3, 59.9], src="G10", face="front", color=WHT)
line_ = lambda a_, b_: P.print(
    "printed_line", [a_, 48.7, b_, 49.1], "ANGLE", face="front", points=[[a_, 48.9], [b_, 48.9]], line_mm=0.35, color=WHT
)
line_(376.0, 386.5)
P.text("PROFESSIONAL DJ CONTROLLER", [437.5, 46.6, 507.5, 50.4], src="ANGLE", face="front", color=WHT)
P.brand([546, 45, 584, 52], "G10", "product name: write the neutral name of your model here", face="front")
P.brand([80, 36, 228, 61], "G10", "software partner logo, large", face="front")
P.brand([703, 36, 879, 61], "G10", "maker logo, large", face="front")
P.brand([170, 34, 385, 62], "ANGLE", "maker logo, large, on the right end", face="right")


# rear: px of three tiles of the straight rear picture (1168 px each, drawn 1.3 times larger)
def rr(i, x0, y0, x1, y1):
    X = lambda c: 945 - (i * 1165 + c / 1.3) * 0.27
    Z = lambda c: 119.6 - (180 + (c - 342 * i) / 1.3) * 0.27
    return [f2(X(x1)), f2(Z(y1)), f2(X(x0)), f2(Z(y0))]


RW = lambda i, t, b_, c=WHT: P.text(t, rr(i, *b_), src="REAR", face="rear", color=c)


def RF(i, *b_, **k):
    P.print("printed_frame", rr(i, *b_), "REAR", face="rear", line_mm=0.45, corner_r=0.3, color=WHT, **k)


def bar(i, *b_):
    P.print("printed_box", rr(i, *b_), "REAR", face="rear", color="#d8d8d8", corner_r=0.6)


for i, x0, y0, x1, y1, yb, t, w in (
    (0, 671, 95, 1024, 268, 247, "MASTER OUT 1", (792, 251, 922, 266)),
    (0, 1024, 153, 1276, 268, 247, "MASTER OUT 2", (1084, 251, 1216, 266)),
    (0, 1276, 153, 1533, 268, 247, "BOOTH OUT", (1350, 251, 1456, 266)),
    (1, 175, 494, 361, 606, 590, "USB B", (252, 592, 306, 605)),
    (1, 361, 428, 569, 606, 590, "CH4", (448, 592, 482, 605)),
    (1, 569, 428, 762, 606, 590, "CH2", (644, 592, 678, 605)),
    (1, 762, 428, 956, 606, 590, "CH1", (844, 592, 876, 605)),
    (1, 956, 428, 1164, 606, 590, "CH3", (1038, 592, 1072, 605)),
    (1, 1164, 494, 1343, 606, 590, "USB A", (1236, 592, 1291, 605)),
    (2, -32, 772, 177, 930, 909, "MIC 2", (54, 912, 97, 926)),
    (2, 177, 772, 380, 930, 909, "MIC 1", (268, 912, 310, 926)),
):
    RF(i, x0, y0, x1, y1)
    bar(i, x0, yb, x1, y1)
    RW(i, t, w, INK)
for i, t, b_ in (
    (0, "R", (831, 210, 841, 224)),
    (0, "L", (956, 210, 965, 224)),
    (0, "1GND", (676, 198, 708, 209)),
    (0, "3 COLD", (676, 227, 720, 239)),
    (0, "2HOT", (730, 227, 763, 239)),
    (0, "R", (1071, 229, 1081, 243)),
    (0, "L", (1219, 229, 1228, 243)),
    (0, "R", (1311, 229, 1321, 243)),
    (0, "L", (1497, 229, 1506, 243)),
    (0, "TRS", (1391, 225, 1418, 237)),
    (1, "SIGNAL", (108, 555, 166, 568)),
    (1, "GND", (120, 574, 154, 587)),
    (1, "SIGNAL", (1356, 555, 1414, 568)),
    (1, "GND", (1368, 574, 1402, 587)),
    (1, "PHONO", (365, 577, 422, 589)),
    (1, "LINE", (525, 577, 561, 589)),
    (1, "CD", (614, 571, 637, 583)),
    (1, "CD", (811, 571, 834, 583)),
    (1, "PHONO", (960, 577, 1017, 589)),
    (1, "LINE", (1118, 577, 1154, 589)),
    (2, "AC IN", (638, 901, 686, 915)),
    (2, "110-240V ~", (593, 741, 682, 754)),
    (2, "50/60 Hz", (593, 764, 653, 777)),
):
    RW(i, t, b_)
for x in (387, 543, 706, 903, 978, 1134):
    RW(1, "L", (x - 5, 455, x + 5, 469))
    RW(1, "R", (x - 6, 545, x + 6, 559))
RF(2, 391, 727, 1146, 791, note="rating plate, three upright lines inside")
P.brand(rr(2, 408, 745, 551, 769), "REAR", "maker logo", face="rear")
P.brand(rr(2, 735, 731, 896, 788), "REAR", "four small lines with the product name", face="rear")
P.brand(rr(2, 932, 733, 1127, 787), "REAR", "maker name and country, three lines", face="rear")
P.print("printed_icon", rr(2, 986, 918, 1014, 946), "REAR", face="rear", icon="power sign", color=WHT)
P.print("printed_icon", rr(2, 514, 924, 532, 951), "REAR", face="rear", icon="small lock with a K", color=WHT)
P.print("printed_icon", rr(0, 697, 204, 742, 226), "REAR", face="rear", icon="circle with three pins and two leads", color=WHT)
for x0 in (60, 1404):
    P.print(
        "printed_icon", rr(1, x0, 505, x0 + 45, 543), "REAR", face="rear", icon="ground sign with a lead to the post", color=WHT
    )
P.brand([366, 82, 582, 110], "REAR", "maker logo, large, on the rear face of the display housing", face="rear")

# ==== proof and words
if os.path.exists(f"{P.raw}/work/flatfit.json"):
    P.flat_file("TOP", "work/flatfit.json", "every control of the packet laid on the maker's straight picture")
for k, f in (("ANGLE", "cam-angle"), ("FRONTUP", "cam-front"), ("R_ANGLE", "cam-real")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "No picture of the bottom and no straight picture of the left or right end was found: the depth of the feet and how far the socket wall stands in under the display housing (42 mm) are estimates.",
    "The line drawing of the whole unit is loose, 1 to 2 mm on the decks; all places on the top come from the maker's straight picture instead (one pixel is 0.27 mm).",
    "Heights of knobs, keys and caps come from the front drawing and from the identical DDJ-RZ pieces.",
    "How deep the DIRECTION and RELEASE FX windows and the display frames go was only read at an angle.",
    "No picture of the inside was found.",
]
P.brief = dict(
    summary="Very large four-channel controller with three 7-inch touch displays in a sloping gloss black housing along the rear, two 217 mm jogs with black dimpled rims and lit rings, sixteen pads, brushed black aluminium plates and silver colour knobs.",
    start_from="The DDJ-RZ packet for knobs, keys, pads, caps and sockets; the CDJ-TOUR1 packet for the jog rim.",
    new_shapes=[
        "Display housing: outline seen from the end, leaning rear face, three windows.",
        "Display frame with slanting inner sides.",
        "RELEASE FX and DIRECTION levers in deep windows.",
        "DECK panel and SYNC field: thin gloss plates with round corners.",
        "Level meters with fifteen round-ended lamps.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC, MASTER: transport.",
    "Jog: scratch on the plate, nudge on the rim; JOG MODE changes between both, JOG FEELING sets the weight, VINYL SPEED how fast the record stops.",
    "DIRECTION lever: slip reverse, forward, reverse.",
    "Touch displays: effects, pads, waveforms, video; the keys beside them choose the picture.",
    "FX 1 to 3 with ON, TIME, BEAT, TAP and the RELEASE FX lever: effects.",
    "HOT CUE, PAD FX 1, SLICER, SAMPLER choose what the eight pads do.",
    "SEQUENCER and CAPTURE: record and play sample patterns.",
    "AUTO BEAT LOOP, 1/2X, 2X, IN, OUT: loops.",
    "Mixer per channel: input switch, LOAD, FX 1/2, TRIM, HI, MID, LOW, COLOR, CUE, fader, crossfader assign; a fifth column for the sampler.",
    "MIC FX and SOUND COLOR FX with their PARAMETER knobs; OSC SAMPLER: NOISE, SINE, SIREN, HORN.",
]
