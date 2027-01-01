# printing of the Xone:92 packet; run by packet.py, which holds the readings and helpers
# ---- 13. printing on the top -------------------------------------------------------------------------------------------------------------
pol = lambda c, r, a: [round(c[0] + r * math.sin(math.radians(a)), 3), round(c[1] - r * math.cos(math.radians(a)), 3)]
box = lambda pts: [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)]
line = lambda pts, w, what, src="TOP", face="top", color=WHITE, **kw: P.print(
    "printed_line", box(pts), src, face=face, points=pts, line_mm=w, color=color, title=what, **kw
)
fill = lambda pts, what, src="TOP", face="top", color=WHITE: P.print(
    "printed_icon", box(pts), src, face=face, icon=what, outline=pts, color=color, title=what
)
say = lambda w, r, color=WHITE: P.text(w, [round(v, 2) for v in r], "TOP", color=color)
rc = lambda f, dx=0.0: [
    round(float(f["x0"]) + dx, 2),
    round(float(f["y0"]), 2),
    round(float(f["x1"]) + dx, 2),
    round(float(f["y1"]), 2),
]

# black fields and black dots first
for k, what in (
    ("mic_box", "field of the two mic strips"),
    ("ph1", "field of PHONO / LINE, channel 1"),
    ("ph2", "channel 2"),
    ("ph3", "channel 3"),
    ("ph4", "channel 4"),
    ("meter1", "meter field, channel 1"),
    ("meter2", "channel 2"),
    ("meter3", "channel 3"),
    ("meter4", "channel 4"),
    ("mast_meter", "field of the main meter"),
    ("master", "field MASTER"),
    ("booth", "field BOOTH"),
    ("monitor", "field MONITOR"),
    ("xf_lamps", "field of the four lamps"),
):
    r = rc(BX[k])
    r[1], r[3] = {"booth": 140.4, "monitor": 188.2}.get(k, r[1]), {"master": 139.55, "booth": 187.4}.get(
        k, r[3]
    )  # 0.8 mm of grey plate shows between these fields
    P.print(
        "printed_box",
        r,
        "TOP",
        color=BLACK,
        corner_r=1.2 if k.startswith("meter") or k == "xf_lamps" else 2.0,
        title="gloss black " + what,
    )
DOTS = {}
for c in range(41):
    for r in range(26):
        if r in (0, 25) and c in (0, 40):
            continue
        DOTS.setdefault([1.68, 1.64, 1.97, 2.25, 2.35, 2.6, 2.3, 2.2, 1.95, 1.66][c % 10], []).append(
            [round(90.638 + 3.5008 * c, 2), round(96.58 + 3.5278 * r, 2)]
        )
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
for n, x0, y0 in ((1, 61.046, 211.99), (2, 235.05, 211.95)):
    DOTS = {}
    for r in range(39):
        for c in range(11):
            if r in (0, 38) and c in (0, 10):
                continue
            DOTS.setdefault([1.21, 1.52, 1.80, 2.05, 2.25, 2.5, 2.25, 2.05, 1.80, 1.52, 1.21][c], []).append(
                [round(x0 + 3.1123 * c, 2), round(y0 + 3.525 * r, 2)]
            )
    for q, pts in sorted(DOTS.items()):
        P.print(
            "printed_dots",
            box(pts),
            "TOP",
            points=pts,
            dot_mm=q,
            color=BLACK,
            title=f"black dot field of filter {n}, columns with dots of {q} mm",
        )
extra = [[round(61.046 + 3.1123 * c, 2), round(211.99 + 3.525 * r, 2)] for r in range(33, 39) for c in (11, 12)]
P.print(
    "printed_dots",
    box(extra),
    "TOP",
    points=extra,
    dot_mm=1.05,
    color=BLACK,
    title="filter 1 only: two more columns of small dots beside the curve knob",
)


# white rings
def segring(c, r0, r1, gap):
    pts = [pol(c, (r0 + r1) / 2, a) for a in range(0, 361, 10)]
    line(pts, round(r1 - r0, 2), "white ring round a knob")
    for a in range(0, 360, 45):
        line([pol(c, r0 - 0.1, a), pol(c, r1 + 0.15, a)], gap, "black line across the white ring", color=BLACK)


EQY = (106.1, 129.15, 152.15, 175.15)
for n in range(4):
    for y in EQY:
        segring((108.42 + 35 * n, y), 7.6, 9.1, 0.35)
for c in ((24.98, 87.15), (47.98, 87.15), (289.05, 102.1), (289.05, 127.15), (288.95, 276.3)):
    segring(c, 5.7, 7.3, 0.45)


