# ---- 5. printing ------------------------------------------------------------------------------------------------------------
# WORDS: boxes of the printed words in the drawing (work/words.json) and how far the picture has them from there; the picture's place counts
WHITE, GREY, DARK = "#e6e6e6", "#a9a9a9", "#141414"
FIX = {n: (0.14, -0.05) for n in (7, 91, 92, 93, 185, 612, 613)}


def wbox(ns):
    B4 = []
    for n in ns if isinstance(ns, (tuple, list)) else (ns,):
        q = WORDS[n]
        dx, dy = (q["dx"] - 0.04, q["dy"] - 0.03) if (q["score"] or 0) > 0.6 else (0.0, 0.0)
        B4.append((q["x0"] + dx, q["y0"] + dy, q["x1"] + dx, q["y1"] + dy))
    return [round(f(b[i] for b in B4), 2) for i, f in enumerate((min, min, max, max))]


def word(text, ns, color=WHITE, **k):
    r = wbox(ns)
    P.print("printed_text", r, "TOP", text=text, size_mm=round(r[3] - r[1], 2), color=color, **k)


def line(ns, mm=0.5, color=WHITE, **k):
    r = wbox(ns)
    P.print(
        "printed_line",
        r,
        "TOP",
        points=[[r[0], round((r[1] + r[3]) / 2, 2)], [r[2], round((r[1] + r[3]) / 2, 2)]],
        line_mm=mm,
        color=color,
        **k,
    )


def tag(text, key, dx=0.0, color=GREY, text_color=DARK, **k):
    """grey box with dark letters: what the key does together with SHIFT"""
    q = LET[key]
    b = q["box"]
    P.print(
        "printed_box",
        [round(b[0] + dx, 2), b[1], round(b[2] + dx, 2), b[3]],
        "TOP",
        color=color,
        corner_r=0.05,
        note="field for the second use of the key with SHIFT",
        **k,
    )
    rows = text if isinstance(text, (list, tuple)) else [text]
    for t, r in zip(rows, q["left"]):
        P.print(
            "printed_text",
            [round(r[0] + dx, 2), r[1], round(r[2] + dx, 2), r[3]],
            "TOP",
            text=t,
            size_mm=round(r[3] - r[1], 2),
            color=text_color,
        )


def cap_word(text, key, level, color, dx=0.0):
    """letters on a key; both decks agree within 0.08 mm"""
    for t, r in zip(text if isinstance(text, (list, tuple)) else [text], LET[key]["left"]):
        P.print(
            "printed_text",
            [round(r[0] + dx, 2), r[1], round(r[2] + dx, 2), r[3]],
            "TOP",
            text=t,
            size_mm=round(r[3] - r[1], 2),
            color=color,
            level=level,
        )


def scale(cx, cy, skip=(), r=9.8, dot=1.0, end=(7.9, 10.2), w=0.5, mark=False, **k):
    cx, cy = float(cx), float(cy)
    P.print(
        "printed_dots",
        ring(cx, cy, r + 0.5),
        "M8",
        centre=[cx, cy],
        r_mm=r,
        dot_mm=dot,
        angles_deg=[a for a in range(-120, 121, 30) if a not in skip and not (mark and a == 0)],
        end_dashes=dict(angles_deg=[-150, 150], r0=end[0], r1=end[1], w=w),
        color=WHITE,
        note="angles from the rear edge, clockwise seen from above",
        **k,
    )
    if mark:
        P.print(
            "printed_line",
            [round(cx - w / 2, 2), round(cy - 10.45, 2), round(cx + w / 2, 2), round(cy - 8.0, 2)],
            "M8",
            color=WHITE,
            line_mm=w,
            note="centre mark",
        )


def bracket(n, pts, mm=0.4):
    r = wbox(n)
    X, Y = (r[0], r[2]), (r[1], r[3])
    P.print("printed_lines", r, "M8", points=[[X[a], Y[b]] for a, b in pts], line_mm=mm, color=WHITE)


