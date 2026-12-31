# ---- 5. printing -----------------------------------------------------------------------------------------------------------
# every word stands in the box that was read round its letters in the drawing; colours come from the photos
DIM, FLAG, DARK, RED = "#c6c7c9", "#9da3a7", "#17171a", "#ff3a28"
CAP_Z, FX_Z, GLASS_Z = 1.9, 2.95, 0.3  # words on the CUE keys, on the FX ON key and in the display
blue_words = {f"t_{k}{n}" for k in ("filter", "lpf", "hpf") for n in (1, 2, 3, 4)}
turned_words = {"t_mic_level", "t_mic_eq"}
box_words = {"t_kill_box"}
cap_words = {f"t_cue{n}" for n in (1, 2, 3, 4)} | {"t_cue_mic", "t_cue_m", "t_cue_fx"}
key_words = {"t_key_fx", "t_key_on"}
flag_words = {"t_flag1", "t_flag2", "t_flag3", "t_flag4", "t_flagm"}
skip = {f"t_vu{n}_0" for n in (1, 2, 3, 4)}  # the same word as t_peak1 to t_peak4
for i, q in T.F.items():
    if q["kind"] != "text" or not i.startswith("t_") or i in skip | turned_words | box_words | flag_words:
        continue
    kw = (
        dict(color=BLUE)
        if i in blue_words
        else (
            dict(color=AMBER, level=CAP_Z, note="left clear in the black print, lit from below")
            if i in cap_words
            else (
                dict(color="#f7a51e", level=FX_Z, note="left clear in the black print, lit from below")
                if i in key_words
                else (
                    dict(color=DIM, note="thinner letters than X and ASSIGN beside it")
                    if i == "t_xf_fader"
                    else dict(color=PRINT)
                )
            )
        )
    )
    if i in ("t_beat", "t_bpm_adjust", "t_hold_+_turn_time", "t_bpm_tap", "t_xf_x", "t_xf_assign", "t_beatfx"):
        kw["note"] = {
            "t_beat": "between the two arrow keys",
            "t_beatfx": "FX is light blue on the shop's unit of the first printing, light grey in the maker's pictures",
        }.get(i, "thin letters" if i in ("t_bpm_adjust", "t_hold_+_turn_time", "t_bpm_tap") else "bold letters")
    P.text(q["text"], T[i], **kw)
for i in sorted(turned_words):  # these two read downward: the box is given as if the word lay flat, then turned about its middle
    q = T[i]
    L, S = q.h / 2, q.w / 2
    P.print(
        "printed_text",
        [q.x - L, q.y - S, q.x + L, q.y + S],
        "TOP",
        text=T.F[i]["text"],
        size_mm=q.w,
        text_size=round(float(q.w) / 0.716, 2),
        rot_deg=90,
        color=PRINT,
        note="turned a quarter clockwise, reads downward",
    )
white_box = lambda q, word: P.print(
    "printed_box",
    q.rect,
    "TOP",
    text=word,
    text_color=DARK,
    color=PRINT,
    size_mm=round(float(q.h) * 0.62, 2),
    note="dark letters on a white field",
)
for n in (1, 2, 3, 4):
    for k in ("high", "mid", "low"):
        white_box(T[f"b_inf_{k}{n}"], "-∞")
    white_box(T[f"b_kill{n}"], "KILL")
white_box(T["t_kill_box"], "KILL")
FLAGS = ("flag1", "flag2", "flag3", "flag4", "flagm")
for k in FLAGS:
    q = T["t_" + k]
    P.print(
        "printed_box",
        T[k].rect,
        "TOP",
        color=FLAG,
        corner_r=1.0,
        note="grey flag at the top of the channel line; its left edge runs on as the line",
    )
    P.print(
        "printed_text",
        q.rect,
        "TOP",
        text=T.F["t_" + k]["text"],
        size_mm=q.h,
        color=DARK,
        note="dark figure on the grey flag, open technical letters",
    )
