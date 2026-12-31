# ---------------------------------------------------------------- 6. printing
INK = "#e4e4e4"
RL = lambda r: [round(float(v), 2) for v in r]
# ---- surfaces that differ from the brushed plates
P.print(
    "printed_fill", [354.37, 124.35, 595.63, 165.29], "TOP", color="#0b0b0b", what="surface of the gloss FX strip, not a print"
)
for n, dx in DECKS:
    a = moved(T["F428"], LSH) if n == "left" else T["F345"]
    m = LX(313.2, n)
    P.print(
        "printed_fill",
        [a.x0, a.y0, m, a.y1],
        "S_TOP",
        color="#090909",
        corner_r=0.9,
        what="gloss half of the panel: slip release",
    )
    P.print("printed_fill", [m, a.y0, a.x1, a.y1], "S_TOP", color="#181818", corner_r=0.9, what="satin half of the panel: stems")
    P.print(
        "printed_fill",
        [LX(318.5, n), 129.0, LX(344.5, n), 249.6],
        "S_TOP",
        color="#2c2c2e",
        corner_r=2.5,
        what="rim of the tempo panel",
    )
    P.print(
        "printed_fill",
        [LX(320.5, n), 131.0, LX(341.8, n), 248.0],
        "S_TOP",
        color="#202022",
        corner_r=1.5,
        what="sunk field of the tempo panel",
    )
for x in (353.86, 596.15):
    P.print("recess", [x - 0.25, 1.47, x + 0.25, 351.88], "S_TOP", what="seam between two housings, 0.5 wide")
for pl, x, y in TOPSCREWS:
    P.print("recess", [x - 2.65, y - 2.65, x + 2.65, y + 2.65], "S_TOP", corner_r=2.65, what="screw hole 5.3 mm")

# ---- words on the top; on = the piece that carries the word (without it: printed on the plate), level = mm above the top face
FIELD = -0.78  # print on the sunk field of the tempo panel
LABEL = round(float(HP) + float(HS) + float(HM) + float(HR) + 0.07, 2)  # print on the disc label


def on_piece(on):
    return dict(on=on, level=round(TOPS[on] + 0.02, 2)) if on else {}


def w(text, *ns, on=None, dx=0.0, color=INK, **kw):
    P.text(text, moved(word(*ns), dx) if dx else word(*ns), color=color, **on_piece(on), **kw)


for q in (
    ("USB 1·2", 23, 24),
    ("USB 1·2", 28, 29),
    ("gain", 85),
    ("gain", 87),
    ("high", 73),
    ("high", 78),
    ("master", 86),
    ("INPUTS", 90),
    ("HEADPHONES", 94),
    ("booth", 126),
    ("aux", 145),
    ("mid", 148),
    ("mid", 153),
    ("cue •", 155),
    ("• mix", 156),
    ("sampler", 181),
    ("low", 211),
    ("low", 216),
    ("mic", 221, 222),
    ("vol", 223),
    ("filter", 230),
    ("reverb", 231),
    ("noise", 233, 234),
    ("channel fx", 262),
    ("master", 265),
    ("low", 268),
    ("high", 274),
    ("mic tone", 269, 271, 272),
    ("filter", 281),
    ("filter", 282),
    ("autoloop", 284),
    ("autoloop", 286),
    ("hold", 289),
    ("hold", 294),
    ("beat", 290),
    ("depth", 315),
    ("loop move", 321, 322),
    ("loop move", 323, 324),
    ("on", 349),
    ("on", 350),
    ("mode", 398),
    ("5", 399),
    ("mode", 400),
    ("6", 401),
    ("mode", 402),
    ("7", 403),
    ("mode", 404),
    ("8", 405),
    ("mode", 406),
    ("5", 407),
    ("mode", 408),
    ("6", 409),
    ("mode", 410),
    ("7", 411),
    ("mode", 412),
    ("8", 413),
    ("beatmatch", 430),
    ("guide", 435),
    ("parameters", 462),
    ("parameters", 463),
    ("1", 481),
    ("master", 482),
    ("2", 483),
):
    w(q[0], *q[1:])