# decks
for s, dx, w in (
    (
        "deck_left",
        0.0,
        dict(
            inn=(4, 5, 6),
            out=7,
            l1=50,
            l2=51,
            load=91,
            inst=(92, 93),
            tagt=116,
            back=131,
            view=132,
            deck=184,
            sel=198,
            jog=(185, 186),
            light=287,
            heavy=288,
            fig=235,
            cl=548,
            mem=554,
            search=571,
            sb=612,
            sf=613,
            pad=(669, 670),
            p1=686,
            p2=687,
            page=671,
            p3=688,
            p4=689,
            mt=(708, 728),
            cue=770,
            pp=853,
            play=889,
            ks=(843, 854),
            kr=(885, 890),
            tempo=917,
            bs=(525, 534),
            rev=603,
            fwd=604,
            slide=99,
            d0=273,
            d1=274,
        ),
    ),
    (
        "deck_right",
        DX,
        dict(
            inn=(10, 11, 12),
            out=13,
            l1=68,
            l2=69,
            load=96,
            inst=(97, 98),
            tagt=128,
            back=145,
            view=146,
            deck=195,
            sel=206,
            jog=(196, 197),
            light=301,
            heavy=302,
            fig=248,
            cl=549,
            mem=557,
            search=575,
            sb=623,
            sf=624,
            pad=(681, 682),
            p1=697,
            p2=698,
            page=683,
            p3=699,
            p4=700,
            mt=(725, 735),
            cue=776,
            pp=860,
            play=904,
            ks=(850, 861),
            kr=(887, 905),
            tempo=922,
            bs=(533, 539),
            rev=608,
            fwd=609,
            slide=115,
            d0=285,
            d1=286,
        ),
    ),
):
    word("IN · 1/2X", w["inn"]), word("OUT · 2X", w["out"]), line(w["l1"]), line(w["l2"])
    word("LOAD /", w["load"]), word("INST. DOUBLES", w["inst"]), word("— TAG TRACK", w["tagt"])
    word("BACK", w["back"], level=float(H_DARK)), word("VIEW", w["view"], level=float(H_DARK)), word(
        "MEMORY", w["mem"], level=float(H_DARK)
    )
    word("DECK", w["deck"]), word("SELECT", w["sel"]), word("JOG ADJUST", w["jog"]), word("LIGHT", w["light"]), word(
        "HEAVY", w["heavy"]
    )
    word("3 / 1" if dx == 0 else "2 / 4", w["fig"], level=1.5), word("CUE / LOOP", w["cl"]), word("SEARCH", w["search"]), word(
        "◄◄", w["sb"], level=1.5
    ), word("►►", w["sf"], level=1.5)
    word("PAD MODE", w["pad"]), line(w["p1"]), line(w["p2"]), word("PAGE", w["page"]), line(w["p3"]), line(w["p4"])
    a, b = w["mt"]
    word("MASTER", a, "#ff2a2a", level=0.5), word("TEMPO", b, "#ff2a2a", level=0.5)
    a, b = w["ks"]
    word("KEY", a, "#1e8cff", level=0.5), word("SYNC", b, "#1e8cff", level=0.5)
    a, b = w["kr"]
    word("KEY", a, level=0.5), word("RESET", b, level=0.5)
    word("CUE", w["cue"], level=1.5), word("PLAY/PAUSE", w["pp"]), word("►/II", w["play"], level=1.5), word(
        "TEMPO", w["tempo"], level=-4.15
    )
    P.print(
        "printed_text",
        [round(228.52 + dx, 2), 200.51, round(234.82 + dx, 2), 202.32],
        "TOP",
        text="BEAT",
        size_mm=1.81,
        color=WHITE,
        level=1.5,
    )
    P.print(
        "printed_text",
        [round(228.33 + dx, 2), 202.95, round(234.92 + dx, 2), 204.84],
        "TOP",
        text="SYNC",
        size_mm=1.89,
        color=WHITE,
        level=1.5,
    )
    for t, col, lv in (
        ("4 BEAT LOOP / EXIT", AMB, 1.5),
        ("QUANTIZE", RED, 1.5),
        ("SLIP", RED, 1.5),
        ("SLIP REVERSE", RED, 1.5),
        ("HOT CUE", "#b27cff", 1.5),
        ("PAD FX1", "#b27cff", 1.5),
        ("BEAT JUMP", "#b27cff", 1.5),
        ("SAMPLER", "#b27cff", 1.5),
        ("◄", RED, 1.5),
        ("►", RED, 1.5),
    ):
        cap_word(t, "plate " + t, lv, col, dx)
    for t in (
        "IN ADJUST",
        "OUT ADJUST / RELOOP",
        "VINYL",
        "REVERSE",
        "MASTER",
        "DEL",
        "CUE / LOOP CALL",
        "KEYBOARD",
        "PAD FX 2",
        "BEAT LOOP",
        "KEY SHIFT",
        "◄ SAMPLER BANK ►",
    ):
        tag(t, "tag " + t, dx)
    tag("SHIFT", "tag SHIFT", dx, color="#d2d2d2")
    tag(["PLAYLIST", "PALETTE"], "tag PLAYLIST PALETTE", dx), tag(["RELATED", "TRACKS"], "tag RELATED TRACKS", dx), tag(
        ["TEMPO", "RANGE"], "tag TEMPO RANGE", dx
    )
    P.print(
        "printed_box",
        [round(60.66 + dx, 2), 27.37, round(93.64 + dx, 2), 30.37],
        "TOP",
        color=GREY,
        corner_r=0.05,
        note="field for the second use of the key with SHIFT",
    )
    P.print(
        "printed_text",
        [round(68.17 + dx, 2), 27.90, round(86.15 + dx, 2), 29.92],
        "TOP",
        text="ACTIVE LOOP",
        size_mm=2.02,
        color=DARK,
    )
    if dx == 0:
        P.print("printed_frame", LET["frame WAKE UP"]["box"], "TOP", line_mm=0.35, corner_r=0.6, color=GREY)
        r = LET["frame WAKE UP"]["left"][0]
        P.print("printed_text", r, "TOP", text="WAKE UP", size_mm=round(r[3] - r[1], 2), color=GREY)
        word("I", 0, note="short line of the power sign"), P.print(
            "printed_icon", wbox(1), "TOP", icon="power (circle with a line)", color=WHITE
        )
    # jog adjust scale: small dots every 30 degrees from -120 to 120, end dashes, centre mark
    jx, jy = 228.66 + dx, 76.78
    P.print(
        "printed_dots",
        ring(jx, jy, 10.2),
        "TOP",
        centre=[round(jx, 2), jy],
        r_mm=9.75,
        dot_mm=0.56,
        angles_deg=[a for a in range(-120, 121, 15) if a % 30 or a],
        end_dashes=dict(angles_deg=[-150, 150], r0=7.9, r1=10.2, w=0.35),
        color=WHITE,
        note="angles from the rear edge, clockwise seen from above",
    )
    P.print(
        "printed_line",
        [round(jx - 0.27, 2), 66.2, round(jx + 0.27, 2), 69.65],
        "TOP",
        color=WHITE,
        line_mm=0.5,
        note="centre mark",
    )
    # arrows that follow the jog
    jcx, jcy = JOG[0] + (dx and 460.91), JOG[1]
    for k, a0, a1, t, rt in (("rev", -149.0, -119.5, "REV", (-133.0, 0)), ("fwd", 119.5, 149.0, "FWD", (133.0, 0))):
        r = wbox(w[k])
        P.print(
            "printed_arc",
            r,
            "TOP",
            centre=[round(jcx, 2), jcy],
            r_outer=112.3,
            arcs=[dict(a0=a0, a1=a1, w0=0.5, w1=0.5)],
            color=WHITE,
            arrow_head="at the lower end, 5.5 mm long and 1.6 mm wide",
            note="thin arrow that follows the jog; the word stands under its middle",
        )
    P.print(
        "printed_text", [round(68.10 + dx, 2), 249.35, round(75.05 + dx, 2), 251.88], "TOP", text="REV", size_mm=2.53, color=WHITE
    ), P.print(
        "printed_line",
        [round(70.4 + dx, 2), 246.9, round(72.75 + dx, 2), 247.3],
        "TOP",
        points=[[round(70.4 + dx, 2), 247.1], [round(72.75 + dx, 2), 247.1]],
        line_mm=0.4,
        color=WHITE,
        note="minus sign over REV",
    )
    P.print(
        "printed_text", [round(172.1 + dx, 2), 249.35, round(179.6 + dx, 2), 251.88], "TOP", text="FWD", size_mm=2.53, color=WHITE
    ), P.print(
        "printed_text", [round(174.7 + dx, 2), 245.85, round(177.1 + dx, 2), 248.2], "TOP", text="+", size_mm=2.35, color=WHITE
    )
    P.print(
        "printed_arc",
        wbox(w["slide"]),
        "TOP",
        centre=[round(jcx, 2), jcy],
        r_outer=115.6,
        arcs=[dict(a0=-47.0, a1=-26.5, w0=3.6, w1=3.6)],
        color=GREY,
        note="grey field that follows the jog, a thin arrow leaves each end and runs about 6 degrees further",
    )
    P.print(
        "printed_arc_text",
        wbox(w["slide"]),
        "TOP",
        text="GRID ADJUST / SLIDE",
        centre=[round(jcx, 2), jcy],
        r_mm=112.75,
        from_deg=-46.0,
        to_deg=-28.6,
        size_mm=2.05,
        color=DARK,
    )
    # tempo scale: a long line every 10 mm, short ones every 2 mm, cut by the slot
    for i in range(51):
        y, x0, x1, mm = (
            round(228.44 + 2 * i - 0.0, 2),
            214.64 if i % 5 == 0 else 215.64,
            232.64 if i % 5 == 0 else 231.64,
            0.40 if i % 5 == 0 else 0.21,
        )
        for a, b in ((x0, 222.45), (224.75, x1)):
            P.print(
                "printed_line",
                [round(a + dx, 2), round(y - mm / 2, 2), round(b + dx, 2), round(y + mm / 2, 2)],
                "M6",
                points=[[round(a + dx, 2), y], [round(b + dx, 2), y]],
                line_mm=mm,
                color="#d8d8d8",
                level=-4.15,
            )
