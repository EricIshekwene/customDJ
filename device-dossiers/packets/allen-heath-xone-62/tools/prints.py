# printing of the Xone:62 packet; run by packet.py, which holds the readings and helpers
# ---- 13. printing on the top -------------------------------------------------------------------------------------------------------------
pol = lambda c, r, a: [round(c[0] + r * math.sin(math.radians(a)), 3), round(c[1] - r * math.cos(math.radians(a)), 3)]
box = lambda pts: [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)]
sh = lambda pts, dx: [[round(x + dx, 3), y] for x, y in pts]
line = lambda pts, w, what, src="TOP", face="top", color=WHITE, **kw: P.print(
    "printed_line", box(pts), src, face=face, points=pts, line_mm=w, color=color, title=what, **kw
)
fill = lambda pts, what, src="TOP", face="top", color=WHITE: P.print(
    "printed_icon", box(pts), src, face=face, icon=what, outline=pts, color=color, title=what
)
say = lambda w, r, color=WHITE, **kw: P.text(w, [round(v, 2) for v in r], "TOP", color=color, **kw)
dot = lambda c, q, what, color=WHITE: P.print(
    "printed_dots",
    [c[0] - q / 2, c[1] - q / 2, c[0] + q / 2, c[1] + q / 2],
    "TOP",
    points=[[round(c[0], 2), round(c[1], 2)]],
    dot_mm=q,
    color=color,
    title=what,
)
field = lambda r, cr, what: P.print(
    "printed_box", [round(v, 2) for v in r], "TOP", color=BLACK, corner_r=cr, title="gloss black " + what
)

# black fields and black dots first
for n in range(6):
    field([25.4 + 35 * n, 59.4, 51.7 + 35 * n, 69.9], 2.0, f"field of the input key, channel {n + 1}")
    field([24.5 + 35 * n, 224.4, 39.9 + 35 * n, 259.4], 2.5, f"field of the channel meter, channel {n + 1}")
field([239.6, 12.1, 287.5, 91.2], 4.0, "field of the main meter")
field([17.7, 309.5, 79.0, 347.8], 2.5, "field of the left filter")
field([211.2, 309.9, 272.5, 348.3], 2.5, "field of the right filter")
EQD, DOTS = [1.58, 2.03, 2.27, 2.57, 2.88, 2.55, 2.25, 2.0, 1.68, 1.37], {}
for c in range(-1, 60):
    for r in range(29):
        DOTS.setdefault(EQD[c % 10], []).append([round(24.94 + 3.5 * c, 2), round(88.76 + 3.5383 * r, 2)])
for q, pts in sorted(DOTS.items()):
    P.print(
        "printed_dots",
        box(pts),
        "TOP",
        points=pts,
        dot_mm=q,
        color=BLACK,
        title=f"black dot field of the EQ, columns with dots of {q} mm; white print lies over the dots",
    )
FCX = [236.26, 239.82, 243.39, 246.90, 250.44, 253.93, 257.48, 261.04, 264.54, 267.97, 271.6]
FCD = [1.61, 1.78, 2.08, 2.42, 2.65, 2.9, 2.62, 2.4, 2.12, 1.8, 1.6]
for c, (x, q) in enumerate(zip(FCX, FCD)):
    pts = [[x, round(176.04 + 3.541 * r, 2)] for r in range(38) if not (r in (0, 37) and c in (0, 10))]
    P.print(
        "printed_dots",
        box(pts),
        "TOP",
        points=pts,
        dot_mm=q,
        color=BLACK,
        title=f"black dot field of XFADE and VCF RESPONSE, column of {q} mm dots",
    )


# white rings
def segring(c, r0, r1, gap):
    line([pol(c, (r0 + r1) / 2, a) for a in range(0, 361, 10)], round(r1 - r0, 2), "white ring round a knob")
    for a in (0, 45, 90, 135, 225, 270, 315):
        line([pol(c, r0 - 0.1, a), pol(c, r1 + 0.15, a)], gap, "black line across the white ring", color=BLACK)