# fields filled with small dots
for k in ("mic", "cue", "master", "start", "beat", "eq", "ch", "filter"):
    P.print(
        "printed_pattern",
        T["strip_" + k].rect,
        "TOP",
        step_mm=0.70,
        dot_mm=0.30,
        color="#77797c",
        note="square raster of small light dots, 0.70 mm from middle to middle; words, arcs and flags lie on it",
    )
# scale dots and arcs round the knobs
ROUND = [-150, -100, -50, 0, 50, 100, 150]


def ring(q, r, angles, what, dot=0.94, color=PRINT):
    P.print(
        "printed_dots",
        [q.x - r, q.y - r, q.x + r, q.y + r],
        "TOP",
        centre=[q.x, q.y],
        r_mm=r,
        dot_mm=dot,
        angles_deg=angles,
        color=color,
        note=what,
    )


for k in [f"k_{a}{n}" for n in (1, 2, 3, 4) for a in ("gain", "high", "mid", "low")] + [
    "k_mic1",
    "k_mic2",
    "k_mic_high",
    "k_mic_low",
    "k_cue_eq",
    "k_cue_mix",
    "k_cue_level",
    "k_bal",
    "k_booth",
]:
    ring(T[k], 9.47, ROUND, "seven dots, 50 degrees apart")
ring(T["k_time"], 11.13, [22.5 * i for i in range(16)], "sixteen dots all round")
for k, col in [(f"k_filter{n}", BLUE) for n in (1, 2, 3, 4)] + [("k_master", PRINT), ("k_level", PRINT)]:
    q = T[k]
    P.print(
        "printed_arc",
        [q.x - 11.74, q.y - 11.74, q.x + 11.74, q.y + 11.74],
        "TOP",
        centre=[q.x, q.y],
        r_outer=11.74,
        w_centre=0.48,
        w_ends=0.48,
        arcs=[dict(a0=-149.7, a1=149.7)],
        color=col,
        r=11.5,
        line_mm=0.48,
        from_deg=120.3,
        to_deg=419.7,
        note="from_deg and to_deg are the same arc counted from the right, clockwise",
    )
    if k.startswith("k_filter"):
        ring(q, 11.5, [0], "dot in the middle of the arc", 0.95, BLUE)


def rays(q, angles, what):
    for a in angles:
        s, c_ = math.sin(math.radians(a)), -math.cos(math.radians(a))
        (x0, y0), (x1, y1) = ((q.x + r * s, q.y + r * c_) for r in (9.33, 11.75))
        m = [(x0 + x1) / 2, (y0 + y1) / 2]
        P.print(
            "printed_line",
            [m[0] - 0.38, m[1] - 1.21, m[0] + 0.38, m[1] + 1.21],
            "TOP",
            points=[[x0, y0], [x1, y1]],
            line_mm=0.76,
            rot_deg=a,
            color=PRINT,
            note=what,
        )


rays(
    T["k_beatfx"],
    [-165, -135, -105, -75, -45, -15, 15, 45, 75],
    "tick of the effect scale, 30 degrees apart; the box is given upright, then turned about its middle",
)
rays(
    T["k_chsel"],
    [-120, -90, -60, -30, 0, 30, 60, 90],
    "tick of the channel scale, 30 degrees apart; the box is given upright, then turned about its middle",
)
P.print(
    "printed_dots",
    [271.85, 178.95, 297.45, 179.85],
    "TOP",
    points=[[272.3, 179.4], [277.6, 179.4], [291.7, 179.4], [297.0, 179.4]],
    dot_mm=0.9,
    color=PRINT,
    note="end dots of the two fader curve trimmers",
)


# lines and brackets
def line(pts, wide, what, color=PRINT, kind="printed_lines", **k):
    x, y = [float(p[0]) for p in pts], [float(p[1]) for p in pts]
    P.print(
        kind,
        [min(x) - wide / 2, min(y) - wide / 2, max(x) + wide / 2, max(y) + wide / 2],
        "TOP",
        points=[[round(a, 2), round(b, 2)] for a, b in zip(x, y)],
        line_mm=wide,
        color=color,
        note=what,
        **k,
    )