P.brand([565.3, 17.6, 605.4, 24.4], "TOP", "software partner logo, right deck")

# mixer
P.brand([329.0, 6.25, 379.0, 13.35], "TOP", "maker logo")
P.brand([333.0, 312.8, 375.2, 315.6], "TOP", "name of the crossfader technology")
for t, n in (
    ("MIC", 8),
    ("MASTER", 9),
    ("PHONO/", 16),
    ("PHONO/", 17),
    ("LEVEL", 18),
    ("OFF", 22),
    ("ON", 23),
    ("TALK OVER", 24),
    ("MIC 1", (80, 81)),
    ("MIC 2", (187, 188)),
    ("LEVEL", 189),
    ("CLIP", 127),
    ("EQ", 393),
    ("HI", 303),
    ("LOW", 392),
    ("L", 387),
    ("dB", 388),
    ("R", 389),
    ("BEAT FX", (500, 501)),
    ("SOUND COLOR FX", (502, 503, 504)),
    ("SAMPLER", 517),
    ("BEAT", 522),
    ("SAMPLER VOL", 545),
    ("ENIGMA JET", 552),
    ("TRANS", 555),
    ("REVERB", 558),
    ("SPIRAL", 569),
    ("MT DELAY", 573),
    ("ECHO", 586),
    ("LOW CUT", 600),
    ("ECHO", 607),
    ("FLANGER", 553),
    ("PHASER", 556),
    ("PITCH", 559),
    ("SLIP ROLL", 570),
    ("ROLL", 574),
    ("MOBIUS", 587),
    ("MOBIUS", 601),
    ("HEADPHONES", 615),
    ("3", 653),
    ("1", 654),
    ("2", 655),
    ("4", 656),
    ("MIC", 679),
    ("SP", 718),
    ("MST", 680),
    ("CUE", 754),
    ("MASTER", 755),
    ("LEVEL / DEPTH", 781),
    ("MIN", 858),
    ("MAX", 859),
    ("CROSS FADER", 865),
    ("ASSIGN", 866),
    ("ON/OFF", 879),
    ("PERFORMANCE", 912),
    ("DJ CONTROLLER", (915, 916)),
    ("DDJ-1000", (923, 924, 925, 926, 927, 928)),
    ("BOOTH", 398),
    ("MONITOR", 399),
    ("3", 518),
    ("1", 519),
    ("2", 520),
    ("4", 521),
    ("−12", 377),
    ("+12", 378),
    ("−12", 469),
    ("+12", 470),
):
    if n in (398, 399, 865, 866):
        continue
    word(t, n)
