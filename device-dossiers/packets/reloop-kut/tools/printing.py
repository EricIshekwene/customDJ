# ---- 5. printing -----------------------------------------------------------------------------------------------------------
# Boxes stand round the letters as they are in the maker's vector drawing; on the photo TP the printing lies within 0.2 mm of it.
# Black part: champagne print. Bare metal part: black print, letters in black fields are left open and show the bare metal.
INK, LACQUER, METAL = "#1b1b1d", "#0f0f12", "#c3b9ab"
BOLD, SEMI, THIN = (
    "grotesque like Helvetica Neue, bold, set tight",
    "grotesque like Helvetica Neue, medium, set tight",
    "grotesque like Helvetica Neue, light, set tight",
)
HEAD = "narrow grotesque like Helvetica Neue Condensed, bold"
WIDE_ = "road-sign grotesque (Interstate kind), bold"


def word(text, x0, y0, x1, y1, color=PRINT, font=BOLD, src="TOP_D", tol=0.1, **kw):
    P.text(text, [x0, y0, x1, y1], src, color=color, font=font, tol=tol, **kw)


def bar(x0, y0, x1, y1, color, note, src="TOP_D", face="top"):
    P.print("printed_fill", [x0, y0, x1, y1], src, face=face, color=color, corner_r=0.02, note=note)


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


# the black part: see-through lacquer over the brushed metal
P.print(
    "printed_fill",
    [0.0, 0.0, 254.0, 208.05],
    "TOP_D",
    color=LACQUER,
    corner_r=0.02,
    tol=0.1,
    note="black part of the plate: see-through black lacquer over the whole width, from the rear edge to this line; the brushing of the metal shines through (roughness about 0.35, stripes along y); the cut edge of the plate stays bare. All other printing lies on it",
)

# heads: champagne bars with letters left open in black
for text, x0, x1, a, b in (
    ("AUX / MIC SECTION", 26.01, 63.96, 32.82, 57.23),
    ("CHANNEL 1", 66.0, 104.25, 78.17, 92.13),
    ("MASTER", 105.78, 148.22, 121.74, 132.25),
    ("CHANNEL 2", 149.75, 188.0, 161.78, 176.09),
):
    bar(x0, 19.76, x1, 23.57, PRINT, f"bar behind the word {text}")
    word(text, a, 20.48, b, 22.79, color=LACQUER, font=HEAD, note="letters left open in the bar, they show the black lacquer")
bar(26.01, 136.21, 63.96, 140.02, PRINT, "bar behind the words EQUALIZER PRESET")
word("EQUALIZER PRESET", 32.75, 137.0, 57.3, 139.51, color=LACQUER, font=HEAD, note="letters left open in the bar")
bar(27.23, 143.32, 38.36, 146.37, PRINT, "field behind the word KILL")
word("KILL", 30.17, 143.84, 35.53, 145.8, color=LACQUER, font=SEMI, note="letters left open in the field")
word("CLASSIC", 51.54, 143.78, 62.62, 145.91, font=SEMI)

# frame lines
stroke(
    [[64.99, 19.74], [64.99, 208.05]],
    0.94,
    "line between the AUX / MIC section and channel 1; ends at the border of the black part",
)
stroke([[189.01, 19.74], [189.01, 208.05]], 0.94, "line right of channel 2")
for x in (105.0, 149.0):
    stroke([[x, 19.74], [x, 172.84]], 0.43, "line beside the MASTER section")
    stroke([[x, 208.94], [x, 229.13]], 0.43, "the same line on the bare metal", INK)
stroke([[64.78, 173.23], [189.22, 173.23]], 0.79, "line behind the effect strip")
stroke([[26.01, 149.52], [63.96, 149.52]], 0.46, "line under EQUALIZER PRESET")

