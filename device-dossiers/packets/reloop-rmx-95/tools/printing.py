# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
# The first edition is described: every box below was read on two studio photos of a real unit (TPS_TOP 12.3 px per mm, TPS_REAR 15.3 px
# per mm, both laid flat) and on the straight front photo TH_FRONT. The maker's current renders show a second edition, see P.gaps.
INK, DULL, SKY, DARKINK = "#f2f2f2", "#a5abad", "#1ba4ea", "#1b1b1d"
HEAVY, THIN = "heavy condensed sans", "light condensed sans"
WORDS = json.load(open(f"{P.raw}/work/tables/top-words2.json", encoding="utf-8"))
SIGNS = json.load(open(f"{P.raw}/work/tables/icons.json", encoding="utf-8"))
RW = json.load(open(f"{P.raw}/work/tables/rear-words.json", encoding="utf-8"))
NUM2 = lambda b: [round(float(v), 2) for v in b]


def w_(text, box, color=INK, src="TPS_TOP", cap=None, **kw):
    """one printed word; cap = height of a capital where the box also holds a tail, a bracket or small letters only"""
    b = NUM2(box)
    if cap:
        kw.update(size_mm=round(cap, 2), text_size=round(cap / 0.716, 2))
    kw.setdefault("font", "bold condensed sans")
    P.text(text, b, src, color=color, **kw)


def tw(id, text=None, color=INK, **kw):
    w_(text or WORDS[id]["text"], WORDS[id]["box"], color, **kw)


def line(points, wide, color=DULL, src="TPS_TOP", face="top", **kw):
    xs, ys = [q[0] for q in points], [q[1] for q in points]
    P.print(
        "printed_line",
        NUM2([min(xs), min(ys), max(xs), max(ys)]),
        src,
        face=face,
        points=[NUM2(q) for q in points],
        line_mm=wide,
        color=color,
        **kw,
    )


def bar(x0, y0, x1, y1, color=DULL, src="TPS_TOP", face="top", **kw):
    P.print("printed_fill", NUM2([x0, y0, x1, y1]), src, face=face, color=color, corner_r=0.05, **kw)


def dots_(points, dia, color=DULL, src="TPS_TOP", face="top", **kw):
    xs, ys = [q[0] for q in points], [q[1] for q in points]
    P.print(
        "printed_dots",
        NUM2([min(xs) - dia / 2, min(ys) - dia / 2, max(xs) + dia / 2, max(ys) + dia / 2]),
        src,
        face=face,
        points=[NUM2(q) for q in points],
        dot_mm=dia,
        color=color,
        **kw,
    )


def open_holes(outer, holes):
    """one outline with its holes left open: the pen runs through a cut of no width to each hole and back"""
    for h in holes:
        i, j = min(((i, j) for i in range(len(outer)) for j in range(len(h))), key=lambda q: math.dist(outer[q[0]], h[q[1]]))
        outer = outer[: i + 1] + h[j:] + h[: j + 1] + outer[i:]
    return outer


def within(p_, poly):
    x, y, c = p_[0], p_[1], False
    for (a, b), (d_, e) in zip(poly, poly[1:] + poly[:1]):
        if (b > y) != (e > y) and x < (d_ - a) * (y - b) / (e - b) + a:
            c = not c
    return c


def sign(what, keys, color=DULL, src="TPS_TOP", face="top", dx=0.0, dy=0.0, only=None, **kw):
    """a small printed sign with its true outline, read on the flat photo"""
    shapes = [q for k in ([keys] if isinstance(keys, str) else keys) for q in SIGNS[k]]
    if only:
        shapes = [q for q in shapes if only(q)]
    move = lambda q: [[round(a + dx, 2), round(b + dy, 2)] for a, b in q["pts"]]
    out, holes = [move(q) for q in shapes if not q["hole"]], [move(q) for q in shapes if q["hole"]]
    out = [open_holes(o, [h for h in holes if within(h[0], o)]) for o in out]
    pts = [p_ for o in out for p_ in o]
    P.print(
        "printed_icon",
        [min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)],
        src,
        face=face,
        icon=what,
        outlines=out,
        color=color,
        **kw,
    )