wd = word(232, 243)
P.text("dub", box(wd.x0, wd.y0, wd.x1, wd.y0 + 2.3, "TOP", "drw", 0.6, "word 232"), color=INK)
P.text("echo", box(wd.x0, wd.y1 - 2.3, wd.x1, wd.y1, "TOP", "drw", 0.6, "word 243"), color=INK)
for t, on, *ns in (
    ("sampler fx", "mixer.sampler_fx", 213, 214),
    ("−", "fx.beat_minus", 300),
    ("+", "fx.beat_plus", 301),
    ("tap", "fx.tap", 304),
    ("in", "fx.loop_in_1", 339, 340),
    ("in", "fx.loop_in_2", 342, 343),
    ("out", "fx.loop_out_1", 341),
    ("out", "fx.loop_out_2", 344),
    ("hot cue 1", "pads_1.mode_1", 369, 370, 371),
    ("loop 2", "pads_1.mode_2", 372, 373),
    ("stems 3", "pads_1.mode_3", 374, 375),
    ("sampler 4", "pads_1.mode_4", 376, 377),
    ("hot cue 1", "pads_2.mode_1", 379, 380, 381),
    ("loop 2", "pads_2.mode_2", 382, 383),
    ("stems 3", "pads_2.mode_3", 384, 385),
    ("sampler 4", "pads_2.mode_4", 386, 387),
    ("shift", "mixer.shift", 378),
    ("◀", "pads_1.param_prev", 474),
    ("▶", "pads_1.param_next", 475),
    ("◀", "pads_2.param_prev", 476),
    ("▶", "pads_2.param_next", 477),
):
    w(t, *ns, on=on)
for i in range(6):
    w(str(i + 1), 329 + i, on=f"fx.fx_{i + 1}")
for ns, on in (
    ((219,), None),
    ((255, 256), "mixer.phones_master"),
    ((493, 494), "mixer.phones_1"),
    ((499, 500), "mixer.phones_2"),
):
    P.print("printed_icon", word(*ns).rect, "TOP", icon="headphones", color=INK if on is None else "#f5eec0", **on_piece(on))