single = lambda *a, **k: line(*a, kind="printed_line", **k)
CH = [T[f"k_gain{n}"].x - T["k_gain1"].x for n in (1, 2, 3, 4)]
flag_foot = lambda k: float(T[k].y0) + 0.5
LINES = [50.08, 94.03, 138.05, 182.0, 226.0]
for i, x in enumerate(LINES):
    top = flag_foot(FLAGS[i])
    if i == 0:
        line(
            [[x, top], [x, 296.8], [x + 0.73, 298.6], [x + 2.5, 299.32], [86.1, 299.32]],
            0.72,
            "channel line: down from the flag, round the corner, along the front; it ends at the next channel",
            FLAG,
        )
    elif i == 4:
        line(
            [
                [x, top],
                [x, 296.8],
                [x - 0.73, 298.6],
                [x - 2.5, 299.32],
                [219.0, 299.32],
                [184.5, 299.32],
                [182.73, 298.6],
                [182.0, 296.8],
                [182.0, 296.3],
            ],
            0.72,
            "last channel line: down from the flag, round the corner to the left, along the front of channel 4 and up again",
            FLAG,
        )
    else:
        single([[x, top], [x, 238.0]], 0.72, "channel line, stops above the fader figures", FLAG)
        if i < 3:
            line(
                [[x, 296.3], [x, 296.8], [x + 0.73, 298.6], [x + 2.5, 299.32], [[130.1, 174.1][i - 1], 299.32]],
                0.72,
                "channel line goes on below the fader figures and turns to the right",
                FLAG,
            )


def bracket(pts, what, wide=0.5):
    line(pts, wide, what)


for n, dx in enumerate(CH, 1):
    dx = float(dx)
    bracket(
        [[59.04 + dx, 17.56], [59.04 + dx, 20.4], [59.7 + dx, 20.9], [61.46 + dx, 20.9]],
        f"mark that leads from CD to the lever, channel {n}",
    )
    bracket(
        [[85.1 + dx, 17.46], [85.1 + dx, 20.4], [84.44 + dx, 20.9], [82.7 + dx, 20.9]],
        f"mark that leads from {'LINE' if n in (1, 4) else 'PHONO'} to the lever, channel {n}",
    )
    bracket(
        [[83.98 + dx, 86.86 + 0.25], [86.1 + dx, 87.11], [86.67 + dx, 87.7], [86.67 + dx, 115.54]],
        f"bracket that ties HIGH, MID and LOW together, upper half, channel {n}",
    )
    bracket(
        [[86.67 + dx, 121.4], [86.67 + dx, 148.5], [86.1 + dx, 149.09], [83.98 + dx, 149.09]],
        f"bracket that ties HIGH, MID and LOW together, lower half, channel {n}",
    )
    bracket(
        [[64.24 + dx, 320.58], [64.24 + dx, 318.0], [64.8 + dx, 317.39], [66.6 + dx, 317.39]],
        f"bracket of THRU, left, channel {n}",
    )
    bracket(
        [[77.5 + dx, 317.39], [79.3 + dx, 317.39], [79.89 + dx, 318.0], [79.89 + dx, 320.58]],
        f"bracket of THRU, right, channel {n}",
    )
bracket([[19.12, 77.32], [19.12, 74.2], [19.7, 73.59], [21.22, 73.59]], "bracket of SOURCE, left")
bracket([[34.92, 73.59], [36.5, 73.59], [37.06, 74.2], [37.06, 77.32]], "bracket of SOURCE, right")
bracket([[39.78, 98.59], [41.9, 98.59], [42.47, 99.2], [42.47, 103.28]], "bracket of MIC LEVEL, upper half")
bracket([[42.47, 120.52], [42.47, 124.5], [41.9, 125.11], [39.78, 125.11]], "bracket of MIC LEVEL, lower half")
bracket([[39.78, 151.53], [41.9, 151.53], [42.47, 152.1], [42.47, 159.3]], "bracket of MIC EQ, upper half")
bracket([[42.47, 170.32], [42.47, 177.5], [41.9, 178.11], [39.78, 178.11]], "bracket of MIC EQ, lower half")
for w, y0, y1 in (("TALKOVER switch", 191.98, 195.78), ("SPLIT", 228.97, 232.26)):
    bracket([[20.28, y1], [20.28, y0 + 0.6], [20.9, y0], [22.62, y0]], f"bracket of the {w}, left")
    bracket([[33.56, y0], [35.3, y0], [35.92, y0 + 0.6], [35.92, y1]], f"bracket of the {w}, right")