# ticks round the knobs
def ticks(c, r0, r1, angles, w=0.55):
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


A3, A5 = (-150, -90, 90, 150), (-150, -90, 0, 90, 150)
for n in range(4):
    for y in (24.1, 50.1, 87.2):
        ticks((112 + 35 * n, y), 6.2, 7.4, A5)
for n in range(2):
    for y in (24.1, 50.1):
        ticks((25 + 23 * n, y), 6.2, 7.4, A5)
    for y in (106.1, 125.1, 144.1, 163.1):
        ticks((25 + 23 * n, y), 6.2, 7.4, A5)
ticks((252.0, 24.1), 6.2, 7.4, A5)
ticks((289.05, 163.2), 6.2, 7.4, A5)
ticks((289.05, 253.4), 8.2, 10.5, A5)
for d in (0, -174):
    ticks((252 + d, 87.1), 8.2, 10.5, A5)
    P.print(
        "printed_dots",
        [251.4 + d, 166.15, 252.5 + d, 167.25],
        "TOP",
        points=[[251.95 + d, 166.7]],
        dot_mm=1.1,
        color=WHITE,
        title="middle mark of RES",
    )
    P.print(
        "printed_dots",
        [256.2 + d, 182.9, 258.4 + d, 185.1],
        "TOP",
        points=[[257.3 + d, 184.0]],
        dot_mm=2.1,
        color=WHITE,
        title="WILD sign, full",
    )
    line([[256.2 + d, 182.5], [256.9 + d, 183.4]], 0.5, "stem of the WILD sign")
    line([pol((247.0 + d, 184.0), 0.93, a) for a in range(0, 361, 24)], 0.5, "MILD sign, open ring")
    line([[247.65 + d, 183.25], [248.3 + d, 182.0]], 0.5, "stem of the MILD sign")
    for x, y, q in (
        (244.7, 317.6, 1.94),
        (241.5, 310.5, 2.67),
        (244.5, 303.0, 2.98),
        (252.0, 299.6, 3.7),
        (259.9, 302.6, 4.6),
        (263.9, 310.5, 5.6),
        (260.9, 319.4, 7.0),
    ):
        P.print(
            "printed_dots",
            [x + d - q / 2, y - q / 2, x + d + q / 2, y + q / 2],
            "TOP",
            points=[[round(x + d, 2), y]],
            dot_mm=q,
            color=WHITE,
            title="FREQ dot: the seven dots grow clockwise from the lower left",
        )

# words of the strips
G4 = {k[3:]: v for k, v in PRN.items() if k.startswith("ch.")}
GM = {k[4:]: v for k, v in PRN.items() if k.startswith("mic.")}
GF = {k[4:]: v for k, v in PRN.items() if k.startswith("fil.")}
CHW = dict(
    AUX_1w="AUX",
    n1="1",
    AUX_2w="AUX",
    n2="2",
    inf1="∞",
    p6_1="+6",
    inf2="∞",
    p6_2="+6",
    PRE1="PRE",
    PRE2="PRE",
    PHONO="PHONO",
    LINE="LINE",
    LEVEL="LEVEL",
    HI="HI",
    MID1="MID",
    MID1n="1",
    MID2="MID",
    MID2n="2",
    LO="LO",
    eq1min="∞",
    eq1max="+6",
    eq2min="-30",
    eq2max="+6",
    eq3min="-30",
    eq3max="+6",
    eq4min="∞",
    eq4max="+6",
    FILTER="FILTER",
    F1="1",
    F2="2",
    OFFf="OFF",
    XFADE="XFADE",
    X="X",
    Y="Y",
    OFFx="OFF",
    CUE="CUE",
    m10="+10",
    m6="+6",
    m3="+3",
    m0="+0",
    mm10="-10",
    mm15="-15",
    mm20="-20",
    inf_f="∞",
)
MW = dict(
    AUX_1w="AUX",
    inf1="∞",
    AUX_2w="AUX",
    inf2="∞",
    PRE1="PRE",
    MIC="MIC",
    RTN="RTN",
    LEVEL="LEVEL",
    lv0="0",
    lv10="10",
    HI="HI",
    MID1="MID",
    MID1n="1",
    MID2="MID",
    MID2n="2",
    LO="LO",
    e1p="+15",
    e2m="-15",
    e2p="+15",
    e3m="-15",
    e3p="+15",
    e4m="-15",
    e4p="+15",
    CUE="CUE",
    DUCK="DUCK",
    OFF="OFF",
    ON="ON",
    ONl="ON",
    inf_f="∞",
)
FW = dict(
    LFO="LFO",
    DEPTH="DEPTH",
    MIN="MIN",
    MAX="MAX",
    ONw="ON",
    TEMPO="TEMPO",
    TAP="TAP",
    RES="RES",
    MILD="MILD",
    WILD="WILD",
    VCFTO="VCF TO",
    XFADER="XFADER",
    HPF="HPF",
    BPF="BPF",
    LPF="LPF",
    FREQ_30="30Hz",
    FREQ_20k="20kHz",
)