DW = dict(
    left=dict(
        prepare=(161,),
        back=(198,),
        keylock=(224,),
        range=(238,),
        up=(257,),
        tempo=(267,),
        down=(280,),
        tm=(299,),
        tp=(480,),
        m=(501,),
        p=(502,),
        r33=(513,),
        r45=(514,),
        slip_release=(541, 542),
        stems=(543,),
        n0=(548,),
        n12=(549,),
        n1=(550,),
        n2=(551,),
        n4=(552,),
        prev=(559,),
        next=(560,),
        vocal=(561,),
        slip=(577,),
        instrumental=(578,),
        shift=(525,),
        sync=(526,),
        cue=(547,),
        play=(571, 572),
        align=(581, 582, 583),
    ),
    right=dict(
        prepare=(176,),
        back=(207,),
        keylock=(225,),
        range=(246,),
        up=(266,),
        tempo=(279,),
        down=(283,),
        tm=(305,),
        tp=(484,),
        m=(507,),
        p=(508,),
        r33=(515,),
        r45=(516,),
        slip_release=(544, 545),
        stems=(546,),
        n0=(554,),
        n12=(555,),
        n1=(556,),
        n2=(557,),
        n4=(558,),
        prev=(562,),
        next=(563,),
        vocal=(564,),
        slip=(579,),
        instrumental=(580,),
        shift=(531,),
        sync=(532,),
        cue=(553,),
        play=(573, 574),
        align=(584, 585, 586),
    ),
)
GREEN, WHITE = "#38e06a", "#f2f2f2"
for n, _ in DECKS:
    S, q, dx = f"deck_{n}", DW[n], LSH if n == "left" else 0.0
    for k, t, on, c in (
        ("prepare", "prepare", "prepare", INK),
        ("back", "back", "back", INK),
        ("keylock", "keylock", None, INK),
        ("range", "range", "range", INK),
        ("up", "▲", "tempo_window", WHITE),
        ("tempo", "tempo", "tempo_window", GREEN),
        ("down", "▼", "tempo_window", WHITE),
        ("tm", "−", None, INK),
        ("tp", "+", None, INK),
        ("m", "−", "minus_33", INK),
        ("p", "+", "plus_45", INK),
        ("r33", "33", None, INK),
        ("r45", "45", None, INK),
        ("slip_release", "slip release", None, INK),
        ("stems", "stems", None, INK),
        ("n0", "0", None, GREEN),
        ("n12", "1/2", None, INK),
        ("n1", "1", None, INK),
        ("n2", "2", None, INK),
        ("n4", "4", None, INK),
        ("prev", "◀", "slip_prev", INK),
        ("next", "▶", "slip_next", INK),
        ("vocal", "vocal", "vocal", INK),
        ("slip", "slip", "slip", INK),
        ("instrumental", "instrumental", "instrumental", INK),
        ("shift", "shift", "shift", INK),
        ("sync", "sync", "sync", INK),
        ("cue", "cue", "cue", "#ff8a2a"),
        ("play", "▶/II", "play", GREEN),
    ):
        kw = dict(on=f"{S}.{on}") if on else {}
        if k in ("tm", "tp"):
            kw["level"] = FIELD
        if k in ("n0", "n12", "n1", "n2", "n4"):
            kw["lit"] = "the number lights green when it is chosen"
        w(t, *q[k], dx=dx, color=c, **kw)
    al, x0 = q["align"], None
    for t, i, c in (("◀", al[0], WHITE), ("align", al[1], GREEN), ("▶", al[2], WHITE)):
        w(t, i, dx=dx, color=c, on=f"{S}.align")
    e = LX(175.3, n) if n == "left" else 739.96  # bright end bar of the align window, toward the mixer
    P.print(
        "printed_fill",
        [e - 0.6, 334.0, e + 0.6, 342.8],
        "S_TOP",
        color="#d8d8d8",
        what="bright bar at the end of the window",
        **on_piece(f"{S}.align"),
    )
    pts = [[round(LX(316.3 + i * 25.6 / 17, n), 2), y] for y in (305.75, 307.4, 309.0) for i in range(18)]
    P.print(
        "printed_dots",
        [pts[0][0], 305.5, pts[-1][0], 309.3],
        "S_TOP",
        points=pts,
        dot_mm=est(0.6, "about one pixel", 0.3),
        color="#a8a8a8",
        what="three rows of 18 dots under the word stems",
    )
    # tempo ticks
    for i in range(25):
        y = 139.8 + i * (239.1 - 139.8) / 24
        t = 0.75 if i in (0, 12, 24) else 0.5
        for x0, x1 in ((324.3, 329.5), (333.6, 338.9)):
            P.print(
                "printed_line",
                [round(LX(x0, n), 2), round(y - t / 2, 2), round(LX(x1, n), 2), round(y + t / 2, 2)],
                "S_TOP",
                color="#d8d8d8",
                level=FIELD,
            )
    # white tick lines on the plate
    a, b = ("F760", "F761") if n == "left" else ("F758", "F759")
    s = T[a]
    P.print(
        "printed_line",
        [float(s.x) - 0.45, s.y0, float(s.x) + 0.45, s.y1],
        "TOP",
        color=INK,
        what="tick at the rear of the platter, 0.9 wide",
    )
    P.print(
        "printed_line",
        RL(T[b].rect),
        "TOP",
        points=[[float(T[b].x1), float(T[b].y0)], [float(T[b].x0), float(T[b].y1)]],
        line_mm=0.9,
        color=INK,
        what="tick at 45 degrees",
    )
P.text("DJCONTROL T10", box(611.1, 8.0, 659.1, 13.2, "S_TOP", tol=0.4), color=INK)
P.text("INDUXFADER", box(462.5, 300.5, 488.2, 303.7, "S_TOP", tol=0.4), color=INK, font="wide, techno style")
# power sign with its line to the rear edge
P.print("printed_icon", RL([285.57, 5.84, 287.91, 8.45]), "TOP", icon="power", color=INK)
P.print(
    "printed_line",
    [288.84, 4.41, 291.84, 7.41],
    "TOP",
    points=[[288.84, 7.41], [291.84, 7.41], [291.84, 4.41]],
    line_mm=0.6,
    color=INK,
    what="line from the power sign to the rear edge, above the power switch",
)