def ticks(c, r0, r1, angles, w=0.5):
    P.print(
        "printed_ticks",
        [c[0] - r1, c[1] - r1, c[0] + r1, c[1] + r1],
        "TOP",
        centre=list(c),
        r0=r0,
        r1=r1,
        marks=[[a, w] for a in angles],
        color=WHITE,
        title="end, quarter and middle marks",
    )


def tri(x0, x1, y0, y1, way):
    ym = (y0 + y1) / 2
    fill({"l": [[x0, ym], [x1, y0], [x1, y1]], "r": [[x1, ym], [x0, y0], [x0, y1]]}[way], "white triangle")


def keysign(x0, x1, y0, y1, out):
    """little picture of a push cap: a block on a foot plate when out, a flat trapezoid when in"""
    m, h = (x1 - x0) * 0.16, y1 - y0
    fill(
        (
            [[x0, y1], [x1, y1], [x1 - m, y1 - 0.3 * h], [x1 - m, y0], [x0 + m, y0], [x0 + m, y1 - 0.3 * h]]
            if out
            else [[x0, y1], [x1, y1], [x1 - 1.6 * m, y0], [x0 + 1.6 * m, y0]]
        ),
        "push cap out" if out else "push cap in",
    )


def hatch(r, what):
    x0, y0, x1, y1 = r
    S, w, h, k = [], x1 - x0, y1 - y0, 0.62
    s = k / 2
    while s < w + h:
        a = [x0 + max(0.0, s - h), y0 + min(h, s)]
        b = [x0 + min(w, s), y0 + max(0.0, s - w)]
        S.append([round(v, 2) for v in a + b])
        s += k * 1.4142
    P.print("printed_lines", [round(v, 2) for v in r], "TOP", points=S, line_mm=0.25, color=WHITE, title=what)


A5 = (-150, -90, 0, 90, 150)
for n in range(6):
    d = 35.0 * n
    for y in (99.6, 125.6, 150.7, 175.7):
        segring((round(39 + d, 2), y), 7.9, 9.1, 0.35)
    for y in (41.44, 78.57):
        ticks((round(39 + d, 2), y), 5.8, 7.4, A5)
    line(sh([[27.1, 39.3], [27.1, 52.4], [27.4, 53.1], [28.1, 53.4], [31.0, 53.4]], d), 0.45, "bracket from AUX to PRE")
    keysign(40.2 + d, 42.0 + d, 63.5, 65.1, True)
    keysign(40.2 + d, 42.0 + d, 66.8, 67.5, False)
    for y in (235.3, 244.3, 253.2, 290.7):
        line(sh([[48.9, y], [53.4, y]], d), 0.6, "fader scale bar")
    hatch([49.1 + d, 237.2, 53.3 + d, 243.0], "hatched field beside the fader, upper")
    hatch([49.1 + d, 245.3, 53.3 + d, 251.1], "hatched field beside the fader, lower")
    if n < 5:
        for y0, y1 in ((34.2, 57.9), (60.7, 305.5)):
            line([[58.2 + d, y0], [58.2 + d, y1]], 1.0, "white line between two channels")
    if n > 1:
        for y0, y1 in ((263.6, 265.5), (270.0, 276.3)):
            line(sh([[29.45, y0], [29.45, y1]], d), 0.45, "line XFADE, ON, X")
        line(
            sh([[29.45, 287.5], [29.45, 290.4], [29.75, 291.25], [30.4, 291.6], [31.3, 291.6]], d),
            0.45,
            "line from Y to the X/Y key",
        )
        tri(34.9 + d, 37.5 + d, 277.8, 280.7, "l")
        tri(34.9 + d, 37.3 + d, 283.0, 285.7, "r")
for c in ((278.94, 107.61), (278.94, 158.73), (254.04, 190.8), (254.04, 215.75)):
    ticks(c, 5.8, 7.4, A5 if c[1] != 158.73 else (-150, -90, 90, 150))  # BOOTH prints a 5 in place of the middle mark
segring((296.98, 231.78), 6.45, 7.35, 0.35)

