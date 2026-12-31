# ---- 5. printing -----------------------------------------------------------------------------------------------------------
# Three screens: white, grey, light blue. Boxes stand round the letters as they are in the manual's drawing (the maker's artwork); on the photographed unit
# the grey screen lies 0.15 left and 0.14 toward the rear, the light blue one 0.4 toward the rear of that artwork.
DIM, LINEGREY, FRAME, DARK, SKY = "#cfd1d2", "#b9bbbd", "#9da3a5", "#17171a", "#35b4da"
BOLD, SEMI, THIN = (
    "road-sign grotesque (Interstate kind), bold",
    "road-sign grotesque (Interstate kind), medium",
    "road-sign grotesque (Interstate kind), light",
)


def word(text, x0, y0, x1, y1, color=PRINT, font=BOLD, src="TOP_D", tol=0.12, **kw):
    P.text(text, [x0, y0, x1, y1], src, color=color, font=font, tol=tol, **kw)


def field(text, x0, y0, x1, y1):
    P.print(
        "printed_box",
        [x0, y0, x1, y1],
        "TOP_D",
        text=text,
        text_color=DARK,
        color=PRINT,
        size_mm=round((y1 - y0) * 0.62, 2),
        note="dark letters left open in a white field, square corners",
    )


def stroke(pts, wide, what, color=PRINT, src="TOP_D", face="top", **k):
    x, y = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [round(min(x) - wide / 2, 2), round(min(y) - wide / 2, 2), round(max(x) + wide / 2, 2), round(max(y) + wide / 2, 2)],
        src,
        face=face,
        points=[[round(a, 2), round(b, 2)] for a, b in pts],
        line_mm=wide,
        color=color,
        note=what,
        **k,
    )


def bend(cx, cy, q, a0, a1, n=5):
    return [
        [cx + q * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + q * math.sin(math.radians(a0 + (a1 - a0) * i / n))]
        for i in range(n + 1)
    ]


MIX = 84.03  # channel 2 lies 84.03 to the right of channel 1


# fields of small dots: they lie under words, arcs and lines; the dots stop at the openings of the knobs, keys and lamps
def raster(x0, y0, nx, ny, what):
    x1, y1 = round(x0 + 0.7 * (nx - 1), 2), round(y0 + 0.7 * (ny - 1), 2)
    P.print(
        "printed_pattern",
        [round(x0 - 0.14, 2), round(y0 - 0.14, 2), round(x1 + 0.14, 2), round(y1 + 0.14, 2)],
        "TOP_D",
        step_mm=0.70,
        dot_mm=0.28,
        dots_across=nx,
        dots_along=ny,
        first_dot=[x0, y0],
        last_dot=[x1, y1],
        color=DIM,
        tol=0.2,
        note=f"{what}: square raster of round light grey dots, 0.28 across, 0.70 from middle to middle; words, arcs and lines lie on it, openings cut it",
    )


raster(26.21, 22.21, 55, 11, "field behind MIC / AUX")
raster(66.18, 22.21, 55, 11, "field behind CH-1")
raster(150.10, 22.21, 55, 11, "field behind CH-2")
raster(108.85, 1.49, 53, 245, "column behind MASTER, the meters and BOOTH")
raster(65.46, 174.28, 177, 49, "effect strip, from frame line to frame line")
raster(31.02, 151.43, 42, 7, "field behind CUE SECTION")

# heads
HEAD = "road-sign grotesque (Interstate kind), black"
word("MIC / AUX", 32.69, 23.43, 57.44, 27.93, font=HEAD, note="the letters are 3.7 high, the stroke between the words 4.5")
word("CH-1", 78.56, 23.43, 91.56, 27.93, font=HEAD)
word("CH-2", 161.56, 23.43, 176.44, 27.93, font=HEAD)
word("MASTER", 119.94, 22.05, 134.19, 24.55, font=HEAD)
word("CUE SECTION", 33.69, 152.18, 57.06, 154.81, font=HEAD)

# input levers: words, letters in a ring, brackets
for text, x0, y0, x1, y1 in (
    ("MIC", 30.06, 32.05, 34.31, 33.93),
    ("AUX", 42.69, 32.05, 47.56, 33.93),
    ("iPAD", 55.19, 32.05, 60.81, 33.93),
    ("PHONO", 67.94, 31.99, 76.69, 33.93),
    ("CD", 83.56, 32.05, 86.81, 33.93),
    ("iPAD", 95.19, 32.05, 100.81, 33.93),
    ("PHONO", 151.81, 31.99, 160.69, 33.93),
    ("CD", 167.44, 32.05, 170.69, 33.93),
    ("iPAD", 179.19, 32.05, 184.81, 33.93),
):
    word(text, x0, y0, x1, y1, color=DIM, font=SEMI)