# effect strip: field of dots; the drawing leaves the dots out where knobs, keys, lamps, arcs and words stand
DOT_RUNS = [
    [[0, 79]],
    [[0, 4], [20, 58], [74, 79]],
    [[0, 3], [20, 26], [37, 42], [53, 57], [74, 79]],
    [[0, 4], [6, 26], [37, 42], [53, 58], [60, 79]],
    [[0, 9], [16, 26], [37, 42], [53, 63], [70, 79]],
    [[0, 7], [18, 26], [37, 42], [53, 61], [72, 79]],
    [[0, 6], [19, 26], [37, 42], [53, 60], [73, 79]],
    [[0, 5], [20, 26], [37, 42], [53, 59], [74, 79]],
    [[0, 5], [20, 26], [37, 42], [53, 59], [74, 79]],
    [[0, 4], [21, 58], [75, 79]],
    [[0, 4], [21, 37], [42, 58], [75, 79]],
    [[0, 4], [21, 37], [42, 58], [75, 79]],
    [[0, 4], [21, 37], [42, 58], [75, 79]],
    [[0, 4], [21, 38], [41, 58], [75, 79]],
    [[0, 4], [21, 58], [75, 79]],
    [[0, 5], [20, 26], [37, 42], [53, 59], [74, 79]],
    [[0, 5], [20, 26], [37, 42], [53, 59], [74, 79]],
    [[0, 6], [8, 9], [16, 17], [19, 26], [37, 42], [53, 60], [62, 63], [70, 71], [73, 79]],
    [[0, 26], [37, 42], [53, 79]],
    [[0, 5], [8, 16], [20, 26], [37, 42], [53, 59], [62, 70], [74, 79]],
    [[0, 26], [37, 42], [53, 79]],
    [[0, 79]],
    [[0, 79]],
]  # for each of the 23 rows: first and last dot of each unbroken run, 0 to 79 across; read from the vector drawing, dots hidden by knobs, keys, lamps and the screw left away
P.print(
    "printed_dots",
    [65.32, 173.45, 188.68, 208.05],
    "TOP_D",
    points=[
        [round(65.6 + 1.555 * i, 2), round(173.73 + 1.555 * j, 2)]
        for j, row in enumerate(DOT_RUNS)
        for a, b in row
        for i in range(a, b + 1)
    ],
    dot_mm=0.555,
    step_mm=1.555,
    color=PRINT,
    tol=0.1,
    note="effect strip: square raster of round champagne dots, 0.555 across, 1.555 from middle to middle, 80 by 23 places, from frame line to frame line and down to the border of the black part; left out round the words, lamps, arcs, knobs, keys, the screw and the signs",
)

# input levers: words and brackets
for text, x0, y0, x1, y1 in (
    ("AUX", 29.16, 29.54, 34.65, 31.63),
    ("MIC", 42.60, 29.49, 47.10, 31.63),
    ("TLK OVR", 52.35, 29.49, 63.53, 31.63),
    ("PHONO", 67.39, 29.49, 76.69, 31.63),
    ("LINE", 82.23, 29.54, 87.77, 31.58),
    ("USB 1/2", 93.48, 29.49, 102.75, 31.63),
    ("PHONO", 151.40, 29.49, 160.70, 31.63),
    ("LINE", 166.23, 29.54, 171.77, 31.58),
    ("USB 3/4", 177.49, 29.49, 186.81, 31.63),
):
    word(text, x0, y0, x1, y1, font=SEMI)
for a, a1, m, b1, b in (
    (31.91, 34.29, 44.91, 55.71, 58.09),
    (71.91, 74.28, 85.0, 95.72, 98.09),
    (155.91, 158.31, 169.0, 179.72, 182.11),
):
    stroke([[a, 33.35], [a, 38.69], [a1, 38.69]], 0.35, "bracket that leads from the left word to the lever")
    stroke([[b, 33.35], [b, 38.69], [b1, 38.69]], 0.35, "bracket that leads from the right word to the lever")
    stroke([[m, 33.35], [m, 35.18]], 0.35, "short line from the middle word to the lever")
for x0 in (90.63, 174.64):
    P.brand([x0, 25.23, round(x0 + 6.77, 2), 28.22], "TOP_D", "USB sign, champagne")

# words over and under the knobs
word("SG/PK", 31.83, 47.17, 38.16, 49.03, font=WIDE_)
word("AUX/MIC", 37.90, 49.41, 52.09, 52.05)
word("-∞", 116.04, 51.62, 121.81, 53.65, font=WIDE_)
word("MAX", 132.50, 51.64, 138.57, 53.65, font=WIDE_)
for x, n in ((45.0, 0), (85.0, 1), (169.0, 2)):
    o = lambda a: round(x + a, 2)
    if n:
        word("GAIN", o(-4.09), 49.41, o(4.09), 52.05)
    word("HIGH", o(-4.04), 78.39, o(4.04), 81.06)
    if n:
        word("MID", o(-2.97), 107.48, o(2.97), 109.99)
        word("LOW", o(-3.84), 136.41, o(3.83), 139.05)
    else:
        word("LOW", o(-3.85), 107.40, o(3.82), 110.04)
    word("-∞", o(-8.34), 75.55, o(-4.25), 77.0, font=SEMI)
    word("max", o(4.05), 75.50, o(8.62), 76.92, font=SEMI)
    for row in ((104.51, 133.52, 162.5) if n else (104.51, 133.52)):
        word("max", o(4.05), row, o(8.62), round(row + 1.42, 2), font=SEMI)
        word(
            "min",
            o(-8.56) if n else o(-7.94),
            row - 0.44 if n else row,
            o(-4.7) if n else o(-4.08),
            round(row + 1.38, 2),
            font=SEMI,
        )
        if n:
            bar(
                o(-4.4),
                round(row - 0.44, 2),
                o(0.05),
                round(row + 1.37, 2),
                PRINT,
                "field behind the sign -∞: the value with KILL",
            )
            word(
                "-∞",
                o(-4.1),
                round(row - 0.05, 2),
                o(-0.4),
                round(row + 0.95, 2),
                color=LACQUER,
                font=SEMI,
                note="left open in the field",
            )
