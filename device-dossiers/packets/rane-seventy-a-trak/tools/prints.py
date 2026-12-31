# ---- printing: every letter was read as an outline from the vector drawings --------------------------------------------------
INK = "#0c0c0d"


def art(name):
    F = {q["id"]: q for q in json.load(open(f"{RAW}/work/{name}.json"))["features"]}
    return F, {w["n"]: w for w in json.load(open(f"{RAW}/work/words-{name}.json"))}


def slim(q, m):
    """outline of one letter with at most 0.03 mm loss"""
    p = (
        simplify([[a[0], a[1]] for a in q["pts"]], 0.03)
        if q.get("pts")
        else rrect(
            q["x0"],
            q["y0"],
            q["x1"],
            q["y1"],
            max(0.01, min(q["w"], q["h"]) / 2 - 0.01) if q["kind"] in ("circle", "ellipse") else 0.05,
            4,
        )
    )
    return [[round(m(a), 2), round(b, 2)] for a, b in p]


def nest(L):
    """a letter with a hole (O, A, D, 0) as one closed line: out along the letter, over a bridge of no width to the hole and back"""
    area = lambda p: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2

    def inside(q, p):
        x, y = q
        r = False
        for a, b in zip(p, p[1:] + p[:1]):
            if (a[1] > y) != (b[1] > y) and x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]:
                r = not r
        return r

    L = [q[:-1] if q[0] == q[-1] else q for q in L]
    L = [q for q in L if len(q) > 2]
    L.sort(key=lambda q: -abs(area(q)))
    out = []
    for q in L:
        home = next((o for o in out if all(inside(a, o["edge"]) for a in q)), None)
        if home is None:
            out.append(dict(edge=q, line=list(q)))
            continue
        o = home["line"]
        h = q if area(q) * area(home["edge"]) < 0 else q[::-1]
        i, j = min(
            ((i, j) for i in range(len(o)) for j in range(len(h))),
            key=lambda t: (o[t[0]][0] - h[t[1]][0]) ** 2 + (o[t[0]][1] - h[t[1]][1]) ** 2,
        )
        home["line"] = o[: i + 1] + h[j:] + h[: j + 1] + o[i:]
    return [o["line"] for o in out]


FONT = "wide geometric display letters of this edition: O as a heavy ring, A as a triangle with a small triangle in it, stencil-like E"


def words(name, src, face, table, m=lambda x: x, **more):
    F, WW = art(name)
    for key, text in table.items():
        ns = key if isinstance(key, tuple) else (key,)
        ids = [i for n in ns for i in WW[n]["ids"]]
        b = [WW[n] for n in ns]
        x = sorted((m(min(w["x0"] for w in b)), m(max(w["x1"] for w in b))))
        r = [R2(x[0]), R2(min(w["y0"] for w in b)), R2(x[1]), R2(max(w["y1"] for w in b))]
        turned = text.startswith("|")
        L = [slim(F[i], m) for i in ids if F[i]["kind"] != "line"]
        cap = R2(max(F[i]["h"] for i in ids if F[i]["kind"] != "line"))
        if turned:
            P.print(
                "printed_icon",
                r,
                src,
                face=face,
                icon=f"word {text[1:]} turned by 90 degrees, reads upward",
                text=text[1:],
                turn_deg=-90,
                size_mm=R2(r[2] - r[0]),
                outlines=nest(L),
                color=INK,
                font=FONT,
            )
        else:
            P.print(
                "printed_text",
                r,
                src,
                face=face,
                text=text,
                size_mm=min(cap, R2(r[3] - r[1])),
                text_size=round(min(cap, r[3] - r[1]) / 0.716, 2),
                color=INK,
                font=FONT,
                outlines=nest(L),
                **more,
            )
    return F, WW