word("BOOTH MONITOR", (398, 399)), word("CROSS FADER ASSIGN", (865, 866))
for t, L in (
    ("TRIM", (82, 83, 84, 85)),
    ("HI", (190, 191, 192, 193)),
    ("MID", (304, 305, 306, 307)),
    ("LOW", (394, 395, 396, 397)),
    ("EQ", (340, 343, 346, 349)),
    ("COLOR", (484, 485, 486, 487)),
    ("LOW", (509, 511, 513, 515)),
    ("HI", (510, 512, 514, 516)),
    ("−26", (291, 293, 295, 297, 379, 381, 383, 385, 471, 473, 475, 477)),
    ("+6", (292, 294, 296, 298, 380, 382, 384, 386, 472, 474, 476, 478)),
    ("−∞", (94, 173, 175, 177, 179, 181, 289, 479, 591, 856)),
    ("0", (95, 174, 290, 480, 592, 857)),
    ("+9", (176, 178, 180, 182)),
    ("LINE", (26, 30, 34, 38)),
    ("USB A", (25, 29, 33, 37)),
    ("USB B", ((27, 28), (31, 32), (35, 36), (39, 40))),
    ("A", (786, 789, 792, 795)),
    ("THRU", (787, 790, 793, 796)),
    ("B", (788, 791, 794, 797)),
):
    for n in L:
        word(t, n)