# ---- lines on the mixer
for p, what in (
    ([[369.18, 31.9], [405.97, 31.9], [405.97, 121.55]], "bracket of the inputs"),
    ([[581.54, 31.9], [544.74, 31.9], [544.74, 121.55]], "bracket of the headphones"),
    ([[448.92, 24.35], [448.92, 89.29]], "line right of channel 1"),
    ([[501.15, 24.35], [501.15, 89.29]], "line left of channel 2"),
):
    P.print(
        "printed_line",
        [min(a[0] for a in p), min(a[1] for a in p), max(a[0] for a in p), max(a[1] for a in p)],
        "TOP",
        points=p,
        line_mm=0.7,
        color=INK,
        what=what,
    )
for p in ([[433.54, 130.22], [433.54, 129.22], [436.56, 129.22]], [[445.35, 129.22], [448.24, 129.22], [448.24, 130.22]]):
    P.print(
        "printed_line",
        [p[0][0], 129.22, p[-1][0], 130.22],
        "TOP",
        points=p,
        line_mm=0.5,
        color=INK,
        what="bracket of the word beat",
    )
for a, b in (("F1244", "F1245"), ("F1246", "F1247")):
    o, i = T[a], T[b]
    P.print(
        "printed_frame",
        RL([(float(u) + float(v)) / 2 for u, v in zip(o.rect, i.rect)]),
        "TOP",
        line_mm=0.35,
        corner_r=1.0,
        color="#b9b9b9",
        what="thin frame round autoloop and loop keys",
    )
for x0, x1 in ((369.2, 405.6), (545.1, 581.5)):
    P.print(
        "printed_pattern",
        [x0, 33.6, x1, 35.6],
        "T_MIXT",
        pattern="square grid of dots",
        rows=2,
        pitch_mm=1.45,
        dot_mm=0.4,
        color="#9a9a98",
        what="two rows of fine dots below the bracket line, left out behind the word",
    )
P.print(
    "printed_pattern",
    [412.5, 93.0, 537.0, 121.5],
    "T_MIXT",
    pattern="square grid of dots",
    pitch_mm=1.45,
    dot_mm=0.4,
    color="#9a9a98",
    what="dot field of the channel fx; plain rings of 26 mm round both filter knobs, plain boxes (10.5 wide, y 95.5 to 112.6) round each key with its word, plain strip behind the words channel fx and filter",
)

# ---- scales
for c, x0L, x1L, x0R, x1R in (
    (435.1, (420.2, 432.5), (437.4, 449.8), (423.4, 432.4), (437.5, 446.6)),
    (514.98, None, None, None, None),
):
    d = c - 435.1
    for i in range(9):
        y = 247.2 + i * 4.675
        end = i in (0, 8)
        t = 1.0 if end else 0.7
        for a, b in (((420.2, 432.5), (437.4, 449.8)) if end else ((423.4, 432.4), (437.5, 446.6))):
            P.print(
                "printed_line",
                [round(a + d, 2), round(y - t / 2, 2), round(b + d, 2), round(y + t / 2, 2)],
                "S_TOP",
                color="#dcdcdc",
            )
for x in (456.2, 474.9, 493.7):
    for y0, y1 in ((309.4, 320.8), (324.3, 335.8)):
        P.print("printed_line", [x - 0.5, y0, x + 0.5, y1], "S_TOP", color="#dcdcdc", what="mark of the crossfader")
for k, q in KNOBS.items():
    lined = k.split("_")[0] in ("mixer.high", "mixer.mid", "mixer.low", "mixer.filter")
    groups = {}
    for a, d in zip(q["angles"], q["dots"]):
        if lined and abs(a) < 2:
            continue
        groups.setdefault(round(d * 20) / 20, []).append(a)
    for d, A in groups.items():
        R = q["r"]
        P.print(
            "printed_dots",
            [q["x"] - R, q["y"] - R, q["x"] + R, q["y"] + R],
            "S_TOP",
            centre=[q["x"], q["y"]],
            r_mm=R,
            dot_mm=d,
            angles_deg=A,
            color=INK,
            on_plate_round=k,
        )
    if lined:
        wide, r0, r1 = (0.46, 9.08, 12.72) if "filter" in k else (0.38, 7.64, 10.64)
        P.print(
            "printed_line",
            [q["x"] - wide / 2, q["y"] - r1, q["x"] + wide / 2, q["y"] - r0],
            "TOP",
            color=INK,
            what="centre line of " + k,
        )

