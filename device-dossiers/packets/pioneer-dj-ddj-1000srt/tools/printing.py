# ---- 5. printing ------------------------------------------------------------------------------------------------------------
# words.json: text and box in mm of every printed word on the maker's straight top picture ("deck" = left deck, mean of both decks)
L_KEY, L_FLAT, L_JOG, L_PIC = (
    1.52,
    0.32,
    15.0,
    13.85,
)  # height of the letters on framed keys, almost level keys, the mask of the jog, the jog display
TOPLINE = "TOP"
DW, FIELD = WD["deck"], "field for the second use of the key with SHIFT"


def word(text, r, color=WHITE, dx=0.0, src=TOPLINE, **k):
    r = [round(r[0] + dx, 2), r[1], round(r[2] + dx, 2), r[3]]
    P.print("printed_text", r, src, text=text, size_mm=round(r[3] - r[1], 2), color=color, **k)


def dword(key, dx, color=WHITE, **k):
    text, r = DW[key]
    word(text, r, color, dx, **k)


def field(r, dx=0.0, color=LIGHT, **k):
    P.print(
        "printed_box",
        [round(r[0] + dx, 2), r[1], round(r[2] + dx, 2), r[3]],
        TOPLINE,
        color=color,
        corner_r=0.15,
        note=k.pop("note", FIELD),
        **k,
    )


def hline(x0, x1, y, mm, color=WHITE, dx=0.0, src=TOPLINE, **k):
    P.print(
        "printed_line",
        [round(x0 + dx, 2), round(y - mm / 2, 2), round(x1 + dx, 2), round(y + mm / 2, 2)],
        src,
        points=[[round(x0 + dx, 2), y], [round(x1 + dx, 2), y]],
        line_mm=mm,
        color=color,
        **k,
    )


def vline(x, y0, y1, mm, color=WHITE, src="M1", **k):
    P.print(
        "printed_line",
        [round(x - mm / 2, 2), y0, round(x + mm / 2, 2), y1],
        src,
        points=[[x, y0], [x, y1]],
        line_mm=mm,
        color=color,
        **k,
    )


def arcline(cx, cy, r, a0, a1, w0, w1, color=WHITE, src=TOPLINE, **k):
    """arc whose middle line has radius r; a from the rear edge, clockwise; w0 wide at a0, w1 at a1"""
    top_w = max(w0, w1)
    pts = [(cx + (r + e) * sin(a), cy - (r + e) * cos(a)) for a in steps(a0, a1, 8) for e in (-top_w / 2, top_w / 2)]
    box = [round(f(p[i] for p in pts), 2) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))]
    P.print(
        "printed_arc",
        box,
        src,
        centre=[round(cx, 2), round(cy, 2)],
        r_outer=round(r + top_w / 2, 2),
        arcs=[dict(a0=round(a0, 1), a1=round(a1, 1), w0=round(w0, 2), w1=round(w1, 2))],
        color=color,
        **k,
    )


def arctext(text, cx, cy, r, a0, a1, size, color, **k):
    pts = [(cx + q * sin(a), cy - q * cos(a)) for a in steps(a0, a1, 4) for q in (r, r + size)]
    box = [round(f(p[i] for p in pts), 2) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))]
    P.print(
        "printed_arc_text",
        box,
        TOPLINE,
        text=text,
        centre=[round(cx, 2), round(cy, 2)],
        r_mm=round(r, 2),
        from_deg=a0,
        to_deg=a1,
        size_mm=size,
        color=color,
        **k,
    )