for n, ic in ((14, "three light rays"), (15, "lamp: talk over indicator (thick bar)"), (587, None)):
    if ic:
        P.print("printed_icon", wbox(n), "TOP", icon=ic, color=WHITE)
P.print("printed_icon", [458.4, 232.1, 460.65, 233.65], "TOP", icon="saw wave", color=WHITE), P.print(
    "printed_icon", [455.9, 235.35, 458.1, 236.9], "TOP", icon="triangle wave", color=WHITE
)
P.print("printed_icon", [255.5, 244.55, 258.3, 248.05], "TOP", icon="headphones", color=WHITE), P.print(
    "printed_text", [259.35, 245.05, 271.35, 247.6], "TOP", text="MIXING", size_mm=2.55, color=WHITE
)
P.print("printed_icon", [256.45, 276.25, 259.25, 279.75], "TOP", icon="headphones", color=WHITE), P.print(
    "printed_text", [260.35, 276.75, 270.65, 279.3], "TOP", text="LEVEL", size_mm=2.55, color=WHITE
)
P.print("printed_text", [311.9, 331.5, 320.0, 335.5], "TOP", text="‹ A", size_mm=4.0, color=WHITE), P.print(
    "printed_text", [389.0, 331.5, 396.4, 335.5], "TOP", text="B ›", size_mm=4.0, color=WHITE
)
line(870, 0.3), line(871, 0.3), line(535, 0.5)
for t in ("master", "mic", "3", "1", "2", "4"):
    cap_word("CUE", f"plate CUE {t}", 1.5, AMB)
for t in ("D.ECHO", "PITCH", "NOISE", "FILTER"):
    cap_word(t, "plate " + t, 1.5, WHT)
cap_word("◄", "plate BEAT <", float(H_DARK), WHITE), cap_word("►", "plate BEAT >", float(H_DARK), WHITE)
for n in (537, 538, 539, 540):
    tag("TAP", f"tag TAP {n}")