def tri(x0, x1, y0, y1, way):
    ym, xm = (y0 + y1) / 2, (x0 + x1) / 2
    fill(
        {
            "l": [[x0, ym], [x1, y0], [x1, y1]],
            "r": [[x1, ym], [x0, y0], [x0, y1]],
            "u": [[xm, y0], [x1, y1], [x0, y1]],
            "d": [[xm, y1], [x1, y0], [x0, y0]],
        }[way],
        "white triangle",
    )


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
    while s < w + h:  # strokes that rise to the right, 45 degrees
        a = [x0 + max(0.0, s - h), y0 + min(h, s)]
        b = [x0 + min(w, s), y0 + max(0.0, s - w)]
        S.append([round(v, 2) for v in a + b])
        s += k * 1.4142
    P.print("printed_lines", [round(v, 2) for v in r], "TOP", points=S, line_mm=0.25, color=WHITE, title=what)


for n in range(1, 5):
    d = 35.0 * (n - 4)
    for k, w in CHW.items():
        r = rc(G4[k], d)
        if k in ("m10", "m3", "m0"):  # the plus sign was too faint for the reading
            r[0] = round(r[2] - {"m10": 3.45, "m3": 2.35, "m0": 2.4}[k], 2)
        if k in ("mm10", "mm15", "mm20"):  # the figures under zero all start in one line
            r = [round(209.95 + d, 2), r[1], round(209.95 + d + 3.4, 2), r[3]]
        say(w, r)
    for w, y in (("-3", 262.3), ("-6", 267.35)):
        say(w, [210.0 + d, y, 212.3 + d, y + 1.75])
    say(str(n), rc(CH[n]["num"]) if "num" in CH[n] else rc(G4["num"], d))
    for k, yb in (("br1", 37.2), ("br2", 63.25)):
        x, y = float(G4[k]["x0"]) + d + 0.17, float(G4[k]["y0"])
        line([[x, y], [x, yb], [x + 3.2, yb]], 0.34, "bracket from AUX to PRE")
    keysign(219.1 + d, 221.0 + d, 70.9, 72.5, True)
    keysign(219.1 + d, 221.0 + d, 74.15, 75.0, False)
    for y0, y1 in ((190.7, 193.9), (204.8, 208.0)):
        tri(206.5 + d, 209.35 + d, y0, y1, "l")
        tri(217.35 + d, 220.2 + d, y0, y1, "r")
    for y in (247.33, 256.35, 265.4, 302.5):
        line([[215.45 + d, y], [219.75 + d, y]], 0.62, "fader scale bar")
    hatch([215.6 + d, 249.2, 219.5 + d, 255.1], "hatched field +10 to +3 beside the fader")
    hatch([215.6 + d, 257.5, 219.5 + d, 264.1], "hatched field 0 to -6 beside the fader")
for n in (1, 2):
    d = 23.0 * (n - 2)
    for k, w in MW.items():
        say(w, rc(GM[k], d))
    say("PK !", [41.3 + d, 222.7, 46.3 + d, 224.7])
    say("-15", [40.7 + d, 112.35, 43.4 + d, 114.1])
    say("1", [37.4 + d, 22.3, 38.1 + d, 24.0])
    say("2", [37.2 + d, 48.3, 38.3 + d, 50.2])
    for y in (30.35, 56.45):
        say("+6", [52.2 + d, y, 54.2 + d, y + 1.65])
    say(str(n), rc(MC[n]["num"]))
    for k, yb in (("br1", 37.1), ("br2", 63.1)):
        x, y = float(GM[k]["x0"]) + d + 0.17, float(GM[k]["y0"])
        line([[x, y], [x, yb], [x + 3.2, yb]], 0.34, "bracket from AUX to PRE")
    keysign(50.0 + d, 51.7 + d, 70.8, 72.3, True)
    keysign(50.0 + d, 51.7 + d, 74.05, 74.85, False)
    tri(39.7 + d, 43.0 + d, 193.4, 196.3, "u")
    tri(39.7 + d, 43.0 + d, 211.9, 214.75, "d")
    for y in (248.8, 257.85, 266.7, 303.9):
        line([[39.3 + d, y], [43.6 + d, y]], 0.62, "fader scale bar")
    hatch([39.5 + d, 250.75, 43.5 + d, 256.6], "hatched field beside the fader")
    hatch([39.5 + d, 258.85, 43.5 + d, 264.7], "hatched field beside the fader")