def bow(centre, table, color=DULL, name=None, src="TPS_TOP", **kw):
    """a printed arc from its table [[angle, inner radius, outer radius], ...], angles clockwise from the rear"""
    at = lambda a, q: [round(centre[0] + q * math.sin(math.radians(a)), 3), round(centre[1] - q * math.cos(math.radians(a)), 3)]
    pts = [at(a, o) for a, i, o in table] + [at(a, i) for a, i, o in reversed(table)]
    P.print(
        "printed_icon",
        NUM2([min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)]),
        src,
        icon=name or "arc",
        outline=pts,
        color=color,
        centre=NUM2(centre),
        from_deg=table[0][0],
        to_deg=table[-1][0],
        r_in=round(table[len(table) // 2][1], 2),
        r_out_ends=[table[0][2], table[-1][2]],
        **kw,
    )


steps = lambda a0, a1, n=24: [a0 + (a1 - a0) * k / n for k in range(n + 1)]


def triangle(cx, y0, color=DULL, wide=1.04, high=0.91, what="small triangle that points to the rear", src="TPS_TOP"):
    P.print(
        "printed_icon",
        NUM2([cx - wide / 2, y0, cx + wide / 2, y0 + high]),
        src,
        icon=what,
        outline=[NUM2(q) for q in ((cx, y0), (cx + wide / 2, y0 + high), (cx - wide / 2, y0 + high))],
        color=color,
    )


COL = [72.48, 116.74, 160.99, 205.24]
# names of the rear sockets along the rear edge, each with a triangle that points to its socket
for text, x0, y0, x1, y1 in (
    ("CD", 70.44, 2.55, 72.64, 4.15),
    ("LI", 84.87, 2.52, 86.34, 4.09),
    ("CD", 113.57, 2.48, 115.81, 4.08),
    ("PH", 127.79, 2.45, 129.93, 4.05),
    ("CD", 156.84, 2.43, 159.04, 4.06),
    ("PH", 171.04, 2.45, 173.14, 4.02),
    ("CD", 200.14, 2.45, 202.34, 4.02),
    ("LI", 214.62, 2.44, 216.05, 4.0),
    ("REC", 232.31, 2.46, 235.54, 4.06),
    ("MST2", 245.7, 2.43, 250.27, 4.06),
):
    w_(text, [x0, y0, x1, y1], DULL, note="names the socket behind it")
    triangle((x0 + x1) / 2, 0.95)
for x, k in ((100.0, "gnd1"), (143.44, "gnd2")):
    sign("ground sign", k)
    triangle(x + 0.1, 0.95)
sign("power sign: ring with a stroke", "power", INK), triangle(288.79, 0.89, INK, 1.15, 1.03)
# AUX and MIC 1
tw("w_aux"), line([[21.34, 20.95], [21.34, 18.02], [25.1, 18.02]], 0.18), line(
    [[31.6, 18.02], [35.39, 18.02], [35.39, 20.9]], 0.18
)
tw("w_mic1")
# input selectors
for n, cx in enumerate(COL, 1):
    d = cx - COL[0]
    tw(f"w_sel_cd{n}"), tw(f"w_sel_li{n}" if n in (1, 4) else f"w_sel_ph{n}"), tw(f"w_sel_usba{n}")
    b = WORDS[f"w_sel_usbb{n}"]["box"]
    w_("USB B", [b[0], b[1], b[2], b[1] + 2.45])
    k = "usb_a4" if n == 4 else "usb_a1"
    x0 = min(q[0] for q in SIGNS[k][0]["pts"])
    for s_ in "ab":
        q = WORDS[f"sign_sel_i{s_}{n}"]["box"]
        sign("USB sign", k, SKY, dx=q[0] + 0.02 - x0, dy=q[1] - min(v[1] for v in SIGNS[k][0]["pts"]))
    m = float(T[f"sel{n}"].x) - 0.02
    for u, pts in (
        (-3.0, [[-3.72, 14.25], [-3.0, 15.25], [-3.0, 16.4]]),
        (-0.97, [[-1.68, 10.45], [-0.97, 11.45], [-0.97, 16.4]]),
        (1.05, [[1.78, 10.45], [1.05, 11.4], [1.05, 16.4]]),
        (3.06, [[3.8, 14.22], [3.06, 15.2], [3.06, 16.4]]),
    ):
        line([[m + a, b_y] for a, b_y in pts], 0.19, note="leads from the word to its place of the lever")
    dots_([[m + u, 16.4] for u in (-3.0, -0.97, 1.05, 3.06)], 0.64, shape="square", note="four places of the lever")
# title bars
for k, x0, x1, y0, y1, text in (
    ("w_bart_ch1", 51.6, 93.46, 33.12, 37.17, "CHANNEL 1"),
    ("w_bart_ch2", 95.88, 137.67, 33.12, 37.12, "CHANNEL 2"),
    ("w_bart_ch3", 140.12, 182.0, 33.12, 37.12, "CHANNEL 3"),
    ("w_bart_ch4", 184.38, 226.25, 33.12, 37.12, "CHANNEL 4"),
    ("w_bart_master", 228.67, 261.86, 33.1, 37.1, "MASTER"),
    ("w_bart_booth", 228.62, 263.04, 122.5, 126.58, "BOOTH"),
    ("w_bart_curve", 268.1, 304.96, 162.1, 166.15, "CURVE"),
    ("w_bart_fx", 268.08, 304.96, 185.21, 189.29, "FX SECTION"),
):
    bar(x0, y0, x1, y1), tw(k, text, DARKINK, note="bare panel shows through the grey bar")
for n, name in ((1, "ONE"), (2, "TWO"), (3, "THREE"), (4, "FOUR"), (5, "MASTER")):
    x0, x1 = {1: (51.54, 93.42), 2: (95.88, 137.67), 3: (140.12, 182.0), 4: (184.38, 226.25), 5: (228.67, 265.92)}[n]
    bar(x0, 206.25, x1, 210.27)
    k = "w_bart_masterb" if n == 5 else f"w_bart_ch{n}b"
    b = WORDS[k + "_thin"]["box"]
    w_("CHANNEL", [b[0], b[1], 207.35 if n == 4 else b[2], b[3]], DARKINK, font=THIN, label_part="1 of 2"), tw(
        k + "_bold", name, DARKINK, font=HEAVY, label_part="2 of 2"
    )
# lines between the columns
for x, u in ((50.38, 44.13), (94.65, 88.4), (138.91, 132.67), (183.16, 176.92)):
    line([[x, 33.1], [x, 39.03], [u, 45.27], [u, 119.9], [x, 126.15], [x, 327.9]], 0.35)
line([[227.43, 33.1], [227.43, 327.9]], 0.35)
line([[7.75, 225.21], [48.6, 225.21]], 0.23), line([[228.68, 169.34], [265.92, 169.34]], 0.23)
line([[305.94, 142.38], [305.94, 364.6]], 0.27)
line([[267.12, 142.38], [267.12, 236.79], [256.46, 236.79], [248.07, 245.08], [248.07, 248.55]], 0.26)
line([[248.05, 331.38], [248.05, 334.75], [256.5, 343.18], [267.08, 343.18], [267.08, 364.6]], 0.24)
line([[247.71, 262.22], [247.71, 268.1]], 0.47, INK), line([[247.71, 274.7], [247.71, 280.85]], 0.47, INK), line(
    [[248.06, 295.5], [248.06, 308.6]], 0.28
)


# knobs: dots every 30 degrees and a triangle over the middle place
def ring(k, r=9.8, dia=0.92, top="triangle", step=30, lo=-150, hi=150, **kw):
    q = T[k]
    cx, cy = float(q.x), float(q.y)
    P.print(
        "printed_dots",
        NUM2([cx - r - dia / 2, cy - r - dia / 2, cx + r + dia / 2, cy + r + dia / 2]),
        "TPS_TOP",
        centre=NUM2([cx, cy]),
        r_mm=r,
        angles_deg=[a for a in range(lo, hi + 1, step) if a or top == "dot"],
        dot_mm=dia,
        color=DULL,
        points=[
            NUM2([cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))])
            for a in range(lo, hi + 1, step)
            if a or top == "dot"
        ],
        **kw,
    )
    if top == "triangle":
        triangle(cx, cy - 10.15)