word("CUE MIX", 37.98, 156.20, 52.0, 158.87)
word("CUE VOL", 37.55, 185.69, 52.46, 188.33)
word("BOOTH", 122.11, 147.38, 131.89, 149.52)
word("cue", 36.43, 182.31, 40.34, 183.71, font=SEMI)
word("mst", 49.33, 181.98, 53.32, 183.71, font=SEMI)
word("-∞", 118.96, 170.60, 123.05, 172.03, font=SEMI)
word("max", 131.13, 170.58, 135.57, 171.97, font=SEMI)
word("-∞", 36.66, 211.83, 40.75, 213.28, color=INK, font=SEMI)
word("max", 49.05, 211.78, 53.62, 213.20, color=INK, font=SEMI)


# scales round the knobs: ten dots and a triangle
def ring(x, y, angles=TEN):
    P.print(
        "printed_dots",
        [round(x - 10.42, 2), round(y - 10.42, 2), round(x + 10.42, 2), round(y + 10.42, 2)],
        "TOP_D",
        centre=[x, y],
        r_mm=10.02,
        dot_mm=0.80,
        angles_deg=angles,
        color=PRINT,
        note="dots 30 degrees apart, none at the middle place, where a small triangle stands",
    )


SMALL_AT = [(45.0, 64.19), (45.0, 93.19), (45.0, 122.2), (45.0, 171.0), (127.0, 160.71)] + [
    (x, y) for x in (85.0, 169.0) for y in (64.19, 93.19, 122.2, 151.21)
]
for x, y in SMALL_AT:
    ring(x, y)
ring(45.0, 200.48, TEN[1:-1])
P.print(
    "printed_dots",
    [39.35, 208.52, 50.64, 209.8],
    "TOP_D",
    points=[[39.98, 209.16], [50.0, 209.16]],
    dot_mm=1.27,
    color=INK,
    note="the two end dots of CUE VOL lie on the bare metal: black and larger",
)
for x, y in SMALL_AT + [(45.0, 200.48)]:
    P.print(
        "printed_icon",
        [round(x - 0.54, 2), round(y - 10.49, 2), round(x + 0.53, 2), round(y - 9.55, 2)],
        "TOP_D",
        icon="small triangle that points to the rear",
        outlines=[
            [
                [round(x - 0.54, 2), round(y - 9.55, 2)],
                [round(x, 2), round(y - 10.49, 2)],
                [round(x + 0.53, 2), round(y - 9.55, 2)],
            ]
        ],
        color=PRINT,
        note="middle place of the scale",
    )
P.print(
    "printed_arc",
    [115.3, 26.99, 138.71, 50.39],
    "TOP_D",
    centre=[127.01, 38.69],
    r_outer=11.7,
    w_centre=0.75,
    w_ends=0.75,
    arcs=[
        dict(a0=a, a1=b)
        for a, b in (
            (-150.5, -135),
            (-129, -97.2),
            (-91.5, -59.2),
            (-53.9, -21.8),
            (-16, 16),
            (21.8, 53.9),
            (59.2, 91.5),
            (97.2, 129),
            (135, 150.5),
        )
    ],
    color=PRINT,
    note="scale of MASTER: nine pieces of a ring",
)
for x in (85.0, 169.0):
    P.print(
        "printed_arc",
        [round(x - 12.17, 2), 179.33, round(x + 12.17, 2), 203.67],
        "TOP_D",
        centre=[x, 191.5],
        r_outer=12.17,
        w_centre=2.13,
        w_ends=2.13,
        arcs=[dict(a0=-133, a1=-6.9), dict(a0=6.9, a1=133)],
        color="#a79a90",
        note="two thick arcs round the gold knob, a little darker than the words",
    )