for letter, x in (("S", 62.56), ("L", 102.56), ("R", 186.44)):
    P.print(
        "printed_arc",
        [round(x - 1.25, 2), 31.73, round(x + 1.25, 2), 34.23],
        "TOP_D",
        centre=[x, 32.98],
        r_outer=1.25,
        w_centre=0.28,
        w_ends=0.28,
        arcs=[dict(a0=0, a1=360)],
        color=DIM,
        note="ring round the letter",
    )
    word(
        letter,
        round(x - 0.55, 2),
        32.33,
        round(x + 0.55, 2),
        33.63,
        color=DIM,
        font=SEMI,
        tol=0.2,
        note="small letter in the ring",
    )
for a, b, foot_a, foot_b in ((32.14, 58.15, 34.73, 55.01), (72.08, 98.10, 74.71, 94.99), (156.04, 182.05, 158.58, 179.00)):
    stroke(
        [[a, 35.3]] + bend(a + 1.0, 37.52, 1.0, 180, 90) + [[foot_a, 38.52]],
        0.45,
        "bracket that leads from the left word to the lever",
        LINEGREY,
    )
    stroke(
        [[b, 35.3]] + bend(b - 1.0, 37.52, 1.0, 0, 90) + [[foot_b, 38.52]],
        0.45,
        "bracket that leads from the right word to the lever",
        LINEGREY,
    )

# words over and under the knobs
word("SG/PK", 32.06, 47.93, 38.19, 49.8)
word("MIC / AUX", 39.06, 51.05, 53.06, 53.68)
word("GAIN", 81.69, 51.3, 88.56, 53.43)
word("GAIN", 165.69, 51.3, 172.44, 53.43)
for x0, x1, m0, m1 in ((41.94, 48.56, 42.31, 48.06), (81.81, 88.56, 82.69, 87.69), (165.81, 172.56, 166.69, 171.56)):
    word("HIGH", x0, 80.31, x1, 82.43)
    word("LOW" if x0 < 50 else "MID", m0, 109.31, m1, 111.31)
word("LOW", 82.31, 138.31, 88.06, 140.31)
word("LOW", 166.19, 138.31, 171.94, 140.31)
word("CUE MIX", 39.31, 158.06, 50.81, 160.18)
word("CUE LEVEL", 37.44, 187.56, 52.94, 189.56)
word("BOOTH", 122.31, 147.56, 131.81, 149.68)
INF = "-∞"
for text, x0, y0, x1, y1 in (
    (INF, 35.19, 72.43, 39.44, 74.06),
    ("max", 50.94, 72.43, 56.19, 74.06),
    (INF, 75.19, 73.93, 79.44, 75.56),
    ("max", 90.06, 73.93, 95.31, 75.56),
    (INF, 159.06, 73.93, 163.31, 75.56),
    ("max", 173.94, 73.93, 179.19, 75.56),
    ("min", 34.94, 101.43, 39.44, 102.93),
    ("max", 50.94, 101.43, 56.19, 102.93),
    ("min", 34.94, 130.31, 39.44, 131.93),
    ("max", 50.94, 130.31, 56.19, 131.93),
    ("cue", 34.94, 180.56, 39.44, 182.18),
    ("mst", 50.31, 180.31, 55.06, 182.31),
    (INF, 35.06, 210.18, 39.44, 211.81),
    ("max", 50.31, 210.06, 55.56, 211.68),
    (INF, 115.31, 49.43, 121.19, 51.55),
    ("MAX", 132.56, 49.55, 138.56, 51.55),
    (INF, 117.06, 170.31, 121.44, 171.93),
    ("max", 131.81, 170.31, 137.19, 171.93),
):
    word(text, x0, y0, x1, y1)
for n in (0, 1):
    for row in (0.0, 28.95, 57.95):
        a, b = round(MIX * n, 2), row
        word("min", round(74.94 + a, 2), round(102.86 + b, 2), round(79.44 + a, 2), round(104.5 + b, 2))
        word("max", round(90.06 + a, 2), round(102.86 + b, 2), round(95.31 + a, 2), round(104.5 + b, 2))
        field(INF, round(80.06 + a, 2), round(102.43 + b, 2), round(85.06 + a, 2), round(104.43 + b, 2))
for text, y0, y1 in (("EQ", 107.56, 110.93),):
    P.print(
        "printed_text",
        [
            round(59.62 - (y1 - y0) / 2, 2),
            round((y0 + y1) / 2 - 1.06, 2),
            round(59.62 + (y1 - y0) / 2, 2),
            round((y0 + y1) / 2 + 1.06, 2),
        ],
        "TOP_D",
        text=text,
        size_mm=2.12,
        text_size=2.96,
        rot_deg=90,
        color=PRINT,
        font=BOLD,
        note="turned a quarter clockwise, reads downward; the box is given as if the word lay flat, turned about its middle",
    )
