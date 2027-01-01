# ---- 5. printing -----------------------------------------------------------------------------------------------------------
# every word stands in the box that was read round its letters on the straight picture laid flat (15 px per mm); prints lie 0.3 mm to the right of the pieces
CLEAR = "left clear in the black print, lit from below"


def word(text, x0, y0, x1, y1, color=PRINT, **k):
    P.text(text, [x0, y0, x1, y1], "TP", color=color, **k)


def line(pts, wide, what, color=PRINT, kind="printed_line", face="top", src="TP", **k):
    x, y = [float(p[0]) for p in pts], [float(p[1]) for p in pts]
    P.print(
        kind,
        [round(min(x) - wide / 2, 2), round(min(y) - wide / 2, 2), round(max(x) + wide / 2, 2), round(max(y) + wide / 2, 2)],
        src,
        face=face,
        points=[[round(u, 2), round(v, 2)] for u, v in zip(x, y)],
        line_mm=wide,
        color=color,
        note=what,
        **k,
    )


def dots(pts, dia, what, color=PRINT, face="top", src="TP"):
    x, y = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_dots",
        [round(min(x) - dia / 2, 2), round(min(y) - dia / 2, 2), round(max(x) + dia / 2, 2), round(max(y) + dia / 2, 2)],
        src,
        face=face,
        points=[[round(u, 2), round(v, 2)] for u, v in pts],
        dot_mm=dia,
        color=color,
        note=what,
    )


SECOND = 73.26  # right half of the print against the left half (rings, words, frames)
# ---- dot fields: pitch 0.968 across, 0.777 along (0.782 at the rear), dots 0.57
PX, FD = 0.968, 0.57
for n, x0, cutx in ((1, 5.70, 1), (2, 85.57, -1)):
    w0, w1, y0, y1 = ((22.0, 32.8, 10.6, 14.5), (95.1, 106.2, 10.5, 14.4))[n - 1]
    pts = []
    for j in range(9):
        for i in range(40):
            k = i if cutx > 0 else 39 - i
            u, v = x0 + PX * i, 9.0 + 0.782 * j
            if k + j < 2 or (w0 < u < w1 and y0 < v < y1):
                continue  # corner cut off by two dots; room for the word
            pts.append((u, v))
    dots(pts, FD, f"halftone field behind CH-{n}, 40 x 9 dots, one corner cut", DIM)
for n, x0, c_, led, fx in ((1, 5.54, 27.75, (11.24, 140.25), (44.0, 140.5)), (2, 83.08, 101.0, (84.56, 140.2), (117.2, 140.5))):
    pts = []
    words = [
        (18.3 + (n - 1) * SECOND, 38.0 + (n - 1) * SECOND, 139.7, 142.9),
        (16.6 + (n - 1) * SECOND, 22.0 + (n - 1) * SECOND, 166.7, 169.0),
        (33.1 + (n - 1) * SECOND, 38.9 + (n - 1) * SECOND, 166.7, 169.0),
        (41.4 + (n - 1) * SECOND, 47.0 + (n - 1) * SECOND, 145.0, 147.4),
    ]
    for j in range(48):
        for i in range(43):
            u, v = x0 + PX * i, 136.34 + 0.776 * j
            r_ = math.hypot(u - c_, v - 156.0)
            if (
                r_ < 10.5
                or abs(r_ - 11.42) < 0.42
                and v < 166.0
                or math.hypot(u - led[0], v - led[1]) < 1.6
                or math.hypot(u - fx[0], v - fx[1]) < 4.6
                or any(q0 < u < q1 and p0 < v < p1 for q0, q1, p0, p1 in words)
            ):
                continue
            if n == 1 and math.hypot(u - 51.5, v - 156.3) < 6.5 or n == 2 and math.hypot(u - 77.15, v - 156.3) < 6.5:
                continue
            pts.append((u, v))
    dots(pts, FD, f"halftone field of FILTER / FX, deck {n}, 43 x 48 dots, left out under words, arc, knob, key and lamp", DIM)