# meters
for dx in (0.0, 11.49):
    for text, x0, y0, x1, y1 in (
        ("PEAK", 118.76, 70.44, 123.76, 71.99),
        ("10", 120.38, 76.49, 122.14, 77.96),
        ("4", 120.76, 82.51, 121.73, 83.95),
        ("1", 121.02, 88.50, 121.50, 89.92),
        ("0", 120.71, 94.37, 121.81, 96.07),
        ("-1", 120.41, 100.52, 121.60, 101.94),
        ("-3", 120.28, 106.49, 121.73, 107.96),
        ("-5", 120.28, 112.51, 121.73, 113.96),
        ("-10", 119.57, 118.48, 122.06, 119.98),
        ("-24", 119.52, 124.50, 122.14, 125.95),
        ("-30", 119.52, 130.49, 122.14, 131.99),
        ("-36", 119.52, 136.49, 122.14, 137.99),
    ):
        word(text, round(x0 + dx, 2), y0, round(x1 + dx, 2), y1, font=WIDE_)
for text, x0, x1 in (("CH1", 113.75, 117.26), ("MST", 124.93, 129.07), ("CH2", 136.41, 140.60)):
    word(text, x0, 144.31, x1, 145.84, font=WIDE_)

# effect strip: words and signs
for x in (85.0, 169.0):
    word("DYNAMIC FX", round(x - 10.41, 2), 174.79, round(x + 11.93, 2), 177.28)
    P.print(
        "printed_lines",
        [round(x - 11.05, 2), 202.52, round(x - 6.6, 2), 204.08],
        "TOP_D",
        points=[[x - 9.55, 202.72, x - 11.0, 203.3], [x - 11.0, 203.3, x - 9.55, 203.88], [x - 8.0, 203.3, x - 6.7, 203.3]],
        line_mm=0.36,
        color=PRINT,
        note="signs < and - under the left end of the arcs",
    )
    P.print(
        "printed_lines",
        [round(x + 7.03, 2), 202.53, round(x + 10.97, 2), 204.07],
        "TOP_D",
        points=[
            [x + 7.05, 203.3, x + 8.5, 203.3],
            [x + 7.77, 202.56, x + 7.77, 204.04],
            [x + 9.5, 202.72, x + 10.95, 203.3],
            [x + 10.95, 203.3, x + 9.5, 203.88],
        ],
        line_mm=0.36,
        color=PRINT,
        note="signs + and > under the right end of the arcs",
    )
KEYWORDS = [
    ("PHASE /", "effects.phase_flange", 110.5, 179.6, 119.0, 181.8),
    ("FLANGE", "effects.phase_flange", 110.35, 182.1, 119.2, 184.3),
    ("WHITE", "effects.white_noise", 135.75, 179.6, 142.75, 181.8),
    ("NOISE", "effects.white_noise", 135.9, 182.1, 142.6, 184.3),
    ("LPF/HPF", "effects.filter", 110.1, 198.6, 119.35, 200.8),
    ("FILTER", "effects.filter", 111.2, 201.1, 118.35, 203.3),
    ("GATE /", "effects.gate_crush", 135.6, 198.6, 142.9, 200.8),
    ("CRUSH", "effects.gate_crush", 135.5, 201.1, 143.0, 203.3),
    ("CUE", "channel_1.cue", 81.05, 213.3, 88.95, 216.3),
    ("CUE", "channel_2.cue", 165.05, 213.3, 172.95, 216.3),
]
for text, key_id, x0, y0, x1, y1 in KEYWORDS:
    word(
        text,
        x0,
        y0,
        x1,
        y1,
        color=LIT_WHITE if text == "CUE" else LIT_GREEN,
        on=key_id,
        level=KEY_UP + 0.01,
        src="TP",
        tol=0.3,
        font=HEAD if text != "CUE" else WIDE_,
        note="left clear in the black print of the key; pale blue-grey #86a3ba while the key is not lit",
    )


# bare metal part
def open_word(text, x0, y0, x1, y1, a, ya, b, yb):
    bar(x0, y0, x1, y1, INK, f"black bar behind the word {text}")
    word(text, a, ya, b, yb, color=METAL, font=HEAD, note="letters left open in the bar, they show the bare metal")


