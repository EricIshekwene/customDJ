# ---- 6. printing -------------------------------------------------------------------------------------------------------------
# Every word stands in the box that was read round its letters on the maker's photo laid flat (work/print*.json, geom*.json).
WHITE, LIGHT, FIELD, INK_D, WALL_INK = "#f7f8fa", "#d4d5d8", "#c4c4c6", "#121213", "#dcdee6"
HEAVY, NARROW_F, ROUND_F, THIN_F, SLANT = (
    "heavy sans, Helvetica-like",
    "heavy condensed sans",
    "technical sans with round ends, DIN-like",
    "thin round figures",
    "heavy italic sans",
)
QT, QG, QM, QX, QD, QA = (
    box("print"),
    {**box("geom1"), **box("geom3")},
    box("print-marks"),
    box("print-extra"),
    box("print-display"),
    box("print-display-all"),
)
QW = {(q["wall"], q["id"]): q for q in json.load(open(f"{RAW}/work/print-walls.json"))["features"]}
STEP = 44.25  # channel to channel in the print
at4 = lambda q: [round(float(q[k]), 2) for k in ("x0", "y0", "x1", "y1")]


def around(pts, w=0.0):
    u, v = [float(q[0]) for q in pts], [float(q[1]) for q in pts]
    return [round(min(u) - w / 2, 2), round(min(v) - w / 2, 2), round(max(u) + w / 2, 2), round(max(v) + w / 2, 2)]


def ink_of(q):
    a, b, e = (int(q["ink"][k : k + 2], 16) for k in (1, 3, 5))
    return INK_D if max(a, b, e) < 0x70 else BLUE if e - a > 0x30 else WHITE if min(a, b, e) >= 0xEC else LIGHT


def word(text, rect, size=None, src="TP", **kw):
    "size: height of the capitals where the box of the letters is lower or higher than that"
    if size:
        kw.update(size_mm=size, text_size=round(size / 0.716, 2))
    P.text(text, rect, src, tol=0.1, **kw)


def field(rect, color=FIELD, src="TP", **kw):
    P.print("printed_fill", [round(float(v), 2) for v in rect], src, color=color, **{"corner_r": 0.05, "tol": 0.1, **kw})


def strokes(rows, wide, color=WHITE, src="TP", **kw):
    rows = [[round(float(v), 2) for v in q] for q in rows]
    P.print(
        "printed_lines",
        around([q[:2] for q in rows] + [q[2:] for q in rows], wide),
        src,
        points=rows,
        line_mm=wide,
        color=color,
        **{"tol": 0.1, **kw},
    )


def bent(pts, wide, color=WHITE, src="TP", **kw):
    P.print(
        "printed_path",
        around(pts, wide),
        src,
        points=[[round(float(a), 2), round(float(b), 2)] for a, b in pts],
        line_mm=wide,
        color=color,
        **{"tol": 0.1, **kw},
    )


def sign(q, color, src="TP", back=None, icon=None, **kw):
    "true outline of a small sign; holes are laid on it in the colour of the ground"
    P.print("printed_icon", at4(q), src, icon=icon or q["what"], outlines=q["outlines"], color=color, **{"tol": 0.1, **kw})
    if back and q.get("holes"):
        P.print(
            "printed_icon",
            around([v for h in q["holes"] for v in h]),
            src,
            icon=f"openings in: {icon or q['what']}",
            outlines=q["holes"],
            color=back,
            **{"tol": 0.1, **kw},
        )


def arcs(cx, cy, r_out, wide, pairs, color, src="TP", **kw):
    P.print(
        "printed_arc",
        [round(cx - r_out, 2), round(cy - r_out, 2), round(cx + r_out, 2), round(cy + r_out, 2)],
        src,
        centre=[round(cx, 2), round(cy, 2)],
        r_outer=r_out,
        arcs=[dict(a0=a, a1=b, w0=w or wide, w1=w or wide) for a, b, w in pairs],
        color=color,
        ends="square",
        **{"tol": 0.15, **kw},
    )


def dots_at(points, dia, color=WHITE, src="TP", **kw):
    P.print(
        "printed_dots",
        around(points, dia),
        src,
        points=[[round(float(a), 2), round(float(b), 2)] for a, b in points],
        dot_mm=dia,
        color=color,
        **{"tol": 0.1, **kw},
    )


# ---- fields first: the grey ground of the effect section, light boxes with dark words, white bars
field(
    [266.89, 187.1, 306.24, 368.05],
    "#5a5a5a",
    corner_r=0.1,
    note="mid grey ground of the effect section; the photo shows #535353 to #6b6a68 across it, the light of the studio",
)
for n in (1, 2, 3, 4):
    field(at4(QG[f"box_ch_{n}"]))
    field(at4(QG[f"box_dvs_{n}"]))
    field(at4(QG[f"bar_l_{n}"]), WHITE)
    field(at4(QG[f"bar_r_{n}"]), WHITE)
    for y0, y1 in ((97.08, 99.04), (128.25, 130.21), (159.42, 161.37)):
        field([67.74 + STEP * (n - 1), y0, 72.2 + STEP * (n - 1), y1], WHITE, note="behind the dark sign -\u221e")