say("MIC/RTN", rc(PRN["m.MICRTN"]))
for d in (0.0, -174.0):
    for k, w in FW.items():
        say(w, rc(GF[k], d))
    say("LFO", [254.2 + d, 104.45, 258.6 + d, 106.6])
    say("X2", [254.6 + d, 123.35, 257.2 + d, 125.4])
    line(
        [[257.0 + d, 248.1], [258.65 + d, 245.4], [258.95 + d, 245.45], [259.4 + d, 246.2], [262.0 + d, 246.2]],
        0.38,
        "high pass curve",
    )
    line(
        [[257.0 + d, 268.2], [258.8 + d, 268.2], [259.6 + d, 265.4], [259.9 + d, 265.4], [260.75 + d, 268.2], [262.5 + d, 268.2]],
        0.38,
        "band pass curve",
    )
    line(
        [[257.05 + d, 286.4], [259.75 + d, 286.4], [260.25 + d, 285.75], [260.55 + d, 285.75], [262.0 + d, 288.5]],
        0.38,
        "low pass curve",
    )
say("FILTER 2", rc(FL[2]["FILTERn"]))
say("FILTER 1", rc(FL[1]["FILTERn"]))
say("VCF", rc(GF["VCFw"]))
say("LINK 2-1", rc(GF["LINK"]))
MM = dict(
    TEMPOADJ="TEMPO ADJ",
    DATA="DATA",
    MIDI="MIDI",
    START="START/STOP",
    X="X",
    Y="Y",
    XFADE_CURVE="XFADE CURVE",
    n1="1",
    n2="2",
    n3="3",
    n4="4",
    L="L",
    R="R",
    MIX="MIX",
    CUEm="CUE",
    PRG="PRG",
    SPLIT="SPLIT",
    MIX1="MIX1",
    m15="5",
    m10="0",
    m110="10",
    MIX2="MIX2",
    m25="5",
    m20="0",
    m210="10",
    MASTER="MASTER",
    MONO="MONO",
    BOOTH="BOOTH",
    b0="0",
    MUTE="MUTE",
    CUEACT="CUE ACTIVE",
    POSTEQ="POST EQ",
    SPLITCUE="SPLIT CUE",
    AUX1="AUX 1",
    AUX2="AUX 2",
    MONITOR="MONITOR",
    CUEc="CUE",
    ADDMIX="ADD MIX",
    ph5="5",
    PLEVEL="LEVEL",
    ph0="0",
    ph11="11",
)
for k, w in {**MM, **{v: v for v in ("+10", "+6", "+3", "0", "-3", "-6", "-10", "-15", "-20")}}.items():
    say(w, rc(REST[k]))
say("5", [288.45, 153.45, 289.65, 155.25])
say("10", [292.1, 170.0, 294.5, 171.75])
for k in ("icoT", "icoS", "icoTap", "icoF2", "icoF1", "icoX"):
    c = (float(REST[k]["x"]), float(REST[k]["y"]))
    line(
        [pol(c, 1.85, a) for a in list(range(18, 343, 12)) + [342]]
        + [[c[0] - 0.35, c[1] - 1.35], [c[0] + 0.35, c[1] - 1.35], pol(c, 1.85, 18)],
        0.34,
        "MIDI sign: ring with a notch at the rear",
    )
    P.print(
        "printed_dots",
        rc(REST[k]),
        "TOP",
        points=[pol(c, 1.18, a) for a in (90, 135, 180, 225, 270)],
        dot_mm=0.46,
        color=WHITE,
        title="MIDI sign: five dots",
    )
for x in (127.8, 162.8, 197.8):
    line([[x, 17.8], [x, 318.6]], 0.8, "white line between two channels")
for k in ("Lr", "Rr", "Cr", "Pr"):
    f = REST[k]
    line([[float(f["x0"]), float(f["y"])], [float(f["x1"]), float(f["y"])]], 0.4, "dash of the meter legend")