open_word("FADER CURVE ADJUST", 26.01, 216.81, 63.96, 220.65, 30.85, 217.6, 59.19, 219.84)
open_word("XF REVERSE", 113.80, 222.53, 140.20, 226.36, 119.19, 223.32, 134.85, 225.56)
open_word("CH", 26.01, 236.72, 37.77, 240.61, 30.31, 237.58, 33.57, 239.81)
open_word("XF", 52.23, 236.72, 63.96, 240.61, 56.60, 237.64, 59.65, 239.81)
stroke([[26.01, 241.86], [63.96, 241.86]], 0.46, "line under CH and XF", INK)
P.print(
    "printed_dots",
    [28.83, 231.92, 60.83, 232.74],
    "TOP_D",
    points=[[29.24, 232.33], [34.5, 232.33], [55.45, 232.33], [60.75, 232.33]],
    dot_mm=0.81,
    color=INK,
    note="end dots of the two trimmers, above their signs; those at x 34.5 and 60.75 are read from TP",
)
stroke([[26.9, 234.53], [27.58, 233.45], [29.64, 233.45]], 0.31, "sign: the fader opens at once", INK)
stroke([[33.71, 234.47], [35.76, 234.47], [36.45, 233.38]], 0.31, "sign: the fader opens late", INK)
P.print(
    "printed_lines",
    [54.16, 233.12, 56.75, 234.75],
    "TOP_D",
    points=[[54.16, 233.27, 56.75, 233.27], [55.12, 233.42, 54.33, 234.67], [55.78, 233.42, 56.57, 234.67]],
    line_mm=0.31,
    color=INK,
    note="sign: both channels fade slowly",
)
P.print(
    "printed_lines",
    [59.95, 233.09, 61.55, 234.72],
    "TOP_D",
    points=[
        [59.95, 233.24, 60.45, 233.24],
        [61.05, 233.24, 61.55, 233.24],
        [60.45, 233.24, 61.3, 234.65],
        [61.05, 233.24, 60.2, 234.65],
    ],
    line_mm=0.31,
    color=INK,
    note="sign: both channels cut hard",
)
word("OFF", 113.93, 215.72, 119.04, 217.85, color=INK, font=SEMI)
word("ON", 134.71, 215.72, 138.44, 217.85, color=INK, font=SEMI)
for text, x0, x1, bars in (
    ("ONE", 81.90, 88.07, ((70.90, 77.76), (92.21, 99.09))),
    ("TWO", 165.60, 172.38, ((154.91, 161.76), (176.22, 183.10))),
):
    word(text, x0, 226.72, x1, 229.33, color=INK, font=HEAD)
    for a, b in bars:
        bar(a, 226.87, b, 229.18, INK, "black bar beside the word")
for x in (85.0, 169.0):
    for y, reach in ((239.79, 13.82), (250.79, 11.0), (261.80, 13.82), (272.80, 11.0), (283.80, 13.82)):
        for s in (-1, 1):
            a, b = x + s * reach, x + s * 2.79
            stroke([[min(a, b), y], [max(a, b), y]], 0.38, "fader scale", INK)
for x, a, b in (
    (106.25, 312.22, 339.86),
    (116.62, 315.07, 337.04),
    (127.0, 312.22, 339.86),
    (137.38, 315.07, 337.04),
    (147.75, 312.22, 339.86),
):
    stroke([[x, a], [x, 323.25]], 0.39, "crossfader scale, behind the slot, printed on the crossfader plate", INK, level=0.01)
    stroke(
        [[x, 328.84], [x, b]], 0.39, "crossfader scale, in front of the slot, printed on the crossfader plate", INK, level=0.01
    )

# marks at the edges: a word or sign and a tick to the edge, for the sockets below
EDGE = "tick to the edge of the plate, over "
word("POWER", 215.08, 3.33, 224.89, 5.36, font=WIDE_)
stroke([[219.99, 0.0], [219.99, 2.49]], 0.36, EDGE + "the power switch")
word("MIC", 185.84, 344.87, 190.39, 346.77, color=INK, font=WIDE_)
word("AUX", 215.46, 344.89, 220.52, 346.75, color=INK, font=WIDE_)
for x, what in ((47.98, "the headphones sockets"), (188.0, "the microphone socket"), (217.98, "the AUX socket")):
    stroke([[x, 348.04], [x, 352.9]], 0.36, EDGE + what, INK)
P.print(
    "printed_path",
    [45.85, 343.6, 50.15, 346.3],
    "TOP_D",
    points=[
        [round(48.0 - 1.95 * math.cos(math.radians(a)), 2), round(345.75 - 1.95 * math.sin(math.radians(a)), 2)]
        for a in range(-15, 196, 15)
    ],
    line_mm=0.38,
    color=INK,
    note="headphones sign: the bow, open to the player",
)
for x0 in (46.25, 48.72):
    P.print(
        "printed_fill",
        [x0, 346.15, round(x0 + 0.95, 2), 347.96],
        "TOP_D",
        color=INK,
        corner_r=0.35,
        note="headphones sign: ear pad",
    )