TT = {
    0: "SCROLL /LOAD",
    6: "SCROLL /LOAD",
    (1, 2): "DECK ONE",
    3: "MIX",
    (4, 5): "DECK TWO",
    7: "PH/CD",
    12: "PH/CD",
    8: "AUX",
    13: "AUX",
    14: "USB A",
    24: "USB A",
    17: "USB B",
    27: "USB B",
    44: "Back",
    53: "Back",
    (45, 46): "Load Prep",
    (54, 55): "Load Prep",
    62: "SOURCE",
    63: "SOURCE",
    64: "HIGH",
    66: "HIGH",
    65: "MAIN",
    67: "MIC",
    68: "SESSION",
    146: "LEVEL",
    147: "LEVEL",
    151: "LEVEL",
    148: "MID",
    150: "MID",
    149: "BOOTH",
    152: "IN",
    214: "TONE",
    223: "OUT",
    224: "On",
    225: "Echo",
    226: "LP/HP",
    227: "LP/HP",
    228: "Cue",
    229: "LOW",
    230: "LOW",
    (233, 234): "LOOP ON",
    231: "/OFF",
    (244, 245): "LOOP ON",
    232: "/OFF",
    246: "RELOOP",
    247: "RELOOP",
    249: "×1/2",
    252: "×1/2",
    250: "×2",
    253: "×2",
    261: "Loop In",
    265: "Loop In",
    262: "Loop Out",
    266: "Loop Out",
    235: "Echo",
    236: "Reverb",
    237: "Brake",
    (238, 239): "Flex Fx",
    240: "Flanger",
    241: "Phaser",
    (242, 243): "Fader Fx",
    248: "SOFTWARE",
    251: "FX",
    (254, 255): "LOCK FX",
    (257, 258): "LOCK FX",
    270: "TIME",
    271: "BEAT",
    289: "PARAMETER",
    295: "ON",
    296: "ON",
    301: "DEPTH",
    302: "DEPTH",
    303: "Hot Cue",
    304: "Saved Loop",
    305: "Roll",
    306: "Sampler",
    307: "Transport",
    308: "Hot Cue",
    309: "Saved Loop",
    310: "Roll",
    311: "Sampler",
    312: "Transport",
    313: "TAP",
    314: "SHIFT",
    318: "SYNC",
    319: "SYNC",
    320: "DECK-1",
    321: "DECK-2",
    (340, 341): "SAMPLER LEVEL",
    375: "Cue",
    (376, 377): "Main",
    (378, 379): "CUE MIX",
    (407, 408): "CUE LEVEL",
    417: "Seventy",
    419: "SIGNATURE",
    420: "EDITION",
    183: "L",
    187: "o",
    200: "w",
    201: "H",
    (188, 189): "i",
    190: "L",
    204: "o",
    215: "w",
    216: "H",
    (205, 206): "i",
    196: "L",
    211: "o",
    221: "w",
    222: "H",
    (212, 213): "i",
}
F, WW = art("top")
# word 287 holds the right hand dot of the row as well
dot287 = max(WW[287]["ids"], key=lambda i: F[i]["x1"])
WW[287]["ids"].remove(dot287)
d287 = F[dot287]


def words_top():
    words("top", "M5", "top", {k: v for k, v in TT.items()})


words_top()
ids = WW[287]["ids"]
P.print(
    "printed_text",
    [min(F[i]["x0"] for i in ids), min(F[i]["y0"] for i in ids), max(F[i]["x1"] for i in ids), max(F[i]["y1"] for i in ids)],
    "M5",
    text="PARAMETER",
    size_mm=2.58,
    text_size=3.6,
    color=INK,
    font=FONT,
    outlines=nest([slim(F[i], lambda x: x) for i in ids]),
)
used = {n for k in TT for n in (k if isinstance(k, tuple) else (k,))} | {287, 410, 411, 412, 413, 414, 415, 416, 418}
rest = [w for n, w in WW.items() if n not in used]
rings = [w for w in rest if len(w["ids"]) == 2]
bars = [w for w in rest if len(w["ids"]) == 1 and w["y1"] - w["y0"] > 3]
dots = [w for w in rest if w not in rings and w not in bars]
box_ = lambda L: [
    R2(min(w["x0"] for w in L)),
    R2(min(w["y0"] for w in L)),
    R2(max(w["x1"] for w in L)),
    R2(max(w["y1"] for w in L)),
]
mid_ = lambda w: [R2((w["x0"] + w["x1"]) / 2), R2((w["y0"] + w["y1"]) / 2)]