def ends(k, low="min", box=False):
    """min (or the sign for minus endless) and max under a knob"""
    q = T[k]
    cx, cy = float(q.x), float(q.y)
    if low == "min":
        (
            w_("min", [cx - 8.41, cy + 9.31, cx - 4.61, cy + 11.37], DULL, cap=2.0)
            if box
            else w_("min", [cx - 7.68, cy + 9.31, cx - 3.88, cy + 11.35], DULL, cap=2.0)
        )
    else:
        w_("-\u221e", [cx - 8.58, cy + 9.82, cx - 4.04, cy + 11.39], DULL, cap=2.0, note="minus and the sign for endless")
    if box:
        bar(cx - 4.04, cy + 9.72, cx, cy + 11.4), w_(
            "-\u221e",
            [cx - 3.69, cy + 9.93, cx - 0.25, cy + 11.15],
            DARKINK,
            cap=1.55,
            note="bare panel shows through the grey field",
        )
    w_("max", [cx + 3.3, cy + 9.8, cx + 7.69, cy + 11.36], DULL, cap=2.0, note="small letters only: their height is 1.56")


for n in (1, 2, 3, 4):
    tw(f"w_gain{n}"), tw(f"w_mid{n}"), tw(f"w_low{n}")
    b = WORDS[f"w_high{n}"]["box"]
    w_(
        "HIGH",
        [b[0], 72.08, b[2], 75.05] if n == 3 else b,
        note="stands 1 mm lower than on the other channels, below the screw" if n == 3 else None,
    )
    ring(f"k_gain{n}"), ends(f"k_gain{n}", "inf")
    for k in ("high", "mid", "low"):
        ring(f"k_{k}{n}"), ends(f"k_{k}{n}", "min", True)
for k, low in (
    ("k_mic1", "inf"),
    ("k_mic2", "inf"),
    ("k_cuevol", "inf"),
    ("k_booth", "inf"),
    ("k_reson", "inf"),
    ("k_mhigh", "min"),
    ("k_mlow", "min"),
):
    ring(k, top="triangle" if k in ("k_reson", "k_mhigh", "k_mlow") else "dot"), ends(k, low)
ring("k_cueeq"), ring("k_cuemix")
ring("k_master", 10.66, 0.98, "dot"), w_("-\u221e", WORDS["w_ma_inf"]["box"], DULL, cap=2.0), w_(
    "max", [254.55, 29.65, 258.95, 31.23], DULL, cap=2.0
)
for k in ("e_select", "e_time"):
    cx, cy = float(T[k].x), float(T[k].y)
    P.print(
        "printed_dots",
        NUM2([cx - 11.2, cy - 11.2, cx + 11.2, cy + 11.2]),
        "TPS_TOP",
        centre=NUM2([cx, cy]),
        r_mm=10.75,
        angles_deg=[22.5 * a for a in range(16)],
        dot_mm=0.86,
        color=DULL,
        points=[
            NUM2([cx + 10.75 * math.sin(math.radians(22.5 * a)), cy - 10.75 * math.cos(math.radians(22.5 * a))])
            for a in range(16)
        ],
    )