# maker's and partner's marks: left blank
P.brand([193.0, 19.76, 220.6, 30.2], "TP", "model name KUT, champagne, fat letters")
P.brand([102.96, 299.42, 151.04, 307.09], "TOP_D", "maker's sign and name in a rounded frame, black on bare metal")
P.brand(
    [118.81, 256.24, 135.21, 267.36],
    "TOP_D",
    "crossfader maker's sign: black field with rounded corners, letters left open (partner logo)",
)

# ---- front wall, [x0, z0, x1, z1]
GILT = "#cbb79d"


def wword(text, x0, z0, x1, z1, face="front", src="FRONT_D", color=GILT, font=HEAD, tol=0.1, **kw):
    P.text(text, [round(x0, 2), round(z0, 2), round(x1, 2), round(z1, 2)], src, face=face, color=color, font=font, tol=tol, **kw)


wword("HEADPHONES", 47.10, 21.59, 64.34, 23.93)
wword("MIC", 185.64, 21.59, 190.39, 23.93)
wword("AUX", 215.34, 21.59, 220.62, 23.88)
P.brand([113.4, 35.5, 140.9, 46.0], "FRONT_D", "model name KUT, champagne, fat letters", face="front")
P.brand([104.28, 19.82, 149.72, 27.06], "FRONT_D", "maker's sign and name in a rounded frame, champagne", face="front")


# ---- rear wall, [x0, z0, x1, z1], x as on the top: seen from behind it runs from right to left
def rword(text, x0, z0, x1, z1, src="REAR_D", font=THIN, color=GILT, tol=0.12, **kw):
    wword(text, x0, z0, x1, z1, "rear", src, color, font, tol, **kw)


def rframe(x0, z0, x1, z1, wide, what):
    P.print("printed_frame", [x0, z0, x1, z1], "REAR_D", face="rear", line_mm=wide, corner_r=0.1, r=0.1, color=GILT, note=what)


rframe(36.25, 37.64, 90.79, 73.23, 0.33, "frame of channel 1")
rframe(93.89, 37.64, 148.43, 73.23, 0.33, "frame of channel 2")
rframe(161.31, 37.64, 183.89, 73.23, 0.33, "frame of the USB port")
rframe(184.80, 37.64, 208.33, 73.23, 0.23, "frame of MASTER 2")
rframe(137.78, 10.56, 197.25, 36.91, 0.31, "frame of MASTER 1")
rframe(110.50, 10.56, 137.10, 36.91, 0.31, "frame of BOOTH")
rframe(93.89, 10.56, 109.69, 36.91, 0.31, "frame of MIDI")
rframe(74.96, 10.56, 90.79, 36.91, 0.31, "frame of CONTROL")
stroke(
    [[230.62, 10.67], [230.62, 73.12], [209.04, 73.12], [209.04, 36.68], [205.61, 36.68], [205.61, 10.67], [230.62, 10.67]],
    0.22,
    "frame of the power switch, the clamp and the DC socket, wider below",
    GILT,
    "REAR_D",
    "rear",
)
for text, x0, x1, z0, z1, a, b in (
    ("POWER", 208.94, 230.63, 69.40, 73.23, 215.4, 224.7),
    ("MASTER 2", 184.83, 208.10, 69.40, 73.23, 186.1, 198.9),
    ("USB INTERFACE", 161.31, 183.89, 69.40, 73.23, 162.5, 182.9),
    ("CHANNEL 2", 93.89, 148.43, 69.40, 73.23, 114.6, 127.7),
    ("CHANNEL 1", 36.25, 90.79, 69.40, 73.23, 57.0, 69.8),
    ("BOOTH", 110.50, 137.10, 33.10, 36.91, 120.4, 127.2),
    ("MIDI", 93.89, 109.69, 33.10, 36.91, 99.0, 103.7),
    ("CONTROL", 74.96, 90.79, 33.10, 36.91, 77.4, 88.4),
):
    bar(x0, z0, x1, z1, GILT, f"bar behind the word {text}", "REAR_D", "rear")
    rword(
        text,
        a,
        z0 + 0.76,
        b,
        z1 - 0.77,
        "BA",
        HEAD,
        "#121213",
        0.3,
        note="letters left open in the bar, they show the black wall; box read from the photos, the height from the drawing",
    )