for k in (
    "title_line",
    "box_mic_aux",
    "box_cue_section",
    "box_master",
    "box_fader_start",
    "box_xf_start",
    "box_xfader",
    "box_eq",
    "box_beat_fx",
):
    field(at4(QG[k]))
field(at4(QG["box_kill"]), WHITE)
field([266.89, 187.1, 306.05, 187.68], note="light line along the upper edge of the grey field")

# ---- lines between the columns
for k in ("v_left_a", "v_left_b", "v_right"):
    field(at4(QG[k]), WHITE)
for n in (1, 2, 3):
    field(at4(QG[f"v_{n}_a"]), WHITE)
    field(at4(QG[f"v_{n}_b"]), WHITE)
    field(at4(QG[f"cj_l_{n}"]), WHITE)
    field(at4(QG[f"cj_r_{n}"]), WHITE)
for n in (1, 2, 3, 4):
    field(at4(QG[f"fl_top_{n}"]), LIGHT)
for n in (1, 2, 3):
    field(at4(QG[f"fl_bot_{n}"]), LIGHT)
field([184.2, 202.68, 226.25, 203.13], LIGHT)
for k in ("xa_line_l", "xa_line_r", "eq_line", "l_on"):
    field(at4(QG[k]), LIGHT)
for k in ("l_beats_a", "l_beats_b", "l_fs", "l_xf", "l_power"):
    field(at4(QG[k]), WHITE)


# ---- brackets: each one is one bent stroke, read off the middle of its two legs
def corner(v, h, color=LIGHT, wide=0.34, **kw):
    "v: the upright leg, h: the level one; the stroke turns where they meet"
    v, h = QG[v] if isinstance(v, str) else v, QG[h] if isinstance(h, str) else h
    x, y = v["x"], h["y"]
    foot = v["y1"] if abs(v["y1"] - y) > abs(v["y0"] - y) else v["y0"]
    tip = h["x1"] if abs(h["x1"] - x) > abs(h["x0"] - x) else h["x0"]
    bent([[x, foot], [x, y], [tip, y]], wide, color, **kw)


for n in (1, 2, 3, 4):
    corner(f"lv_l_{n}_v", f"lv_l_{n}_h", note=f"from CD to the lever of channel {n}")
    corner(f"lv_r_{n}_v", f"lv_r_{n}_h", note=f"from {'LINE' if n in (1, 4) else 'PHONO'} to the lever of channel {n}")
    field(at4(QG[f"lv_c_{n}"]), LIGHT, note="from the DVS field to the lever")
    corner(f"eq_t_{n}_v", f"eq_t_{n}_h", note="ties HIGH, MID and LOW together, upper half")
    corner(f"eq_b_{n}_v", f"eq_b_{n}_h", note="lower half")
    corner(f"th_l_{n}_v", f"th_l_{n}_h", note="from THRU to A")
    corner(f"th_r_{n}_v", f"th_r_{n}_h", note="from THRU to B")
for k, w in (("src", "SOURCE"), ("tlk", "ON"), ("spl", "SPLIT")):
    corner(f"{k}_l_v", f"{k}_l_h", note=f"left of {w}")
    corner(f"{k}_r_v", f"{k}_r_h", note=f"right of {w}")
corner("bth_lv", "bth_lh", WHITE, 0.5, note="left of BOOTH")
corner(dict(x=255.3, y0=130.25, y1=132.82), "bth_rh", WHITE, 0.5, note="right of BOOTH")
corner("vol_t_v", "vol_t_h", WHITE, 0.46, note="ties the two microphone levels together, upper half")
corner("vol_b_v", "vol_b_h", WHITE, 0.46, note="lower half")
bent([[39.37, 151.17], [42.57, 151.17], [42.57, 162.36]], 0.43, note="ties the two microphone tone knobs together, upper half")
bent([[42.57, 166.52], [42.57, 177.68], [39.37, 177.68]], 0.43, note="lower half")

# ---- scales of the faders: strokes end at the slot; the caps hide some of them on the photo, the step is even
for n in (1, 2, 3, 4):
    d = STEP * (n - 1)
    rows = [[a + d, 302.36 - 6.031 * k, b + d, 302.36 - 6.031 * k] for k in range(11) for a, b in ((57.83, 70.77), (74.0, 86.33))]
    strokes(rows[:2] + rows[-2:], 1.28, note=f"0 and 10, channel {n}")
    strokes(rows[2:-2], 0.66, note=f"1 to 9, channel {n}")