# meter scales
for n in (1, 2, 3, 4):
    for v in ("PEAK", "+8", "+4", "+2", "0", "-2", "-4", "-8", "-12", "-16", "-24", "-32"):
        tw(f"w_sc{n}_{v}", color=DULL)
for v in ("PEAK", "+10", "+8", "+4", "+2", "0", "-2", "-4", "-8", "-12", "-16", "-24"):
    tw(f"w_scM_{v}", color=DULL)
# SOUND FILTER: field of small squares, words, two arcs
PITCH, SQ = 1.792, 0.63
for n, cx in enumerate(COL, 1):
    q, cy = T[f"k_filter{n}"], 186.12
    lamp, holes = T[f"led_f{n}"], []
    boxes = [WORDS[f"w_{k}{n}"]["box"] for k in ("filter", "lpf", "hpf")]
    pts = []
    for i in range(-11, 13):
        for j in range(92, 115):
            x, y = cx - 0.889 + i * PITCH, 0.4975 + j * PITCH
            if (
                math.hypot(x - cx, y - cy) < 13.6
                or math.hypot(x - float(lamp.x), y - float(lamp.y)) < 2.6
                or (n == 3 and math.hypot(x - 160.99, y - 202.67) < 3.0)
            ):
                continue
            if any(b[0] - 0.75 < x < b[2] + 0.75 and b[1] - 0.75 < y < b[3] + 0.75 for b in boxes):
                continue
            pts.append([x, y])
    dots_(
        pts,
        SQ,
        shape="square",
        pitch_mm=PITCH,
        name=f"field of small squares round the SOUND FILTER of channel {n}",
        note="24 columns, 23 rows; left out round the arcs, the lamp, the words" + (" and the screw" if n == 3 else ""),
    )
    tw(f"w_filter{n}", color=SKY, font=HEAVY), tw(f"w_lpf{n}", color=SKY), tw(f"w_hpf{n}", color=SKY)
    for lo, hi in ((-127.5, -6.0), (6.0, 128.0)):
        bow(
            [cx, cy],
            [
                [round(a, 1), 11.64 if abs(a) > 45 else 11.8 - 0.0036 * abs(a), round(12.845 - 0.0087 * abs(a), 3)]
                for a in steps(lo, hi)
            ],
            SKY,
            "arc that grows toward the rear",
            note="inner radius 11.64 to 11.8; 0.12 wide at its lower end, 1.0 at its upper end",
        )
    # circle with the channel number under the CUE key
    P.print(
        "printed_arc",
        NUM2([cx - 3.63, 224.35, cx + 3.63, 231.6]),
        "TPS_TOP",
        centre=NUM2([cx, 227.97]),
        r_outer=3.63,
        arcs=[dict(a0=0, a1=360, w0=0.26, w1=0.26)],
        color=DULL,
    )
    line([[cx, 222.45], [cx, 224.45]], 0.26), tw(f"w_num{n}", color=DULL, font=HEAVY)
    # fader scale
    for k in range(11):
        line(
            [[cx - 14.19, 242.9 + 5.83 * k], [cx + 14.19, 242.9 + 5.83 * k]],
            1.06 if k in (0, 10) else 0.46,
            note="runs across the slot, which is cut through it",
        )
    # crossfader assign
    d = cx - COL[0]
    tw(f"w_ass_a{n}", color=DULL), tw(f"w_ass_t{n}", color=DULL), tw(f"w_ass_b{n}", color=DULL)
    line([[68.04 + d, 318.32], [68.04 + d, 319.6], [70.2 + d, 319.6]], 0.2), line(
        [[72.48 + d, 318.32], [72.48 + d, 319.3]], 0.2
    ), line([[76.94 + d, 318.34], [76.94 + d, 319.6], [74.8 + d, 319.6]], 0.2)
    dots_([[70.47 + d, 319.6], [72.48 + d, 319.6], [74.54 + d, 319.6]], 0.6, shape="square", note="three places of the switch")
P.print(
    "printed_arc",
    [244.42, 224.35, 251.7, 231.6],
    "TPS_TOP",
    centre=[248.05, 227.97],
    r_outer=3.63,
    arcs=[dict(a0=0, a1=360, w0=0.26, w1=0.26)],
    color=DULL,
)
line([[248.05, 222.45], [248.05, 224.45]], 0.26), tw("w_numM", color=DULL, font=HEAVY)
# microphone and headphone column
tw("w_src"), tw("w_src_aux", color=DULL), tw("w_src_mic", color=DULL)
tw("w_mic1aux"), tw("w_peak1"), tw("w_mic2"), tw("w_peak2"), tw("w_mhigh"), tw("w_mlow"), tw("w_eq", color=DULL, cap=2.35)
tw("w_tlk"), tw("w_tlk_on", color=DULL), tw("w_tlk_off", color=DULL), tw("w_micon"), tw("w_split"), tw(
    "w_split_on", color=DULL
), tw("w_split_off", color=DULL)
for y, xl, xr in ((73.34, 24.22, 32.27), (191.71, 22.42, 33.93), (228.92, 23.44, 32.88)):  # brackets of SRC, TLKOVR, SPLIT
    l, r_ = (19.6, 36.92) if y < 100 else (19.5, 36.83)
    line([[xl, y], [l, y], [l, y + 3.8]], 0.17), line([[xr, y], [r_, y], [r_, y + 3.8]], 0.17), dots_(
        [[l, y + 4.0], [r_, y + 4.0]], 0.5, shape="square"
    )