P.print(
    "printed_dots",
    [285.3, 25.5, 286.3, 66.5],
    "TOP",
    points=[[285.8, 26.05 + 5 * i] for i in range(9)],
    dot_mm=1.0,
    color=WHITE,
    title="white dots between the two columns of the main meter",
)
for k in ("masT", "bT", "monT"):
    f = REST[k]
    x0, y0, x1, y1 = (float(f[q]) for q in ("x0", "y0", "x1", "y1"))
    line(
        [[x0, y0 + 0.25], [x1 - 1.0, y0 + 0.25], [x1 - 0.45, y0 + 0.45], [x1 - 0.25, y0 + 1.0], [x1 - 0.25, y1]],
        0.5,
        "bracket, rear part",
    )
for k in ("masB", "bB"):
    f = REST[k]
    x0, y0, x1, y1 = (float(f[q]) for q in ("x0", "y0", "x1", "y1"))
    line(
        [[x0, y1 - 0.25], [x1 - 1.0, y1 - 0.25], [x1 - 0.45, y1 - 0.45], [x1 - 0.25, y1 - 1.0], [x1 - 0.25, y0]],
        0.5,
        "bracket, front part",
    )
line(
    [[305.3, 245.5], [305.3, 325.4], [305.1, 326.1], [304.4, 326.4], [287.1, 326.4]],
    0.5,
    "MONITOR line down to the headphone sockets",
)
line(
    [
        [278.0, 306.45],
        [274.4, 306.45],
        [273.75, 306.65],
        [273.5, 307.3],
        [273.5, 325.6],
        [273.75, 326.25],
        [274.4, 326.45],
        [276.2, 326.45],
    ],
    0.5,
    "line that joins the two headphone sockets",
)
line([pol((281.75, 317.9), 2.75, a) for a in range(-90, 91, 15)], 0.45, "headphones sign, band")
for s in (-1, 1):
    fill(
        [[281.75 + s * 2.3, 317.6], [281.75 + s * 3.5, 317.9], [281.75 + s * 3.5, 319.9], [281.75 + s * 2.3, 320.1]],
        "headphones sign, ear cup",
    )
line([[85.6, 348.7], [87.1, 349.45], [88.8, 349.45], [90.3, 348.7]], 0.34, "slow crossfade sign")
line([[85.6, 350.2], [87.1, 349.5], [88.8, 349.5], [90.3, 350.2]], 0.34, "slow crossfade sign")
line([[94.2, 350.4], [94.2, 348.65], [98.85, 348.65], [98.85, 350.4]], 0.34, "fast cut sign")
P.brand([58.0, 30.4, 94.8, 46.2], "TOP", "model number, large, slanted")
P.brand([134.6, 4.8, 183.1, 11.8], "TOP", "maker name")
P.brand([9.4, 330.7, 55.0, 340.1], "TOP", "model family name with its sign")
P.brand([272.3, 341.9, 308.4, 346.9], "TOP", "crossfader maker's name")

# ---- 13b. printing on the rear --------------------------------------------------------------------------------------------------------------
Z = lambda v: round(88 - v, 2)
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
cr = lambda i, a, b, c, d: (
    a / 12.8 - 6 + 81 * i,
    b / 12.8 - 3,
    c / 12.8 - 6 + 81 * i,
    d / 12.8 - 3,
)  # px on the sheets rr0 to rr3
fr = cr(0, 118, 102, 772, 252)
rline([[fr[0], fr[1]], [fr[2], fr[1]], [fr[2], fr[3]], [fr[0], fr[3]], [fr[0], fr[1]]], 0.35, "frame of the warning")
cb = cr(0, 291, 110, 601, 242)
rbox(cb[0], cb[1] + 3.75, cb[2], cb[3], WHITE, "white field of the warning")
rline([[cb[0], cb[1]], [cb[2], cb[1]], [cb[2], cb[3]], [cb[0], cb[3]], [cb[0], cb[1]]], 0.35, "inner frame of the warning")
rsay("CAUTION", *cr(0, 367, 124, 517, 151))
rsay("RISK OF ELECTRIC SHOCK", *cr(0, 303, 173, 590, 196), color=INK)
rsay("DO NOT OPEN", *cr(0, 371, 203, 522, 226), color=INK)
for (a, b, c, d), sign in ((cr(0, 138, 120, 280, 240), "bolt"), (cr(0, 616, 120, 757, 240), "exclamation mark")):
    m = (a + c) / 2
    rfill([[m, b], [c, d], [a, d]], "white warning triangle")
    rfill([[m, b + 0.95], [c - 0.85, d - 0.5], [a + 0.85, d - 0.5]], "its black inside", color="#1b1b1d")
    if sign == "bolt":
        rline([[m + 0.5, b + 2.4], [m - 0.6, b + 5.2], [m + 0.6, b + 5.0], [m - 0.3, b + 7.8]], 0.55, "bolt in the triangle")
    else:
        rline([[m, b + 3.0], [m, b + 6.4]], 0.9, "exclamation mark in the triangle")
        P.print(
            "printed_dots",
            RB(m - 0.5, b + 7.0, m + 0.5, b + 8.0),
            "REAR",
            face="rear",
            points=[[round(320 - m, 2), Z(b + 7.5)]],
            dot_mm=1.0,
            color=WHITE,
            title="its dot",
        )