word("EQ/", 97.44, 119.56, 102.06, 122.0)
field("KILL", 96.44, 122.18, 102.94, 124.68)
word("EQ/", 152.19, 119.56, 156.81, 122.0)
field("KILL", 151.19, 122.18, 157.56, 124.68)
word("EQ CURVE", 37.94, 137.18, 52.19, 139.43)
field("KILL", 31.06, 143.56, 37.69, 145.93)
word("CLASSIC", 52.19, 143.68, 63.81, 145.93)


# scales round the knobs
def ring(x, y):
    P.print(
        "printed_dots",
        [round(x - 9.97, 2), round(y - 9.97, 2), round(x + 9.97, 2), round(y + 9.97, 2)],
        "TOP_D",
        centre=[x, y],
        r_mm=9.48,
        dot_mm=0.98,
        angles_deg=SEVEN,
        color=PRINT,
        note="seven dots, 50 degrees apart",
    )


for x, y in (
    (45.07, 64.14),
    (45.05, 93.12),
    (45.03, 122.11),
    (45.0, 170.9),
    (44.96, 200.37),
    (85.04, 64.19),
    (85.04, 93.16),
    (85.03, 122.15),
    (85.01, 151.14),
    (169.06, 64.23),
    (169.06, 93.22),
    (169.07, 122.21),
    (169.07, 151.2),
    (127.04, 160.67),
):
    ring(x, y)
for x, y, ro, wide, col in (
    (127.03, 38.71, 11.69, 0.39, PRINT),
    (85.07, 191.38, 11.69, 0.41, SKY),
    (169.0, 191.38, 11.69, 0.41, SKY),
):
    P.print(
        "printed_arc",
        [round(x - ro, 2), round(y - ro, 2), round(x + ro, 2), round(y + ro, 2)],
        "TOP_D",
        centre=[x, y],
        r_outer=ro,
        w_centre=wide,
        w_ends=wide,
        arcs=[dict(a0=-150, a1=150)],
        r=round(ro - wide / 2, 2),
        line_mm=wide,
        from_deg=120,
        to_deg=420,
        color=col,
        note="from_deg and to_deg are the same arc counted from the right, clockwise",
    )
    if col == SKY:
        P.print(
            "printed_dots",
            [round(x - 0.55, 2), round(y - 12.04, 2), round(x + 0.55, 2), round(y - 10.94, 2)],
            "TOP_D",
            centre=[x, y],
            r_mm=11.49,
            dot_mm=1.1,
            angles_deg=[0],
            color=SKY,
            note="dot on the arc over the middle",
        )


# brackets that tie the equaliser knobs together
def tie(x, y0, y1, foot, gap, what):
    s = 1 if foot < x else -1  # the feet point to the knobs
    stroke(
        [[foot, y0]] + bend(x - s * 0.6, y0 + 0.6, 0.6, -90, 0 if s > 0 else -180) + [[x, gap[0]]],
        0.43,
        f"bracket of the equaliser, {what}, rear half",
    )
    stroke(
        [[x, gap[1]]] + bend(x - s * 0.6, y1 - 0.6, 0.6, 0 if s > 0 else 180, 90) + [[foot, y1]],
        0.43,
        f"bracket of the equaliser, {what}, front half",
    )


tie(59.71, 94.82, 123.77, 57.05, (106.66, 111.96), "microphone")
tie(99.66, 94.82, 152.78, 97.0, (118.92, 125.2), "channel 1")
tie(154.42, 94.82, 152.78, 157.06, (118.92, 125.2), "channel 2")

# meters: figures between the windows, the same on both sides of the master meter
for dx in (0.0, 11.5):
    word("PEAK", round(118.69 + dx, 2), 70.31, round(123.69 + dx, 2), 72.06)
    for text, x0, y0, x1, y1 in (
        ("10", 120.44, 76.43, 122.19, 77.93),
        ("4", 120.81, 82.56, 121.81, 83.93),
        ("1", 121.06, 88.43, 121.69, 89.93),
        ("0", 120.69, 94.31, 121.94, 95.93),
        ("-1", 120.2, 100.43, 121.69, 101.93),
        ("-3", 119.95, 106.43, 121.94, 107.93),
        ("-5", 119.95, 112.43, 121.81, 113.93),
        ("-10", 119.3, 118.43, 122.19, 119.93),
        ("-24", 119.3, 124.43, 122.19, 125.93),
        ("-30", 119.4, 130.43, 122.19, 131.93),
        ("-36", 119.4, 136.43, 122.19, 137.93),
    ):
        word(text, round(x0 + dx, 2), y0, round(x1 + dx, 2), y1)