line([[15.62, 151.0], [13.25, 154.4], [13.25, 161.2]], 0.16), line([[13.25, 167.23], [13.25, 174.0], [15.62, 177.45]], 0.16)
w_("CUE EQ", [23.69, 245.74, 32.16, 248.34], cap=2.43), tw("w_ce_low", color=DULL), tw("w_ce_high", color=DULL), tw(
    "w_cuemix"
), tw("w_cm_cue", color=DULL), tw("w_cm_mst", color=DULL), tw("w_cuevol")
sign("headphones", "phones")
# innoFADER sign: another maker's logo
P.brand(
    [50.6, 343.1, 69.75, 354.45],
    "TPS_TOP",
    "sign of the crossfader maker in three lines with a small hexagon at its left: leave blank. White, the first word and the pointer in the hexagon light blue",
)
# crossfader
for x, wide, y in ((117.28, 1.17, 337.3), (128.1, 0.72, 340.17), (149.75, 0.72, 340.17), (160.54, 1.17, 337.3)):
    line([[x, y], [x, 346.44]], wide), line([[x, 352.0], [x, 361.12 if wide > 1 else 358.32]], wide)
tw("w_xf_a", color=DULL), tw("w_xf_b", color=DULL), sign("triangle that points left", "trixl"), sign(
    "triangle that points right", "trixr"
)
# master and booth
tw("w_master"), tw("w_mono", color=DULL), tw("w_stereo", color=DULL), tw("w_blevel"), tw("w_reson")
# keys, curves
tw("w_autotap"), tw("w_tap"), tw("w_utility", color=DULL)
P.print("printed_frame", [282.67, 147.78, 290.35, 150.91], "TPS_TOP", line_mm=0.18, corner_r=0.0, color=DULL), line(
    [[286.51, 150.91], [286.51, 155.02]], 0.2
), line([[283.35, 155.02], [289.72, 155.02]], 0.18)
tw("w_linef"), tw("w_xf")
sign("curve: rises at once", "cv1"), sign("curve: rises late", "cv2"), sign("crossfader curve: sharp", "cv3"), sign(
    "crossfader curve: soft", "cv4"
)
# effect section
tw("w_fxselect"), w_("PUSH 2 SELECT", [281.5, 208.38, 293.04, 209.94]), sign("small bent arrow", "push", INK)
tw("w_fxrout")
for k in ("ch1", "ch2", "ch3", "ch4", "mic1", "mic2", "cfa", "cfb"):
    tw("w_r_" + k, color=DULL)
w_("MST", [297.7, 261.55, 301.7, 263.35], DULL)
cx, cy = float(T["k_routing"].x), float(T["k_routing"].y)
P.print(
    "printed_ticks",
    NUM2([cx - 11.8, cy - 11.8, cx + 11.8, cy + 5.95]),
    "TPS_TOP",
    centre=NUM2([cx, cy]),
    r0=9.42,
    r1=11.79,
    marks=[[a, 0.2] for a in range(-120, 121, 30)],
    color=DULL,
)
w_("TIME", [283.16, 270.23, 289.13, 272.66]), w_("BPM ADJ", [280.75, 274.3, 289.15, 276.08], DULL), sign(
    "round arrow: turn", "bpmsign"
)
P.print("printed_frame", [280.0, 273.29, 293.07, 277.09], "TPS_TOP", line_mm=0.27, corner_r=0.0, color=DULL)
tw("w_leveldepth"), tw("w_dry", color=DULL), tw("w_wet", color=DULL)
cx, cy = 286.5, 322.92
bow([cx, cy], [[round(a, 1), 11.16, 11.93] for a in steps(-150.0, 0.0)], name="arc of DRY: 0.77 wide")
bow(
    [cx, cy],
    [[round(a, 1), round(11.05 - 0.0023 * a, 3), round(12.77 - 0.003 * a, 3)] for a in steps(0.0, 150.0)],
    name="arc of WET: 1.7 wide, further out",
)
w_("BEATS", WORDS["w_beats"]["box"]), tw("w_fxfreq", cap=2.45), w_("LPF", [239.52, 329.61, 242.78, 331.38], DULL), w_(
    "HPF", [253.9, 329.61, 257.37, 331.38], DULL
)
for lo, hi in ((-124.0, -6.5), (6.5, 124.0)):
    bow(
        [248.02, 322.93],
        [
            [round(a, 1), round(6.82 if abs(a) < 64 else 6.82 - 0.0037 * (abs(a) - 64), 3), round(7.41 - 0.0047 * abs(a), 3)]
            for a in steps(lo, hi)
        ],
        name="arc that grows toward the rear",
        note="0.24 wide at its lower end, 0.56 at its upper end",
    )
