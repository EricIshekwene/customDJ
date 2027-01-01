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


MIX = [0.0, 84.03, 124.03]  # channels 2 and 3 lie so far to the right of channel 1

# fields of small dots: they lie under words, arcs and lines; the dots stop at the openings of the knobs, keys and lamps
MODELBOX, LOGOBOX = [14.4, 262.0, 50.45, 270.1], [104.4, 299.4, 149.6, 306.7]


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
raster(190.10, 22.21, 55, 11, "field behind CH-3")
raster(108.85, 1.49, 53, 245, "column behind MASTER, the meters and BOOTH")
raster(65.46, 174.28, 177, 49, "effect strip, from frame line to frame line")
raster(190.10, 174.28, 55, 49, "effect strip of channel 3, right of the frame line")
raster(31.02, 151.43, 42, 7, "field behind CUE SECTION")

# heads
HEAD = "road-sign grotesque (Interstate kind), black"
word("MIC / AUX", 32.69, 23.43, 57.44, 27.93, font=HEAD, note="the letters are 3.7 high, the stroke between the words 4.5")
word("CH-1", 78.56, 23.43, 91.56, 27.93, font=HEAD)
word("CH-2", 161.56, 23.43, 176.44, 27.93, font=HEAD)
word("CH-3", 201.56, 23.43, 216.44, 27.93, font=HEAD)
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
    ("LINE", 193.56, 32.05, 198.94, 33.93),
    ("CD", 220.44, 32.05, 223.69, 33.93),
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
for a, b, foot_a, foot_b in (
    (32.14, 58.15, 34.73, 55.01),
    (72.08, 98.10, 74.71, 94.99),
    (156.04, 182.05, 158.58, 179.00),
    (196.04, 222.07, 198.58, 219.0),
):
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
word("SG/PK", 215.94, 47.93, 222.07, 49.8)
word("MIC / AUX", 39.06, 51.05, 53.06, 53.68)
word("GAIN", 81.69, 51.3, 88.56, 53.43)
word("GAIN", 165.69, 51.3, 172.44, 53.43)
word("GAIN", 205.69, 51.3, 212.44, 53.43)
for x0, x1, m0, m1 in (
    (41.94, 48.56, 42.31, 48.06),
    (81.81, 88.56, 82.69, 87.69),
    (165.81, 172.56, 166.69, 171.56),
    (205.81, 212.56, 206.69, 211.56),
):
    word("HIGH", x0, 80.31, x1, 82.43)
    word("LOW" if x0 < 50 else "MID", m0, 109.31, m1, 111.31)
word("LOW", 82.31, 138.31, 88.06, 140.31)
word("LOW", 166.19, 138.31, 171.94, 140.31)
word("LOW", 206.19, 138.31, 211.94, 140.31)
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
    (INF, 199.06, 73.93, 203.31, 75.56),
    ("max", 213.94, 73.93, 219.19, 75.56),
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
for n in (0, 1, 2):
    for row in (0.0, 28.95, 57.95):
        a, b = MIX[n], row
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
word("EQ/", 192.19, 119.56, 196.81, 122.0)
field("KILL", 191.19, 122.18, 197.56, 124.68)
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
    (209.03, 64.16),
    (209.05, 93.19),
    (209.07, 122.22),
    (209.07, 151.19),
    (127.04, 160.67),
):
    ring(x, y)