XL = (
    (117.0, 1.33, 336.85, 360.8),
    (127.82, 0.75, 339.7, 357.9),
    (138.66, 0.7, 336.95, 360.62),
    (149.49, 0.79, 339.72, 358.0),
    (160.33, 1.36, 336.92, 360.87),
)
for x, w_, a, b in XL:
    strokes([[x, a, x, 346.08], [x, 351.55, x, b]], w_, note="crossfader scale, behind and before the slot")


# ---- dots, arcs and marks round the knobs
def ring_of(id, x, y, plain=False):
    P.print(
        "printed_dots",
        [round(x - 10.25, 2), round(y - 10.25, 2), round(x + 10.25, 2), round(y + 10.25, 2)],
        "TP",
        tol=0.1,
        centre=[round(x, 2), round(y, 2)],
        r_mm=10.25,
        angles_deg=[a for a in range(-150, 151, 30) if a or plain],
        dot_mm=1.36,
        color=WHITE,
        note=f"scale of {id}",
    )
    if not plain:
        P.print(
            "printed_icon",
            [round(x - 0.71, 2), round(y - 10.8, 2), round(x + 0.71, 2), round(y - 9.5, 2)],
            "TP",
            tol=0.1,
            icon="small triangle that points away from the knob",
            outlines=[
                [
                    [round(x, 2), round(y - 10.8, 2)],
                    [round(x + 0.71, 2), round(y - 9.5, 2)],
                    [round(x - 0.71, 2), round(y - 9.5, 2)],
                ]
            ],
            color=WHITE,
        )


for n in (1, 2, 3, 4):
    for k, y in (("gain", 55.05), ("high", 86.21), ("mid", 117.37), ("low", 148.55)):
        ring_of(f"channel_{n}.{k}", 72.13 + STEP * (n - 1), y)
for k, x, y in (
    ("mic.level_1", 27.82, 97.82),
    ("mic.level_2", 27.8, 124.45),
    ("mic.high", 27.79, 151.09),
    ("mic.low", 27.78, 177.72),
    ("headphones.cue_eq", 27.78, 259.61),
    ("headphones.cue_mix", 27.79, 290.75),
    ("headphones.cue_level", 27.81, 321.89),
    ("master.balance", 247.6, 155.05),
    ("master.booth", 247.61, 186.22),
):
    ring_of(k, x, y, k in ("headphones.cue_level", "master.booth"))
for k, y in (("effects.select", 223.35), ("effects.time", 289.7)):
    P.print(
        "printed_dots",
        [274.92, y - 11.2, 297.32, y + 11.2],
        "TP",
        tol=0.1,
        centre=[286.12, y],
        r_mm=11.2,
        angles_deg=[22.5 * i for i in range(16)],
        dot_mm=0.97,
        color=WHITE,
        note=f"sixteen dots round {k}",
    )
arcs(
    247.7,
    21.2,
    12.05,
    1.02,
    [
        (-151.2, -134.9, None),
        (-128.7, -96.9, None),
        (-90.7, -58.9, None),
        (-53.1, -21.4, None),
        (-15.9, 15.9, None),
        (21.4, 53.1, None),
        (58.9, 90.7, None),
        (96.9, 128.7, None),
        (134.9, 151.2, None),
    ],
    LIGHT,
    note="nine strokes round MASTER",
)
arcs(285.91, 322.99, 11.95, 1.02, [(-150.8, 0.0, None)], WHITE, note="left half of the ring round LEVEL / DEPTH, narrow")
arcs(
    285.91, 322.99, 12.77, 1.84, [(0.0, 153.9, None)], WHITE, note="right half, wider to the outside; the step stands at the top"
)
for n in (1, 2, 3, 4):
    x = 72.03 + STEP * (n - 1)
    arcs(
        x,
        186.1,
        12.2,
        2.2,
        [(-134.2, -7.3, None), (6.4, 135.0, None)],
        "#4d9ad9",
        note="light blue ring round SOUND FILTER in two halves; it runs from #7fbdeb at the top to #2f93d3 at the bottom",
        color_top="#7fbdeb",
        color_bottom="#2f93d3",
    )
P.print(
    "printed_ticks",
    [274.37, 244.75, 297.87, 268.25],
    "TP",
    tol=0.15,
    centre=[286.12, 256.5],
    r0=9.3,
    r1=11.75,
    marks=[[a, 0.85] for a in range(-120, 91, 30)],
    color=WHITE,
    note="eight strokes round FX ROUTING",
)
for q in json.load(open(f"{RAW}/work/dots.json")):
    dots_at(
        [(q["ax"][0] + q["ax"][1] * i, q["ay"][0] + q["ay"][1] * j) for i, j in q["have"]],
        0.46,
        "#8e8e8e",
        note=f"dot field behind SOUND FILTER {q['n']}, square raster of 1.56 mm; words and ring stay clear of it",
    )