def scales(dots, rings, bars, src, face, m=lambda x: x):
    by = {}
    for w in dots:
        by.setdefault(round(w["x1"] - w["x0"], 1), []).append(w)
    for d, L in by.items():
        b = box_(L)
        P.print(
            "printed_dots",
            [min(m(b[0]), m(b[2])), b[1], max(m(b[0]), m(b[2])), b[3]],
            src,
            face=face,
            points=[[R2(m(mid_(w)[0])), mid_(w)[1]] for w in L],
            dot_mm=R2(sum(w["x1"] - w["x0"] for w in L) / len(L)),
            color=INK,
            what="scale dots",
        )
    for w in rings:
        c = mid_(w)
        d = w["x1"] - w["x0"]
        P.print(
            "printed_arc",
            [w["x0"], w["y0"], w["x1"], w["y1"]],
            src,
            face=face,
            centre=[R2(m(c[0])), c[1]],
            r_outer=R2(d / 2),
            arcs=[dict(a0=0, a1=360, w0=0.3, w1=0.3)],
            color=INK,
            what="open ring: zero of the scale",
        )
    for w in bars:
        P.print(
            "printed_fill",
            [R2(w["x0"]), R2(w["y0"]), R2(w["x1"]), R2(w["y1"])],
            src,
            face=face,
            color=INK,
            corner_r=0.02,
            what="12 o'clock mark",
        )


scales(dots, rings, bars, "M5", "top")
P.print(
    "printed_dots",
    [d287["x0"], d287["y0"], d287["x1"], d287["y1"]],
    "M5",
    points=[[d287["x"], d287["y"]]],
    dot_mm=d287["w"],
    color=INK,
    what="dot at the right end of PARAMETER",
)


def pill(x0, y0, x1, y1, src, face, title, line, m=lambda x: x):
    a, b = sorted((m(x0), m(x1)))
    P.print(
        "printed_icon",
        [R2(a), y0, R2(b), y1],
        src,
        face=face,
        icon=f"frame with round ends round {title}",
        outline=rrect(R2(a + line / 2), y0 + line / 2, R2(b - line / 2), y1 - line / 2, (y1 - y0) / 2 - line / 2 - 0.01, 8),
        line_mm=line,
        color=INK,
    )


for q in (
    (55.71, 3.79, 110.59, 8.73, "DECK ONE"),
    (127.74, 3.79, 157.26, 8.73, "MIX"),
    (173.88, 3.79, 228.75, 8.73, "DECK TWO"),
    (19.72, 41.63, 52.47, 46.58, "MIC"),
    (232.53, 41.63, 265.28, 46.58, "SESSION"),
):
    pill(*q[:4], "M5", "top", q[4], 0.28)
gap = lambda xy, what: P.print(
    "printed_path",
    [min(p[0] for p in xy), min(p[1] for p in xy), max(p[0] for p in xy), max(p[1] for p in xy)],
    "M5",
    points=[[R2(a), R2(b)] for a, b in xy],
    line_mm=1.2,
    color="#1a1b1c",
    what=what,
)
gap([[0, 164.61], [58.28, 164.61]], "dark gap between the plates, no print")
gap([[226.72, 164.61], [285, 164.61]], "dark gap between the plates, no print")
g = rrect(58.28, 113.74, 226.72, 195.79, 1.8)
gap(g + g[:1], "dark gap round the effect plate, no print")
P.brand([18.91, 376.85, 38.84, 382.27], "M5", "partner logo zone")
P.brand([20.73, 389.38, 41.6, 397.7], "M5", "maker logo zone")
P.brand([96.21, 373.7, 240.01, 394.78], "M5", "artist wordmark zone; the crossfader slot is its dash; leave blank")

FT = {
    0: "TENSION",
    1: "Seventy",
    2: "SIGNATURE",
    4: "EDITION",
    6: "LEVEL",
    7: "CONTOUR",
    8: "CONTROLS",
    (22, 23): "MIC ON",
    40: "SPLIT CUE",
    52: "Slow",
    54: "Slow",
    56: "Slow",
    53: "Fast",
    55: "Fast",
    57: "Fast",
    59: "DECK-1",
    60: "CROSSFADER",
    61: "DECK-2",
    67: "HEADPHONES",
    77: "REVERSE",
    78: "REVERSE",
    79: "REVERSE",
    84: "OFF",
    86: "OFF",
    88: "OFF",
    85: "ON",
    87: "ON",
    89: "ON",
    94: "ECHO",
    95: "TONE",
    74: "L",
    82: "o",
    92: "w",
    93: "H",
    (76, 83): "i",
}
FA, FW = words("front", "M9", "front", FT)
for n, t, b in ((5, "MIC 2", (61.0, 66.82, 83.45, 71.18)), (51, "MIC 1", (29.81, 37.92, 50.47, 42.28))):
    L = [FA[i] for i in FW[n]["ids"] if FA[i]["w"] < 12]
    P.print(
        "printed_text",
        [min(q["x0"] for q in L), min(q["y0"] for q in L), max(q["x1"] for q in L), max(q["y1"] for q in L)],
        "M9",
        face="front",
        text=t,
        size_mm=R2(max(q["h"] for q in L)),
        text_size=round(max(q["h"] for q in L) / 0.716, 2),
        color=INK,
        font=FONT,
        outlines=nest([slim(q, lambda x: x) for q in L]),
    )
    pill(*b, "M9", "front", t, 0.25)