# printed fields with dark letters: name of the word, field (left deck)
FIELDS = dict(
    t_active=(60.73, 27.55, 93.72, 30.55),
    t_vinyl=(176.06, 27.62, 190.05, 30.62),
    t_half=(13.79, 31.77, 23.90, 34.77),
    t_2x=(39.31, 31.76, 49.43, 34.76),
    t_reverse=(11.64, 53.24, 35.64, 56.24),
    t_view=(202.56, 53.29, 216.57, 56.29),
    t_area=(221.56, 53.28, 235.56, 56.28),
    t_syncoff=(225.79, 209.73, 237.33, 212.73),
    t_bjhalf=(19.41, 249.22, 27.79, 252.22),
    t_bj2=(35.40, 249.22, 43.78, 252.22),
    t_cueloop=(62.03, 270.45, 79.98, 273.45),
    t_saved=(86.37, 270.45, 104.34, 273.45),
    t_slicerl=(110.21, 270.46, 129.19, 273.46),
    t_pitchplay=(135.06, 270.46, 153.02, 273.46),
    t_keyup=(193.28, 290.81, 206.27, 293.79),
    t_keydown=(193.31, 326.27, 206.29, 329.25),
)
for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    jx, jy = JOG[0] + dx, JOG[1]
    for key in (
        "in",
        "out",
        "load",
        "back",
        "loadp",
        "deck",
        "select",
        "jogadj",
        "light",
        "heavy",
        "grid",
        "adj",
        "bjump",
        "rev",
        "fwd",
        "plus",
        "padmode",
        "param1",
        "playpause",
    ):
        dword(key, dx)
    hline(70.48, 72.72, 247.25, 0.38, dx=dx, note="minus sign over REV")
    hline(28.24, 35.23, 21.32, 0.5, dx=dx), hline(53.33, 59.82, 21.33, 0.5, dx=dx)
    hline(61.95, 96.87, 257.55, 0.5, dx=dx), hline(118.05, 152.98, 257.55, 0.5, dx=dx)
    for key, r in FIELDS.items():
        field(r, dx), dword(key, dx, DARK)
    field((159.10, 270.41, 183.88, 273.41), dx), dword("t_param2", dx, DARK), dword("t_p2l", dx, DARK), dword("t_p2r", dx, DARK)
    field((193.28, 270.46, 206.27, 276.19), dx), dword("t_tempo", dx, DARK), dword("t_range", dx, DARK)
    # letters on the keys
    dword("beat4", dx, "#fe8e03", level=L_KEY), dword("quantize", dx, "#ff4a4a", level=L_KEY), dword(
        "slip", dx, "#ff4a4a", level=L_KEY
    ), dword("censor", dx, "#ff4a4a", level=L_KEY)
    for key, col in (
        ("hotcue", "#e8e8e8"),
        ("roll", "#1fc795"),
        ("slicer", "#ff5448"),
        ("sampler", "#b07cff"),
        ("par_l", "#ff4a4a"),
        ("par_r", "#ff4a4a"),
    ):
        dword(key, dx, col, level=L_KEY)
    dword("sync", dx, "#f4f4f4", level=L_KEY)
    for key, col in (
        ("key_a", "#ff3a3a"),
        ("lock", "#ff3a3a"),
        ("key_b", "#4a8cff"),
        ("sync_b", "#4a8cff"),
        ("key_c", "#d0d0d0"),
        ("reset", "#d0d0d0"),
    ):
        dword(key, dx, col, level=L_FLAT)
    dword("cue", dx, "#1a1a1b", level=1.55), dword("play", dx, "#1a1a1b", level=1.55)
    word(*(WD["deck"]["d31"] if dx == 0 else WD["deck"]["d24"]), "#f0f0f0", level=0.8)
    field(
        (17.88, 217.75, 29.28, 221.15),
        dx,
        color="#c9c9c9",
        level=float(H_DARK),
        note="light grey field with dark letters on the SHIFT key; it is print, not light",
    )
    dword("shift", dx, DARK, level=round(float(H_DARK) + 0.01, 2))
    dword("bj_l", dx, "#f0f0f0", level=0.9, note="arrow to the left with a small square behind it"), dword(
        "bj_r", dx, "#f0f0f0", level=0.9, note="arrow to the right with a small square behind it"
    )
    # arrows and field that follow the jog: thin arcs with a half arrow head on the outer side
    for a0, a1, head in ((-161.5, -146.8, -1), (146.8, 161.5, 1)):
        arcline(
            jx,
            jy,
            112.0,
            a0,
            a1,
            0.5,
            0.5,
            note="arrow "
            + ("REV" if head < 0 else "FWD")
            + " along the jog; its head is a half arrow on the outer side, 3 degrees long and 1.5 mm high",
        )
        arcline(jx, jy, 112.5, *((-161.4, -158.5, 0.1, 1.5) if head < 0 else (158.5, 161.4, 1.5, 0.1)), note="arrow head")
    arcline(jx, jy, 110.79, -120.6, -113.7, 0.5, 0.5, note="double arrow GRID along the jog")
    arcline(jx, jy, 111.3, -120.5, -118.7, 0.1, 1.5, note="arrow head"), arcline(
        jx, jy, 111.3, -115.6, -113.8, 1.5, 0.1, note="arrow head"
    )
    arcline(jx, jy, 112.0, -45.4, -23.9, 0.55, 0.55, color=LIGHT, note="double arrow SKIP along the jog")
    arcline(jx, jy, 112.5, -45.4, -43.5, 0.1, 1.6, color=LIGHT, note="arrow head"), arcline(
        jx, jy, 112.5, -25.7, -23.9, 1.6, 0.1, color=LIGHT, note="arrow head"
    )
    arcline(
        jx,
        jy,
        113.78,
        -38.9,
        -30.4,
        4.05,
        4.05,
        color=LIGHT,
        note="light grey field between radius 111.75 and 115.8 with round outer corners; its short sides are slanted",
    )
    arctext("SKIP", jx, jy, 112.35, -36.6, -32.4, 2.35, DARK), arctext(
        "-", jx, jy, 112.35, -38.5, -37.5, 2.35, DARK, note="minus sign, 2.2 mm long"
    ), arctext("+", jx, jy, 112.35, -31.7, -30.5, 2.35, DARK, note="plus sign, 2.2 mm")
    # jog adjust scale: small dots every 24 degrees, end dashes, centre mark
    ax, ay = 228.5 + dx, 76.98
    P.print(
        "printed_dots",
        ring_box(ax, ay, 10.4),
        "M1",
        centre=[round(ax, 2), ay],
        r_mm=9.6,
        dot_mm=0.62,
        angles_deg=[-120, -96, -72, -48, -24, 24, 48, 72, 96, 120],
        end_dashes=dict(angles_deg=[-144, 144], r0=7.2, r1=10.6, w=0.45),
        color=WHITE,
        note="angles from the rear edge, clockwise seen from above",
    )
    vline(round(228.44 + dx, 2), 66.33, 69.78, 0.5, note="centre mark")
    # tempo tray: a long line every 10 mm, short ones every 2 mm, cut by the slot; the word stands on the floor of the tray
    for i in range(51):
        y, x0, x1, mm = (
            round(228.66 + 2 * i, 2),
            214.64 if i % 5 == 0 else 215.64,
            232.63 if i % 5 == 0 else 231.63,
            0.40 if i % 5 == 0 else 0.20,
        )
        for u, v in ((x0, 222.5), (224.7, x1)):
            hline(u, v, y, mm, "#d8d8d8", dx, "M1", level=-TRAY)
    dword("tempo", dx, "#d8d8d8", level=-TRAY)
    # jog window: white print that stays, lamps behind the grey fields
    arctext("DECK", jx, jy, 27.3, -8.6, 8.6, 2.3, "#d8d8d8", level=L_JOG)
    arctext(
        "MODE",
        jx,
        jy,
        29.8,
        189.2,
        170.8,
        2.3,
        "#d8d8d8",
        level=L_JOG,
        reads="from outside",
        note="stands on the lower half of the circle, upright for the player",
    )
    for a0, a1 in ((-35.0, -11.2), (11.2, 35.0), (145.0, 168.8), (191.2, 215.0)):
        arcline(jx, jy, 28.9, a0, a1, 0.35, 0.35, "#d8d8d8", level=L_JOG)
    for text, r, col in (
        ("3" if dx == 0 else "2", (102.75, 120.0, 105.15, 123.55), "#8a8a8c"),
        ("1" if dx == 0 else "4", (141.35, 120.05, 142.85, 123.5), "#ffffff" if dx == 0 else "#2f8dff"),
    ):
        word(text, r, col, dx, level=L_JOG, note="lights up when this deck is chosen; dark with the lights off")
    arctext(
        "SLIP",
        jx,
        jy,
        30.4,
        229.0,
        218.6,
        2.5,
        "#8a8a8c",
        level=L_JOG,
        reads="from outside",
        note="lights up red with SLIP; dark with the lights off",
    )
    arctext(
        "VINYL",
        jx,
        jy,
        30.4,
        141.5,
        128.0,
        2.5,
        "#33bbff",
        level=L_JOG,
        reads="from outside",
        note="lights up blue in vinyl mode; dark with the lights off",
    )
    word(
        "120.0",
        (113.9, 126.9, 131.6, 134.6),
        "#f4f4f4",
        dx,
        level=L_PIC,
        note="own generic figures at the place and size of the tempo display",
    ), word("BPM", (120.3, 135.7, 126.4, 137.8), "#f4f4f4", dx, level=L_PIC)
    word("+0.0%", (105.9, 138.6, 119.1, 142.1), "#f4f4f4", dx, level=L_PIC), word(
        "±8", (132.0, 138.6, 137.6, 142.1), "#f4f4f4", dx, level=L_PIC
    )
    word("01:23.4", (111.6, 149.2, 135.4, 154.4), "#f4f4f4", dx, level=L_PIC), word(
        "02:34.5", (111.6, 156.6, 135.4, 161.7), "#f4f4f4", dx, level=L_PIC
    )