tw("w_fxon")
w_("EQ PRESET", [241.21, 351.87, 254.08, 354.51], cap=2.4), tw("w_classic", color=DULL)
bar(230.95, 358.02, 241.6, 361.05), w_(
    "KILL -\u221e", [231.85, 358.63, 240.71, 360.43], DARKINK, note="bare panel shows through the grey field"
)
line([[240.65, 353.27], [239.37, 353.27], [239.37, 357.0]], 0.19), line(
    [[255.4, 353.27], [256.68, 353.27], [256.68, 357.0]], 0.19
), dots_([[239.37, 357.07], [256.68, 357.07]], 0.5, shape="square")
# signs of the keys, left clear in their black print and lit from below
KEYTOP = 2.02
for n, cx in enumerate(COL, 1):
    sign(
        "headphones",
        "hp_cue1",
        AMBER,
        level=KEYTOP,
        dx=float(T[f"key_cue{n}"].x) - 72.49,
        note="left clear in the black print of the key, lit from below",
    )
sign("headphones", "hp_mst", AMBER, level=KEYTOP, note="left clear in the black print of the key, lit from below"), sign(
    "headphones", "hp_fx", FXBLUE, level=KEYTOP, note="left clear in the black print of the key, lit from below"
)
sign(
    "microphone",
    "mic_on",
    RED,
    level=KEYTOP,
    note="left clear in the black print of the key, lit from below; the maker's current render shows headphones here",
)
sign("arrow to the rear", "arr_up", BEAT, level=1.42, note="left clear in the black print of the key, lit from below"), sign(
    "arrow to the front", "arr_dn", BEAT, level=1.42, note="left clear in the black print of the key, lit from below"
)
# printed behind the display window: it shows level with the panel
SILVER, ON_LENS = "#b4babc", -0.04
P.text(
    "FX / PARAM",
    [279.67, 14.4, 293.5, 16.81],
    "TPS_TOP",
    color=SILVER,
    font="bold condensed sans",
    level=ON_LENS,
    note="printed behind the clear plate",
)
line(
    [[278.4, 15.6], [268.6, 15.6], [267.75, 15.85], [267.25, 16.4], [267.1, 17.2], [267.1, 139.6]],
    0.44,
    "#6d7678",
    name="frame line, left",
    level=ON_LENS,
), line(
    [[294.2, 15.6], [304.4, 15.6], [305.2, 15.85], [305.7, 16.4], [305.83, 17.2], [305.83, 139.6]],
    0.44,
    "#6d7678",
    name="frame line, right",
    level=ON_LENS,
    note="both frame lines run on in front of the window as thinner lines on the panel",
)
P.brand([270.55, 44.7, 302.3, 49.75], "TPS_TOP", "maker's logo in a box with round ends, silver-grey: leave blank", level=ON_LENS)
# what the lit display shows in the straight photo: ECHO on the text display, the fields below it on the second one
TEXT_LCD, FIELD_LCD, PALE, GLOW, DARKBLUE = -5.98, -2.06, "#e4f8fc", "#f98570", "#3c4470"


def lit(kind, box, level=FIELD_LCD, color=PALE, **kw):
    kw.setdefault("note", "light of the display")
    P.print(kind, NUM2(box), "TPS_TOP", level=level, color=color, **kw)


lit(
    "printed_text",
    [271.46, 21.47, 285.42, 26.68],
    TEXT_LCD,
    text="ECHO",
    size_mm=5.21,
    text_size=7.28,
    font="5 x 7 dot letters, field to field 3.54",
    note="light of the text display, 4 of 8 fields of the upper line",
)
for text, x0, y0, x1, y1, a, b_y, c_, d_ in (
    ("FX CHANNEL", 275.5, 58.12, 296.46, 61.29, 278.98, 58.95, 293.05, 60.63),
    ("TIME / LENGTH", 275.46, 74.25, 296.46, 77.42, 278.06, 75.06, 293.86, 76.72),
    ("BPM CHANNEL / FX", 275.46, 94.42, 296.42, 97.58, 276.1, 95.16, 295.94, 96.86),
    ("BPM CUE", 275.42, 108.33, 296.38, 111.46, 281.2, 109.12, 290.88, 110.75),
):
    lit("printed_fill", [x0, y0, x1, y1], corner_r=0.55), lit(
        "printed_text",
        [a, b_y, c_, d_],
        FIELD_LCD + 0.02,
        DARKBLUE,
        text=text,
        size_mm=round(d_ - b_y, 2),
        text_size=round((d_ - b_y) / 0.716, 2),
        font="wide light sans",
        note="dark letters in the lit bar",
    )
lit("printed_frame", [291.75, 68.25, 296.5, 72.12], color=GLOW, line_mm=0.22, corner_r=0.8), sign(
    "letter m, two feet and two round tops: the microphone field", "lcd_m", PALE, level=FIELD_LCD, note="light of the display"
)
for x0, x1 in ((286.29, 289.33), (289.87, 292.9)):
    lit("printed_frame", [x0, 78.85, x1, 81.42], color=GLOW, line_mm=0.22, corner_r=0.5)