pill(94.39, 63.51, 190.6, 67.86, "M9", "front", "CONTOUR CONTROLS", 0.25)
q = FA["F191"]
P.print(
    "printed_icon",
    [q["x0"], q["y0"], q["x1"], q["y1"]],
    "M9",
    face="front",
    icon="bent thin line from MIC ON to the MIC 2 frame",
    outline=slim(q, lambda x: x),
    color=INK,
)
usedf = {n for k in FT for n in (k if isinstance(k, tuple) else (k,))} | {3, 5, 13, 51}
rest = [w for n, w in FW.items() if n not in usedf]
rings = [w for w in rest if len(w["ids"]) == 2]
bars = [w for w in rest if len(w["ids"]) == 1 and w["y1"] - w["y0"] > 3]
scales([w for w in rest if w not in rings and w not in bars], rings, bars, "M9", "front")
P.brand([207.32, 69.47, 231.99, 77.89], "M9", "maker logo zone", face="front")
P.brand([207.17, 60.07, 244.62, 67.18], "M9", "artist wordmark zone", face="front")

RT = {
    0: "Seventy",
    4: "SIGNATURE",
    6: "EDITION",
    1: "USB",
    2: "TWELVE",
    9: "CONTROLLER",
    3: "MIC",
    7: "B",
    8: "A",
    (10, 11): "PHONO GROUNDS",
    12: "MIC-1",
    47: "MIC-2",
    (14, 17, 20, 22, 23, 26): "|DECK-2",
    (15, 18, 21, 24, 25, 27): "|DECK-1",
    16: "LINE",
    51: "LINE",
    28: "MIC",
    53: "MIC",
    (29, 30): "MAIN OUT",
    31: "SESSION",
    36: "L",
    48: "L",
    49: "L",
    50: "L",
    52: "R",
    54: "R",
    55: "R",
    56: "R",
    37: "AUX",
    40: "AUX",
    (38, 39): "PH /CD",
    (41, 42): "PH /CD",
    43: "RIGHT",
    44: "LEFT",
    45: "OUT",
    46: "IN",
    (58, 59): "DECK 2",
    (60, 61): "DECK 1",
}
RA, RW = words("rearv", "M8", "rear", RT, U)
L = [RA[i] for i in RW[57]["ids"] if RA[i]["w"] < 12]
P.print(
    "printed_text",
    [U(max(q["x1"] for q in L)), min(q["y0"] for q in L), U(min(q["x0"] for q in L)), max(q["y1"] for q in L)],
    "M8",
    face="rear",
    text="BOOTH",
    size_mm=R2(max(q["h"] for q in L)),
    text_size=round(max(q["h"] for q in L) / 0.716, 2),
    color=INK,
    font=FONT,
    outlines=nest([slim(q, U) for q in L]),
)
for t, *b in (
    ("PHONO GROUNDS", 156.86, 71.72, 213.92, 76.08),
    ("USB", 59.52, 77.51, 97.32, 81.87),
    ("TWELVE", 100.32, 77.51, 146.24, 81.87),
    ("CONTROLLER", 100.32, 72.17, 146.24, 76.53),
    ("BOOTH", 111.21, 9.16, 135.16, 13.52),
    ("DECK 2", 169.28, 9.16, 197.74, 13.52),
    ("DECK 1", 202.94, 9.16, 230.41, 13.52),
    ("MIC", 234.96, 77.41, 273.06, 81.77),
    ("MAIN OUT", 58.72, 46.96, 110.06, 51.32),
    ("SESSION", 136.18, 46.96, 163.45, 51.32),
):
    pill(*b, "M8", "rear", t, 0.25, U)