# ---- signs
for n in (1, 2, 3, 4):
    sign(QM[f"usb_{n}"], BLUE, icon="usb")
for n in (1, 2, 3):
    q = QM[f"phones_ring_{n}"]
    arcs(
        q["x"],
        q["y"],
        round(q["r_out"], 2),
        round(q["r_out"] - q["r_in"], 2),
        [(0, 360, None)],
        WHITE,
        note="ring on the line between two channels, with the headphones in it",
    )
    sign(QM[f"phones_{n}"], WHITE, icon="headphones")
sign(QM["mic_sign"], LIGHT, icon="mic")
sign(QM["power"], WHITE, icon="power")
sign(QM["push_arrow"], WHITE)
sign(QM["tap_hand"], WHITE, icon="hand")
sign(QM["beat_up_arrow"], "#9fe0ba", icon="arrow_up", on="effects.beat_up")
sign(QM["beat_down_arrow"], "#9fe0ba", icon="arrow_down", on="effects.beat_down")
for n in (1, 2, 3, 4):
    sign(QM[f"curve_{n}"], WHITE)
strokes(
    [[286.41, y - 0.27, 286.41, y + 0.27] for y in (160.45, 159.15, 157.83, 156.53)]
    + [[x - w_ / 2, 154.94, x + w_ / 2, 154.94] for x, w_ in ((289.61, 0.52), (288.03, 0.72), (284.74, 0.75), (283.21, 0.45))]
    + [[286.05, 154.98, 286.75, 154.98], [286.4, 154.98, 286.4, 155.45]],
    0.26,
    LIGHT,
    note="dashed line that joins the two start keys and runs down to UTILITY",
)
field(at4(QM["utility_bar"]), LIGHT)
P.print(
    "printed_frame",
    [240.73, 226.89, 254.48, 245.61],
    "TP",
    tol=0.1,
    line_mm=0.52,
    corner_r=0.0,
    color=BLUE,
    note="frame round RMX 90 DVS; the rect is the middle of the line",
)
P.print(
    "printed_frame",
    [274.84, 204.23, 297.25, 208.14],
    "TP",
    tol=0.1,
    line_mm=0.41,
    corner_r=0.0,
    color=WHITE,
    note="frame round CHOOSE FX; the rect is the middle of the line",
)

# ---- words
LOWER = {"max", "min", "low", "high", "cue", "mst"}  # small letters: x-height 1.53, ascender 1.97, the font has 2.0 mm capitals
FIX = {
    "high_3": [156.41, 71.25, 164.71, 74.06],
    "filter_3": [148.86, 165.71, 172.25, 168.6],
    "filter_4": [193.12, 165.6, 216.55, 168.5],
    "high_ninf_1": [68.13, 97.41, 71.81, 98.73],
    "mid_ninf_2": [112.4, 128.55, 116.06, 129.87],
    "name_4": [200.55, 228.69, 209.0, 231.46],
}
FONTS_OF = {
    **{
        k: NARROW_F
        for k in (
            "mic_aux_section",
            "cue_section",
            "master",
            "eq_preset",
            "xfader_assign",
            "fader_start",
            "xf_start",
            "beat_fx",
            "effects_param",
        )
    },
    **{
        k: ROUND_F
        for k in (
            "push",
            "bpm_tap",
            "bpm_adjust",
            "hold_turn",
            "utility",
            "r_mic",
            "r_ch1",
            "r_ch2",
            "r_ch3",
            "r_ch4",
            "r_cfa",
            "r_cfb",
            "r_mst",
            "dry",
            "wet",
        )
    },
    "n90": THIN_F,
    "title": ROUND_F,
}
SPECIAL_KEYS = {"cue_key_mic", "cue_key_mst"} | {f"cue_key_{n}" for n in (1, 2, 3, 4)}
SPECIAL = (
    {"effects_param"}
    | SPECIAL_KEYS
    | {k for k in QT if k[0] == "m" and k[1:2] in ("1", "2", "3", "4", "m") and "_" in k and k.split("_")[1].isdigit()}
)
for k, q in QT.items():
    if k in SPECIAL:
        continue
    text, rect, kw = q["text"], FIX.get(k) or at4(q), {}
    kw = dict(
        color=ink_of(q),
        font=FONTS_OF.get(k) or (NARROW_F if k.startswith("channel_") else ROUND_F if k.startswith(("dvs_", "name_")) else HEAVY),
    )
    if k in ("clssc", "kill"):
        kw["font"] = "plain sans"
    if text in LOWER:
        kw["size"] = 2.0
    if text == "-\u221e":
        kw["size"] = 1.66 if kw["color"] == INK_D else 2.0 if k != "mst_ninf" else 1.98
    if k == "eq_preset":
        kw["size"] = 2.3
    word(text, rect, **kw)