P.print("printed_frame", [154.76, 27.37, 169.16, 30.77], TOPLINE, line_mm=0.4, corner_r=0.6, color=LIGHT), dword(
    "wake", 0.0, LIGHT
)
P.print("printed_icon", DW["power"][1], TOPLINE, icon="power (circle open at the rear with an upright line)", color=WHITE)
P.brand([106.0, 16.2, 141.2, 24.7], TOPLINE, "software partner logo, white, left deck"), P.brand(
    [574.0, 9.0, 597.0, 32.0], TOPLINE, "software partner logo and sign, right deck"
)

# mixer
P.brand([328.9, 6.3, 379.1, 13.6], TOPLINE, "maker logo"), P.brand(
    [332.9, 312.8, 375.2, 315.9], TOPLINE, "name of the crossfader technology"
)
SKIPWORDS = ("CLIP", "MIX", "LEVEL")
for text, r in WD["mix"]:
    if text == "MIX":
        P.print("printed_icon", [r[0], r[1], round(r[0] + 2.9, 2), r[3]], TOPLINE, icon="headphones", color=WHITE), word(
            text, [round(r[0] + 3.75, 2), round(r[1] + 0.35, 2), r[2], round(r[3] - 0.25, 2)]
        )
    elif text == "LEVEL" and r[0] < 262 and r[1] > 250:
        P.print("printed_icon", [r[0], r[1], round(r[0] + 2.9, 2), r[3]], TOPLINE, icon="headphones", color=WHITE), word(
            text, [round(r[0] + 3.75, 2), round(r[1] + 0.35, 2), r[2], round(r[3] - 0.25, 2)]
        )
    elif text in ("MOBIUS ⩘", "MOBIUS △"):
        cut = round(r[2] - (2.6 if "△" in text else 2.9), 2)
        word("MOBIUS", [r[0], r[1], round(cut - 0.4, 2), r[3]]), P.print(
            "printed_icon", [cut, r[1], r[2], r[3]], TOPLINE, icon="saw wave" if "⩘" in text else "triangle wave", color=WHITE
        )
    else:
        word(text.replace("-", "−"), r, "#ff6a6a" if text == "CLIP" else WHITE)
