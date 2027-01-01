# printed lines, frames, fields and signs
def ln(pts, mm, face="top", src=None, color=WHT, **kw):
    src = src or {"top": "TOP", "front": "FRONTD", "rear": "REARD"}[face]
    if face == "front":
        pts = [[x, r2(z - UP)] for x, z in pts]
    m = mm / 2
    P.print(
        "printed_line",
        [
            r2(min(p[0] for p in pts) - m),
            r2(min(p[1] for p in pts) - m),
            r2(max(p[0] for p in pts) + m),
            r2(max(p[1] for p in pts) + m),
        ],
        src,
        face=face,
        points=[[r2(a), r2(b)] for a, b in pts],
        line_mm=mm,
        color=color,
        **kw,
    )


def rnd(x0, y0, x1, y1, r, open_=None):
    p = [[r2(a), r2(b)] for a, b in rr(x1 - x0, y1 - y0, r, 6, (x0 + x1) / 2, (y0 + y1) / 2)]
    return p + [p[0], p[1]]


def field(x0, y0, x1, y1, r=0.6, face="top", **kw):
    P.print(
        "printed_fill",
        [x0, y0, x1, y1],
        kw.pop("src", {"top": "TOP", "rear": "REARD"}[face]),
        face=face,
        corner_r=r,
        color=kw.pop("color", WHT),
        **kw,
    )


def dots(pts, mm, face="top", **kw):
    if face == "front":
        pts = [[x, r2(z - UP)] for x, z in pts]
    P.print(
        "printed_dots",
        [
            r2(min(p[0] for p in pts) - mm / 2),
            r2(min(p[1] for p in pts) - mm / 2),
            r2(max(p[0] for p in pts) + mm / 2),
            r2(max(p[1] for p in pts) + mm / 2),
        ],
        {"top": "TOP", "front": "FRONTD", "rear": "REARD"}[face],
        face=face,
        points=[[r2(a), r2(b)] for a, b in pts],
        dot_mm=mm,
        color=WHT,
        **kw,
    )


LW = 0.5


def frame_of(id, what):
    p = [[r2(a), r2(b)] for a, b in T[id].pts]
    p = p if p[0] == p[-1] else p + [p[0]]
    ln(p, LW, title=what)


def header(x0, y0, x1, y1, what, r=1.5):
    """white field with two round corners at its rear end"""
    p = [q for q in rr(x1 - x0, 2 * (y1 - y0), r, 6, (x0 + x1) / 2, y1) if q[1] <= y1 + 0.001]
    p.sort(key=lambda q: math.atan2(q[0] - (x0 + x1) / 2, y1 - q[1]))
    P.print(
        "printed_fill",
        [x0, y0, x1, y1],
        "TOP",
        color=WHT,
        corner_r=0.6,
        points=p + [[x1, y1], [x0, y1]],
        title=what,
        note="only its two rear corners are round, radius 1.5 mm",
    )


for id, what in (
    ("F4788", "frame MIC"),
    ("F4787", "frame MONITOR"),
    ("F5586", "frame BOOTH/SEND"),
    ("F6406", "frame MASTER"),
    ("F5585", "frame FX1"),
    ("F5674", "frame FX2"),
    ("F5724", "frame DECK CHG., left"),
    ("F5725", "frame DECK CHG., right"),
    ("F5675", "stepped frame loop and cue, left"),
    ("F5722", "stepped frame loop and cue, right"),
    ("F5588", "frame PARAM"),
    ("F6262", "frame CF MODE"),
):
    frame_of(id, what)
for id, what in (("F4783", "field MIC"), ("F4784", "field MONITOR"), ("F6397", "field MASTER")):
    q = T[id]
    header(q.x0, q.y0, q.x1, q.y1, what)
header(422.0, 126.02, 447.0, 136.2, "field BOOTH/SEND")
for a, b2 in ((43.0, 156.0), (303.0, 416.0)):
    q = T["F5585" if a < 100 else "F5674"]
    ln([[q.x0, 18.0], [q.x1, 18.0]], LW, title="line under FX1 / FX2")
for id in ("F5675", "F5722"):
    q = T[id]
    ln([[q.x0, 82.7], [q.x1, 82.7]], LW, title="line between loop and cue keys")