for x, y, ro, wide, col in (
    (127.03, 38.71, 11.69, 0.39, PRINT),
    (85.07, 191.38, 11.69, 0.41, SKY),
    (169.0, 191.38, 11.69, 0.41, SKY),
    (209.0, 191.38, 11.69, 0.41, SKY),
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
tie(194.42, 94.82, 152.78, 197.06, (118.92, 125.2), "channel 3")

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
for x0, x1, m0, m1, p0, p1 in (
    (76.31, 96.81, 77.44, 79.19, 90.94, 92.69),
    (160.19, 180.69, 161.31, 163.19, 174.81, 176.56),
    (200.19, 220.69, 201.31, 203.19, 214.81, 216.56),
):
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
    ("CUE", "channel_3.cue", 205.18, 213.06, 212.68, 216.18),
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
for a, b in ((194.94, 207.4), (210.7, 223.11)):
    stroke([[a, 283.61], [b, 283.61]], 0.48, "fader scale of channel 3, figure 0, white like the other lines")
SCALE_Y = [239.65, 244.02, 248.45, 252.83, 257.21, 261.55, 266.02, 270.40, 274.79, 279.18]
for i, y in enumerate(SCALE_Y):
    for a, b in ((70.94, 83.36), (86.70, 99.16), (154.88, 167.36), (170.66, 183.08), (194.94, 207.4), (210.7, 223.11)):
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
    for m in (103.07, 151.07, 227.05):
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
    stroke([[x, a], [x, 323.04]], 0.45, "crossfader scale, behind the slot, printed on the crossfader plate", level=-0.14)
    stroke([[x, 328.58], [x, b]], 0.45, "crossfader scale, in front of the slot, printed on the crossfader plate", level=-0.14)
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
P.brand(MODELBOX, "TOP_D", "model name left of the faders: RMX white, bold; 33i in thin light blue strokes")
P.brand(LOGOBOX, "TOP_D", "maker's sign and name in a white box with round corners, in front of the middle screw")
P.brand(
    [217.31, 323.43, 231.56, 329.06], "TOP_D", "crossfader maker's sign and name (partner logo): white with one light blue word"
)
word("compatible", 216.95, 329.81, 231.31, 332.06, note="p reaches below the line; the letters without it end at y 331.6")

# ---- front wall, [x0, z0, x1, z1]
SILVER = "#c9ccce"


def wword(text, x0, z0, x1, z1, face="front", src="FRONT_D", color=SILVER, font=SEMI, tol=0.15, **kw):
    P.text(text, [round(x0, 2), round(z0, 2), round(x1, 2), round(z1, 2)], src, face=face, color=color, font=font, tol=tol, **kw)


phones(48.12, 57.12, 4.25, 4.5, face="front", up=-1, src="FRONT_D", color=SILVER)
wword("MIC", 185.75, 56.38, 190.25, 58.38)
wword("AUX", 215.62, 47.62, 220.62, 49.62)
stroke([[57.1, 40.54], [60.6, 40.54]], 0.48, "short line between the two headphones sockets", SILVER, "FRONT_D", "front")
P.brand([108.0, 46.5, 145.9, 52.5], "FRONT_D", "maker's sign and name in a silver box with round corners", face="front")
P.brand([116.6, 39.7, 145.6, 45.6], "FRONT_D", "model name: RMX silver, 33i light blue", face="front")

# ---- rear wall, [x0, z0, x1, z1], x as on the top: seen from behind it runs from right to left
# read from the maker's photo BA, laid flat over the corners of the long frame (9 px per mm); the manual's drawing agrees to 0.4 mm except on channel 3
WHITE = "#e6e7e8"


def rtext(text, x1, x0, z, high=1.65, font=SEMI, tol=0.3, src="BA+REAR_D", **kw):
    wword(text, x0, z - high / 2, x1, z + high / 2, "rear", src, WHITE, font, tol, **kw)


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


rframe(35.16, 37.62, 208.59, 67.52, 0.56, 1.2, "one long frame of MASTER-2 and the three channels")
for x, what in ((192.6, "MASTER-2 and CH-3"), (150.3, "CH-3 and CH-2"), (92.8, "CH-2 and CH-1")):
    stroke([[x, 37.62], [x, 67.52]], 0.56, "line between " + what, WHITE, "REAR_D", "rear")
rframe(110.33, 13.23, 137.31, 34.18, 0.5, 1.2, "frame of BOOTH")
rframe(56.2, 71.2, 156.1, 80.9, 0.4, 1.3, "frame of the radio rules")
for text, x1, x0, z, high in (
    ("POWER", 225.2, 215.2, 64.15, 1.95),
    ("OFF", 229.9, 224.9, 61.35, 1.95),
    ("ON", 214.3, 210.4, 61.35, 1.95),
    ("WARNING", 231.1, 216.2, 81.15, 1.95),
    ("CAUTION", 197.9, 183.9, 81.2, 1.95),
    ("(UNBALANCED)", 208.1, 193.6, 66.1, 1.7),
    ("MASTER-2", 209.1, 191.1, 35.3, 2.5),
    ("MASTER-1", 167.3, 150.4, 36.0, 2.3),
    ("(BALANCED)", 178.3, 166.9, 11.2, 1.75),
    ("CH-3", 161.8, 153.6, 63.6, 2.55),
    ("CH-2", 147.3, 138.9, 63.55, 2.55),
    ("CH-1", 89.3, 81.8, 63.55, 2.55),
    ("BOOTH", 128.6, 119.1, 14.7, 2.0),
):
    rtext(text, x1, x0, z, high, font=BOLD if text[0] != "(" and text not in ("OFF", "ON") else SEMI)
for text, x1, x0, z, high in (
    ("CD", 187.6, 184.7, 66.05, 1.65),
    ("LINE", 174.7, 169.8, 66.05, 1.65),
    ("CD", 129.95, 127.05, 66.0, 1.65),
    ("PHONO", 118.4, 110.5, 66.0, 1.65),
    ("CD", 72.4, 69.4, 66.0, 1.65),
    ("PHONO", 60.8, 52.9, 66.0, 1.65),
    ("GND", 102.3, 97.7, 64.05, 1.6),
    ("GND", 44.6, 40.0, 64.05, 1.6),
    ("L", 195.5, 194.1, 59.1, 1.95),
    ("R", 195.6, 194.0, 45.1, 2.0),
    ("L", 179.7, 178.35, 59.1, 1.95),
    ("R", 179.7, 178.15, 45.1, 2.0),
    ("L", 122.2, 120.85, 59.1, 1.95),
    ("R", 122.3, 120.75, 45.1, 2.0),
    ("L", 64.6, 63.2, 59.1, 1.95),
    ("R", 64.7, 63.1, 45.1, 2.0),
    ("CONTROL", 162.8, 152.3, 39.5, 1.7),
    ("CONTROL", 105.3, 94.9, 39.5, 1.7),
    ("CONTROL", 47.7, 37.2, 39.4, 1.75),
    ("iPAD", 145.5, 140.3, 39.7, 1.7),
    ("iPAD", 88.0, 82.9, 39.7, 1.7),
    ("R", 169.9, 168.3, 15.1, 2.0),
    ("L", 142.6, 141.2, 15.0, 2.0),
    ("R", 131.5, 129.9, 30.25, 2.0),
    ("L", 117.4, 116.0, 30.25, 2.0),
    ("iPad is a trademark of Apple Inc.", 108.4, 74.6, 33.3, 1.9),
    ("XFADER START", 108.5, 94.6, 26.05, 1.6),
    ("CH FADER START", 90.8, 75.0, 26.0, 1.6),
    ("OFF", 107.5, 103.7, 17.55, 1.6),
    ("ON", 98.5, 95.6, 17.55, 1.6),
    ("OFF", 88.7, 84.9, 17.5, 1.6),
    ("ON", 79.7, 76.8, 17.5, 1.6),
):
    rtext(text, x1, x0, z, high)
for letter, x in (("R", 139.1), ("L", 81.6)):
    P.print(
        "printed_arc",
        [round(x - 1.3, 2), 38.5, round(x + 1.3, 2), 41.1],
        "BA+REAR_D",
        face="rear",
        centre=[x, 39.8],
        r_outer=1.3,
        w_centre=0.28,
        w_ends=0.28,
        arcs=[dict(a0=0, a1=360)],
        color=WHITE,
        tol=0.3,
        note="ring round the letter",
    )
    rtext(letter, x + 0.53, x - 0.52, 39.8, 1.3, note="small letter in the ring")
for text, x0, z in (
    ("TO PREVENT ELECTRIC SHOCK", 202.4, 78.9),
    ("DO NOT REMOVE COVER.", 208.1, 77.0),
    ("NO USER SERVICEABLE", 209.7, 75.1),
    ("PARTS INSIDE.", 218.1, 73.1),
    ("LEAVE SERVICING TO", 211.6, 71.1),
    ("QUALIFIED SERVICE", 213.0, 69.05),
    ("PERSONAL.", 220.4, 66.95),
):
    rtext(text, 231.1, x0, z, 1.45, font=THIN, note="printed like this" if text == "PERSONAL." else None)
for text, x0, z in (
    ("TO REDUCE THE RISK OF FIRE AND ELECTRIC", 157.8, 78.95),
    ("SHOCK DO NOT EXPOSE THIS APPLIANCE TO", 157.8, 77.05),
    ("RAIN AND MOISTURE. THIS PRODUCT IS NOT", 157.8, 75.15),
    ("INTENDED FOR USE OTHER THAN STATED.", 159.3, 73.25),
):
    rtext(text, 197.9, x0, z, 1.45, font=THIN)
for text, x0, z in (
    ("This device complies with Part 15 of the FCC Rules.  Operation is subject to the following", 57.2, 79.4),
    ("two conditions:", 139.1, 77.3),
    ("(1) this device may not cause harmful interference, and (2) this device must accept any", 57.2, 74.9),
    ("interference received, including interference that may cause undesired operation.", 67.7, 72.7),
):
    rtext(text, 155.3, x0, z, 1.9, font=THIN, note="the box holds the capitals and the brackets")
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
        note="earth sign under the GND post, which hides it from most sides; channel 3 has none",
    )