for text, r in WD["digits"] + WD["thru"]:
    word(text, r)
for (n, x), r in zip(CH, WD["big"]):
    word(n, r)
for key, (text, r) in WD["keys"].items():
    if key in ("t_auto", "t_tap"):
        field((432.04, 208.29, 441.41, 211.29) if key == "t_auto" else (446.53, 208.29, 455.91, 211.29)), word(text, r, DARK)
    elif key in ("beat_l", "beat_r"):
        word(text, r, "#f0f0f0", level=float(H_DARK))
    else:
        word(text, r, "#ffa04a" if text == "CUE" else "#f0f0f0", level=L_KEY)
hline(441.01, 447.01, 202.97, 0.5, src="M1", note="short line between the two BEAT keys")
word("‹ A", [312.0, 331.6, 320.1, 335.6]), word("B ›", [388.9, 331.6, 396.4, 335.6])
word("DDJ-1000SRT", [254.43, 335.1, 294.92, 339.68], note="model name")


def dots_scale(cx, cy, skip=(), mark=False, r0=7.45, r1=10.4, **k):
    """eleven places from -150 to 150 degrees: end dashes, dots of 1 mm on a circle of 9.8 mm, centre mark where the knob has a middle position"""
    P.print(
        "printed_dots",
        ring_box(cx, cy, 10.45),
        "M1",
        centre=[cx, cy],
        r_mm=9.8,
        dot_mm=1.0,
        angles_deg=[a for a in range(-120, 121, 30) if a not in skip and not (mark and a == 0)],
        end_dashes=dict(angles_deg=[-150, 150], r0=r0, r1=r1, w=0.5),
        color=WHITE,
        note="angles from the rear edge, clockwise seen from above",
        **k,
    )
    if mark:
        vline(cx, round(cy - 10.48, 2), round(cy - 7.36, 2), 0.5, note="centre mark")