bar(193.44, 10.77, 197.25, 36.91, GILT, "upright bar behind the word MASTER 1 (BAL)", "REAR_D", "rear")
P.print(
    "printed_text",
    [194.22, 13.4, 196.47, 34.1],
    "BA",
    face="rear",
    text="MASTER 1 (BAL)",
    size_mm=2.25,
    text_size=3.15,
    rot_deg=90,
    color="#121213",
    font=HEAD,
    tol=0.4,
    note="turned a quarter: reads upward, letters 2.25 high across the bar, the word 20.7 long; the box is the true place on the wall",
)
stroke([[36.25, 65.35], [90.79, 65.35]], 0.33, "line under the names of the sockets", GILT, "REAR_D", "rear")
stroke([[93.89, 65.35], [148.43, 65.35]], 0.33, "line under the names of the sockets", GILT, "REAR_D", "rear")
stroke([[184.83, 65.35], [208.10, 65.35]], 0.23, "line under UNBALANCED", GILT, "REAR_D", "rear")
rword("OFF", 224.41, 63.07, 229.44, 65.10, font=WIDE_)
rword("ON", 210.38, 63.07, 213.99, 65.10, font=WIDE_)
rword("DC IN", 210.92, 15.92, 215.74, 17.52)
rword("UNBALANCED", 187.88, 66.32, 204.95, 68.43)
rword("8 x IN / 6 x OUT", 163.77, 58.52, 181.32, 60.63)
rword("24bit / 96 kHz", 165.96, 56.06, 179.27, 57.91)
for d in (0.0, 57.62):
    o = lambda v: round(v + d, 2)
    for text, x0, x1 in (("USB IN", 81.60, 89.65), ("LINE", 68.14, 73.58), ("PHONO", 52.24, 61.38), ("GND", 39.56, 45.15)):
        rword(text, o(x0), 66.32, o(x1), 68.43)
    rword("SOURCE", o(81.65), 51.51, o(89.60), 53.09)
    rword("PH", o(87.34), 38.84, o(89.78), 40.36)
    rword("LN", o(81.35), 38.84, o(83.60), 40.36)
    rword("CONTROL", o(37.66), 38.76, o(46.88), 40.34)
    rword("L", o(63.17), 58.12, o(64.45), 60.10, font=WIDE_)
    rword("R", o(63.05), 44.12, o(64.57), 46.10, font=WIDE_)
    stroke([[o(85.87), 46.61], [o(85.87), 50.93]], 0.2, "line from the word SOURCE to its switch", GILT, "REAR_D", "rear")
    x = o(42.49)
    P.print(
        "printed_lines",
        [round(x - 2.49, 2), 52.6, round(x + 2.49, 2), 55.42],
        "REAR_D",
        face="rear",
        points=[
            [x, 55.42, x, 54.0],
            [x - 2.49, 53.97, x + 2.49, 53.97],
            [x - 1.5, 53.36, x + 1.5, 53.36],
            [x - 0.51, 52.75, x + 0.51, 52.75],
        ],
        line_mm=0.28,
        color=GILT,
        note="earth sign under the GND post, which hides its upper part from above",
    )
rword("L", 194.05, 58.12, 195.35, 60.10, font=WIDE_)
rword("R", 194.05, 44.12, 195.55, 46.10, font=WIDE_)
rword("L", 116.14, 14.17, 117.44, 16.15, font=WIDE_)
rword("R", 130.03, 14.17, 131.53, 16.15, font=WIDE_)
rword("L", 141.39, 14.17, 142.69, 16.15, font=WIDE_)
rword("R", 168.37, 14.17, 169.87, 16.15, font=WIDE_)
rword("ALL CONTROLS", 94.55, 25.35, 108.82, 26.92)
rword("FADER START", 76.46, 25.35, 88.66, 26.92)
for d in (0.0, 19.0):
    rword("OFF", round(83.78 + d, 2), 16.94, round(87.39 + d, 2), 18.39, font=WIDE_)
    rword("ON", round(78.62 + d, 2), 16.89, round(81.19 + d, 2), 18.36, font=WIDE_)
# pin plan of the XLR plugs
CX, CZ = 152.36, 42.70
P.print(
    "printed_arc",
    [149.65, 39.98, 155.08, 45.42],
    "REAR_D",
    face="rear",
    centre=[CX, CZ],
    r_outer=2.72,
    w_centre=0.36,
    w_ends=0.36,
    arcs=[dict(a0=0, a1=360)],
    color=GILT,
    note="pin plan of the XLR plugs: outer ring",
)
for u, v in ((0, 1.43), (1.45, 0), (0, -1.41)):
    P.print(
        "printed_arc",
        [round(CX + u - 0.7, 2), round(CZ + v - 0.7, 2), round(CX + u + 0.7, 2), round(CZ + v + 0.7, 2)],
        "REAR_D",
        face="rear",
        centre=[round(CX + u, 2), round(CZ + v, 2)],
        r_outer=0.7,
        w_centre=0.36,
        w_ends=0.36,
        arcs=[dict(a0=0, a1=360)],
        color=GILT,
        note="pin plan: one pin",
    )