for text, x0, x1 in (("CH1", 113.81, 117.31), ("MST", 124.94, 128.94), ("CH2", 136.44, 140.69)):
    word(text, x0, 144.18, x1, 145.81)

# effect strip
for x0, x1, m0, m1, p0, p1 in ((76.31, 96.81, 77.44, 79.19, 90.94, 92.69), (160.19, 180.69, 161.31, 163.19, 174.81, 176.56)):
    word("INSTANT FX", x0, 175.06, x1, 177.68, color=SKY)
    stroke([[m0, 203.18], [m1, 203.18]], 0.55, "minus under the left end of the arc", SKY)
    m = round((p0 + p1) / 2, 2)
    P.print(
        "printed_lines",
        [p0, 202.18, p1, 204.06],
        "TOP_D",
        points=[[p0, 203.12, p1, 203.12], [m, 202.18, m, 204.06]],
        line_mm=0.55,
        color=SKY,
        note="plus under the right end of the arc",
    )
KEYWORDS = [
    ("WHITE", "effects.white_noise", 109.31, 178.81, 120.31, 181.31),
    ("NOISE", "effects.white_noise", 109.56, 182.31, 120.06, 184.93),
    ("FILTER", "effects.filter", 133.44, 180.56, 145.06, 183.18),
    ("BIT", "effects.bit_crush", 112.06, 197.93, 117.44, 200.31),
    ("CRUSH", "effects.bit_crush", 108.81, 201.31, 120.81, 203.93),
    ("GATE", "effects.gate", 134.94, 199.68, 143.68, 202.06),
    ("CUE", "channel_1.cue", 81.31, 213.18, 88.81, 216.18),
    ("CUE", "channel_2.cue", 165.18, 213.06, 172.68, 216.18),
]
for text, key_id, x0, y0, x1, y1 in KEYWORDS:
    word(
        text,
        x0,
        y0,
        x1,
        y1,
        color=AMBER if text == "CUE" else LIT_BLUE if text == "FILTER" else "#c9ccd0",
        on=key_id,
        level=2.11,
        note="left clear in the black print of the key, "
        + ("lit from below" if text in ("CUE", "FILTER") else "pale grey while the key is not lit"),
    )

# faders
word("CH FADER", 25.06, 216.06, 38.94, 218.18, color=DIM, font=SEMI, note="CH is bold, FADER medium")
word("CURVE", 27.81, 219.06, 35.94, 221.18, color=DIM, font=THIN)
word("XFADER", 52.81, 216.06, 63.69, 218.18, color=DIM, font=SEMI, note="X is bold, FADER medium")
word("CURVE", 53.94, 219.06, 62.31, 221.18, color=DIM, font=THIN)
P.print(
    "printed_dots",
    [29.06, 231.74, 61.19, 232.62],
    "TOP_D",
    points=[[29.5, 232.18], [34.5, 232.18], [55.55, 232.18], [60.75, 232.18]],
    dot_mm=0.88,
    color=PRINT,
    note="end dots of the two trimmers, above their signs",
)
stroke([[27.2, 234.3], [27.85, 233.28], [29.8, 233.28]], 0.38, "sign: the fader opens at once")
stroke([[33.8, 234.35], [35.75, 234.35], [36.4, 233.3]], 0.38, "sign: the fader opens late")
P.print(
    "printed_lines",
    [53.96, 232.96, 57.24, 234.6],
    "TOP_D",
    points=[[54.15, 233.15, 57.05, 233.15], [55.0, 233.15, 54.2, 234.4], [56.2, 233.15, 57.0, 234.4]],
    line_mm=0.38,
    color=PRINT,
    note="sign: both channels fade slowly",
)
P.print(
    "printed_lines",
    [59.16, 232.96, 62.24, 234.65],
    "TOP_D",
    points=[[59.35, 233.15, 62.05, 233.15], [60.25, 234.45, 61.15, 233.15], [60.25, 233.15, 61.15, 234.45]],
    line_mm=0.38,
    color=PRINT,
    note="sign: both channels cut hard",
)
stroke(
    [[65.06, 22.04], [65.06, 281.41]] + bend(67.26, 281.41, 2.2, 180, 90)[1:] + [[83.36, 283.61]],
    0.65,
    "frame of both channels, left side and its lower left corner; it is also the line 0 of the fader scale",
    FRAME,
)
stroke(
    [[188.98, 22.04], [188.98, 281.41]] + bend(186.78, 281.41, 2.2, 0, 90)[1:] + [[170.66, 283.61]],
    0.67,
    "frame of both channels, right side and its lower right corner",
    FRAME,
)
for a, b in ((86.70, 99.16), (154.88, 167.36)):
    stroke([[a, 283.61], [b, 283.61]], 0.69, "frame, piece inside the fader: the line 0 of the scale", FRAME)