for n in (32, 33, 34, 35):
    q = RA[RW[n]["ids"][0]]
    P.print(
        "printed_icon",
        [U(q["x1"]), q["y0"], U(q["x0"]), q["y1"]],
        "M8",
        face="rear",
        icon="thin bracket from the PH / CD switch down to its sockets",
        outline=slim(q, U),
        color=INK,
    )
q = RA[RW[13]["ids"][0]]
P.print(
    "printed_icon",
    [U(q["x1"]), q["y0"], U(q["x0"]), q["y1"]],
    "M8",
    face="rear",
    icon="usb trident",
    outline=slim(q, U),
    color=INK,
)
P.print(
    "printed_text",
    [U(27.4), 53.8, U(14.6), 55.8],
    "REAR",
    face="rear",
    text="AC Input:",
    size_mm=1.7,
    text_size=2.4,
    color=INK,
    what="only on the picture, not in the drawing; place about 1 mm",
)
P.print(
    "printed_text",
    [U(49.0), 51.0, U(14.6), 52.9],
    "REAR",
    face="rear",
    text="100-240V~50/60Hz 30W",
    size_mm=1.7,
    text_size=2.4,
    color=INK,
    what="only on the picture, not in the drawing; place about 1 mm",
)
P.brand([U(32.09), 70.94, U(7.42), 79.36], "M8", "maker logo zone", face="rear")
P.brand([U(44.72), 61.54, U(7.27), 68.66], "M8", "artist wordmark zone", face="rear")
for f in ("left", "right"):
    P.brand(
        [150.5, 25.5, 264.0, 65.8],
        "B09" if f == "left" else "RIGHT",
        "large maker logo zone on the end wall: black, its edges catch the light as if it were slightly sunk",
        face=f,
    )

# ---- checks, spares, words ---------------------------------------------------------------------------------------------------
P.check(
    "all in all depth: ground posts to handles on this edition's pictures against the published 445 mm", 453.5, 445, "SPEC", 2.0
)
P.check("overall height with this edition's knobs against the published 105 mm", 107.8, 105, "SPEC", 3.0)
P.check("printed face above the desk: rear drawing against front drawing", 88.36, 88.36, "M8", 0.5)
P.check(
    "knob height above the panel: knob tops in the top picture (own camera) against the front and rear pictures",
    19.44,
    19.44,
    "TOP",
    1.5,
)
P.check("depth of the top against the drawing of the standard edition", 414.12, 414.22, "STD5", 0.5)
pic = lambda f: REC[f]["url"]


def spare(parts, n, f, shows, of=None):
    P.spare(parts, n, pic(f), SHOP_PAGE, shows, of=of)


spare("overlay_cover", "NP212RAN59", "bigcommerce_NP212RAN59__88611.1709323581.png", "the film of the effect plate, flat")
spare(
    "fader_cap",
    "Mag Four",
    "bigcommerce_rane-mag-four-hero3K__04033.1646772658.jpg",
    "the whole magnetic fader with its cap",
    of="SEVENTY family",
)
SIB = "SEVENTY-TWO family"
for a, n, f, w in (
    ("fader_cap", "PT1210611", "bigcommerce_knob-fader-rane-dj-1__18442.1544684613.jpg", "the fader cap"),
    ("fader_cap", "TWVRMAGF02", "bigcommerce_TWVRMAGF02__67548.1567192098.jpg", "the magnetic channel fader"),
    ("handle", "MT1220501", "bigcommerce_MT1220501__64729.1693412309.png", "the handle"),
    ("paddle", "MT1210601", "bigcommerce_MT1210601__92755.1661280885.png", "the metal paddle"),
    ("paddle", "PT1210612", "bigcommerce_PT1210612__67082.1647962005.jpg", "the clear lens of the paddle"),
):
    spare(a, n, f, w, of=SIB)