P.print(
    "printed_lines",
    [CX - 0.18, CZ - 3.15, CX + 3.18, CZ + 3.17],
    "REAR_D",
    face="rear",
    points=[[CX, CZ + 1.9, CX, CZ + 3.1], [CX, CZ - 1.9, CX, CZ - 3.1], [CX + 1.9, CZ, CX + 3.1, CZ]],
    line_mm=0.35,
    color=GILT,
    note="pin plan: short lines from the pins to their names",
)
rword("1 GND", 150.71, 45.98, 153.99, 46.89, font=WIDE_)
rword("2 HOT", 150.74, 38.53, 153.99, 39.45, font=WIDE_)
rword("3 COLD", 155.88, 42.27, 159.91, 43.16, font=WIDE_)
rword("BATTLE FX MIXER WITH USB-INTERFACE", 161.18, 78.44, 231.04, 81.54, font=HEAD)
rword("DESIGNED BY RELOOP GERMANY", 66.78, 80.65, 108.57, 82.48, font=WIDE_)
rword("www.reloop.com", 87.84, 77.35, 108.83, 79.48, font=WIDE_)
rword("ASSEMBLED IN CHINA", 90.08, 74.86, 108.72, 76.13, font=WIDE_)
P.brand([112.10, 75.77, 148.35, 81.56], "REAR_D", "maker's sign and name in a rounded frame, champagne", face="rear")
P.brand([51.49, 28.70, 72.93, 36.91], "REAR_D", "model name KUT, champagne, fat letters", face="rear")
P.brand([164.13, 61.93, 181.07, 68.31], "REAR_D", "USB sign with its three letters, champagne", face="rear")
P.brand([25.28, 71.76, 33.28, 79.76], "REAR_D", "approval sign: PS over E in a ring", face="rear")
P.brand([24.90, 63.35, 33.63, 69.78], "REAR_D", "approval sign: CE", face="rear")
P.print(
    "printed_lines",
    [25.02, 52.76, 33.53, 61.34],
    "REAR_D",
    face="rear",
    points=[
        [25.15, 61.2, 33.4, 52.9],
        [33.4, 61.2, 25.15, 52.9],
        [26.9, 59.75, 31.52, 59.75],
        [27.35, 59.6, 27.8, 54.3],
        [31.1, 59.6, 30.6, 54.0],
        [28.4, 54.0, 30.6, 54.0],
        [28.6, 60.65, 29.8, 60.65],
    ],
    line_mm=0.29,
    color=GILT,
    tol=0.2,
    note="crossed-out bin on wheels, for separate disposal",
)
P.print(
    "printed_arc",
    [27.26, 53.47, 28.65, 54.87],
    "REAR_D",
    face="rear",
    centre=[27.95, 54.17],
    r_outer=0.7,
    w_centre=0.3,
    w_ends=0.3,
    arcs=[dict(a0=0, a1=360)],
    color=GILT,
    note="wheel of the bin",
)
bar(25.61, 49.35, 32.74, 51.21, GILT, "bar under the bin", "REAR_D", "rear")
P.print(
    "printed_icon",
    [34.67, 13.38, 38.69, 18.39],
    "REAR_D",
    face="rear",
    icon="padlock with a K",
    outlines=[
        [[34.67, 13.38], [38.69, 13.38], [38.69, 16.53], [34.67, 16.53], [34.67, 13.38]],
        [
            [35.26, 16.5],
            [35.28, 17.3],
            [35.49, 17.75],
            [35.82, 18.13],
            [36.27, 18.34],
            [36.68, 18.39],
            [37.04, 18.34],
            [37.52, 18.1],
            [37.88, 17.78],
            [38.08, 17.2],
            [38.1, 16.5],
            [37.6, 16.5],
            [37.6, 17.1],
            [37.3, 17.65],
            [36.7, 17.88],
            [36.1, 17.7],
            [35.76, 17.1],
            [35.76, 16.5],
            [35.26, 16.5],
        ],
    ],
    color=GILT,
    tol=0.15,
    note="padlock sign under the security slot, a dark K on its body",
)
P.print(
    "printed_text",
    [35.8, 13.8, 37.6, 16.1],
    "REAR_D",
    face="rear",
    text="K",
    size_mm=2.3,
    text_size=3.2,
    color="#121213",
    font=HEAD,
    tol=0.3,
    note="dark letter on the padlock",
)

# all wall prints lie on the case, which stands back from the edge of the plate: level counts from that edge, minus = behind it
for face_, depth in (("front", float(Y1) - float(D)), ("rear", -float(Y0))):
    for q in P.prints[face_]:
        q["level"] = round(depth, 2)