SCALE_Y = [239.65, 244.02, 248.45, 252.83, 257.21, 261.55, 266.02, 270.40, 274.79, 279.18]
for i, y in enumerate(SCALE_Y):
    for a, b in ((70.94, 83.36), (86.70, 99.16), (154.88, 167.36), (170.66, 183.08)):
        stroke([[a, y], [b, y]], 0.48 if not i else 0.37, f"fader scale, figure {10 - i}")
for i, (y0, y1) in enumerate(
    (
        (238.56, 240.68),
        (242.93, 245.06),
        (247.31, 249.43),
        (251.68, 253.81),
        (256.18, 258.43),
        (260.56, 262.68),
        (264.93, 266.93),
        (269.31, 271.43),
        (273.81, 275.93),
        (278.18, 280.18),
        (282.56, 284.68),
    )
):
    wide = [2.3, 1.5, 1.6, 1.13, 1.6, 1.5, 1.45, 1.25, 1.25, 0.63, 1.7][i]
    for m in (103.07, 151.07):
        word(str(10 - i), round(m - wide / 2, 2), y0, round(m + wide / 2, 2), y1)
word("OFF", 114.81, 215.68, 119.94, 217.81)
word("ON", 134.06, 215.68, 137.94, 217.81)
word("XFADER", 115.44, 223.06, 126.31, 225.06, color=DIM, font=SEMI, note="X is bold, FADER medium")
word("REVERSE", 127.31, 223.0, 138.69, 225.12, color=DIM, font=THIN)
stroke([[119.22, 218.6]] + bend(119.82, 221.0, 0.6, 180, 90) + [[121.6, 221.6]], 0.42, "bracket that leads from OFF to the words")
stroke([[134.86, 218.6]] + bend(134.26, 221.0, 0.6, 0, 90) + [[132.4, 221.6]], 0.42, "bracket that leads from ON to the words")

# crossfader: on its own plate
for i, x in enumerate((105.57, 116.28, 127.0, 137.77, 148.51)):
    a, b = (314.86, 336.80) if i in (1, 3) else (312.06, 339.64)
    stroke([[x, a], [x, 323.04]], 0.45, "crossfader scale, behind the slot")
    stroke([[x, 328.58], [x, b]], 0.45, "crossfader scale, in front of the slot")
LINE = "road-sign grotesque (Interstate kind), medium, round ends"
word("A", 61.1, 326.06, 63.81, 329.56, font=LINE)
word("B", 190.56, 326.06, 193.1, 329.56, font=LINE)
stroke([[60.45, 326.6], [59.3, 327.82], [60.45, 329.05]], 0.35, "arrow head that points to the left, open at the back")
stroke([[193.45, 326.55], [194.68, 327.82], [193.45, 329.1]], 0.35, "arrow head that points to the right, open at the back")

# marks at the edges: a word or sign and a tick to the edge, for the sockets below
EDGE = "tick to the edge of the plate, over "
word("POWER", 215.06, 3.43, 224.81, 5.43, color=DIM, font=SEMI)
stroke([[219.98, 0.0], [219.98, 2.74]], 0.40, EDGE + "the power switch", DIM)
word("MIC", 185.81, 344.56, 190.31, 346.56, color=DIM, font=SEMI)
stroke([[187.99, 347.78], [187.99, 352.8]], 0.38, EDGE + "the microphone socket", DIM)
word("AUX", 215.44, 344.68, 220.31, 346.56, color=DIM, font=SEMI)
stroke([[217.97, 347.76], [217.97, 352.8]], 0.38, EDGE + "the AUX socket", DIM)
stroke([[48.1, 347.84], [48.1, 352.8]], 0.38, EDGE + "the headphones sockets", DIM)


def phones(cx, top, wide, high, face="top", up=1, src="TOP_D", color=None):
    "headphones sign: a bow open to the player, an ear pad at each end"
    q = wide / 2 - 0.45
    at_ = lambda x, v: [round(cx + x, 2), round(top + up * v, 2)]
    bow_ = (
        [at_(-q, high - 0.9)]
        + [at_(-q * math.cos(math.radians(a)), 0.25 + q * 0.95 * (1 - math.sin(math.radians(a)))) for a in range(0, 181, 20)]
        + [at_(q, high - 0.9)]
    )
    P.print(
        "printed_path",
        sorted_box([p for p in bow_], 0.2),
        src,
        face=face,
        points=bow_,
        line_mm=0.38,
        color=color or DIM,
        note="headphones sign: the bow",
    )
    for s in (-1, 1):
        a, b = at_(s * q - 0.42, high - 1.75), at_(s * q + 0.42, high)
        P.print(
            "printed_fill",
            sorted_box([a, b], 0.0),
            src,
            face=face,
            color=color or DIM,
            corner_r=0.35,
            note="headphones sign: ear pad",
        )