CUES = [
    ("mic.cue", 27.93, 216.78),
    *[(f"channel_{n}.cue", 72.16 + 44.25 * (n - 1), 216.78) for n in (1, 2, 3, 4)],
    ("master.cue", 247.66, 216.78),
    ("effects.cue", 286.13, 196.18),
]
for id, x, y in CUES:
    word(
        "CUE",
        [round(x - 4.16, 2), round(y - 1.66, 2), round(x + 4.16, 2), round(y + 1.66, 2)],
        on=id,
        color=INK_D,
        font=HEAVY,
        note="in the middle of the key; on the photo the keys sit up to 0.4 mm beside their drawn place, each with its word",
    )
MARKS = ["PEAK", "10", "4", "1", "0", "-1", "-3", "-5", "-10", "-24", "-30", "-36"]
MARK_X = dict(
    zip(
        MARKS,
        (
            (54.26, 59.08),
            (55.28, 56.91),
            (55.62, 56.4),
            (55.92, 56.35),
            (55.52, 56.59),
            (55.25, 56.36),
            (55.22, 56.55),
            (55.23, 56.57),
            (54.61, 56.97),
            (54.51, 56.9),
            (54.52, 57.01),
            (54.53, 57.0),
        ),
    )
)
MARK_Y = [48.93] + [54.95 + 6.039 * i for i in range(11)]
for n in (1, 2, 3, 4):
    d = 44.26 * (n - 1)
    for w_, y in zip(MARKS, MARK_Y):
        h_ = {"PEAK": 1.57, "0": 1.62}.get(w_, 1.46)
        word(
            w_,
            [round(MARK_X[w_][0] + d, 2), round(y - h_ / 2, 2), round(MARK_X[w_][1] + d, 2), round(y + h_ / 2, 2)],
            color=LIGHT,
            font=ROUND_F,
        )
for i, (w_, y) in enumerate(zip(MARKS, [48.98] + [55.02 + 6.036 * i for i in range(11)])):
    q, h_ = QT[f"mm_{i}"], {"PEAK": 1.67, "0": 1.78}.get(w_, 1.6)
    word(w_, [round(q["x0"], 2), round(y - h_ / 2, 2), round(q["x1"], 2), round(y + h_ / 2, 2)], color=WHITE, font=ROUND_F)
word("ON", at4(QX["on_key"]), on="effects.on", color="#e9fff2", font=ROUND_F, note="left clear in the black disc, lit from below")
P.brand([207.1, 338.8, 263.1, 347.7], "TP", "maker's logo with its name, light grey")
P.brand(
    [56.9, 344.3, 71.5, 353.4], "TP", "crossfader maker's sign with the word compatible (partner logo), white, inno in light blue"
)

# ---- display window: what is lit on the maker's photo; the frame and the field EFFECTS / PARAM are printed behind the window
GLASS, SCREEN, LCD_W, LCD_O = (
    0.3,
    0.37,
    "#f4f5fb",
    "#e08d74",
)  # the window stands 0.3 above the panel; what the two displays show is laid just above their surface


def lit(kind, rect, level=SCREEN, **kw):
    P.print(kind, [round(float(v), 2) for v in rect], "TP", level=level, **{"tol": 0.15, **kw})


def lit_word(text, rect, color, size=None, level=SCREEN, **kw):
    word(text, rect, size, level=level, color=color, **kw)


lit(
    "printed_frame",
    [266.72, 15.13, 305.63, 134.93],
    GLASS,
    line_mm=0.5,
    corner_r=1.0,
    color=WHITE,
    note="white frame on the window; the rect is the middle of the line",
)
lit("printed_line", [266.72, 37.85, 305.63, 38.35], GLASS, points=[[266.72, 38.1], [305.63, 38.1]], line_mm=0.5, color=WHITE)
lit("printed_fill", [272.12, 13.16, 300.29, 17.1], GLASS, color=FIELD, corner_r=0.05, note="light field that breaks the frame")
lit_word("EFFECTS / PARAM", at4(QT["effects_param"]), INK_D, 2.29, GLASS, font=NARROW_F)
for row, y0, y1 in ((1, 20.72, 26.45), (2, 26.65, 32.35)):
    for i in range(8):
        lit(
            "printed_fill",
            [271.78 + 3.58 * i, y0, 274.92 + 3.58 * i, y1],
            color="#84888a",
            corner_r=0.02,
            note=f"cell {i + 1} of line {row}, a lit grey field of 5 x 8 dots",
        )