bracket([[238.65, 131.82], [238.65, 129.1], [239.3, 128.53], [241.0, 128.53]], "bracket of BOOTH, left")
bracket([[251.86, 128.53], [253.6, 128.53], [254.26, 129.1], [254.26, 131.82]], "bracket of BOOTH, right")
single([[287.37, 1.02], [287.37, 4.04]], 0.5, "tick at the rear edge: the power switch is behind it")
for y0, y1 in ((259.26, 267.36), (272.16, 280.14)):
    single([[246.47, y0], [246.47, y1]], 0.62, "line between the arrow keys and BEAT")
for x, w in ((274.98, "CH START"), (294.44, "XF START")):
    single([[x, 160.2], [x, 168.78]], 0.6, f"line from the {w} key to its trimmer")
for k in ("pill_ch", "pill_xf"):
    P.print(
        "printed_frame",
        T[k].rect,
        "TOP",
        line_mm=0.5,
        corner_r=1.84,
        r=1.84,
        color=PRINT,
        note="line with full round ends about the words",
    )
single([[72.14, 313.46], [126.0, 313.46]], 0.48, "line left of XFADER ASSIGN")
single([[150.46, 313.46], [203.88, 313.46]], 0.48, "line right of XFADER ASSIGN")
# fader scales
for n, dx in enumerate(CH, 1):
    for i, y in enumerate((241.36, 247.14, 252.93, 258.77, 264.58, 270.45, 276.15, 281.94, 287.72, 293.5)):
        for a, b in ((57.97, 69.69), (74.45, 86.18)):
            single(
                [[a + dx, y], [b + dx, y]],
                0.72 if not i else 0.6,
                f"fader scale, channel {n}, figure {10 - i}",
                PRINT if not i else DIM,
            )
for i, x in enumerate((116.54, 127.3, 138.12, 148.77, 159.5)):
    a, b = (335.8, 357.8) if i in (1, 3) else (333.0, 360.6)
    single([[x, a], [x, 344.04]], 0.6, "crossfader scale, behind the slot")
    single([[x, 349.6], [x, b]], 0.6, "crossfader scale, in front of the slot")
# signs
for k, dx in (("i_up", 1), ("i_down", -1)):
    q = T[k]
    x, a, b, w = float(q.x), float(q.y0), float(q.y1), float(q.w)
    tip, tail = (a, b) if dx > 0 else (b, a)
    s = 1 if dx > 0 else -1
    line([[x, tail], [x, tip + 0.3 * s]], 0.5, "shaft of the arrow on the key", AMBER, level=CAP_Z + 0.02)
    line(
        [[x - w / 2 + 0.2, tip + 1.25 * s], [x, tip + 0.3 * s], [x + w / 2 - 0.2, tip + 1.25 * s]],
        0.5,
        "head of the arrow on the key",
        AMBER,
        level=CAP_Z + 0.02,
    )
P.print(
    "printed_icon", T["i_mic"].rect, "TOP", icon="mic", color=PRINT, rot_deg=-45, note="small microphone, head at the upper left"
)
P.print("printed_icon", T["i_hand"].rect, "TOP", icon="hand", color=PRINT, note="a hand that presses a small button")


def curve(k, pts, what):
    q = T[k]
    line([[float(q.x0) + u * float(q.w), float(q.y1) - v * float(q.h)] for u, v in pts], 0.45, what)