def sorted_box(pts, m):
    x, y = [p[0] for p in pts], [p[1] for p in pts]
    return [round(min(x) - m, 2), round(min(y) - m, 2), round(max(x) + m, 2), round(max(y) + m, 2)]


phones(48.06, 343.31, 4.25, 4.45)

# maker's and partner's marks: left blank
P.brand(
    [198.31, 22.05, 245.06, 28.3],
    "TOP_D",
    "maker's sign and name, white; on the first printing the model name with 22i in light blue stands here",
)
P.brand(
    [112.19, 258.43, 141.81, 264.93],
    "TOP_D",
    "model name between the faders: RMX- white (x 112.2 to 129.6), 22i light blue (x 130.2 to 141.8); on the first printing the maker's old sign in a box stands here",
)
P.brand(
    [217.31, 323.43, 231.56, 329.06], "TOP_D", "crossfader maker's sign and name (partner logo): white with one light blue word"
)
word("compatible", 217.19, 329.81, 231.31, 332.06, note="p reaches below the line; the letters without it end at y 331.6")

# ---- front wall, [x0, z0, x1, z1]
SILVER = "#c9ccce"


def wword(text, x0, z0, x1, z1, face="front", src="FRONT_D", color=SILVER, font=SEMI, tol=0.15, **kw):
    P.text(text, [round(x0, 2), round(z0, 2), round(x1, 2), round(z1, 2)], src, face=face, color=color, font=font, tol=tol, **kw)


phones(48.12, 57.12, 4.25, 4.5, face="front", up=-1, src="FRONT_D", color=SILVER)
wword("MIC", 185.75, 56.38, 190.25, 58.38)
wword("AUX", 215.62, 47.62, 220.62, 49.62)
stroke([[57.1, 40.54], [60.6, 40.54]], 0.48, "short line between the two headphones sockets", SILVER, "FRONT_D", "front")
P.brand([104.88, 43.5, 147.5, 49.25], "FRONT_D", "maker's sign and name, silver", face="front")
P.brand([121.12, 36.38, 147.5, 42.12], "FRONT_D", "model name: RMX- silver, 22i light blue (from x 137.4)", face="front")

# ---- rear wall, [x0, z0, x1, z1], x as on the top: seen from behind it runs from right to left
WHITE = "#e6e7e8"


def rword(text, cx, cz, w_, h_, src="REAR_D", font=SEMI, color=WHITE, tol=0.15, **kw):
    wword(text, cx - w_ / 2, cz - h_ / 2, cx + w_ / 2, cz + h_ / 2, "rear", src, color, font, tol, **kw)


def rframe(x0, z0, x1, z1, wide, q, what):
    P.print(
        "printed_frame",
        [x0, z0, x1, z1],
        "REAR_D",
        face="rear",
        line_mm=wide,
        corner_r=q,
        r=q,
        color=WHITE,
        note=what + "; the box counts to the middle of the line",
    )