for id, what in (("F26", "line round channel 2"), ("F19", "line round channel 3")):
    ln([[r2(a), r2(b)] for a, b in T[id].pts], LW, title=what)
# scales: dots round the knobs
for x, y, r, big in (
    [(55 + 30 * i + d, 30.68, 9.0, 0) for i in range(4) for d in (0, 260)]
    + [
        (25.52, 38.67, 9.0, 0),
        (25.52, 65.68, 9.0, 0),
        (25.52, 204.67, 9.0, 0),
        (25.52, 229.67, 9.0, 0),
        (217.5, 49.15, 9.0, 0),
        (242.5, 49.15, 9.0, 0),
        (434.5, 38.73, 10.5, 0),
        (434.5, 152.12, 9.0, 0),
        (434.5, 179.17, 9.0, 1),
        (434.5, 202.17, 9.0, 1),
    ]
    + [(x, y, 9.0, k) for x in (172.02, 195.02, 265.02, 288.02) for y, k in ((52.63, 0), (78.65, 1), (106.6, 1), (134.62, 1))]
):
    p = [[x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))] for a in range(-120, 121, 30) if a or not big]
    dots(p, 0.8, title="knob scale")
    if big:
        dots([[x, y - r]], 1.2, title="knob scale, larger dot in the middle")
for x, angs in (
    (172.28, (-45, -15, 15, 45)),
    (195.01, (-15, 15)),
    (265.01, (-15, 15)),
    (288.01, (-45, -15, 15, 45)),
    (434.5, (-60, -30, 0, 30, 60)),
):
    y, r0, r1 = (229.67, 6.6, 8.2) if x > 400 else (30.6, 6.7, 8.7)
    P.print(
        "printed_lines",
        [r2(x - r1), r2(y - r1), r2(x + r1), r2(y)],
        "TOP",
        points=[
            [
                r2(x + r0 * math.sin(math.radians(a))),
                r2(y - r0 * math.cos(math.radians(a))),
                r2(x + r1 * math.sin(math.radians(a))),
                r2(y - r1 * math.cos(math.radians(a))),
            ]
            for a in angs
        ],
        line_mm=0.5,
        color=WHT,
        title="places of the selector",
    )


# slider scales
def ticks(L, mm, what):
    P.print(
        "printed_lines",
        [min(q[0] for q in L), min(q[1] for q in L), max(q[2] for q in L), max(q[3] for q in L)],
        "TOP",
        points=[[r2(v) for v in q] for q in L],
        line_mm=mm,
        color=WHT,
        title=what,
    )


for x in (175.01, 205.01, 255.01, 285.0):
    Y = [170.17 + 4.5 * k for k in range(11)]
    ticks([[x + s * 3.3, y, x + s * 12.4, y] for y in Y[1:-1] for s in (-1, 1)], 0.5, "scale of a channel fader")
    ticks([[x + s * 3.3, y, x + s * 12.4, y] for y in (Y[0], Y[-1]) for s in (-1, 1)], 1.1, "end lines of a channel fader")