lit("printed_dots", [287.17, 79.5, 292.03, 80.8], points=[[287.82, 80.15], [291.38, 80.15]], dot_mm=1.3)
sign("1000 in seven-stroke figures, white", "dig1000", PALE, level=FIELD_LCD, note="light of the display: 1000 mSec"), sign(
    "129.9 in seven-stroke figures, red",
    "dig129",
    GLOW,
    level=FIELD_LCD,
    only=lambda q: q["area"] > 0.9,
    note="light of the display: 129.9 BPM",
), sign("- - . - in seven-stroke figures, red", "digdash", GLOW, level=FIELD_LCD, note="light of the display: no tempo found")
for text, b, col in (
    ("mSec", [291.79, 92.46, 296.42, 94.04], PALE),
    ("Auto", [292.79, 103.29, 296.42, 104.62], GLOW),
    ("BPM", [292.83, 104.95, 296.42, 106.29], GLOW),
    ("BPM", [292.79, 118.96, 296.38, 120.33], GLOW),
    ("MIDI", [292.33, 126.54, 296.38, 127.92], GLOW),
):
    lit(
        "printed_text",
        b,
        color=col,
        text=text,
        size_mm=round(b[3] - b[1], 2),
        text_size=round((b[3] - b[1]) / 0.716, 2),
        font="wide light sans",
    )
lit("printed_line", [275.42, 122.21, 296.38, 122.83], points=[[275.7, 122.52], [296.1, 122.52]], line_mm=0.62)
OFFSET = (-0.72, -0.6)  # the real display sits this far from the drawn one: 14 fields compared
shift_ = lambda k: [
    round(float(T[k].x0) + OFFSET[0], 2),
    round(float(T[k].y0) + OFFSET[1], 2),
    round(float(T[k].x1) + OFFSET[0], 2),
    round(float(T[k].y1) + OFFSET[1], 2),
]
P.extra["display_fields"] = dict(  # every field that the two displays can light, for the engine that draws them
    src="TOP+TPS_TOP",
    tol=0.4,
    unit="mm on the top face [x0, y0, x1, y1]; the drawing's places moved by -0.72, -0.6 onto the real display",
    lit_in_photos=[
        "ECHO",
        "FX CHANNEL",
        "m",
        "TIME / LENGTH",
        "beat fields 4 and 5",
        "1000",
        "mSec",
        "BPM CHANNEL / FX",
        "129.9",
        "Auto BPM",
        "BPM CUE",
        "- - . -",
        "BPM",
        "line",
        "MIDI",
    ],
    dark_in_photos=[
        dict(text=text, rect=shift_(k), size_mm=round(float(T[k].h), 2))
        for k, text in (
            ("d_t_beat", "Beat"),
            ("d_t_pct", "%"),
            ("d_t_khz", "kHz"),
            ("d_t_master", "MASTER"),
            ("d_t_mode", "CONTROL MODE:"),
            ("d_t_p3", "P3"),
        )
    ],
    cells=[
        dict(text=text, rect=shift_(f"d_ch{k}")) for k, text in enumerate(("1", "2", "3", "4", "A", "B", "M", "microphone"), 1)
    ],
    beat_fields=[shift_(f"d_beat{k}") for k in range(1, 7)],
    letters=dict(lines=2, columns=8, first=shift_("d_cell11"), pitch_x=3.54, pitch_y=6.1, dots="5 x 7"),
    figures=[
        dict(what=w, digits=[shift_(k) for k in ks])
        for w, ks in (
            ("time or length, white", ("d_dig11", "d_dig12", "d_dig13", "d_dig14")),
            ("tempo of the effect channel, red", ("d_one2", "d_dig21", "d_dig22", "d_dig23")),
            ("tempo of the cue channel, red", ("d_one3", "d_dig31", "d_dig32", "d_dig33")),
        )
    ],
)

# ---- 6. printing on the front wall, [x0, z0, x1, z1] in mm from the left edge of the plate and above the desk ---------------------
FRONT = dict(src="TH_FRONT", face="front")
P.print("printed_frame", [46.75, 33.35, 66.04, 57.47], line_mm=0.56, corner_r=0.0, color=INK, **FRONT)
w_("RMX", [48.21, 50.47, 64.5, 56.02], font="extra heavy sans, letters touch", **FRONT), w_(
    "95", [48.25, 35.23, 64.54, 49.52], font="very thin sans, strokes 0.75 wide", **FRONT
)
P.brand([122.56, 41.79, 200.9, 54.29], "TH_FRONT", "maker's logo in a box with round ends, white: leave blank", face="front")
w_("DIGITAL CLUB MIXER WITH INTERFACE", [123.06, 36.02, 200.35, 39.48], font="light condensed sans", **FRONT)
sign("headphones", "f_phones", INK, dx=0.72, dy=-1.08, **FRONT), sign("microphone", "f_mic", INK, dx=0.39, dy=-1.74, **FRONT)
w_("MIC 2 (TRS)", [281.14, 47.84, 295.1, 50.47], cap=2.39, **FRONT)

# ---- 7. printing on the rear wall, [x0, z0, x1, z1]; x runs as on the top, so it runs to the left as you look at the rear -----------
REAR = dict(src="TPS_REAR", face="rear")
for k in (
    "mst2",
    "rec",
    "usbif",
    "line4",
    "cd4",
    "ch4",
    "ph3",
    "cd3",
    "ch3",
    "ph2",
    "cd2",
    "ch2",
    "mst1",
    "booth",
    "line1",
    "cd1",
    "ch1",
):
    q = R[f"bar_{k}"]
    P.print("printed_fill", NUM2(q.rect), "REAR_D", face="rear", color=INK, corner_r=0.05)