# words of the strips
FIX = dict(
    mid1=[23.92, 116.1, 29.35, 118.55],
    mid1d=[26.1, 119.0, 27.1, 121.5],
    mid2d=[25.85, 144.1, 27.65, 146.6],
    xf=[26.52, 260.9, 32.97, 263.15],
    b5=[278.35, 151.05, 279.55, 152.7],
    b0=[274.3, 165.3, 275.7, 167.1],
    b10=[282.45, 165.3, 284.6, 167.1],
)
XTRA = {"m0": ("0", [281.9, 42.7, 283.5, 44.95]), "mon0": ("0", TW["m0"]["box"])}
for k, w in TW.items():
    if k.startswith("brand") or k == "b62":
        continue
    r, t, n = FIX.get(k, w["box"]), w["text"], w["n"]
    if k in XTRA:
        continue
    first = 2 if n == 4 else 0
    for i in range(first, first + (1 if n == 1 else {6: 6, 4: 4, 2: 2}[n])):
        dx = 35.0 * i if n > 1 else 0.0
        if k.startswith("num"):
            dx = 0.0 if r[0] > 60 else 35.0 * (int(k[3:]) - 1)
        say(t, [r[0] + dx, r[1], r[2] + dx, r[3]])
for t, r in XTRA.values():
    say(t, r)
for i in (0, 1):  # the sign under the faders of channels 1 and 2
    r = TW["fzinf"]["box"]
    say("∞", [r[0] + 35 * i, r[1], r[2] + 35 * i, r[3]])
P.print(
    "printed_dots",
    [260.5, 23.1, 262.3, 79.8],
    "TOP",
    points=[[261.4, round(24.0 + 4.99 * i, 2)] for i in range(12)],
    dot_mm=1.7,
    color=WHITE,
    title="white dots between the two columns of the main meter",
)
line([[255.5, 85.9], [255.5, 87.1], [255.8, 87.6], [256.4, 87.8], [257.5, 87.8]], 0.4, "hook from CUE to SPLIT")
line([[267.9, 85.9], [267.9, 87.1], [267.6, 87.6], [267.0, 87.8], [265.5, 87.8]], 0.4, "hook from PRG to SPLIT")
line([[255.4, 95.4], [294.3, 95.4], [295.0, 95.7], [295.3, 96.4], [295.3, 105.3]], 0.45, "line from the CUE lamp to MONITOR")
line([[295.3, 109.5], [295.3, 133.6], [295.0, 134.3], [294.3, 134.6], [289.9, 134.6]], 0.45, "line from MONITOR to AUX")
line([[290.6, 146.7], [294.3, 146.7], [295.0, 147.0], [295.3, 147.7], [295.3, 156.4]], 0.45, "bracket from MONO to BOOTH")
line([[295.3, 160.9], [295.3, 170.8], [295.0, 171.5], [294.3, 171.8], [290.0, 171.8]], 0.45, "bracket from BOOTH to MUTE")
line(
    [
        [262.2, 179.5],
        [268.1, 179.5],
        [268.8, 179.8],
        [269.1, 180.5],
        [269.1, 222.2],
        [268.8, 222.9],
        [268.1, 223.2],
        [263.6, 223.2],
    ],
    0.45,
    "bracket of XFADE",
)
line(
    [
        [262.2, 236.5],
        [268.2, 236.5],
        [268.9, 236.8],
        [269.2, 237.5],
        [269.2, 304.3],
        [268.9, 305.0],
        [268.2, 305.3],
        [263.9, 305.3],
    ],
    0.45,
    "bracket of VCF RESPONSE",
)
dot((254.15, 237.5), 1.1, "middle mark of RES")
line([pol((249.08, 254.7), 0.95, a) for a in range(0, 361, 24)], 0.5, "MILD sign, open ring")
line([[249.65, 253.95], [250.0, 253.2]], 0.5, "stem of the MILD sign")
dot((259.5, 254.7), 2.1, "WILD sign, full")
line([[258.8, 254.0], [258.3, 253.2]], 0.5, "stem of the WILD sign")
line([[259.4, 269.6], [260.9, 267.2], [264.5, 267.2]], 0.4, "high pass curve")
line([[259.3, 284.7], [260.9, 284.7], [262.1, 282.0], [263.0, 284.7], [265.0, 284.7]], 0.4, "band pass curve")
line([[259.5, 297.5], [262.9, 297.3], [264.5, 299.8]], 0.4, "low pass curve")
for d in (0.0, 220.1):
    for x, y, q in (
        (25.2, 331.7, 2.1),
        (22.1, 324.6, 2.8),
        (25.0, 317.2, 3.1),
        (32.4, 313.6, 3.8),
        (40.4, 316.6, 4.6),
        (44.4, 324.5, 5.6),
        (41.3, 333.4, 7.2),
    ):
        dot((x + d, y), q, "frequency dot: the seven dots grow clockwise from the lower left")