# ---- grey band with the disc round the TRACK SELECT knob
disc = [(64.5 + 14.27 * math.sin(math.radians(q)), 180.35 - 14.27 * math.cos(math.radians(q))) for q in range(0, 360, 4)]
dy = lambda y: math.degrees(math.acos((180.35 - y) / 14.27))
top_, low_ = dy(173.4), dy(187.33)
arc_ = lambda q0, q1: [
    (
        64.5 + 14.27 * math.sin(math.radians(q0 + (q1 - q0) * i / 24)),
        180.35 - 14.27 * math.cos(math.radians(q0 + (q1 - q0) * i / 24)),
    )
    for i in range(25)
]
outline = [(5.2, 173.4)] + arc_(-top_, top_) + [(124.05, 173.4), (124.05, 187.33)] + arc_(low_, 360 - low_) + [(5.2, 187.33)]
P.print(
    "printed_icon",
    [5.2, 166.08, 124.05, 194.62],
    "TP",
    icon="band with a disc in the middle",
    outline=[[round(u, 2), round(v, 2)] for u, v in outline],
    color=BAND,
    note="light grey field behind both LOAD keys and the TRACK SELECT knob; the hole of the knob leaves a ring 1.3 wide",
)
for n, pts, x0, x1, rot in (
    (1, [(9.1, 178.05), (9.1, 182.85), (6.8, 182.85), (6.8, 181.6), (5.87, 180.45), (6.8, 179.3), (6.8, 178.05)], 7.1, 8.9, -90),
    (
        2,
        [
            (120.15, 178.05),
            (120.15, 182.85),
            (122.45, 182.85),
            (122.45, 181.6),
            (123.38, 180.45),
            (122.45, 179.3),
            (122.45, 178.05),
        ],
        120.35,
        122.15,
        90,
    ),
):
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), 178.05, max(p[0] for p in pts), 182.85],
        "TP",
        icon="dark flag with a point toward the edge",
        outline=[list(p) for p in pts],
        color="#1e1e1e",
        note="behind the word TAB",
    )
    xm = (x0 + x1) / 2
    P.print(
        "printed_text",
        [xm - 2.1, 180.45 - 0.9, xm + 2.1, 180.45 + 0.9],
        "TP",
        text="TAB",
        size_mm=1.8,
        text_size=2.5,
        rot_deg=rot,
        color=BAND,
        note="turned a quarter: reads upward at the left, downward at the right; the box is given as if the word lay flat",
    )