ticks(
    [[x, a, x, b2] for x in [207.88 + 4.425 * k for k in range(11)] for a, b2 in ((228.8, 237.4), (243.95, 252.6))],
    0.85,
    "scale of the crossfader",
)
for d in (0, 260):
    ticks(
        [[a + d, 60.2 + 6 * k, b2 + d, 60.2 + 6 * k] for k in range(11) for a, b2 in ((135.2, 141.7), (148.3, 154.8))],
        0.45,
        "scale of the pitch slider",
    )
    ln([[156.3 + d, 57.8], [158.4 + d, 57.8]], 0.4, title="minus at the pitch slider")
    ln([[155.9 + d, 122.05], [158.4 + d, 122.05]], 0.4, title="plus at the pitch slider")
    ln([[157.15 + d, 120.85], [157.15 + d, 123.25]], 0.4, title="plus at the pitch slider")
    ln([[98.0 + d, 76.2], [102.3 + d, 76.2]], LW, title="line from - to AUTO LOOP")
    ln([[120.4 + d, 76.2], [124.6 + d, 76.2]], LW, title="line from AUTO LOOP to +")
    ln([[112.6 + d, 106.7], [118.3 + d, 106.7]], LW, title="line from the light to the SAMP. key")
    for x0, y0, x1, y1, w in (
        (47.15, 96.84, 62.65, 99.92, 0.35),
        (69.35, 96.84, 84.85, 99.92, 0.35),
        (92.45, 96.84, 107.95, 99.92, 0.35),
        (114.85, 96.84, 130.35, 99.92, 0.35),
        (92.46, 105.02, 107.97, 108.08, 0.35),
    ):
        ln(rnd(x0 + d, y0, x1 + d, y1, 0.5), w, title="frame round SAMP.")
    for id in (("F5477", "F5475", "F5476") if d == 0 else ("F5490", "F5750", "F5751")):
        field(*[r2(v) for v in T[id].rect], r=0.4, title="white tag of MASTER, BEND or VINYL")
    # signs on the keys
    s = "deck_left" if d == 0 else "deck_right"
    x = 122.51 + d
    P.print(
        "printed_icon",
        [r2(x - 1.9), 58.2, r2(x + 2.0), 63.1],
        "TOP",
        icon="eighth note",
        on=f"{s}.key_lock",
        color=INK,
        outlines=[
            [[r2(x + a), b2] for a, b2 in q]
            for q in (
                [
                    [-0.1, 58.3],
                    [0.25, 58.3],
                    [0.6, 59.2],
                    [1.5, 60.0],
                    [1.85, 60.9],
                    [1.5, 61.9],
                    [1.45, 60.9],
                    [0.3, 60.1],
                    [0.3, 62.2],
                    [-0.1, 62.2],
                ],
                [[-1.7, 62.3], [-1.2, 61.7], [-0.3, 61.6], [0.25, 62.0], [0.0, 62.6], [-0.8, 63.0], [-1.6, 62.9]],
            )
        ],
        note="outline drawn over the picture, 0.2 mm",
    )
    q = 107.2 + d
    P.print(
        "printed_icon",
        [q, 239.3, r2(q + 12.2), 242.1],
        "TOP",
        icon="play / pause: triangle, slash, two bars",
        on=f"{s}.play",
        color=INK,
        outlines=[
            [[q, 239.3], [r2(q + 4.1), 240.7], [q, 242.1]],
            [[r2(q + 6.4), 239.1], [r2(q + 7.1), 239.1], [r2(q + 6.0), 242.4], [r2(q + 5.3), 242.4]],
            [[r2(q + 9.0), 239.4], [r2(q + 10.2), 239.4], [r2(q + 10.2), 242.0], [r2(q + 9.0), 242.0]],
            [[r2(q + 11.0), 239.4], [r2(q + 12.2), 239.4], [r2(q + 12.2), 242.0], [r2(q + 11.0), 242.0]],
        ],
    )
    for id, x0, dirn in (("bend_back", 46.0, -1), ("bend_fwd", 59.0, 1)):
        tri = [
            (
                [[x0 + a, 240.75], [x0 + a + 2.5, 239.7], [x0 + a + 2.5, 241.8]]
                if dirn < 0
                else [[x0 + a, 239.7], [x0 + a + 2.5, 240.75], [x0 + a, 241.8]]
            )
            for a in (0, 2.5)
        ]
        P.print(
            "printed_icon",
            [r2(x0 + d), 239.7, r2(x0 + 5 + d), 241.8],
            "TOP",
            icon="double triangle",
            on=f"{s}.{id}",
            color=WHT,
            outlines=[[[r2(a + d), b2] for a, b2 in t] for t in tri],
        )
    P.print(
        "printed_fill",
        [137.3 + d, 240.3, 140.1 + d, 241.1],
        "TOP",
        on=f"{s}.pitch_minus",
        color=WHT,
        corner_r=0.05,
        title="minus",
    )
    P.print(
        "printed_fill",
        [149.8 + d, 240.35, 152.5 + d, 241.15],
        "TOP",
        on=f"{s}.pitch_plus",
        color=WHT,
        corner_r=0.05,
        title="plus",
    )
    P.print(
        "printed_fill",
        [150.75 + d, 239.5, 151.55 + d, 242.0],
        "TOP",
        on=f"{s}.pitch_plus",
        color=WHT,
        corner_r=0.05,
        title="plus",
    )
    P.print(
        "printed_fill", [92.6 + d, 75.8, 95.4 + d, 76.6], "TOP", on=f"{s}.loop_minus", color=WHT, corner_r=0.05, title="minus"
    )
    P.print(
        "printed_fill", [127.1 + d, 75.8, 129.7 + d, 76.6], "TOP", on=f"{s}.loop_plus", color=WHT, corner_r=0.05, title="plus"
    )
    P.print(
        "printed_fill", [128.0 + d, 74.9, 128.8 + d, 77.5], "TOP", on=f"{s}.loop_plus", color=WHT, corner_r=0.05, title="plus"
    )