rtext("DC IN ~", 216.9, 206.9, 15.45, 2.05, src="BA")
rtext(
    "5V/3A", 216.6, 206.4, 12.2, 2.25, src="BA", note="printed on a small black sticker 11.4 x 5 mm, turned by about one degree"
)
rtext("www.reloop.com", 66.3, 45.1, 19.8, 2.0, font=BOLD, src="BA", note="the box holds the tall letters")
rtext("ASSEMBLED IN CHINA", 66.3, 47.4, 17.0, 1.4, src="BA")
rtext("DESIGNED BY RELOOP GERMANY", 66.2, 23.9, 14.1, 1.85, font=BOLD, src="BA")
P.brand([42.0, 29.4, 73.9, 34.6], "BA", "maker's sign and name in a white box with round corners", face="rear")
P.brand([42.4, 23.9, 66.8, 29.2], "BA", "model name: RMX white, 33i light blue (x 42.4 to 50.6)", face="rear")
P.brand([25.1, 47.6, 32.7, 52.8], "BA", "approval sign CE, white", face="rear")
P.print(
    "printed_lines",
    [24.6, 57.5, 33.0, 65.9],
    "BA",
    face="rear",
    points=[
        [24.7, 65.7, 32.9, 57.7],
        [32.9, 65.7, 24.7, 57.7],
        [26.2, 64.6, 31.3, 64.6],
        [26.5, 64.3, 27.2, 58.8],
        [31.1, 64.3, 30.4, 58.8],
        [27.2, 58.8, 30.4, 58.8],
        [27.9, 65.2, 29.8, 65.2],
    ],
    line_mm=0.35,
    color=WHITE,
    tol=0.4,
    note="crossed-out bin on wheels, for separate disposal; one wheel as a small ring at x 27.6, z 58.9",
)
P.print("printed_fill", [25.3, 54.3, 32.3, 56.2], "BA", face="rear", color=WHITE, tol=0.3, note="bar under the bin")
P.print(
    "printed_icon",
    [27.8, 24.4, 32.1, 29.6],
    "BA",
    face="rear",
    icon="padlock with a K",
    outlines=[
        [[27.8, 24.4], [32.1, 24.4], [32.1, 27.5], [27.8, 27.5], [27.8, 24.4]],
        [
            [28.4, 27.5],
            [28.4, 28.4],
            [28.85, 29.2],
            [29.95, 29.6],
            [31.05, 29.2],
            [31.5, 28.4],
            [31.5, 27.5],
            [30.95, 27.5],
            [30.95, 28.3],
            [30.6, 28.85],
            [29.95, 29.05],
            [29.3, 28.85],
            [28.95, 28.3],
            [28.95, 27.5],
            [28.4, 27.5],
        ],
    ],
    color=WHITE,
    tol=0.3,
    note="padlock sign beside the security slot, a dark K on its body",
)
P.print(
    "printed_text",
    [29.1, 24.8, 30.9, 26.9],
    "BA",
    face="rear",
    text="K",
    size_mm=2.0,
    text_size=2.8,
    color=DARK,
    font=BOLD,
    tol=0.3,
    note="dark letter on the padlock",
)

# all wall prints lie on the case, which stands back from the edge of the plate: level counts from that edge, minus = behind it
for face_, depth in (("front", float(Y1) - float(D)), ("rear", -float(Y0))):
    for q in P.prints[face_]:
        q["level"] = round(depth, 2)