# ---- both halves
RINGS = {"gain": 34.12, "high": 63.47, "mid": 93.78, "low": 124.09}
WORDS = {
    "gain": ("GAIN", 24.5, 31.3, 20.05, 22.05),
    "high": ("HIGH", 24.5, 31.3, 49.45, 51.4),
    "mid": ("MID", 25.4, 30.5, 79.85, 81.8),
    "low": ("LOW", 25.0, 30.8, 110.15, 112.1),
}
for n in (1, 2):
    dx, x = (n - 1) * SECOND, (27.88, 101.14)[n - 1]
    word(f"CH-{n}", *((22.2, 10.9, 32.5, 14.2), (95.3, 10.75, 106.0, 14.1))[n - 1], color="#e4e6e4")
    for k, y in RINGS.items():
        P.print(
            "printed_dots",
            [x - 10.77, y - 10.77, x + 10.77, y + 10.77],
            "TP",
            centre=[x, y],
            r_mm=10.27,
            dot_mm=1.0,
            angles_deg=[-150 + 30 * i for i in range(11)],
            color=PRINT,
            note="eleven dots, 30 degrees apart, from -150 to +150",
        )
        t_, x0, x1, y0, y1 = WORDS[k]
        word(t_, round(x0 + dx, 2), y0, round(x1 + dx, 2), y1)
        if k == "gain":
            word("-∞", round(18.3 + dx, 2), round(y + 9.95, 2), round(22.7 + dx, 2), round(y + 11.45, 2))
        else:
            word(
                "min",
                round(18.2 + dx, 2),
                round(y + 9.55, 2),
                round(22.7 + dx, 2),
                round(y + 11.55, 2),
                note="round thin letters; the box holds the dot of the i",
            )
        word(
            "max",
            round(32.7 + dx, 2),
            round(y + 10.0, 2),
            round(37.75 + dx, 2),
            round(y + 11.55, 2),
            note="round thin letters, height of small letters",
        )
    ex = (n - 1) * 24.74
    word("MODE", 49.1 + ex, 45.3, 55.45 + ex, 46.95)
    line(
        [[46.2 + ex, 47.7], [46.2 + ex, 46.6], [46.4 + ex, 46.15], [46.85 + ex, 46.0], [48.8 + ex, 46.0]],
        0.25,
        "bracket from MODE to T",
        kind="printed_path",
    )
    line(
        [[55.95 + ex, 46.0], [57.6 + ex, 46.0], [58.05 + ex, 46.15], [58.25 + ex, 46.6], [58.25 + ex, 47.7]],
        0.25,
        "bracket from MODE to C",
        kind="printed_path",
    )
    for i, (k, t_, x1, y0) in enumerate(
        (
            ("half", "HALF LOOP", 54.75, 73.3),
            ("double", "DOUBLE LOOP", 57.75, 90.25),
            ("grid", "SET GRID", 52.9, 107.15),
            ("gotobeg", "GO TO BEG.", 55.3, 124.0),
        )
    ):
        P.print(
            "printed_frame",
            T[f"frame_{k}{n}"].rect,
            "TP",
            line_mm=0.25,
            corner_r=0.0,
            color=DIM,
            note="thin frame: second function of the key, with SHIFT",
        )
        word(t_, 44.2 + ex, y0, round(x1 + ex, 2), y0 + 1.48, color=DIM)
    word("FILTER / FX", (18.5, 91.8)[n - 1], 139.9, (37.8, 111.1)[n - 1], 142.7, color="#e4e6e4")
    P.print("printed_frame", T[f"frame_sel{n}"].rect, "TP", line_mm=0.22, corner_r=0.0, color=DIM, note="thin frame")
    word("SEL", 42.5 + dx, 145.55, 45.95 + dx, 147.05, color=DIM)
    cx = (27.75, 101.0)[n - 1]
    P.print(
        "printed_arc",
        [cx - 11.6, 144.4, cx + 11.6, 167.6],
        "TP",
        centre=[cx, 156.0],
        r_outer=11.6,
        w_centre=0.35,
        w_ends=0.35,
        arcs=[dict(a0=-150, a1=150)],
        color=BLUE,
        r=11.42,
        line_mm=0.35,
        from_deg=120,
        to_deg=420,
        note="light blue arc, open toward the player; from_deg and to_deg are the same arc counted from the right, clockwise",
    )
    word("LPF", (16.8, 90.0)[n - 1], 166.9, (21.8, 95.0)[n - 1], 168.85, color=BLUE)
    word("HPF", (33.3, 106.5)[n - 1], 166.9, (38.75, 111.95)[n - 1], 168.85, color=BLUE)
    P.print(
        "printed_frame",
        T[f"frame_prev{n}"].rect,
        "TP",
        line_mm=0.25,
        corner_r=0.0,
        color=DIM,
        note="thin frame: second function of the key, with SHIFT",
    )
    word(("PREVIEW", "QUEUE")[n - 1], (23.8, 98.0)[n - 1], 203.5, (32.0, 104.65)[n - 1], 205.1, color=DIM)
    P.print("printed_frame", T[f"frame_fs{n}"].rect, "TP", line_mm=0.25, corner_r=0.0, color=DIM, note="thin frame")
    word("FADER START", (21.5, 95.2)[n - 1], 278.2, (33.9, 107.55)[n - 1], 279.7, color=DIM)
    A, B_, C_, E_ = ((13.7, 26.3, 28.85, 41.9), (87.3, 99.9, 102.4, 115.35))[n - 1]
    for i in range(11):
        y = 226.38 + 4.417 * i
        for u, v in ((A, B_), (C_, E_)):
            line(
                [[u, y], [v, y]], 0.45 if i in (0, 10) else 0.25, f"fader scale, figure {10 - i}", PRINT if i in (0, 10) else DIM
            )
        mid_, half = (46.65, 82.75)[n - 1], 1.25 if i == 0 else 0.4 if i == 9 else 0.72
        word(
            str(10 - i),
            round(mid_ - half, 2),
            round(y - 0.97, 2),
            round(mid_ + half, 2),
            round(y + 0.97, 2),
            note="thin round figures",
        )