for k in ("mst2", "rec", "ch4", "ch3", "ch2", "ch1", "ch1r", "usb", "usbmst", "mstbooth", "boothr"):
    q = R[f"line_{k}"]
    line([[float(q.x), float(q.y0)], [float(q.x), float(q.y1)]], 0.3, INK, src="REAR_D", face="rear")
CAPS = {"booth_l": 2.1, "t_booth": 2.45, "t_mst1": 2.45}  # words with brackets: height of a capital
for k, q in RW.items():
    if k in ("rmx", "n95", "t_hub2", "t_hub3"):
        continue
    small = k.startswith(("warn_", "fcc"))
    w_(
        q["text"],
        q["box"],
        DARKINK if q["pol"] < 0 else INK,
        cap=CAPS.get(k) or (1.72 if k.startswith("fcc") else None),
        font=(
            "condensed sans"
            if small
            else "heavy condensed sans" if k in ("smart1", "smart2") else "sans" if k in ("v5a", "v5b") else "bold condensed sans"
        ),
        **REAR,
    )
P.print("printed_frame", [19.83, 52.0, 45.33, 83.92], line_mm=0.75, corner_r=0.0, color=INK, **REAR)
w_("RMX", RW["rmx"]["box"], font="extra heavy sans, letters touch", **REAR), w_(
    "95", RW["n95"]["box"], font="very thin sans, strokes 0.75 wide", **REAR
)
P.print("printed_frame", [26.21, 25.5, 85.79, 39.08], line_mm=0.35, corner_r=0.0, color=INK, note="box of the FCC words", **REAR)
w_("PREMIERE", [114.12, 74.83, 150.62, 79.96], font="bold sans", label_part="1 of 2", **REAR), w_(
    "LINE", [99.62, 74.83, 113.12, 79.96], font="very thin sans", label_part="2 of 2", **REAR
)
P.brand(
    [197.67, 74.54, 255.92, 84.0], "TPS_REAR", "maker's logo in a box with round ends, white: leave blank", face="rear"
), P.brand([93.33, 76.79, 100.29, 82.79], "TPS_REAR", "round sign behind PREMIERE LINE, white: leave blank", face="rear")
for b, what in (
    ([78.54, 32.74, 84.17, 37.48], "FCC sign"),
    ([76.46, 12.96, 86.75, 20.38], "CE sign"),
    ([67.12, 12.96, 74.55, 20.44], "UKCA sign"),
    ([55.21, 13.0, 65.21, 20.42], "RCM sign"),
    ([45.83, 13.04, 53.33, 20.46], "EAC sign"),
    ([34.88, 11.58, 44.0, 21.92], "RoHS sign"),
    ([25.42, 10.71, 33.96, 22.83], "crossed bin with its bar"),
):
    P.brand(b, "TPS_REAR", f"approval sign: {what}, white", face="rear")
sign("lock with a dark K", "r_lock", INK, **REAR)
for x in (143.45, 100.12):  # earth sign under each GND post
    line([[x, 58.0], [x, 56.3]], 0.35, INK, **REAR)
    for z, wide in ((56.27, 5.08), (55.65, 3.08), (55.02, 1.12)):
        line([[x - wide / 2, z], [x + wide / 2, z]], 0.35, INK, **REAR)
ringed = lambda x, z, r_, wide, **kw: P.print(
    "printed_arc",
    NUM2([x - r_, z - r_, x + r_, z + r_]),
    centre=[x, z],
    r_outer=r_,
    arcs=[dict(a0=0, a1=360, w0=wide, w1=wide)],
    color=INK,
    **REAR,
    **kw,
)
ringed(202.31, 28.41, 3.89, 0.33, note="wiring sign of the XLR sockets: shell and three pins")
for x, z, pts in (
    (202.32, 30.47, [[202.32, 32.82], [202.32, 31.2]]),
    (200.26, 28.41, [[197.94, 28.41], [199.55, 28.41]]),
    (202.32, 26.38, [[202.32, 24.06], [202.32, 25.65]]),
):
    ringed(x, z, 0.83, 0.35), line(pts, 0.32, INK, **REAR)
line([[218.68, 10.31], [221.59, 10.31]], 0.32, INK, note="sign for direct current", **REAR)
for x0, x1 in ((220.82, 221.59), (219.74, 220.5), (218.68, 219.44)):
    line([[x0, 9.47], [x1, 9.47]], 0.32, INK, **REAR)
for n, z0, z1 in ((3, 12.67, 20.62), (2, 21.21, 29.12)):  # white fields round the ports of the hub, two corners cut
    P.print(
        "printed_icon",
        [209.75, z0, 228.31, z1],
        icon="white field round the port, its two corners at the low x cut by 1.03",
        outline=[[228.31, z0], [228.31, z1], [210.78, z1], [209.75, z1 - 1.03], [209.75, z0 + 1.03], [210.78, z0]],
        color=INK,
        note="the opening of the port is cut out of it",
        **REAR,
    )
    b = RW[f"t_hub{n}"]["box"]
    w_(
        f"CH{n}",
        b,
        DARKINK,
        rot_deg=90,
        reads="upward as you look at the rear",
        size_mm=round(b[2] - b[0], 2),
        text_size=round((b[2] - b[0]) / 0.716, 2),
        **REAR,
    )