# selector: white tags
field(159.21, 21.92, 167.81, 24.96, title="field AUX 1")
field(274.92, 21.92, 283.52, 24.96, title="field AUX 2")
field(193.2, 15.6, 202.9, 18.5, title="field USB 1/2")
field(263.5, 15.6, 274.6, 18.5, title="field USB 3/4")
# middle
for a, b2 in ((218.5, 222.0), (238.0, 241.3)):
    ln([[a, 138.7], [b2, 138.7]], LW, title="line from the light to CF MODE")
for a, b2 in ((211.8, 222.5), (224.5, 235.3), (237.5, 248.3)):
    ln([[a, 120.2], [a, 119.1], [b2, 119.1], [b2, 120.2]], 0.35, title="bracket under the mode names")
ln([[222.2, 146.6], [225.1, 146.6]], 0.4, title="line beside CH2/3")
ln([[234.9, 146.6], [237.8, 146.6]], 0.4, title="line beside MASTER")
dots([[226.1, 146.6], [230.0, 146.6], [233.9, 146.6]], 0.8, title="places of the meter switch")
ln([[230.0, 157.8], [230.0, 159.7]], 0.4, title="line from the switch to the meters")
ln([[223.0, 161.4], [223.0, 159.7], [236.95, 159.7], [236.95, 161.4]], 0.4, title="bracket over the meters")
# power legend: two small keys, pressed and out
P.print(
    "printed_icon",
    [379.2, 6.2, 381.6, 8.3],
    "TOP",
    icon="key pressed in",
    color=WHT,
    outlines=[[[379.2, 7.9], [379.9, 7.9], [379.9, 7.1], [380.9, 7.1], [380.9, 7.9], [381.6, 7.9], [381.6, 8.3], [379.2, 8.3]]],
    tol_mm=0.5,
)
P.print(
    "printed_icon",
    [388.5, 6.0, 390.9, 8.3],
    "TOP",
    icon="key standing out",
    color=WHT,
    outlines=[[[388.5, 7.9], [389.1, 7.9], [389.1, 6.1], [390.3, 6.1], [390.3, 7.9], [390.9, 7.9], [390.9, 8.3], [388.5, 8.3]]],
    tol_mm=0.5,
)
# brand zones
P.brand([207.5, 14.4, 252.3, 24.4], "TOP", "maker name in white")
P.brand([422.0, 66.5, 447.0, 71.0], "TOP", "partner mark, white")
P.brand([428.3, 75.2, 440.9, 81.8], "TOP", "MIDI mark in a white frame")
P.brand([428.8, 86.0, 440.4, 101.5], "TOP", "partner mark, red frame with a red and white sign")
P.brand([421.4, 106.2, 446.9, 112.3], "TOP", "partner mark, red field with black and white letters")
for side in ("left", "right"):
    P.brand(LOGO_SIDE, "BSIDE", "maker name in black in the middle of the side cover", face=side)
# front wall
F_ = lambda pts, mm=0.45, **kw: ln(pts, mm, face="front", **kw)
for a, b2 in ((45.35, 105.57), (117.42, 177.64)):
    F_([[a, 28.9], [a, 30.5], [a + 0.5, 31.0], [b2 - 0.5, 31.0], [b2, 30.5], [b2, 28.9]], title="bracket over the MIC knobs")