# ---- middle
word("MASTER", 57.95, 19.65, 71.1, 22.25)
word("-∞", 54.6, 42.2, 59.1, 43.7)
word("max", 69.35, 42.25, 74.4, 43.8, note="round thin letters, height of small letters")
word("CUE VOL", 47.5, 147.5, 57.3, 149.4)
word("CUE MIX", 72.4, 147.5, 81.45, 149.4)
word("0", 48.0, 163.3, 49.15, 164.8)
word("10", 54.35, 163.3, 56.5, 164.8)
word("CUE", 71.45, 163.3, 75.6, 164.8)
word("MST", 78.3, 163.3, 82.4, 164.8)
line([[61.1, 156.48], [67.35, 156.48]], 0.38, "short line between the two headphone knobs")
word("HOLD", 56.8, 196.1, 62.0, 197.8, color=DIM)
word("T", 62.7, 196.1, 64.0, 197.8, color="#e4e6e4", note="bold")
word("TO SEEK", 64.6, 196.1, 72.4, 197.8, color=DIM)
for t_, x0, x1, y0 in (
    ("OVR", 62.5, 66.7, 233.6),
    ("4", 64.05, 65.1, 240.7),
    ("0", 63.95, 65.25, 247.7),
    ("-6", 63.65, 65.55, 254.8),
    ("-24", 63.05, 66.1, 261.8),
):
    word(t_, x0, y0, x1, y0 + 1.5)
for x, l0, l1 in (
    (41.88, 282.9, 306.8),
    (53.08, 285.7, 303.9),
    (64.32, 282.9, 306.8),
    (75.47, 285.7, 303.9),
    (86.68, 282.9, 306.8),
):
    line([[x, l0], [x, 292.0]], 0.4, "crossfader scale, behind the slot")
    line([[x, 297.65], [x, l1]], 0.4, "crossfader scale, in front of the slot")
word("LED METER", 11.1, 302.5, 22.1, 304.15)
word("MST", 11.1, 305.0, 14.95, 306.45, color=DIM)
word("PFL", 19.1, 305.0, 22.35, 306.45, color=DIM)
dots([(14.53, 307.27), (19.2, 307.27)], 0.95, "one dot for each place of the switch in the front wall")


def headphones(cx, cy, w, h):
    "outline of the headphone sign: a bow with two cups"
    R0, R1 = w / 2, w / 2 - 0.12 * w
    top = cy - h / 2 + R0
    bow = [(cx + R0 * math.sin(math.radians(q)), top - R0 * math.cos(math.radians(q))) for q in range(-115, 116, 10)]
    back = [(cx + R1 * math.sin(math.radians(q)), top - R1 * math.cos(math.radians(q))) for q in range(115, -116, -10)]
    cup = lambda s: [
        (cx + s * w * u, cy + h * v)
        for u, v in ((0.13, 0.08), (0.27, 0.06), (0.36, 0.12), (0.30, 0.42), (0.24, 0.5), (0.13, 0.5))
    ]
    r2 = lambda L: [[round(u, 2), round(v, 2)] for u, v in L]
    return [r2(bow + back), r2(cup(-1)), r2(cup(1))]