tag("AUTO", "tag AUTO 541"), tag("TAP", "tag TAP 542"), tag("RELEASE FX", "tag RELEASE FX 929")
# brackets: HI / MID / LOW are tied by EQ, MIC 1 / MIC 2 by LEVEL, the mic EQ by EQ
for n in (135, 337):
    bracket(n, [(0, 0), (1, 0), (1, 1)])
for n in (201, 403):
    bracket(n, [(1, 0), (1, 1), (0, 1)])
for n in (253, 254, 255, 256):
    bracket(n, [(0, 0), (1, 0), (1, 1)])
for n in (350, 351, 352, 353):
    bracket(n, [(1, 0), (1, 1), (0, 1)])
# signs over the slide switches: hook to the left position, three dots, hook to the right position
for x, mic in ((264.12, True), (300.12, False), (336.12, False), (372.11, False), (408.10, False)):
    P.print(
        "printed_lines",
        [round(x - 9.16, 2), 20.0, round(x - 4.2, 2), 21.14],
        "M8",
        points=[[round(x - 8.96, 2), 20.0], [round(x - 8.96, 2), 20.94], [round(x - 4.2, 2), 20.94]],
        line_mm=0.4,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        [round(x + (0.0 if mic else 4.2), 2), 20.0, round(x + 9.16, 2), 21.14],
        "M8",
        points=[[round(x + (0.0 if mic else 4.2), 2), 20.94], [round(x + 8.96, 2), 20.94], [round(x + 8.96, 2), 20.0]],
        line_mm=0.4,
        color=WHITE,
    )
    P.print(
        "printed_dots",
        [round(x - 3.5, 2), 20.44, round(x + 3.5, 2), 21.44],
        "M8",
        points=[[round(x + q, 2), 20.94] for q in (-3.0, 0.0, 3.0)],
        dot_mm=1.0,
        color=WHITE,
    )
for n, x in CH:
    P.print(
        "printed_lines",
        [round(x - 7.66, 2), 282.58, round(x - 3.49, 2), 284.02],
        "M8",
        points=[[round(x - 7.46, 2), 282.58], [round(x - 7.46, 2), 283.52], [round(x - 3.49, 2), 283.52]],
        line_mm=0.35,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        [round(x + 3.51, 2), 282.58, round(x + 7.64, 2), 284.02],
        "M8",
        points=[[round(x + 3.51, 2), 283.52], [round(x + 7.46, 2), 283.52], [round(x + 7.46, 2), 282.58]],
        line_mm=0.35,
        color=WHITE,
    )
    P.print(
        "printed_dots",
        [round(x - 3.0, 2), 283.02, round(x + 3.5, 2), 284.02],
        "M8",
        points=[[round(x + q, 2), 283.52] for q in (-2.99, 0.01, 3.0)],
        dot_mm=1.0,
        color=WHITE,
    )
    P.print(
        "printed_arc",
        ring(x, 169.0, 10.2),
        "TOP",
        centre=[x, 169.0],
        r_outer=9.85,
        arcs=[dict(a0=-150, a1=-3, w0=1.35, w1=0.45), dict(a0=3, a1=150, w0=0.45, w1=1.35)],
        color=WHITE,
        note="two white arcs that grow wider to both ends",
    )
    for y, m in ((47.82, False), (76.82, True), (105.81, True), (134.80, True)):
        scale(x, y, mark=m)
for y, m in ((47.82, False), (76.88, False), (105.72, True), (134.75, True), (259.28, True), (290.77, False)):
    scale(XM, y, mark=m)