for x in (54.47, 75.47, 96.47, 126.47, 147.47, 168.47, 195.97, 336.95):
    p = [[x + 9 * math.sin(math.radians(a)), 15.73 + 9 * math.cos(math.radians(a))] for a in range(-120, 121, 30) if a or x > 180]
    dots(p, 0.7, face="front", title="knob scale")
    if x < 180:
        dots([[x, 24.73]], 1.2, face="front", title="knob scale, larger dot in the middle")
F_([[395.4, 22.5], [395.4, 24.2], [395.9, 24.7], [437.3, 24.7], [437.8, 24.2], [437.8, 22.5]], title="bracket STANDBY MODE")
F_([[398.9, 19.2], [398.9, 13.4], [402.2, 13.4]], title="line from RESTART to its key")
F_([[416.95, 19.6], [416.95, 16.9]], title="line from STANDBY to its light")
dots([[426.8, 19.6], [432.1, 19.6]], 0.7, face="front", title="places of the standby switch")
for x in (294.45, 315.45, 358.45, 379.45):
    dots([[x - 3.93, 19.4], [x, 19.4], [x + 3.93, 19.4]], 0.6, face="front", title="places of the assign switch")
for r_c, ic, C_ in (
    ([328.7, 5.6, 333.9, 8.0], "crossfader curve, slow: two lines that cross", CURVE_L),
    ([340.9, 5.7, 344.8, 7.9], "crossfader curve, fast: a flat line with two steep ends", CURVE_R),
):
    P.print("printed_icon", r_c, "FRONTD", face="front", icon=ic, color=WHT, points=C_, line_mm=0.5)
    for q in C_:
        P.print(
            "printed_line",
            [
                r2(min(v[0] for v in q) - 0.25),
                r2(min(v[1] for v in q) - 0.25),
                r2(max(v[0] for v in q) + 0.25),
                r2(max(v[1] for v in q) + 0.25),
            ],
            "FRONTD",
            face="front",
            points=q,
            line_mm=0.5,
            color=WHT,
            title="stroke of the curve sign",
        )
# rear wall: name bars, frames
for a, b2, what in (
    (301.8, 367.2, "USB"),
    (261.6, 301.4, "BOOTH / SEND OUT"),
    (168.2, 261.2, "MASTER OUT"),
    (154.3, 167.8, "REC OUT"),
    (126.5, 153.8, "AUX IN"),
    (69.3, 126.0, "LINE"),
    (55.3, 68.8, "SIGNAL GND"),
    (12.2, 54.8, "MIC"),
):
    p = [q for q in rr(b2 - a, 9.8, 1.8, 6, (a + b2) / 2, 42.3) if q[1] >= 42.299]
    p.sort(key=lambda q: math.atan2(q[0] - (a + b2) / 2, q[1] - 42.3))
    P.print(
        "printed_fill",
        [a, 42.3, b2, 47.2],
        "REARD",
        face="rear",
        corner_r=1.0,
        color=WHT,
        points=[[a, 42.3]] + p + [[b2, 42.3]],
        title=f"white bar {what}",
        note="round corners only at the top, radius 1.8 mm",
    )
R_ = lambda pts, mm=0.35, **kw: ln(pts, mm, face="rear", **kw)
for x in (140.25, 94.7, 41.4):
    R_([[x, 43.1], [x, 46.4]], 0.3, color="#17171a", title="thin line in the white bar")


def bay(a, b2, z1a=37.5, z1b=37.5, r=2.0):
    p = (
        [[a, z1a], [a, 4.7 + r]]
        + [[a + r - r * math.cos(math.radians(t)), 4.7 + r - r * math.sin(math.radians(t))] for t in range(15, 91, 15)]
        + [[b2 - r + r * math.sin(math.radians(t)), 4.7 + r - r * math.cos(math.radians(t))] for t in range(0, 91, 15)]
        + [[b2, z1b]]
    )
    R_(p, title="frame under a white bar")


bay(301.6, 367.2)
bay(261.3, 301.6)
bay(168.0, 261.3)
bay(154.0, 168.0)
bay(126.25, 154.0)
bay(62.3, 126.25, z1a=22.5)
bay(12.2, 61.9, z1b=22.5)
for x, L in (
    (419.75, ((37.5, 17.6), (9.7, 4.9))),
    (396.1, ((37.5, 4.9),)),
    (333.3, ((37.5, 4.7),)),
    (317.4, ((37.5, 4.7),)),
    (140.25, ((37.5, 27.0), (18.3, 4.7))),
    (94.7, ((37.5, 4.7),)),
    (41.4, ((37.5, 4.7),)),
):
    for a, b2 in L:
        R_([[x, a], [x, b2]], title="dividing line")