# ---- the disc label, turned so that the white cue line points to the rear
for n, _ in DECKS:
    X, Y, on = PLX[n], PLY, f"deck_{n}.record_label"
    for t, x0, y0, x1, y1, c in (
        ("IT'S", 7.7, -34.0, 24.0, -26.0, INK),
        ("YOUR", 7.7, -24.5, 32.7, -16.5, INK),
        ("TURN", 7.7, -15.0, 32.7, -7.0, INK),
    ):
        P.text(
            t,
            box(X + x0, Y + y0, X + x1, Y + y1, "S_TOP", tol=1.0),
            color=c,
            on=on,
            level=LABEL,
            note="the O is a solid disc, the apostrophe is red" if t != "TURN" else "turns with the disc",
        )
    P.print(
        "printed_line",
        [X - 0.7, Y - 49.4, X + 0.7, Y - 3.5],
        "S_TOP",
        color="#f2f2f2",
        on=on,
        level=LABEL,
        what="cue line on the label",
    )
    P.brand([X - 18.8, Y - 25.5, X - 6.8, Y - 5.5], "S_TOP", "maker mark on the disc label, red underline", on=on, level=LABEL)

# ---- brand zones on the top
P.brand([21.2, 7.4, 55.4, 28.4], "S_TOP", "Hercules logo")
P.brand([382.5, 319.5, 402.0, 325.5], "S_TOP", "DJUCED logo")
P.brand([420.3, 318.0, 436.0, 327.0], "S_TOP", "Innofader approved logo")
P.brand([546.8, 319.5, 568.2, 325.5], "S_TOP", "Serato logo")


# ---- front: recess wall (y 332.3) and band (y 353.35); rects are x0, z low, x1, z high from the desk
def fw(text, x0, x1, z0, z1, face="front", src="S_FRONT", **kw):
    P.text(text, box(x0, z0 + G, x1, z1 + G, src, tol=0.4), src=src, face=face, color=INK, **kw)


RCS = dict(face_y=332.3)
for t, x0, x1, z0, z1 in (
    ("min", 368.2, 374.1, 8.5, 11.1),
    ("max", 384.2, 390.9, 8.5, 11.1),
    ("no - yes", 399.7, 412.7, 8.5, 11.1),
    ("slow", 435.0, 442.3, 8.5, 11.1),
    ("fast", 453.1, 459.2, 8.5, 11.1),
    ("CUT-LAG", 371.5, 385.8, 4.1, 6.6),
    ("REVERSE", 399.0, 413.4, 4.1, 6.6),
    ("CURVE", 442.8, 453.4, 4.1, 6.6),
    ("HEADPHONES OUT", 537.4, 566.8, 4.1, 6.6),
    ("light", 463.1, 470.2, 22.1, 25.0),
    ("heavy", 480.1, 489.2, 22.1, 25.0),
    ("FEELING", 468.7, 482.0, 13.7, 16.0),
    ("XFADER", 469.2, 481.4, 9.7, 12.1),
):
    fw(t, x0, x1, z0, z1, **RCS)
ZD = 19.3 + G
for x0, x1, k in ((390.1, 395.8, 2), (416.9, 437.3, 6), (456.9, 485.8, 8)):
    for i in range(k):
        a = x0 + i * (x1 - 2.1 - x0) / (k - 1)
        P.print(
            "printed_line",
            [round(a, 2), ZD - 0.3, round(a + 2.1, 2), ZD + 0.3],
            "T_FPAN",
            face="front",
            color=INK,
            what="dash of the line that joins the three settings",
            **RCS,
        )
P.print(
    "printed_line",
    [487.0, ZD, 488.9, 20.7 + G],
    "S_FRONT",
    face="front",
    points=[[487.0, ZD], [488.9, 20.7 + G]],
    line_mm=0.6,
    color=INK,
    what="slanted end of the line",
    **RCS,
)
for x, z in ((378.54, 19.25), (447.39, 19.28)):
    for A, d in (([-120, -90, -60, -30, 0, 30, 60, 90, 120], 0.95), ([-150, 150], 1.3)):
        P.print(
            "printed_dots",
            [x - 9.07, z + G - 9.07, x + 9.07, z + G + 9.07],
            "S_FRONT",
            face="front",
            centre=[x, z + G],
            r_mm=9.07,
            dot_mm=d,
            angles_deg=A,
            color=INK,
            **RCS,
        )