curve("i_c1", [(0.05, 0.1), (0.28, 0.42), (0.5, 0.85), (0.95, 0.85)], "fader curve: rises at once")
curve("i_c2", [(0.05, 0.12), (0.5, 0.12), (0.72, 0.42), (0.95, 0.9)], "fader curve: rises late")
curve("i_c3", [(0.06, 0.1), (0.5, 0.9), (0.94, 0.1)], "crossfader curve: soft, meets in a point")
curve("i_c4", [(0.05, 0.85), (0.95, 0.85)], "crossfader curve: sharp, upper bar")
curve("i_c4", [(0.18, 0.08), (0.5, 0.8), (0.82, 0.08)], "crossfader curve: sharp, two legs")
single([[281.3, 346.8], [287.8, 346.8]], 0.42, "line between FX and ON on the key", "#f7a51e", level=FX_Z)
P.brand([239.3, 328.3, 254.0, 334.3], "TOP", "crossfader maker's logo above the word compatible")
P.brand([264.7, 15.6, 304.7, 21.0], "DISP_D", "maker wordmark on the display window, white")
P.brand([272.6, 36.7, 296.8, 48.5], "DISP_D", "model name RMX-60 DIGITAL on the display window: RMX- white, the rest light blue")


# the display: what is lit on the maker's photos (TP, PP) and in the drawing
def lit(rect, kind="printed_fill", **k):
    P.print(kind, rect, "DISP_D", level=GLASS_Z, **k)


for b, w in (("fx", "fx_channel"), ("time", "time_length"), ("bpmfx", "bpm_channel_fx"), ("cue", "bpm_cue")):
    lit(T["d_bar_" + b].rect, color="#f4f6fa", note="white bar, always lit")
    q = T["d_t_" + w]
    lit(q.rect, "printed_text", text=T.F["d_t_" + w]["text"], size_mm=q.h, color="#101014")
lit(
    T["d_cell_10"].rect,
    "printed_frame",
    line_mm=0.35,
    corner_r=0.4,
    color=RED,
    note="field of the chosen effect channel: only the microphone field is lit in the photos",
)
lit(T["d_glyph_10"].rect, "printed_icon", icon="mic", color=RED)
for i in (3, 4):
    q = T[f"d_dotbox_{i}"]
    o = T[f"d_dot_{i}"]
    lit(q.rect, "printed_frame", line_mm=0.35, corner_r=0.3, color=RED, note="beat field, two of six are lit in the photos")
    lit([o.x - 0.6, o.y - 0.6, o.x + 0.6, o.y + 0.6], "printed_dots", points=[[o.x, o.y]], dot_mm=1.17, color="#f4f6fa")
for k, w, col in (("d_fig_time", "50.0", "#f4f6fa"), ("d_fig_bpmfx", "120.0", RED), ("d_fig_bpmcue", "120.0", RED)):
    q = T[k]
    x0 = q.x1 - 13.2 if w == "50.0" else q.x0
    lit(
        [x0, q.y0, q.x1, q.y1],
        "printed_text",
        text=w,
        size_mm=q.h,
        color=col,
        note="seven-segment figures, 7.05 mm high, leaning about 6 degrees; the full field is " + T.F[k]["text"],
    )
for k, col in (("d_t_pct", "#f4f6fa"), ("d_t_auto", RED), ("d_t_bpm1", RED), ("d_t_bpm2", RED)):
    lit(T[k].rect, "printed_text", text=T.F[k]["text"], size_mm=T[k].h, color=col)