line([[64.0, 319.3], [64.0, 337.6], [63.7, 338.3], [63.0, 338.6], [60.1, 338.7]], 0.45, "line from the FILTER lamp to VCF, left")
line(
    [[221.1, 319.4], [221.1, 337.7], [221.4, 338.4], [222.1, 338.7], [225.2, 338.8]],
    0.45,
    "line from the FILTER lamp to VCF, right",
)
for a, b in (([69.8, 328.7], [76.0, 330.5]), ([69.8, 330.5], [76.0, 328.7])):
    line([a, b], 0.4, "slow crossfade sign: two crossed lines")
line([[69.8, 332.2], [76.0, 332.2]], 0.4, "fast cut sign")
line([[69.9, 334.1], [71.6, 332.7], [73.0, 332.3], [74.4, 332.7], [75.9, 334.1]], 0.4, "fast cut sign")
for c, what in (((268.2, 101.8), "beside MONITOR"), ((294.9, 304.9), "behind the headphone socket")):
    line([pol(c, 3.0, a) for a in range(-90, 91, 15)], 0.45, "headphones sign, band, " + what)
    for s in (-1, 1):
        fill(
            [
                [round(c[0] + s * 1.8, 2), c[1] - 0.1],
                [round(c[0] + s * 3.5, 2), c[1] + 0.1],
                [round(c[0] + s * 3.5, 2), c[1] + 1.9],
                [round(c[0] + s * 1.8, 2), c[1] + 2.0],
            ],
            "headphones sign, ear cup",
        )
P.brand([135.8, 14.0, 181.9, 24.0], "TOP", "maker name")
P.brand([133.0, 24.6, 187.0, 36.0], "TOP", "family name with its sign")
P.brand([235.0, 125.0, 265.5, 154.5], "TOP", "maker's X sign, large")
P.brand([277.5, 194.9, 315.0, 210.3], "TOP", "model number, large")

# ---- 13b. printing on the rear --------------------------------------------------------------------------------------------------------------
Z = lambda v: round(105 - v, 2)
RB = lambda u0, v0, u1, v1: [round(320 - u1, 2), Z(v1), round(320 - u0, 2), Z(v0)]
rsay = lambda w, u0, v0, u1, v1, color=WHITE: P.text(w, RB(u0, v0, u1, v1), "REAR", face="rear", color=color)
rline = lambda pts, w, what, color=WHITE: line(
    [[round(320 - u, 2), Z(v)] for u, v in pts], w, what, src="REAR", face="rear", color=color
)
rfill = lambda pts, what, color=WHITE: fill(
    [[round(320 - u, 2), Z(v)] for u, v in pts], what, src="REAR", face="rear", color=color
)
rbox = lambda u0, v0, u1, v1, color, what, r=0.05: P.print(
    "printed_box", RB(u0, v0, u1, v1), "REAR", face="rear", color=color, corner_r=r, title=what
)
RFIX = dict(
    clean1=(94.2, 51.8, 110.4, 53.9),
    mix=(153.6, 59.5, 165.3, 61.6),
    inp2=(231.6, 59.8, 239.8, 61.9),
    num2=(241.2, 58.0, 244.4, 61.9),
    fv1=(69.1, 88.8, 78.2, 90.2),
    fv2=(80.0, 88.8, 98.0, 90.3),
)
for k, w in RW.items():
    if k == "eng":
        continue
    rsay(w["text"], *RFIX.get(k, w["box"]))