for r, what in (
    ([382.2, 43.8, 401.3, 49.8], "DJUCED logo"),
    ([461.4, 39.0, 489.2, 54.9], "Hercules logo"),
    ([546.9, 44.3, 567.9, 49.8], "Serato logo"),
):
    P.brand([r[0], r[1] + G, r[2], r[3] + G], "S_FRONT", what + " on the front band", face="front")

# ---- rear
WALL, BANDY = dict(face_y=1.3), dict(face_y=0.4)
for t, x0, x1, z0, z1, kw in (
    ("BOOTH OUT", 553.1, 572.0, 42.8, 45.2, WALL),
    ("balanced", 558.0, 567.5, 39.6, 41.3, WALL),
    ("MASTER OUT", 479.1, 499.8, 42.5, 44.9, WALL),
    ("balanced", 504.2, 514.0, 39.6, 41.3, WALL),
    ("unbalanced", 452.3, 464.7, 39.6, 41.3, WALL),
    ("MIC IN", 420.6, 430.6, 42.8, 45.2, WALL),
    ("balanced", 420.9, 430.6, 39.6, 41.3, WALL),
    ("AUX IN", 376.6, 387.0, 42.8, 45.2, WALL),
    ("unbalanced", 375.6, 388.0, 39.6, 41.3, WALL),
    ("R", 571.7, 573.3, 7.6, 10.2, WALL),
    ("L", 551.8, 553.2, 7.6, 10.2, WALL),
    ("R", 523.8, 525.4, 7.6, 10.2, WALL),
    ("L", 496.0, 497.4, 7.6, 10.2, WALL),
    ("R", 465.3, 466.9, 2.8, 5.4, WALL),
    ("L", 450.4, 451.8, 2.8, 5.4, WALL),
    ("R", 388.2, 389.8, 2.8, 5.4, WALL),
    ("L", 373.3, 374.7, 2.8, 5.4, WALL),
    ("USB2", 330.9, 338.9, 35.2, 37.6, BANDY),
    ("-", 325.9, 327.5, 36.2, 36.7, BANDY),
    ("USB1", 315.1, 323.0, 35.2, 37.6, BANDY),
    ("POWER", 283.8, 299.2, 35.2, 38.6, BANDY),
    ("DC-IN", 260.9, 270.6, 41.4, 43.9, BANDY),
    ("18.5V", 268.4, 274.1, 35.2, 37.1, BANDY),
    ("2.59A", 257.0, 262.8, 35.2, 37.1, BANDY),
):
    fw(t, x0, x1, z0, z1, face="rear", src="S_REAR", **kw)
for p in ([[537.1, 41.1], [535.0, 43.7], [503.4, 43.7]], [[477.6, 43.7], [445.9, 43.7], [444.1, 41.2]]):
    p = [[a, round(b + G, 2)] for a, b in p]
    P.print(
        "printed_line",
        [min(a[0] for a in p), min(a[1] for a in p), max(a[0] for a in p), max(a[1] for a in p)],
        "S_REAR",
        face="rear",
        points=p,
        line_mm=0.5,
        color=INK,
        what="bracket of MASTER OUT",
        **WALL,
    )
for x0, x1 in ((331.6, 337.7), (315.9, 322.1)):
    P.print("printed_icon", [x0, 39.2 + G, x1, 44.0 + G], "S_REAR", face="rear", icon="laptop", color=INK, **BANDY)
P.print(
    "printed_icon",
    [260.8, 37.9 + G, 270.1, 40.8 + G],
    "S_REAR",
    face="rear",
    icon="polarity: minus outside, plus on the pin",
    color=INK,
    **BANDY,
)
P.print(
    "printed_icon",
    [263.8, 35.4 + G, 267.4, 36.9 + G],
    "T_RPAN",
    face="rear",
    icon="direct current sign between 2.59A and 18.5V",
    color=INK,
    **BANDY,
)
for r, what in (
    ([829.3, 40.1, 872.8, 52.8], "DJUCED logo"),
    ([643.0, 40.4, 693.4, 52.3], "Serato logo"),
    ([145.3, 35.4, 182.8, 57.6], "Hercules logo"),
):
    P.brand([r[0], r[1] + G, r[2], r[3] + G], "S_REAR", what + " on the rear band", face="rear")