PIXEL = dict(
    L=["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    O=[".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    P=["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    R=["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
)


def dot_word(text, x0, y0, sx=0.65, sy=0.743):
    "letters of 5 x 7 dots, as the display shows them: one rectangle for each run of lit dots"
    shapes = []
    for n, letter in enumerate(text):
        for row, line in enumerate(PIXEL[letter]):
            for run in re.finditer("#+", line):
                a, b = x0 + 3.58 * n + sx * run.start(), x0 + 3.58 * n + sx * run.end()
                u, v = y0 + sy * row, y0 + sy * (row + 1)
                shapes.append(
                    [
                        [round(a, 2), round(u, 2)],
                        [round(b, 2), round(u, 2)],
                        [round(b, 2), round(v, 2)],
                        [round(a, 2), round(v, 2)],
                    ]
                )
    lit(
        "printed_icon",
        around([q for o in shapes for q in o]),
        icon=f"the word {text} in dots",
        text=text,
        outlines=shapes,
        color="#fbfcfb",
        note="lit in the photo, cells 3 to 6; any effect name can stand here",
    )


dot_word("LOOP", 278.85, 20.62)
dot_word("ROLL", 278.85, 26.63)
P.brand([270.15, 43.87, 302.26, 51.62], "TP", "software partner's word, light grey", level=GLASS)
GLOW, DARK_G = "#231716", "#141216"  # the display lets a little orange light through where its orange fields are
for x0, y0, x1, y1 in (
    (274.7, 62.0, 297.5, 72.7),
    (274.7, 77.6, 297.5, 81.8),
    (274.7, 97.8, 297.4, 106.6),
    (274.7, 111.4, 297.4, 120.4),
    (274.7, 122.7, 297.4, 130.0),
):
    lit(
        "printed_fill",
        [x0, y0, x1, y1],
        color=GLOW,
        corner_r=0.05,
        tol=0.3,
        note="faint brown field, seen when the display is lit",
    )
for x0, y0, x1, y1 in (
    (276.6, 63.4, 279.2, 66.2),
    (287.1, 63.4, 290.4, 66.2),
    (292.4, 63.4, 295.9, 66.2),
    (276.4, 68.3, 279.5, 71.2),
    (281.7, 68.3, 284.9, 71.2),
    (287.1, 68.3, 290.4, 71.2),
    (292.4, 68.3, 295.9, 71.2),
    (276.4, 79.0, 277.9, 80.4),
    (280.0, 79.0, 281.6, 80.4),
    (283.6, 79.0, 285.2, 80.4),
    (274.7, 124.9, 291.5, 127.3),
):
    lit("printed_fill", [x0, y0, x1, y1], color=DARK_G, corner_r=0.05, tol=0.3, note="darker field: a sign that is off")
for text, k, y0, y1 in (
    ("FX CHANNEL", "d_fxch", 57.91, 60.82),
    ("TIME / LENGTH", "d_timel", 74.04, 76.91),
    ("BPM CHANNEL/FX", "d_bpmch", 94.17, 96.95),
    ("BPM CUE", "d_bpmcue", 107.91, 110.77),
):
    lit("printed_fill", [275.6, y0, 296.4, y1], color=LCD_W, corner_r=0.45, note="white bar, always lit")
    lit_word(text, at4(QD[k]), "#1c1e2c", 1.66, font="plain sans")
lit("printed_line", [275.7, 121.6, 296.39, 122.01], points=[[275.7, 121.8], [296.39, 121.8]], line_mm=0.41, color=LCD_W)
QV = box("print-figures")
lit(
    "printed_frame",
    [281.06, 63.18, 285.53, 66.69],
    line_mm=0.32,
    corner_r=0.75,
    color=LCD_O,
    note="field of the chosen effect channel",
)
lit(
    "printed_icon",
    at4(QV["fig_two"]),
    icon="figure 2 with round ends",
    text="2",
    outlines=QV["fig_two"]["outlines"],
    color="#fcfdff",
)
for x0, x1, x in ((286.24, 289.35, 287.8), (289.76, 292.87, 291.33), (293.33, 296.41, 294.9)):
    lit("printed_frame", [x0 + 0.17, 78.74, x1 - 0.17, 80.92], line_mm=0.34, corner_r=0.4, color=LCD_O, note="beat field")
    lit("printed_dots", [x - 0.59, 79.21, x + 0.59, 80.39], points=[[x, 79.8]], dot_mm=1.18, color=LCD_W)
for k, text, col in (("fig_time", "8 - 1", LCD_W), ("fig_bpm1", "128.0", "#d8735c"), ("fig_bpm2", "128.0", "#d8735c")):
    lit(
        "printed_icon",
        at4(QV[k]),
        icon=f"the figures {text} in seven segments",
        text=text,
        outlines=QV[k]["outlines"],
        color=col,
        note="upright seven-segment figures, 7.05 mm high, strokes 1.05 mm wide; each segment is one outline",
    )
for text, k, col in (
    ("Beat", "d_beat", LCD_W),
    ("Auto", "d_auto", "#d8735c"),
    ("BPM", "d_bpm1", "#d8735c"),
    ("BPM", "d_bpm2", "#d8735c"),
    ("DVS", "d_dvs", "#d8735c"),
    ("MIDI", "d_midi", "#d8735c"),
):
    lit_word(text, at4(QD[k]), col, font="plain sans")
P.extra["display_fields"] = dict(  # every field the display can light, for the engine that draws the screen
    src="DISP_D",
    tol=0.1,
    unit="mm on the top face [x0, y0, x1, y1]",
    lit_in_photo=[
        "LOOP ROLL",
        "four bars",
        "effect channel 2",
        "beat fields 4, 5 and 6",
        "8 - 1",
        "Beat",
        "128.0 Auto BPM",
        "128.0 BPM",
        "line",
        "DVS",
        "MIDI",
    ],
    fields=[dict(id=k, text=q["text"], rect=at4(q)) for k, q in QA.items()],
)


# ---- front wall
def wall(text, rect, face, color=WALL_INK, size=None, src="FR", **kw):
    word(text, rect, size, src, face=face, color=color, **kw)


QF = box("print-front")
field([16.91, 50.3, 39.91, 54.16], "#8e8d95", "FR", face="front", tol=0.3, note="light grey bar")
field([277.72, 50.04, 296.2, 53.93], "#8e8d95", "FR", face="front", tol=0.3, note="light grey bar")
wall("HEADPHONES 2", at4(QF["phones2"]), "front", INK_D, font=NARROW_F)
wall("MIC 2", at4(QF["mic2"]), "front", INK_D, font=NARROW_F)
P.print(
    "printed_frame",
    [43.72, 28.3, 61.91, 53.15],
    "FR",
    face="front",
    line_mm=0.45,
    corner_r=0.0,
    color=WALL_INK,
    tol=0.3,
    note="frame round RMX 90 DVS; the rect is the middle of the line",
)
wall("RMX", at4(QF["rmx"]), "front", font=ROUND_F)
wall("90", at4(QF["n90"]), "front", BLUE, font=THIN_F)
wall("DVS", at4(QF["dvs"]), "front", font=ROUND_F)
P.brand([252.5, 28.6, 274.5, 53.9], "FR", "software partner's badge, light grey", face="front")
P.brand([125.3, 35.2, 197.6, 46.9], "FR", "maker's logo with its name, light grey", face="front")


# ---- rear wall: read on the photo laid flat, moved into the frame of the drawing (68 words, rest 0.04 mm), then x = 322 - u
def moved(u, z):
    return round(322 - (u - (0.432 + 0.058 * (u - 161) / 100 - 0.141 * (z - 45) / 100)), 2), round(
        z - (-0.264 + 0.154 * (u - 161) / 100 + 0.246 * (z - 45) / 100), 2
    )


def rear4(u0, z0, u1, z1):
    (a, b), (e, g) = moved(u0, z0), moved(u1, z1)
    return [min(a, e), min(b, g), max(a, e), max(b, g)]


QR = box("print-rear")
NOT_WORDS = {
    "serato_usb",
    "weee",
    "weee_bar",
    "ce",
    "fcc_logo",
    "earth_3",
    "earth_2",
    "lock",
    "sdj_1",
    "sdj_2",
    "sdvs_1",
    "sdvs_2",
    "sdvs_dvs",
}
for k, q in QR.items():
    if k in NOT_WORDS:
        continue
    slim = k in ("active_hub", "usb_word")
    kw = dict(
        font=(
            SLANT
            if slim
            else (
                THIN_F
                if k == "n90"
                else "condensed sans" if k[0] in "wcf" and k[1:].isdigit() or k in ("designed", "assembled") else ROUND_F
            )
        )
    )
    if k == "usb_word":
        continue
    if k == "n90":
        kw["color"] = BLUE
    if k == "www":
        kw["size"] = 1.95
    wall(q["text"], rear4(*at4(q)), "rear", **{"src": "BA", **kw})


def wall_frame(u0, z0, u1, z1, wide, r_=1.05, **kw):
    P.print(
        "printed_frame",
        rear4(u0 + wide / 2, z0 + wide / 2, u1 - wide / 2, z1 - wide / 2),
        "BA",
        face="rear",
        line_mm=wide,
        corner_r=r_,
        color=WALL_INK,
        tol=0.25,
        **kw,
    )


def wall_line(rows, wide, **kw):
    strokes([[*moved(a, b), *moved(e, g)] for a, b, e, g in rows], wide, WALL_INK, "BA", face="rear", **{"tol": 0.25, **kw})


wall_frame(65.51, 74.64, 203.46, 82.84, 0.44, 1.98, note="frame round the FCC words")
wall_frame(62.83, 38.94, 98.86, 72.86, 0.41, note="MASTER and REC")
wall_line([[81.425, 39.1, 81.425, 72.7]], 0.41, note="between MASTER and REC; the screw sits on it")
for n, u0, u1 in ((4, 101.19, 142.07), (3, 144.43, 185.32), (2, 187.69, 228.56), (1, 230.91, 271.79)):
    wall_frame(u0, 39.1, u1, 73.0, 0.4, note=f"channel {n}")
wall_frame(193.51, 8.14, 233.13, 36.17, 0.38, 0.82, note="BOOTH")
wall_frame(285.82, 43.15, 299.62, 61.86, 0.42, 0.0, note="RMX 90 DVS")
bent(
    [
        moved(*v)
        for v in (
            (60.6, 32.13),
            (59.18, 31.4),
            (59.18, 10.6),
            (60.2, 9.69),
            (113.2, 9.69),
            (114.22, 10.6),
            (114.22, 31.2),
            (113.2, 32.13),
            (94.86, 32.13),
        )
    ],
    0.88,
    WALL_INK,
    "BA",
    face="rear",
    tol=0.25,
    note="thick frame round the USB sockets, round corners; its upper line is broken by the word USB and the partner's word",
)
wall_line([[60.0, 32.13, 65.2, 32.13]], 0.88, note="short piece of the upper line, left of USB")
field(
    rear4(65.2, 30.2, 75.0, 34.0), WALL_INK, "BA", face="rear", tol=0.3, corner_r=0.5, note="light plate shaped like a USB plug"
)
wall("USB", rear4(66.2, 30.95, 72.85, 33.25), "rear", INK_D, src="BA", font=SLANT)
wall_line(
    [[86.2, 23.59, 98.7, 23.59], [92.96, 15.72, 98.36, 15.72], [105.195, 19.92, 105.195, 22.18]],
    0.4,
    note="lines between the sockets of the hub",
)
wall_line([[85.945, 19.84, 85.945, 23.34]], 0.44)
x, z = moved(121.49, 31.84)
arcs(x, z, 3.89, 0.36, [(0, 360, None)], WALL_INK, "BA", face="rear", note="wiring sign of the XLR sockets")
for u, v in ((121.487, 33.887), (123.547, 31.844), (121.488, 29.823)):
    x, z = moved(u, v)
    arcs(x, z, 0.8, 0.355, [(0, 360, None)], WALL_INK, "BA", face="rear", note="pin of the wiring sign")
wall_line(
    [[121.48, 34.6, 121.48, 36.26], [121.495, 27.44, 121.495, 29.3], [124.2, 31.845, 125.88, 31.845]],
    0.36,
    note="strokes from the pins to their names",
)
for n, u, z in ((3, 179.07, 56.05), (2, 222.3, 56.125)):
    wall_line(
        [
            [u - 2.5, z, u + 2.5, z],
            [u - 1.52, z - 0.61, u + 1.52, z - 0.61],
            [u - 0.53, z - 1.23, u + 0.53, z - 1.23],
            [u, z, u, z + 0.65],
        ],
        0.32,
        note=f"earth sign, channel {n}",
    )
q = QW["rear", "lock"]
sign(
    dict(
        what="padlock with a K",
        outlines=[[list(moved(*v)) for v in o] for o in q["outlines"]],
        holes=[[list(moved(*v)) for v in o] for o in q["holes"]],
        **dict(zip(("x0", "y0", "x1", "y1"), rear4(*at4(q)))),
    ),
    WALL_INK,
    "BA",
    back="#0e0e10",
    icon="lock",
    face="rear",
    tol=0.25,
)
for b, what in (
    ((5.0, 8.35, 13.5, 20.6), "crossed-out bin"),
    ((14.05, 8.45, 23.0, 15.05), "CE sign"),
    ((66.95, 75.5, 75.7, 81.85), "FC sign"),
    ((274.9, 64.9, 317.2, 71.5), "maker's logo with its name"),
    ((255.3, 13.2, 271.0, 31.3), "software partner's badge"),
    ((277.6, 13.2, 293.6, 31.3), "software partner's DVS badge"),
    ((76.35, 30.8, 93.85, 35.1), "software partner's word"),
):
    P.brand(rear4(*b), "BA", what + ", light grey", face="rear")
# ---- both ends: the maker's series name, near the rear edge, at the same spot on the left and on the right end
for side, y0, y1, src in (("left", 40.6, 98.2, "AB1"), ("right", 41.3, 98.9, "DSPP")):
    P.brand(
        [y0, 48.4, y1, 56.7],
        src,
        "maker's series name PREMIERELINE (PREMIERE bold, LINE thin, capitals 5.2 mm, 50.9 mm long, their foot at z 48.5) and behind it a hook-shaped sign 7.8 mm wide, z 50.7 to 56.7; white, the lower half of the sign light blue; reads upright as you look at that end",
        face=side,
        tol=1.0,
    )