for n, x in CH:
    dots_scale(x, 47.96)
    for y in (76.95, 105.97, 135.0):
        dots_scale(x, y, mark=True)
    for a0, a1, w0, w1 in (
        (-147.6, -98.0, 1.48, 1.12),
        (-98.0, -50.0, 1.12, 0.8),
        (-50.0, -2.5, 0.8, 0.6),
        (2.5, 50.0, 0.6, 0.8),
        (50.0, 98.0, 0.8, 1.12),
        (98.0, 147.6, 1.12, 1.48),
    ):
        arcline(
            x,
            169.0,
            8.71 + (w0 + w1) / 4,
            a0,
            a1,
            w0,
            w1,
            src="M1",
            note="white arc round COLOR in three pieces: inner radius 8.7 all along, 0.6 wide at the rear, 1.48 wide at both ends",
        )
for y, m in ((47.96, False), (76.95, False), (105.97, True), (135.0, True), (259.5, True), (291.0, False)):
    dots_scale(XM, y, mark=m)
dots_scale(XR, 135.0), dots_scale(XR, 291.0, mark=True), dots_scale(XR, 27.95, skip=(60, 90, 120), r1=9.95)
arcline(
    XR,
    27.95,
    9.68,
    58.2,
    118.4,
    0.75,
    0.75,
    src="M1",
    note="bracket in place of the last three dots, with short ticks outward to radius 10.75 at both ends and in the middle",
)
for a in (59.7, 89.7, 119.7):
    u, v = [[round(XR + r * sin(a), 2), round(27.95 - r * cos(a), 2)] for r in (10.0, 10.75)]
    P.print(
        "printed_line",
        [min(u[0], v[0]), min(u[1], v[1]) - 0.1, max(u[0], v[0]), max(u[1], v[1]) + 0.1],
        "M1",
        points=[u, v],
        line_mm=0.5,
        color=WHITE,
        note="tick of the bracket",
    )
for a0, a1, ri, w0, w1 in (
    (-152.0, -91.3, 8.76, 0.29, 0.39),
    (-88.4, -46.1, 8.79, 0.40, 0.58),
    (-43.3, -1.1, 8.82, 0.59, 0.71),
    (1.7, 43.7, 8.75, 0.73, 1.28),
    (46.4, 88.4, 8.59, 1.33, 1.70),
    (91.1, 151.3, 8.56, 1.73, 1.90),
):
    arcline(
        XM,
        225.0,
        ri + (w0 + w1) / 4,
        a0,
        a1,
        w0,
        w1,
        src="M1",
        note="white level scale of SAMPLER VOL in six pieces that grow wider clockwise",
    )
P.print(
    "printed_line",
    [
        round(XM + 10.2 * sin(-150), 2),
        round(225 + 6.0 * cos(30), 2),
        round(XM + 6.0 * sin(-150), 2),
        round(225 + 10.2 * cos(30), 2),
    ],
    "M1",
    points=[[round(XM + r * sin(-150.0), 2), round(225.0 - r * cos(-150.0), 2)] for r in (6.0, 10.2)],
    line_mm=0.5,
    color=WHITE,
    note="cross line that closes the thin end",
)
# fields of fine grey dots behind the section names: rows 0.6 apart, every second row shifted by half a step
for x0, y0, x1, y1 in [
    (247.88, 7.32, 280.57, 12.42),
    (427.49, 7.32, 459.59, 12.42),
    (247.88, 188.70, 280.57, 193.80),
    (247.88, 238.79, 280.57, 243.89),
    (427.84, 164.23, 460.43, 169.42),
] + [(x, 152.23, round(x + 32.7, 2), 183.72) for x in (247.70, 283.70, 319.69, 355.68, 391.68)]:
    P.print(
        "printed_pattern",
        [x0, y0, x1, y1],
        "M1",
        step_mm=1.2,
        row_step_mm=0.6,
        dot_mm=0.30,
        color="#8f8f91",
        note="fine dots 0.3 mm, 1.2 mm apart in a row, rows 0.6 mm apart and shifted by half a step; left out under the letters, keys and knobs",
    )