P.brand(RB(260.4, 98.3, 300.4, 99.6), "REAR", "line that says where it was engineered and by which company", face="rear")
rbox(22.7, 21.7, 46.8, 28.1, WHITE, "white field of the warning")
rline([[9.5, 17.3], [59.9, 17.3], [59.9, 29.0], [9.5, 29.0], [9.5, 17.3]], 0.35, "frame of the warning")
rline([[22.8, 18.1], [46.7, 18.1], [46.7, 28.1], [22.8, 28.1], [22.8, 18.1]], 0.35, "inner frame of the warning")
rsay("RISK OF ELECTRIC SHOCK", 23.7, 22.9, 45.7, 24.3, color=INK)
rsay("DO NOT OPEN", 28.9, 25.2, 40.6, 26.6, color=INK)
for a, c, sign in ((10.5, 22.4, "bolt"), (47.3, 59.2, "mark")):
    b, d, m = 18.0, 28.2, (a + c) / 2
    rfill([[m, b], [c, d], [a, d]], "white warning triangle")
    if sign == "bolt":
        rfill(
            [
                [m + 0.1, 20.0],
                [m + 0.75, 20.0],
                [m + 0.35, 22.7],
                [m + 0.95, 22.6],
                [m + 0.05, 25.7],
                [m + 0.35, 25.8],
                [m - 0.45, 27.3],
                [m - 0.75, 25.6],
                [m - 0.4, 25.7],
                [m - 0.1, 23.6],
                [m - 0.85, 23.7],
            ],
            "black bolt in the triangle",
            color=INK,
        )
    else:
        rfill(
            [[m - 0.6, 19.9], [m - 0.3, 19.6], [m + 0.3, 19.6], [m + 0.6, 19.9], [m + 0.25, 25.6], [m - 0.25, 25.6]],
            "black exclamation mark in the triangle",
            color=INK,
        )
        rfill(
            [
                [round(m + 0.5 * math.cos(t * math.pi / 6), 2), round(26.75 + 0.5 * math.sin(t * math.pi / 6), 2)]
                for t in range(12)
            ],
            "its dot",
            color=INK,
        )
rline([[40.6, 64.9], [61.0, 64.9], [61.0, 68.4], [40.6, 68.4], [40.6, 64.9]], 0.3, "frame of the mains voltage")
rline([[68.0, 87.5], [98.8, 87.5], [98.8, 90.8], [68.0, 90.8], [68.0, 87.5]], 0.3, "frame of the fuse values")
rline([[79.2, 87.5], [79.2, 90.8]], 0.3, "its divider")
rfill(
    [[5.0, 80.2], [8.9, 80.2], [8.5, 79.7], [8.2, 79.7], [8.2, 77.3], [5.7, 77.3], [5.7, 79.7], [5.4, 79.7]], "power button out"
)
rfill(
    [[4.7, 83.4], [9.0, 83.4], [8.6, 83.05], [8.25, 83.05], [8.25, 82.0], [5.5, 82.0], [5.5, 83.05], [5.1, 83.05]],
    "power button in",
)


def bracket(u, v0, v1, a0, a1, what, w=0.35):
    rline(
        [
            [a0, v0],
            [u + 0.8, v0],
            [u + 0.2, v0 + 0.2],
            [u, v0 + 0.8],
            [u, v1 - 0.8],
            [u + 0.2, v1 - 0.2],
            [u + 0.8, v1],
            [a1, v1],
        ],
        w,
        "bracket of " + what,
    )


bracket(91.0, 20.8, 48.4, 94.8, 94.6, "BOOTH")
bracket(108.8, 20.8, 48.4, 112.4, 112.4, "AUX OUT")
bracket(130.9, 7.5, 33.5, 134.5, 134.5, "RECORD OUT")
for u, v0, v1, a0, a1, what in (
    (164.3, 7.55, 40.8, 172.5, 167.8, "input 6"),
    (202.7, 7.65, 40.95, 210.8, 206.1, "input 5"),
    (240.9, 7.8, 41.05, 249.0, 244.6, "input 4"),
    (278.6, 8.0, 41.2, 286.8, 282.4, "input 3"),
):
    bracket(u, v0, v1, a0, a1, what)