rframe(192.39, 37.62, 208.59, 67.52, 0.55, 1.2, "frame of MASTER-2")
rframe(35.16, 37.62, 148.11, 67.52, 0.56, 1.2, "frame of both channels")
stroke([[92.66, 37.62], [92.66, 67.52]], 0.56, "line between CH-1 and CH-2", WHITE, "REAR_D", "rear")
rframe(110.33, 13.23, 137.31, 34.18, 0.5, 1.2, "frame of BOOTH")
rframe(94.67, 69.24, 195.98, 80.89, 0.5, 1.8, "frame of the radio rules")
for text, cx, cz, w_, h_ in (
    ("POWER", 219.81, 65.19, 9.9, 2.1),
    ("OFF", 226.88, 61.44, 5.0, 2.1),
    ("ON", 212.12, 61.38, 3.75, 2.1),
    ("(UNBALANCED)", 200.5, 66.0, 14.5, 1.75),
    ("L", 194.69, 59.06, 1.38, 2.0),
    ("R", 194.69, 45.12, 1.62, 2.0),
    ("MASTER-2", 200.1, 35.25, 18.0, 2.6),
    ("CAUTION", 181.81, 63.2, 13.9, 2.3),
    ("WARNING", 181.56, 51.5, 14.6, 2.2),
    ("MASTER-1", 158.94, 36.19, 16.9, 2.6),
    ("R", 169.06, 15.12, 1.62, 2.0),
    ("L", 141.94, 15.0, 1.38, 2.0),
    ("(BALANCED)", 172.56, 11.25, 11.6, 1.75),
    ("CD", 128.38, 65.94, 3.0, 1.75),
    ("CD", 70.81, 65.94, 3.0, 1.75),
    ("PHONO", 114.31, 65.88, 7.9, 1.75),
    ("PHONO", 56.81, 65.88, 7.9, 1.75),
    ("GND", 99.88, 64.0, 4.5, 1.75),
    ("GND", 42.31, 64.0, 4.5, 1.75),
    ("CH-2", 141.88, 59.25, 8.25, 2.5),
    ("CH-1", 85.31, 59.25, 7.4, 2.5),
    ("L", 121.31, 59.06, 1.38, 2.0),
    ("L", 63.81, 59.06, 1.38, 2.0),
    ("R", 121.31, 45.06, 1.62, 2.0),
    ("R", 63.75, 45.06, 1.62, 2.0),
    ("iPAD", 142.75, 39.62, 5.0, 1.75),
    ("iPAD", 85.31, 39.62, 5.0, 1.75),
    ("CONTROL", 99.88, 39.5, 10.3, 1.75),
    ("CONTROL", 42.44, 39.5, 10.3, 1.75),
    ("R", 130.69, 30.25, 1.62, 2.0),
    ("L", 116.69, 30.25, 1.38, 2.0),
    ("BOOTH", 123.85, 14.7, 9.5, 2.0),
    ("iPad is a trademark of Apple Inc.", 91.69, 33.38, 33.6, 2.0),
    ("XFADER START", 101.56, 26.06, 13.9, 1.6),
    ("CH FADER START", 82.62, 26.06, 16.0, 1.6),
    ("OFF", 105.62, 17.6, 3.75, 1.6),
    ("ON", 97.06, 17.56, 2.8, 1.6),
    ("OFF", 86.69, 17.56, 3.75, 1.6),
    ("ON", 78.0, 17.56, 2.8, 1.6),
):
    rword(
        text,
        cx,
        cz,
        w_,
        h_,
        font=BOLD if text in ("MASTER-1", "MASTER-2", "CH-1", "CH-2", "CAUTION", "WARNING", "POWER", "BOOTH") else SEMI,
    )
for letter, x, z in (("R", 139.06, 39.75), ("L", 81.38, 39.75)):
    P.print(
        "printed_arc",
        [round(x - 1.3, 2), round(z - 1.3, 2), round(x + 1.3, 2), round(z + 1.3, 2)],
        "REAR_D",
        face="rear",
        centre=[x, z],
        r_outer=1.3,
        w_centre=0.28,
        w_ends=0.28,
        arcs=[dict(a0=0, a1=360)],
        color=WHITE,
        note="ring round the letter",
    )
    rword(letter, x, z, 1.05, 1.3, note="small letter in the ring", tol=0.2)
for text, cz in (
    ("TO REDUCE THE RISK OF FIRE AND ELECTRIC", 61.05),
    ("SHOCK DO NOT EXPOSE THIS APPLIANCE TO", 59.15),
    ("RAIN AND MOISTURE. THIS PRODUCT IS NOT", 57.25),
    ("INTENDED FOR USE OTHER THAN STATED.", 55.4),
):
    wide = 40.5 if "INTENDED" not in text else 37.9
    rword(
        text,
        188.75 - wide / 2,
        cz,
        wide,
        1.5,
        font=THIN,
        align="right",
        note="all lines end at x 148.2 and begin at x 188.8 or a little further in",
        tol=0.3,
    )
for text, cx, cz, w_ in (
    ("TO PREVENT ELECTRIC SHOCK", 174.62, 49.19, 28.25),
    ("DO NOT REMOVE COVER. NO", 175.94, 47.31, 26.1),
    ("USER SERVICEABLE PARTS INSIDE.", 173.62, 45.38, 30.5),
    ("LEAVE SERVICING TO QUALIFIED", 174.25, 43.5, 29.5),
    ("SERVICE PERSONAL.", 179.69, 41.44, 18.4),
):
    rword(text, cx, cz, w_, 1.5, font=THIN, note="printed like this" if text == "SERVICE PERSONAL." else None)
for text, cx, cz, w_ in (
    ("This device complies with Part 15 of the FCC Rules.  Operation is subject to the following", 145.25, 78.62, 97.75),
    ("two conditions:", 186.5, 76.69, 15.5),
    ("(1) this device may not cause harmful interference, and (2) this device must accept any", 145.31, 73.94, 97.9),
    ("interference received, including interference that may cause undesired operation.", 150.81, 71.94, 86.9),
):
    rword(text, cx, cz, w_, 2.0, font=THIN, note="the box holds the capitals and the brackets")
for x in (142.95, 85.45):
    P.print(
        "printed_arc",
        [round(x - 4.5, 2), 40.62, round(x + 4.5, 2), 49.62],
        "REAR_D",
        face="rear",
        centre=[x, 45.12],
        r_outer=4.5,
        w_centre=0.6,
        w_ends=0.6,
        arcs=[dict(a0=0, a1=360)],
        color=SKY,
        note="light blue ring printed round the iPAD socket",
    )