P.print(
    "printed_icon",
    [108.9, 302.45, 113.9, 307.6],
    "TP",
    icon="headphones",
    outlines=headphones(111.4, 305.0, 5.0, 5.15),
    color=PRINT,
    note="shows where the headphone socket is; a short stroke leads from it to the edge",
)
line([[111.4, 307.75], [111.4, 308.6]], 0.3, "stroke below the headphone sign")
P.brand([47.4, 9.0, 80.9, 15.4], "TP", "product name in the maker's own lettering")
P.brand([49.0, 214.3, 79.8, 221.4], "TP", "software partner logo")
P.brand([49.1, 274.2, 79.85, 279.6], "TP", "maker logo")
# ---- on the keys
KP, KR, KL, KC, KM, KF = 2.76, 1.56, 1.56, 1.41, 2.76, 1.56
for n in (1, 2):
    for i, (t_, w_) in enumerate((("LOOP", 10.4), ("SYNC", 10.2), ("CUE", 8.0), ("PLAY", 9.4))):
        q = T[f"pad{n}_{i}"]
        x, y = float(q.x), float(q.y)
        P.text(t_, [x - 8.15, y - 4.1, x - 8.15 + w_, y - 1.35], "TP", color=GREEN, level=KP, note=CLEAR + "; bold wide letters")
        P.print(
            "printed_box",
            [x + 2.95, y - 0.65, x + 8.35, y + 3.4],
            "TP",
            text=f"C{i + 1}",
            text_color="#1c1c18",
            size_mm=2.2,
            corner_r=0.15,
            color=GREEN,
            level=KP,
            note="clear box with dark letters",
        )
    q = T[f"t{n}"]
    P.text(
        "T", [float(q.x) - 1.2, float(q.y) - 1.45, float(q.x) + 1.2, float(q.y) + 1.45], "TP", color=GREEN, level=KM, note=CLEAR
    )
    q = T[f"c{n}"]
    P.print(
        "printed_box",
        [float(q.x) - 2.2, float(q.y) - 1.8, float(q.x) + 2.2, float(q.y) + 1.8],
        "TP",
        text="C",
        text_color="#1c1c18",
        size_mm=2.2,
        color=ORANGE,
        level=KM,
        note="clear box with a dark letter",
    )
    q = T[f"fx{n}"]
    P.text(
        "FX",
        [float(q.x) - 1.5, float(q.y) - 1.0, float(q.x) + 1.4, float(q.y) + 1.0],
        "TP",
        color="#e6f0ff",
        level=KF,
        note=CLEAR,
    )
    q = T[f"load{n}"]
    P.text(
        "LOAD",
        [float(q.x) - 5.15, float(q.y) - 1.45, float(q.x) + 5.1, float(q.y) + 1.45],
        "TP",
        color=WHITE,
        level=KL,
        note=CLEAR,
    )
    q = T[f"cue{n}"]
    P.print(
        "printed_icon",
        [float(q.x) - 3.0, float(q.y) - 2.9, float(q.x) + 3.0, float(q.y) + 3.4],
        "TP",
        icon="headphones",
        outlines=headphones(float(q.x), float(q.y) + 0.25, 6.0, 6.3),
        color="#ffd35a",
        level=KC,
        note=CLEAR,
    )
q = T["shift"]
P.text(
    "SHIFT", [float(q.x) - 3.2, float(q.y) - 1.05, float(q.x) + 3.2, float(q.y) + 1.05], "TP", color=WHITE, level=KR, note=CLEAR
)
q = T["back"]
P.text("BACK", [float(q.x) - 3.4, float(q.y) + 0.6, float(q.x) + 3.4, float(q.y) + 2.8], "TP", color=WHITE, level=KR, note=CLEAR)
bx, by = float(q.x), float(q.y)
line(
    [
        [bx - 1.0, by + 0.1],
        [bx + 0.9, by + 0.1],
        [bx + 1.45, by - 0.35],
        [bx + 1.45, by - 0.75],
        [bx + 0.9, by - 1.2],
        [bx - 0.9, by - 1.2],
    ],
    0.45,
    "arrow of BACK: turns round to the left",
    WHITE,
    kind="printed_path",
    level=KR,
)
line(
    [[bx - 0.55, by - 1.85], [bx - 1.25, by - 1.2], [bx - 0.55, by - 0.55]],
    0.45,
    "head of the arrow",
    WHITE,
    kind="printed_path",
    level=KR,
)