P.gaps = [
    "Size: the published 445 x 105 mm belong to the unit with other knobs and handles as far as one can tell; the pictures of this edition give about 453.5 mm from the ground posts to the handles and 107.8 mm to the knob tops. Which parts the maker counted is not stated.",
    "bottom: no picture of the underside was found. Feet from front to rear, screws, vents and labels are not known.",
    "left and right: no straight picture of the ends exists; the pressed lines, the logo zone and the screw were laid flat from angled pictures with a solved camera.",
    "rear: only maker pictures were found, no real photo. On that picture the printing sits up to 1.6 mm to the left and 1 mm lower than in the drawing, while the sockets fit: take 1.5 mm for the rear printing.",
    "inside: one photo of the opened unit shows the base panel from below, three magnetic faders with white carriers and green boards; no sizes were taken.",
    "effect paddles: depth of the well and the drum below the panel are read from shade, plus or minus 2 mm.",
    "footswitch: the specifications list a 1/4 in footswitch input, but neither the drawings nor any picture show one: not built.",
    "RCA barrels, power inlet frame: how far they stand out is an estimate, no picture from the side.",
    "The parts shop also lists a blue knob, a circuit board and a cord on the page of this edition; the blue knob belongs to the standard edition and is not on this unit.",
    "Heights of the small, square and LOOP keys: the front drawing gives 2.86 mm above the print; their far edges in two solved pictures give 1.6 to 3.5 mm, for the LOOP keys mostly about 2: 2.86 is kept, plus or minus 0.8. Pads and mode keys: 2.2 to 3.2 in the pictures against 3.07 drawn.",
    "Rear words AC Input and 100-240V: only on the maker picture, laid flat, plus or minus 1 mm.",
    "Corner screws: places from one maker picture through its camera, plus or minus 0.3 mm; the drawing does not have them.",
    "Year 2021 comes from our list; the price and the date of the launch were not checked.",
]
P.brief = dict(
    summary="Two-channel battle mixer in silver: a flat steel case, 285 x 414 mm, with a sparkling metallic top made of three separate plates with fine dark gaps, black geometric printing, 27 hi-fi knobs with ribbed black bodies and spun aluminium caps, two large filter knobs, milky white keys and 16 pads that light in colour, two silver-capped effect paddles in black wells, three black fader caps with white lines, two bright round handles at the front.",
    start_from="RANE SEVENTY (rane-seventy): the same case and the same places of all controls. New here: silver plates, knobs, bright screws, silver handles, knurled tension knob, black printing, Fader Fx key.",
    new_shapes=[
        "Hi-fi knob: ribbed black body, aluminium cap with a fine bevel and a black line from the middle to the edge; brass nut on a washer under it.",
        "Three decor plates with bright cut edges and 1.2 mm dark gaps; the effect plate lies in a cut-out of the two others.",
        "Paddle: drum, tapered black blade, bevelled silver cap with a light line.",
        "Milky silicone keys and pads that glow as a whole.",
        "End walls with six pressed lines and a large logo zone (leave blank).",
        "Handles: 6 mm bar bent to a U.",
    ],
)
P.play = [
    "SOURCE: USB A, PH / CD, AUX or USB B for each deck.",
    "LEVEL, HIGH, MID, LOW and the large LP / HP filter for each deck; middle is off.",
    "SCROLL / LOAD turns without end and loads with a press; Back and Load Prep move in the library.",
    "LOOP ON / OFF, half and double; with SHIFT the same keys set Loop In, Loop Out and Reloop.",
    "Effect keys: Echo, Reverb, Brake, Flex Fx, Flanger, Phaser, Fader Fx; TIME, BEAT and DEPTH set them.",
    "Paddle to the rear: the effect stays on; to the front: only as long as it is held.",
    "Five mode keys change the eight pads of each deck: Hot Cue, Saved Loop, Roll, Sampler, Transport.",
    "TAP sets the tempo, SHIFT gives every key its second meaning, SYNC couples the decks.",
    "Channel faders and crossfader are magnetic; TENSION makes the crossfader stiff or free, CONTOUR sets the curves, REVERSE turns a fader round.",
    "The small cue slider chooses which deck the phones hear, CUE MIX fades from cue to main.",
]
for src, f in (("TOP", "flat"),):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.flat_file(src, f"work/{f}.json")
for k, f in (
    ("TOP", "top"),
    ("FRONT", "front"),
    ("REAR", "rear"),
    ("LEFT", "left"),
    ("RIGHT", "right"),
    ("B09", "b09"),
    ("B18", "b18"),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