rsay("AVIS: RISQUE DE CHOC ELECTRIQUE - NE PAS OUVRIR.", *cr(0, 182, 264, 722, 282))
for y, x1, t in (
    (300, 700, "THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES."),
    (327, 762, "OPERATION IS SUBJECT TO THE FOLLOWING TWO CONDITIONS:"),
    (354, 773, "(1) THIS DEVICE MAY NOT CAUSE HARMFUL INTERFERENCE, AND"),
    (381, 742, "(2) THIS DEVICE MUST ACCEPT ANY INTERFERENCE RECEIVED,"),
    (409, 832, "INCLUDING INTERFERENCE THAT MAY CAUSE UNDESIRED OPERATION."),
    (437, 373, "CAN ICES-3 (B)/NMB-3 (B)"),
    (476, 1037, "LAITE ON LIITETTÄVÄ SUOJAMAADOITUSKOSKETTIMILLA VARUSTETTUUN PISTORASIAAN."),
    (503, 633, "APPARATET MÅ TILKOPLES JORDET STIKKONTAKT."),
    (531, 641, "APPARATEN SKALL ANSLUTAS TILL JORDAT UTTAG."),
    (570, 751, "WARNING: THIS APPLIANCE MUST BE CONNECTED TO A MAINS"),
    (597, 752, "SOCKET OUTLET WITH A PROTECTIVE EARTHING CONNECTION."),
    (625, 619, "ATTENTION: CET APPAREIL DOIT ETRE RACCORDE"),
    (652, 561, "A UNE PRISE ELECTRIQUE SECURISEE RELIEE"),
    (680, 235, "A LA TERRE."),
):
    rsay(t, *cr(0, 118, y, x1, y + 18))
rsay("OFF", *cr(0, 225, 720, 288, 746))
rsay("ON", *cr(0, 230, 845, 281, 870))
rsay("SERIAL No:", *cr(0, 141, 916, 253, 933))
rsay("AC MAINS IN ~", *cr(0, 698, 983, 902, 1006))
rsay("100-240V~ 50/60Hz 30W", *cr(0, 626, 1020, 975, 1044))
rsay("CAUTION: FOR CONTINUED PROTECTION AGAINST RISK OF FIRE REPLACE FUSE WITH SAME TYPE AND RATING.", 36.3, 81.0, 123.3, 82.3)
rsay("ATTENTION: REMPLACER PAR UN FUSIBLE STRICTEMENT IDENTIQUE EN VALEURS.", 130.2, 81.0, 194.3, 82.3)
rsay("T500mA L 250V 20mm", 79.5, 76.6, 102.5, 78.4)
rfill(
    [[9.9, 58.3], [15.7, 58.3], [15.2, 57.6], [14.7, 57.6], [14.7, 55.8], [10.9, 55.8], [10.9, 57.6], [10.4, 57.6]],
    "power button out",
)
rfill([[9.9, 61.6], [15.7, 61.6], [14.7, 60.3], [10.9, 60.3]], "power button in")
rbox(0.3, 55.0, 8.4, 64.2, "#e9e7df", "recycling sticker with the figure 10, orange ring on white", r=0.3)
rsay("MIDI OUT", *cr(0, 872, 172, 1027, 198))
mc = ((1049 + 1101) / 2 / 12.8 - 6, (220 + 271) / 2 / 12.8 - 3)
P.print(
    "printed_icon",
    RB(mc[0] - 2, mc[1] - 2, mc[0] + 2, mc[1] + 2),
    "REAR",
    face="rear",
    icon="midi",
    line_mm=0.35,
    outline=[
        [round(320 - mc[0] + 1.85 * math.sin(math.radians(a)), 2), round(Z(mc[1]) + 1.85 * math.cos(math.radians(a)), 2)]
        for a in range(18, 343, 12)
    ],
    color=WHITE,
    title="MIDI sign",
)
P.print(
    "printed_dots",
    RB(mc[0] - 1.4, mc[1] - 1.4, mc[0] + 1.4, mc[1] + 1.4),
    "REAR",
    face="rear",
    points=[
        [round(320 - mc[0] + 1.18 * math.sin(math.radians(a)), 2), round(Z(mc[1]) + 1.18 * math.cos(math.radians(a)), 2)]
        for a in (90, 135, 180, 225, 270)
    ],
    dot_mm=0.46,
    color=WHITE,
    title="MIDI sign: five dots",
)
RW = lambda k, w, du=0.0: rsay(w, float(RPR[k]["x0"]) + du, float(RPR[k]["y0"]), float(RPR[k]["x1"]) + du, float(RPR[k]["y1"]))
for i in range(4):
    du = 35.08 * (i - 1)
    for k, w in (
        ("i3.Lp", "L"),
        ("i3.PHONO", "PHONO"),
        ("i3.Rp", "R"),
        ("i3.INPUT", "INPUT"),
        ("i3.num", str(4 - i)),
        ("i3.Ll", "L"),
        ("i3.LINE", "LINE"),
        ("i3.Rl", "R"),
    ):
        RW(k, w, du)
    for k in ("i3.d1", "i3.d2", "i3.d3", "i3.d4"):
        f = RPR[k]
        rline([[float(f["x0"]) + du, float(f["y"])], [float(f["x1"]) + du, float(f["y"])]], 0.4, "dash")
    u = 119.75 + du
    rline([[122.6 + du, 5.75], [u, 5.75], [u, 17.3]], 0.4, "bracket to PHONO")
    rline([[u, 27.3], [u, 34.5], [122.6 + du, 34.5]], 0.4, "bracket to LINE")
    rbox(132.65 + du, 10.45, 137.6 + du, 16.4, WHITE, "white bar that joins left and right PHONO")
    rbox(132.7 + du, 24.5, 137.6 + du, 30.5, WHITE, "white bar that joins left and right LINE")