q = T["d_line_mode"]
lit(
    q.rect,
    "printed_line",
    points=[[q.x0, q.y], [q.x1, q.y]],
    line_mm=0.36,
    color="#f4f6fa",
    note="white line above the operating mode words",
)
OFF_WORDS = [
    "d_glyph_00",
    "d_glyph_01",
    "d_glyph_11",
    "d_glyph_02",
    "d_glyph_12",
    "d_glyph_03",
    "d_glyph_13",
    "d_t_beat",
    "d_t_khz",
    "d_t_msec",
    "d_t_tap",
    "d_t_dvs",
    "d_t_master",
    "d_t_external",
    "d_t_control_mode",
    "d_t_midi",
] + [f"d_t_p{i}" for i in range(1, 7)]
P.extra["display_fields"] = dict(  # every field the screen can light, for the engine that draws the screen
    src="DISP_D",
    tol=0.1,
    unit="mm on the top face [x0, y0, x1, y1]",
    lit_in_photos=["bars", "microphone field", "beat fields 4 and 5", "50.0", "%", "120.0 Auto BPM", "120.0 BPM", "line"],
    dark_in_photos=[dict(text=T.F[i]["text"], rect=NUM(*T[i].rect), size_mm=round(float(T[i].h), 2)) for i in OFF_WORDS],
    cells=[dict(text=T.F[f"d_cell_{a}{b}"]["text"], rect=NUM(*T[f"d_cell_{a}{b}"].rect)) for a in (0, 1) for b in (0, 1, 2, 3)],
    beat_fields=[NUM(*T[f"d_dotbox_{i}"].rect) for i in range(6)],
    figures=[
        dict(what=w, text=T.F[k]["text"], rect=NUM(*T[k].rect))
        for k, w in (
            ("d_fig_time", "time or length"),
            ("d_fig_bpmfx", "tempo of the effect channel"),
            ("d_fig_bpmcue", "tempo of the cue channel"),
        )
    ],
)
# ---- front
SILVER = "#b9bdc0"
for i in ("t_phones2", "t_mic2"):
    P.text(F.F[i]["text"], F[i], face="front", color=SILVER)
P.print(
    "printed_box",
    F["b_phones2"].rect,
    "FRONT_D",
    face="front",
    color=SILVER,
    corner_r=0.9,
    note="field with the headphone sign left open",
)
P.print(
    "printed_box",
    F["b_mic2"].rect,
    "FRONT_D",
    face="front",
    color=SILVER,
    corner_r=0.9,
    note="field with the microphone sign left open",
)
q = F["b_phones2"]
P.print("printed_icon", [q.x0 + 1.3, q.y0 + 0.8, q.x1 - 1.3, q.y1 - 0.8], "FRONT_D", face="front", icon="headphones", color=DARK)
q = F["b_mic2"]
P.print(
    "printed_icon",
    [q.x0 + 1.3, q.y0 + 0.8, q.x1 - 1.3, q.y1 - 0.8],
    "FRONT_D",
    face="front",
    icon="mic",
    rot_deg=-45,
    color=DARK,
    note="head at the upper left",
)
P.brand(F["wordmark"].rect, "FRONT_D", "maker wordmark, silver", face="front")
P.brand(F["t_model"].rect, "FRONT_D", "model name RMX-60 DIGITAL: RMX- silver, the rest light blue", face="front")
# ---- rear
FRAME_Z = (39.06, 71.7)


def frame(x0, z0, x1, z1, what, wide=0.5, src="REAR_D", **k):
    P.print("printed_frame", [x0, z0, x1, z1], src, face="rear", line_mm=wide, corner_r=1.2, r=1.2, color=PRINT, note=what, **k)


for i in ("z_frame1", "z_frame2", "z_frame3", "z_frame4", "z_framem", "z_framebooth"):
    q = R[i]
    frame(
        q.x0,
        q.y0,
        q.x1,
        q.y1,
        {
            "z_framem": "frame of MASTER and REC",
            "z_framebooth": "frame of BOOTH; a screw head hides a piece of its left line seen from behind",
        }.get(i, f"frame of channel {i[-1]}"),
    )
P.print(
    "printed_line",
    [239.23, 39.06, 239.63, 71.7],
    "REAR_D",
    face="rear",
    points=[[239.43, 39.06], [239.43, 71.7]],
    line_mm=0.4,
    color=PRINT,
    note="line between MASTER and REC; the screw hides its middle",
)
rear_skip = (
    {"t_www", "t_germany", "t_model_a", "t_model_b", "t_designed_by", "t_assembled"}
    | {f"t_warn{i}" for i in range(1, 5)}
    | {f"t_caut{i}" for i in range(1, 5)}
    | {"t_warning", "t_caution"}
    | {f"t_uk{i}" for i in range(1, 5)}
)
for i, q in R.F.items():
    if q["kind"] == "text" and i.startswith("t_") and i not in rear_skip:
        P.text(q["text"], R[i], face="rear", color=PRINT)