R_([[69.1, 37.7], [69.1, 27.4], [62.1, 23.9], [55.0, 27.4], [55.0, 37.7]], title="pointed frame of SIGNAL GND")
R_([[59.3, 26.7], [60.0, 28.3], [64.1, 28.3], [64.9, 26.7]], 0.4, title="earth sign")
R_([[61.6, 26.9], [62.2, 28.3]], 0.4, title="earth sign, middle stroke", tol_mm=0.6)
dots(
    [[x + s * 2.25, 19.6] for x in (69.57, 103.06, 195.56, 309.54, 325.54, 341.54) for s in (-1, 1)],
    0.7,
    face="rear",
    title="places of the rear switches",
)
R_(rnd(275.7, 26.6, 287.4, 33.8, 0.4), 0.3, src="BREAR", title="frame of the small table", tol_mm=0.4)
R_(rnd(197.4, 28.4, 204.9, 35.0, 0.4), 0.3, src="BREAR", title="frame of the small table", tol_mm=0.4)
P.print(
    "printed_icon",
    [322.7, 43.0, 329.5, 46.5],
    "REARD",
    face="rear",
    icon="USB sign",
    color="#17171a",
    line_mm=0.35,
    outlines=[
        [[329.0, 44.75], [324.0, 44.75], [329.0, 44.75]],
        [[327.4, 44.75], [325.9, 46.0], [327.4, 44.75]],
        [[326.6, 44.75], [325.2, 43.5], [326.6, 44.75]],
    ],
    tol_mm=0.4,
)
P.print(
    "printed_icon",
    [432.9, 30.7, 437.3, 36.9],
    "BSIDE",
    face="rear",
    icon="padlock with the letter K cut out",
    color=WHT,
    outlines=[
        [[432.9, 30.7], [437.3, 30.7], [437.3, 34.6], [432.9, 34.6]],
        [
            [433.6, 34.6],
            [434.2, 34.6],
            [434.2, 35.7],
            [434.7, 36.3],
            [435.5, 36.3],
            [436.0, 35.7],
            [436.0, 34.6],
            [436.6, 34.6],
            [436.6, 35.9],
            [435.8, 36.9],
            [434.4, 36.9],
            [433.6, 35.9],
        ],
    ],
    note="units sold carry it 7.6 mm higher than the manual draws it",
)
P.print(
    "printed_icon",
    [388.3, 30.5, 391.3, 31.7],
    "REARD",
    face="rear",
    icon="key pressed in",
    color=WHT,
    outlines=[
        [[388.3, 30.5], [391.3, 30.5], [391.3, 30.8], [390.8, 30.8], [390.8, 31.7], [388.8, 31.7], [388.8, 30.8], [388.3, 30.8]]
    ],
)
P.print(
    "printed_icon",
    [379.0, 30.5, 382.0, 32.5],
    "REARD",
    face="rear",
    icon="key standing out",
    color=WHT,
    outlines=[
        [[379.0, 30.5], [382.0, 30.5], [382.0, 30.8], [381.5, 30.8], [381.5, 32.5], [379.5, 32.5], [379.5, 30.8], [379.0, 30.8]]
    ],
)
P.print(
    "printed_icon",
    [410.7, 5.0, 418.6, 7.3],
    "REARD",
    face="rear",
    icon="plug polarity: minus outside, plus inside (minus at the left as seen from behind)",
    color=WHT,
    line_mm=0.25,
    outlines=[
        [[418.6, 6.15], [417.45, 7.3], [416.3, 6.15], [417.45, 5.0]],
        [[413.0, 6.15], [411.85, 7.3], [410.7, 6.15], [411.85, 5.0]],
        [[415.6, 6.15], [415.2, 6.9], [414.6, 7.1], [414.0, 6.9], [413.7, 6.15], [414.0, 5.4], [414.6, 5.2], [415.2, 5.4]],
    ],
)