for u0, g0, g1, u1, v, leg, what in (
    (131.0, 152.4, 166.6, 188.0, 60.2, 64.0, "MIX OUT"),
    (218.5, 231.2, 244.6, 256.6, 60.5, 64.2, "INPUT 2"),
    (270.5, 283.1, 296.4, 308.3, 60.5, 64.2, "INPUT 1"),
):
    rline([[u0, leg], [u0, v + 0.8], [u0 + 0.2, v + 0.2], [u0 + 0.8, v], [g0, v]], 0.35, f"bracket of {what}, one half")
    rline([[g1, v], [u1 - 0.8, v], [u1 - 0.2, v + 0.2], [u1, v + 0.8], [u1, leg]], 0.35, f"bracket of {what}, other half")
for u, v0, v1, what in (
    [(142.85, 21.5, 26.0, "RECORD")]
    + [(u, 21.6, 26.1, "input") for u in (175.85, 190.1, 214.15, 228.35, 252.4, 266.15, 290.45, 304.2)]
    + [(101.5, 34.3, 41.5, "BOOTH"), (119.6, 34.3, 41.5, "AUX OUT"), (251.4, 78.0, 84.0, "LINE 2"), (303.1, 78.0, 84.0, "LINE 1")]
):
    rbox(u - 3.0, v0, u + 3.0, v1, WHITE, "white bar that joins left and right, " + what)
for u in (210.4, 286.3):
    rline([[u, 48.9], [u, 50.8]], 0.4, "earth sign")
    for i, w in enumerate((3.5, 2.0, 0.7)):
        rline([[u - w, 50.8 + 1.55 * i], [u + w, 50.8 + 1.55 * i]], 0.4, "earth sign")
a, b, c, d = 200.0, 76.0, 207.8, 84.2
rline([[a, b + 0.4], [c, d]], 0.45, "crossed out bin")
rline([[c, b + 0.4], [a, d]], 0.45, "crossed out bin")
rline([[a + 1.6, b + 1.4], [a + 2.2, d - 0.6], [c - 2.2, d - 0.6], [c - 1.6, b + 1.4], [a + 1.6, b + 1.4]], 0.4, "bin")
rbox(200.6, 84.8, 207.2, 86.4, WHITE, "bar under the bin")
a, b, c, d = 199.8, 87.9, 207.2, 92.8
r = (d - b) / 2 - 0.25
for u0 in (a + r + 0.2, c - 0.3):
    rline(
        [[u0 + r * math.sin(math.radians(t)), (b + d) / 2 - r * math.cos(math.radians(t))] for t in range(0, -181, -15)],
        0.6,
        "CE sign",
    )
rline([[c - 0.3 - r, (b + d) / 2], [c - 0.6, (b + d) / 2]], 0.6, "CE sign")
P.brand(RB(104.0, 65.0, 116.5, 74.5), "REAR", "test house mark", face="rear")
P.brand(RB(4.9, 4.2, 65.1, 12.2), "REAR", "model name with its sign", face="rear")

# ---- 13c. front and ends ---------------------------------------------------------------------------------------------------------------------
P.brand([69.5, 48.0, 243.0, 72.5], "FRONT", "model name with its sign, large", face="front")
P.text(
    "PROFESSIONAL DJ MIXER",
    [77.5, 39.2, 239.0, 43.6],
    "FRONT",
    face="front",
    color=WHITE,
    letter_spacing="wide: the words fill the width",
)
P.brand([91.0, 40.7, 267.5, 64.0], "LEFT", "maker name, letters 23.3 high", face="left")
P.brand([91.0, 40.7, 267.5, 64.0], "HERO", "maker name, letters 23.3 high", face="right")
P.brand(
    [2.0, 6.0, 119.0, 13.5], "HERO", "small print, three lines, not readable on any picture; it names the maker", face="right"
)