for n in (2, 3):
    q = R[f"z_gndsign{n}"]
    m, a, b = float(q.x), float(q.y0), float(q.y1)
    for pts in (
        [[m, b], [m, a + 1.9]],
        [[m - 2.3, a + 1.75], [m + 2.3, a + 1.75]],
        [[m - 1.4, a + 1.0], [m + 1.4, a + 1.0]],
        [[m - 0.6, a + 0.3], [m + 0.6, a + 0.3]],
    ):
        x, z = [p[0] for p in pts], [p[1] for p in pts]
        P.print(
            "printed_line",
            [min(x) - 0.17, min(z) - 0.17, max(x) + 0.17, max(z) + 0.17],
            "REAR_D",
            face="rear",
            points=[[round(u, 2), round(v, 2)] for u, v in pts],
            line_mm=0.34,
            color=PRINT,
            note="earth sign over GND",
        )
P.print("printed_icon", R["lock_icon"].rect, "REAR_D", face="rear", icon="lock", color=PRINT, note="lock with a dark K")
P.print(
    "printed_icon",
    R["bin"].rect,
    "REAR_D",
    face="rear",
    icon="crossed-out bin",
    color=PRINT,
    line_mm=0.3,
    note="sign for separate disposal",
)
P.print("printed_fill", R["bin_bar"].rect, "REAR_D", face="rear", color=PRINT, note="bar under the bin")
P.brand(R["wordmark"].rect, "REAR_D", "maker wordmark, white", face="rear")
P.brand(
    R["t_model_a"].rect[:2] and [R["t_model_b"].x0, R["t_model_b"].y0, R["t_model_a"].x1, R["t_model_b"].y1],
    "REAR_D",
    "model name RMX-60 DIGITAL: RMX- white, the rest light blue",
    face="rear",
)
P.brand(
    [12.7, 57.4, 47.6, 70.1], "REAR_D", "web address of the maker and the line DESIGNED BY with the maker's name", face="rear"
)
P.brand(R["marks"].rect, "REAR_D", "approval marks", face="rear")
for i in ("t_assembled",):
    P.text(R.F[i]["text"], R[i], face="rear", color=PRINT)
q = R["z_uk"]
P.print(
    "printed_frame",
    q.rect,
    "REAR_D",
    face="rear",
    line_mm=0.34,
    corner_r=0.4,
    r=0.4,
    color=PRINT,
    note="field of the distributor for the United Kingdom, with an inner line at z 80.5",
)
for i in ("t_uk1", "t_uk2", "t_uk3", "t_uk4"):
    P.text(R.F[i]["text"], R[i], face="rear", color=PRINT)
P.print(
    "printed_line",
    [12.97, 80.29, 47.42, 80.75],
    "REAR_D",
    face="rear",
    points=[[12.97, 80.52], [47.42, 80.52]],
    line_mm=0.46,
    color=PRINT,
    note="inner line of the distributor field",
)
P.print(
    "printed_line",
    [12.8, 65.56, 47.4, 65.86],
    "REAR_D",
    face="rear",
    points=[[12.8, 65.71], [47.4, 65.71]],
    line_mm=0.3,
    color=PRINT,
    note="line under the web address",
)
WARN = json.load(open(f"{P.raw}/work/warn.json")) if os.path.exists(f"{P.raw}/work/warn.json") else []
for w in WARN:
    P.print(
        "printed_text",
        w["rect"],
        w["src"],
        face="rear",
        text=w["text"],
        size_mm=w["size_mm"],
        color=PRINT,
        align="right",
        note=w.get("note"),
    )
if not WARN:
    for i in ["t_warning"] + [f"t_warn{k}" for k in range(1, 5)] + ["t_caution"] + [f"t_caut{k}" for k in range(1, 5)]:
        P.text(R.F[i]["text"], R[i], face="rear", color=PRINT)