RW("FUSE", "FUSE")
for k, w in (
    ("boothL", "L"),
    ("BOOTH", "BOOTH"),
    ("boothR", "R"),
    ("mixL", "L"),
    ("MIX2", "MIX2"),
    ("mixR", "R"),
    ("LEFT", "LEFT"),
    ("RIGHT", "RIGHT"),
    ("MIX1", "MIX 1"),
    ("RECORD", "RECORD"),
    ("recL", "L"),
    ("recR", "R"),
):
    RW(k, w)
for du, a in ((0.0, "2"), (19.2, "1")):
    RW("a2.AUX", "AUX " + a, du)
    RW("a2.L", "L", du)
    RW("a2.R", "R", du)
    rline(
        [
            [193.8 + du, 43.95],
            [189.75 + du, 43.95],
            [189.0 + du, 44.7],
            [189.0 + du, 75.3],
            [189.75 + du, 76.0],
            [193.8 + du, 76.0],
        ],
        0.4,
        "bracket of AUX",
    )
    rbox(195.4 + du, 60.0, 201.3 + du, 68.5, WHITE, "white bar that joins left and right AUX")
for du, a in ((0.0, "2"), (40.1, "1")):
    for k, w in (("m2.MIC", "MIC"), ("m2.num", a), ("m2.LM", "L/M"), ("m2.RET", "RETURN"), ("m2.numR", a), ("m2.R", "R")):
        RW(k, w, du)
    rline([[238.7 + du, 36.65], [233.75 + du, 36.65], [233.75 + du, 40.9]], 0.4, "bracket of MIC, upper part")
    rline([[233.75 + du, 46.9], [233.75 + du, 76.0], [236.1 + du, 76.0]], 0.4, "bracket from MIC to RETURN")
rbox(249.8, 70.5, 258.2, 76.2, WHITE, "white bar that joins left and right RETURN 2")
rbox(290.2, 70.5, 298.6, 76.2, WHITE, "white bar that joins left and right RETURN 1")
rline([[168.2, 49.45], [165.2, 49.45], [164.45, 50.2], [164.45, 75.2], [165.2, 75.95], [168.2, 75.95]], 0.4, "bracket of RECORD")
rbox(170.8, 63.7, 176.8, 68.6, WHITE, "white bar that joins left and right RECORD")
rbox(92.0, 42.2, 101.2, 47.9, WHITE, "white bar that joins left and right BOOTH")
rbox(132.3, 42.0, 140.9, 48.1, WHITE, "white bar that joins left and right MIX2")
ge = cr(2, 920, 312, 1012, 378)
gm = (ge[0] + ge[2]) / 2
rline([[gm, ge[1]], [gm, ge[1] + 2.4]], 0.4, "earth sign")
for i, w in enumerate((3.5, 2.2, 0.9)):
    rline([[gm - w, ge[1] + 2.4 + 1.25 * i], [gm + w, ge[1] + 2.4 + 1.25 * i]], 0.4, "earth sign")