# section lines
for x, L, mm in (
    (282.05, ((7.28, 305.34),), 0.5),
    (426.02, ((7.28, 305.34),), 0.5),
    (318.04, ((16.29, 223.01), (274.0, 299.69)), 0.3),
    (354.03, ((16.29, 223.01), (274.0, 299.69)), 0.3),
    (390.03, ((16.29, 223.01), (274.0, 299.69)), 0.3),
):
    for a, b in L:
        vline(x, a, b, mm, "#d0d0d2")
hline(289.14, 331.51, 305.23, 0.3, "#d0d0d2", src="M1"), hline(376.56, 418.92, 305.23, 0.3, "#d0d0d2", src="M1")
# hooks and dots over the slide switches
for x, mic in ((264.1, True), (300.1, False), (336.1, False), (372.1, False), (408.1, False)):
    P.print(
        "printed_lines",
        [round(x - 9.15, 2), 20.1, round(x - 4.2, 2), 21.3],
        "M1",
        points=[[round(x - 8.95, 2), 20.1], [round(x - 8.95, 2), 21.1], [round(x - 4.2, 2), 21.1]],
        line_mm=0.4,
        color=WHITE,
        note="hook to the left position",
    )
    P.print(
        "printed_lines",
        [round(x + (0.0 if mic else 4.2), 2), 20.1, round(x + 9.15, 2), 21.3],
        "M1",
        points=[[round(x + (0.0 if mic else 4.2), 2), 21.1], [round(x + 8.95, 2), 21.1], [round(x + 8.95, 2), 20.1]],
        line_mm=0.4,
        color=WHITE,
        note="hook to the right position",
    )
    P.print(
        "printed_dots",
        [round(x - 3.5, 2), 20.6, round(x + 3.5, 2), 21.6],
        "M1",
        points=[[round(x + q, 2), 21.1] for q in ((-3.0,) if mic else (-3.0, 0.0, 3.0))],
        dot_mm=1.0,
        color=WHITE,
    )
P.print(
    "printed_icon",
    [271.37, 14.63, 274.70, 15.52],
    "M1",
    icon="thick bar over TALK OVER with three short rays above it: lamp of the talk-over function",
    color=WHITE,
)
for n, x in SLIDE.items():
    P.print(
        "printed_lines",
        [round(x - 7.66, 2), 282.8, round(x - 3.49, 2), 284.2],
        "M1",
        points=[[round(x - 7.46, 2), 282.8], [round(x - 7.46, 2), 283.72], [round(x - 3.49, 2), 283.72]],
        line_mm=0.35,
        color=WHITE,
        note="hook to A",
    )
    P.print(
        "printed_lines",
        [round(x + 3.51, 2), 282.8, round(x + 7.66, 2), 284.2],
        "M1",
        points=[[round(x + 3.51, 2), 283.72], [round(x + 7.46, 2), 283.72], [round(x + 7.46, 2), 282.8]],
        line_mm=0.35,
        color=WHITE,
        note="hook to B",
    )
    P.print(
        "printed_dots",
        [round(x - 3.5, 2), 283.22, round(x + 3.5, 2), 284.22],
        "M1",
        points=[[round(x + q, 2), 283.72] for q in (-3.0, 0.0, 3.0)],
        dot_mm=1.0,
        color=WHITE,
    )
# BEAT FX display: own generic words at the places of the real ones
for t, r in (
    ("LOW CUT ECHO", [430.6, 175.6, 451.8, 178.6]),
    ("AUTO", [430.6, 180.0, 436.6, 182.2]),
    ("120.0", [430.6, 183.4, 441.6, 186.6]),
    ("1/2", [446.4, 179.9, 457.6, 186.6]),
):
    word(t, r, "#eef4ff", src="COLCU", level=-2.9, note="own generic picture on the display")
exec(open(f"{HERE}/walls.py").read())