for x in (99.88, 42.38):  # earth sign: a stem on three bars that get shorter
    P.print(
        "printed_lines",
        [round(x - 2.5, 2), 52.5, round(x + 2.5, 2), 56.25],
        "REAR_D",
        face="rear",
        points=[
            [x, 56.25, x, 54.35],
            [x - 2.5, 54.35, x + 2.5, 54.35],
            [x - 1.6, 53.5, x + 1.6, 53.5],
            [x - 0.7, 52.68, x + 0.7, 52.68],
        ],
        line_mm=0.34,
        color=WHITE,
        note="earth sign under the GND post, which hides it from most sides",
    )
# the group at the right end of the wall as it is printed today (photo BA); the drawing in the manual is one step older
NOW = dict(src="BA", tol=0.4)
rword("DC IN ~", 211.99, 15.33, 10.0, 2.0, note="printed on a small black sticker, turned by about one degree", **NOW)
rword("5V/3A", 211.35, 12.15, 10.2, 2.4, note="second line on the sticker", **NOW)
rword("WWW.RELOOP.COM", 54.44, 20.35, 21.75, 1.8, font=BOLD, **NOW)
stroke([[43.56, 18.5], [65.31, 18.5]], 0.25, "thin line under the web address", WHITE, "BA", "rear")
for text, x0, z0, x1, z1 in (
    ("DESIGNED BY", 53.40, 16.21, 65.28, 17.84),
    ("RELOOP GERMANY", 43.60, 13.75, 65.35, 15.5),
    ("ASSEMBLED IN PRC", 47.94, 11.23, 65.32, 12.88),
):
    wword(text, x0, z0, x1, z1, "rear", "BA", WHITE, SEMI, 0.4)
P.brand(
    [58.65, 75.84, 92.05, 80.35],
    "BA",
    "maker's sign and name, white; the sign stands at the left end seen from behind",
    face="rear",
)
P.brand([58.70, 70.25, 79.34, 74.77], "BA", "model name: RMX- white, 22i light blue (x 58.7 to 66.7)", face="rear")
P.brand(
    [43.59, 22.62, 65.42, 35.8],
    "BA",
    "approval signs, white: CE (x 58.4 to 65.4, z 30.9 to 35.8), EAC (59.6 to 65.4, 22.7 to 28.4), tick in a triangle (50.5 to 58.4, 22.7 to 28.5), UK over CA (43.6 to 49.4, 22.6 to 28.4)",
    face="rear",
)
BIN_X, BIN_Z = 28.99, 57.5  # crossed-out bin over a bar
P.print(
    "printed_lines",
    [24.6, 52.9, 33.4, 62.1],
    "BA",
    face="rear",
    points=[
        [24.7, 62.0, 33.3, 53.0],
        [33.3, 62.0, 24.7, 53.0],
        [26.1, 60.2, 32.0, 60.2],
        [26.6, 59.9, 27.3, 54.2],
        [31.4, 59.9, 30.7, 54.2],
        [27.3, 54.2, 30.7, 54.2],
        [28.0, 60.9, 30.0, 60.9],
    ],
    line_mm=0.35,
    color=WHITE,
    tol=0.5,
    note="crossed-out bin on wheels, for separate disposal",
)
P.print("printed_fill", [25.09, 49.25, 32.89, 51.25], "BA", face="rear", color=WHITE, tol=0.5, note="bar under the bin")
P.print(
    "printed_icon",
    [27.59, 24.71, 31.84, 29.83],
    "BA",
    face="rear",
    icon="padlock with a K",
    outlines=[
        [[27.59, 24.71], [31.84, 24.71], [31.84, 27.6], [27.59, 27.6], [27.59, 24.71]],
        [
            [28.35, 27.6],
            [28.35, 28.6],
            [28.75, 29.45],
            [29.72, 29.83],
            [30.68, 29.45],
            [31.08, 28.6],
            [31.08, 27.6],
            [30.55, 27.6],
            [30.55, 28.5],
            [30.25, 29.05],
            [29.72, 29.28],
            [29.18, 29.05],
            [28.88, 28.5],
            [28.88, 27.6],
            [28.35, 27.6],
        ],
    ],
    color=WHITE,
    tol=0.4,
    note="padlock sign over the security slot, a dark K on its body",
)
P.print(
    "printed_text",
    [28.9, 25.2, 30.5, 27.1],
    "BA",
    face="rear",
    text="K",
    size_mm=1.9,
    text_size=2.65,
    color=DARK,
    font=BOLD,
    tol=0.4,
    note="dark letter on the padlock",
)