scale(XR, 134.80), scale(XR, 290.77, mark=True)
scale(XR, 27.82, skip=(60, 90, 120))
P.print(
    "printed_arc",
    wbox(67),
    "M8",
    centre=[XR, 27.82],
    r_outer=10.2,
    arcs=[dict(a0=58, a1=122, w0=0.45, w1=0.45)],
    end_ticks_mm=1.4,
    centre_tick_mm=1.1,
    color=WHITE,
    note="bracket in place of the last three dots",
)
P.print(
    "printed_arc",
    ring(XM, 224.78, 10.3),
    "TOP",
    centre=[XM, 224.78],
    r_outer=9.95,
    arcs=[
        dict(a0=-149, a1=-91, w0=0.45, w1=0.5),
        dict(a0=-89, a1=-45, w0=0.5, w1=0.6),
        dict(a0=-43, a1=-1, w0=0.6, w1=0.8),
        dict(a0=1, a1=43, w0=0.8, w1=1.2),
        dict(a0=45, a1=89, w0=1.2, w1=1.6),
        dict(a0=91, a1=150, w0=1.6, w1=2.1),
    ],
    color=WHITE,
    note="white level scale in six pieces that grow wider clockwise; a short cross line closes the thin end",
)
# halftone fields behind the section names
for x0, y0, x1, y1 in [
    (247.7, 7.5, 280.6, 12.5),
    (427.5, 7.5, 460.1, 12.5),
    (247.9, 152.4, 280.6, 184.0),
    (247.9, 188.8, 280.6, 194.0),
    (247.9, 239.0, 280.6, 244.0),
    (427.9, 164.5, 460.7, 169.5),
] + [(round(x - 16.35, 2), 152.4, round(x + 16.35, 2), 184.0) for _, x in CH]:
    P.print(
        "printed_pattern",
        [x0, y0, x1, y1],
        "M8",
        step_mm=0.8,
        dot_mm=0.30,
        color="#8f8f91",
        note="rows of fine round dots, every second row shifted by half a step; left out under the letters",
    )
# separators
for x, L, mm in (
    (282.0, ((7.5, 305.5),), 0.5),
    (426.0, ((7.5, 305.5),), 0.5),
    (318.0, ((16.5, 223.0), (273.8, 299.5)), 0.3),
    (354.0, ((16.5, 223.0), (273.8, 299.5)), 0.3),
    (390.0, ((16.5, 223.0), (273.8, 299.5)), 0.3),
):
    for a, b in L:
        P.print(
            "printed_line",
            [round(x - mm / 2, 2), a, round(x + mm / 2, 2), b],
            "M8",
            points=[[x, a], [x, b]],
            line_mm=mm,
            color="#bdbdbf",
        )
# figures of the channel faders and of the master meter
for x in (318.0, 354.0, 390.0):
    for i in range(11):
        y, half = 226.29 + 4.4 * i, 1.6 if i == 0 else 0.75
        P.print(
            "printed_text",
            [round(x - half, 2), round(y - 1.0, 2), round(x + half, 2), round(y + 1.0, 2)],
            "TOP",
            text=str(10 - i),
            size_mm=2.0,
            color=WHITE,
        )
for i, t in enumerate(("15", "12", "9", "6", "0", "−6", "−12", "−18", "−24")):
    y, half = 49.4 + 7.7 * i + 1.0, 1.4 if len(t) == 2 else 0.7 if len(t) == 1 else 2.2
    P.print(
        "printed_text",
        [round(444.1 - half, 2), round(y - 0.95, 2), round(444.1 + half, 2), round(y + 0.95, 2)],
        "M8",
        text=t,
        size_mm=1.9,
        color=WHITE,
    )
# grey ribs of the case between the plates, dark gaps beside them
for x in (245.1, 463.2):
    P.print(
        "printed_fill",
        [round(x - 1.55, 2), 3.6, round(x + 1.55, 2), 350.0],
        "TOP",
        color="#050505",
        note="dark gap between two plates",
    )
    P.print("printed_fill", [round(x - 0.5, 2), 3.6, round(x + 0.5, 2), 350.0], "TOP", color="#4a4a4c", note="rib of the case")

# front and rear walls
P.print("printed_text", [263.5, 34.5, 277.5, 37.0], "M11", face="front", text="PHONES", size_mm=2.5, color=WHITE)
P.brand([64.7, 16.4, 184.0, 36.8], "M11", "software partner logo", face="front"), P.brand(
    [525.0, 17.4, 645.0, 34.4], "M11", "maker logo", face="front"
)
P.brand([646.8, 35.7, 696.2, 43.0], "M10", "maker logo", face="rear")
P.brand([125.0, 24.0, 245.0, 41.0], "OWRIGHT", "maker logo on the right end", face="right")
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rearprint.py")).read())