# ---- rear wall, x in plan, z above the desk
def rear(text, x0, z0, x1, z1, **k):
    P.text(text, [x0, rz_(z0), x1, rz_(z1)], "BA", face="rear", color=PRINT, **k)


rear("iOS Connection", 9.2, -19.85, 31.1, -17.35)
rear("USB", 39.4, -19.95, 45.7, -17.4)
rear("MASTER OUT", 60.25, -20.4, 80.4, -17.85)
rear("DC IN", 94.0, -18.75, 99.0, -17.3)
rear("POWER", 107.05, -20.7, 118.75, -18.2)
rear("12V", 99.7, -22.3, 102.6, -20.95)
rear("1.5A", 90.55, -22.2, 94.1, -20.85)
rear("ON", 104.55, -8.7, 106.75, -7.45)
rear("OFF", 104.25, -11.8, 107.0, -10.55)
box_ = lambda x0, z0, x1, z1, what: P.print("printed_box", [x0, rz_(z0), x1, rz_(z1)], "BA", face="rear", color=PRINT, note=what)
box_(104.25, -9.9, 106.95, -9.55, "sign for a pressed button: base line")
box_(104.95, -9.55, 106.25, -9.05, "sign for a pressed button: low block")
box_(104.2, -13.6, 106.9, -13.3, "sign for a released button: base line")
box_(104.9, -13.3, 106.35, -12.15, "sign for a released button: high block")
box_(94.45, -21.45, 98.95, -21.05, "direct current sign: upper bar")
for x0, x1 in ((94.45, 95.45), (96.25, 97.1), (98.0, 98.95)):
    box_(x0, -22.25, x1, -21.8, "direct current sign: lower dashes")
zc = rz_(-19.92)
line([[99.1, zc], [100.3, zc]], 0.28, "polarity sign: minus, outside contact", face="rear", src="BA")
line([[97.35, zc], [98.45, zc]], 0.28, "polarity sign: line from the ring", face="rear", src="BA")
line([[94.75, zc], [96.5, zc]], 0.28, "polarity sign: line from the middle", face="rear", src="BA")
line([[92.9, zc], [94.05, zc]], 0.28, "polarity sign: plus, bar across", face="rear", src="BA")
line([[93.47, zc - 0.58], [93.47, zc + 0.58]], 0.28, "polarity sign: plus, bar upright", face="rear", src="BA")
line(
    [[96.55 + 0.62 * math.sin(math.radians(q_)), zc + 0.62 * math.cos(math.radians(q_))] for q_ in range(-135, 136, 27)],
    0.25,
    "polarity sign: ring, open toward the plus",
    kind="printed_path",
    face="rear",
    src="BA",
)
dots([(96.55, zc)], 0.6, "polarity sign: middle contact", face="rear", src="BA")
# ---- front wall and ends
P.brand([46.45, fz(-15.65), 83.75, fz(-8.9)], "FR", "product name in the maker's own lettering", face="front")
P.brand([61.0, up(-22.5), 125.5, up(-8.7)], "AB1", "software partner logo; y from the rear edge, z above the desk", face="left")
P.brand([47.0, up(-20.7), 135.3, up(-7.1)], "PP+AB2", "maker logo; y from the rear edge, z above the desk", face="right")
P.print(
    "printed_icon",
    [36.8, up(-14.0), 40.3, up(-10.0)],
    "AB1",
    face="left",
    icon="padlock with a K",
    outlines=[
        [[36.9, up(-14.0)], [40.2, up(-14.0)], [40.2, up(-11.4)], [36.9, up(-11.4)]],
        [
            [37.5, up(-11.4)],
            [37.5, up(-10.7)],
            [38.0, up(-10.15)],
            [38.55, up(-10.0)],
            [39.1, up(-10.15)],
            [39.6, up(-10.7)],
            [39.6, up(-11.4)],
            [39.15, up(-11.4)],
            [39.15, up(-10.8)],
            [38.55, up(-10.45)],
            [37.95, up(-10.8)],
            [37.95, up(-11.4)],
        ],
    ],
    color=PRINT,
    note="sign above the security slot, a dark K on the body of the lock",
)