C3 = lambda a, b, c, d: (a / 12.8 + 237, b / 12.8 - 3, c / 12.8 + 237, d / 12.8 - 3)
rsay("PROFESSIONAL DJ MIXER", *C3(367, 223, 964, 237))
rsay("3047465", *C3(110, 380, 287, 405))
rsay("CONFORMS TO ANSI/UL STD. 60065-2003", *C3(30, 418, 377, 434))
rsay("Cert. to CAN/CSA Std. C22.2 No. 60065-03", *C3(28, 440, 380, 456))
rsay("MADE IN CHINA", *C3(861, 1055, 1020, 1073))
for q, nm in ((C3(935, 588, 1028, 678), "circle: up to 2000 m"), (C3(936, 711, 1028, 801), "circle: not for tropical use")):
    c, r = ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2), (q[2] - q[0]) / 2 - 0.2
    P.print(
        "printed_icon",
        RB(*q),
        "REAR",
        face="rear",
        icon=nm,
        line_mm=0.4,
        outline=[
            [round(320 - c[0] + r * math.sin(math.radians(a)), 2), round(Z(c[1]) + r * math.cos(math.radians(a)), 2)]
            for a in range(0, 360, 15)
        ],
        color=WHITE,
        title=nm,
    )
a, b, c, d = C3(934, 815, 1036, 948)
rline([[a, b + 0.6], [c, d - 2.2]], 0.45, "crossed out bin")
rline([[c, b + 0.6], [a, d - 2.2]], 0.45, "crossed out bin")
rline([[a + 1.6, b + 1.6], [a + 2.2, d - 2.6], [c - 2.2, d - 2.6], [c - 1.6, b + 1.6], [a + 1.6, b + 1.6]], 0.4, "bin")
rbox(a + 1.0, d - 1.1, c - 1.0, d, WHITE, "bar under the bin")
a, b, c, d = C3(936, 967, 1031, 1030)
r = (d - b) / 2 - 0.25
for u0 in (a + r + 0.2, c - 0.6):
    rline(
        [[u0 + r * math.sin(math.radians(t)), (b + d) / 2 - r * math.cos(math.radians(t))] for t in range(0, -181, -15)],
        0.6,
        "CE sign",
    )
rline([[c - 0.7 - r, (b + d) / 2], [c - 1.0, (b + d) / 2]], 0.6, "CE sign")
for q, w in (
    ((336, 118, 978, 202), "model name with its sign, large"),
    ((498, 278, 1014, 345), "maker name"),
    ((133, 230, 262, 370), "test house mark"),
    ((311, 1055, 829, 1073), "line that says where it was engineered and by which company"),
):
    P.brand(RB(*C3(*q)), "REAR", w, face="rear")

# ---- 13c. front and ends ---------------------------------------------------------------------------------------------------------------------
P.brand([73.8, 38.8, 247.2, 62.2], "B01", "model name with its sign, large", face="front")
for c, x0, x1 in zip(
    "PROFESSIONALDJMIXER",
    (
        81.7,
        89.8,
        98.2,
        107.0,
        115.0,
        123.0,
        131.2,
        139.5,
        145.5,
        154.3,
        162.8,
        171.5,
        185.7,
        194.0,
        207.7,
        216.7,
        222.7,
        231.0,
        239.0,
    ),
    (
        85.0,
        93.2,
        102.2,
        110.2,
        118.2,
        126.3,
        134.5,
        140.5,
        149.3,
        158.0,
        166.5,
        174.5,
        189.2,
        196.3,
        211.5,
        217.7,
        225.8,
        234.0,
        242.3,
    ),
):
    P.text(c, [x0, 30.0, x1, 33.6], "B01", face="front", color=WHITE, title="one letter of PROFESSIONAL DJ MIXER, set wide")
P.brand([91.0, 34.0, 267.0, 57.3], "B00", "maker name, letters 23.3 high", face="left")
P.brand([91.0, 34.0, 267.0, 57.3], "M2R", "maker name, letters 23.3 high", face="right")
