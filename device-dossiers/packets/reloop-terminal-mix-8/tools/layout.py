# places and printing of the Terminal Mix 8; run by packet.py
Y = lambda y: round(
    y + 8.5e-6 * y * y, 2
)  # readings of the first ruler picture -> mm (the y stretch of the straight-on picture, see gaps)
pp = lambda x, y, how="read with a ruler on the straight-on picture", tol=0.4: (
    photo(x, "TP", how, tol),
    photo(Y(y), "TP", how, tol),
)
WHITE, BLUE, SILVER, ICE = "#ececec", "#7ea6e6", "#c3c9cb", "#a9d9ec"
# ---- case ----
P.place("shell", "case", WW / 2, DD / 2, 0)
P.place("panel", "panel", PLT.x, PLT.y, H - 2.0, parent="case")
P.place("bottom_plate", "bottom", WW / 2, DD / 2, FOOT + 0.3, parent="case")
for n, x, y in (("rl", 30, 30), ("rr", WW - 30, 30), ("fl", 30, DD - 30), ("fr", WW - 30, DD - 30)):
    P.place("foot", f"foot_{n}", est(x, "no picture from below", 20), est(y, "no picture from below", 20), 0, parent="bottom")
for i in range(21):
    P.place("panel_screw", f"panel_screw_{i + 1}", T[f"s{i + 1}"].x, T[f"s{i + 1}"].y, H - 2.1, parent="panel", face="top")


# ---- pieces that stand in one row share one y: the middle reading of the row (the light on some rims pulls a single reading off by 0.5 to 2.5 mm) ----
def level(keys, y=None):
    y = y or sorted(float(T[k].y) for k in keys)[len(keys) // 2]
    for k in keys:
        d = T[k].d
        go = y - float(T[k].y)
        for q in ("y", "y0", "y1"):
            d[q] = d[q] + go


level([s + k for s in "LR" for k in ("pad1", "pad2", "pad3", "pad4")])
level([s + k for s in "LR" for k in ("pad5", "pad6", "pad7", "pad8")])
level(["mL", "mR"], 264.0)
level(["La1", "La2", "Rb1", "Rb2"])
level(["area"], float(T["view"].y))
# ---- decks ----
FXK = dict(L=(70.94, 101.56, 132.14), R=(362.62, 393.22, 423.86))
DN = dict(L=3, R=4)
for s, sec in (("L", "deck_left"), ("R", "deck_right")):
    for i, k in enumerate(("a1", "a2") if s == "L" else ("b1", "b2")):
        P.put(
            "key_sq",
            f"{sec}.fx_assign{i + 1}",
            dn(T[s + k], 0.7),
            sec,
            f"Deck FX assign {i + 1}",
            cap_text=str(i + 1),
            sublabel=("RANGE", "KEY")[i],
            group_label="DECK FX ASSIGN",
            light="#ff4a3a",
        )
    for i in range(3):
        P.put(
            "knob",
            f"{sec}.fx_level{i + 1}",
            pp(FXK[s][i], 20.95, "centre of its dot ring", 0.15),
            sec,
            f"FX {i + 1} level",
            scale=dict(dots=11, r_mm=11.3, color=BLUE),
        )
        P.put(
            "key_rect",
            f"{sec}.fx{i + 1}",
            dn(T[f"{s}fx{i + 1}"], 0.7),
            sec,
            f"Effect {i + 1} on",
            cap_text=f"FX{i + 1}",
            sublabel="FX SEL",
            light="#ff5a6e",
        )
    P.put(
        "loop_knob",
        f"{sec}.loop_size",
        pp({"L": 162.73, "R": 454.42}[s], 20.75, "centre of its dot ring", 0.3),
        sec,
        "Loop size, push for loop roll",
        label="LOOP SIZE",
        sublabel="LOOP ROLL",
        scale=dict(dots=12, r_mm=10.85, color="#0a0a0a"),
    )
    P.put("key_rect", f"{sec}.loop_on", dn(T[s + "fx4"], 0.7), sec, "Loop on", cap_text="ON", sublabel="TAP", light="#5f8dff")
    for i, (k, t, c) in enumerate(
        (("slice", "SLICE", "#dff03a"), ("sample", "SMPL", "#ff7a3c"), ("cue", "CUE", "#ff5a4a"), ("loop", "LOOP", "#6f97ff"))
    ):
        P.put(
            "key_rect",
            f"{sec}.mode_{k}",
            dn(T[f"{s}pm{i + 1}"], 0.7),
            sec,
            f"Performance mode {t.lower()}",
            cap_text=t,
            light=c,
            group_label="PERFORMANCE MODE",
        )
    COL = ("#d05cf0", "#7a5cff", "#5a6cff", "#5fd8d0") if s == "L" else ("#4fd8b0", "#a8e83a", "#f2e03a", "#ffa040")
    for i in range(8):
        P.put("pad", f"{sec}.pad{i + 1}", dn(T[f"{s}pad{i + 1}"], 0.8), sec, f"Pad {i + 1}", light=COL[i % 4])
    sl = T[s + "pslot"]
    x = float(sl.x)
    q = 27.6 if s == "L" else -27.6
    P.put(
        "pitch_cap",
        f"{sec}.pitch",
        (sl.x, photo(Y(106.0), "TP", "pictured near the middle; its place is the centre of the scale", 0.4)),
        sec,
        "Pitch fader",
        slot=dict(x=sl.x, y0=sl.y0, y1=sl.y1, w=sl.w),
        scale=dict(x0=round(x - 13.7, 2), x1=round(x + 13.5, 2), y0=Y(56), y1=Y(156), ticks=21, major_every=2),
    )
    P.put("zero_led", f"{sec}.pitch_led", pp({"L": 43.4, "R": 482.2}[s], 106.0), sec, "Pitch centre lamp")
    P.put(
        "key_sq",
        f"{sec}.jog_mode",
        dn(T[s + "jogkey"], 0.7),
        sec,
        "Jog mode",
        cap_icon="record disc",
        label="JOG",
        sublabel="SLIP",
        light="#ff5a5a",
    )
    c = T[s + "ring"]
    P.put("jog_rim", f"{sec}.jog", (c.x, c.y), sec, "Jog wheel", sublabel="SKIP")
    P.place("jog_plate", f"{sec}.jog_plate", c.x, c.y, H + J - 0.5, parent=f"{sec}.jog")
    P.put("key_shift", f"{sec}.shift", dn(T[s + "shift"], 1.2), sec, "Shift", label="SHIFT")
    for k, n, t, u, c in (
        ("sync", "Sync", "SYNC", None, "#ff4a6a"),
        ("stut", "Stutter", "STUTTER", None, "#ffc040"),
        ("cue", "Cue", "CUE", "|<", "#ffb030"),
        ("play", "Play / pause", None, "REV", "#d8ef50"),
    ):
        P.put(
            "key_big",
            f"{sec}.{k}",
            dn(T[s + k], 1.4),
            sec,
            n,
            light=c,
            **(dict(cap_text=t) if t else dict(cap_icon="play_pause")),
            **(dict(sublabel=u) if u else {}),
        )
    P.put("key_deck", f"{sec}.deck", dn(T[s + "deck"], 1.2), sec, f"Deck {DN[s]}", cap_text=str(DN[s]), label="DECK")
P.put("status_led", "deck_left.midi_led", T["midi"], "deck_left", "MIDI lamp", label="MIDI", light="#ff3a2a")
P.put("power_led", "deck_right.power_led", T["pow"], "deck_right", "Power lamp", label="POWER", light="#3a5bff")

# ---- mixer ----
CX = {3: 198.43, 1: 230.47, 2: 294.57, 4: 326.64}
for c, x in CX.items():
    for n, y in (("gain", 24.92), ("high", 57.97), ("mid", 91.03), ("low", 124.12)):
        P.put(
            "knob",
            f"mixer.{n}_{c}",
            pp(x, y, "centre of its dot ring", 0.15),
            "mixer",
            f"{n.title()}, channel {c}",
            label=n.upper(),
            scale=dict(dots=11, r_mm=11.3, color=WHITE),
            group_label=None if n == "gain" else "EQ/KILL",
        )
    P.put(
        "filter_knob",
        f"mixer.filter_{c}",
        pp(x, 157.15, "centre of its printed arc", 0.15),
        "mixer",
        f"Filter, channel {c}",
        label="FILTER",
        sublabel="LPF / HPF",
        scale=dict(arc=True, arc_r_mm=11.55, color=ICE),
    )
    P.put(
        "key_rect",
        f"mixer.load_{c}",
        dn(T[f"load{c}"], 0.7),
        "mixer",
        f"Load, deck {c}",
        cap_text=str(c),
        sublabel="F.START",
        light="#4a7dff" if c in (3, 4) else "#ff4a3a",
    )
    P.put(
        "key_rect",
        f"mixer.phones_{c}",
        dn(T[f"hp{c}"], 0.7),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_icon="headphones",
        label=f"CH-{c}",
        light="#ff5a5a",
    )
    s = T["slot1"] if c == 4 else T[f"slot{c}"]
    sx = s.x if c != 4 else photo(326.35, "TP", "slot edges", 0.3)
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (sx, photo(Y({3: 283.9, 1: 268.9, 2: 254.4, 4: 243.2}[c]), "TP", "white line, as pictured", 0.5)),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=sx, y0=s.y0, y1=s.y1, w=photo(5.4, "TP", "dark slot", 0.4)),
        scale=dict(x0=round(float(sx) - 14.3, 2), x1=round(float(sx) + 14.2, 2), y0=Y(242), y1=Y(287), ticks=10, major_every=9),
    )
P.put(
    "master_knob",
    "mixer.master",
    pp(262.45, 23.9, "centre of its printed arc", 0.15),
    "mixer",
    "Master level",
    label="MASTER",
    scale=dict(arc=True, arc_r_mm=11.55, color=WHITE),
)
for i, y in (("BOOTH", 54.39), ("PHONES", 84.96), ("CUE MIX", 115.55)):
    P.put(
        "knob",
        "mixer." + i.lower().replace(" ", "_"),
        pp(262.5, y, "centre of its dot ring", 0.15),
        "mixer",
        i.title() + " level" * (i != "CUE MIX"),
        label=i,
        scale=dict(dots=11, r_mm=11.3, color=WHITE),
    )
P.put(
    "sampler_knob",
    "mixer.sampler_vol",
    pp(262.4, 146.1, "centre of its dark ring", 0.4),
    "mixer",
    "Sampler volume, push for output",
    label="SAMPLER VOL",
    sublabel="OUTPUT",
)
for i, k, l in (("area", "area", "AREA"), ("view", "view", "VIEW"), ("back", "back", "BACK"), ("prepare", "prep", "PREPARE")):
    P.put(
        "key_sq",
        f"mixer.{i}",
        dn(T[k], 0.7),
        "mixer",
        l.title(),
        label=l,
        cap_icon={"area": "two tilted frames", "view": "list", "back": "arrow left", "prepare": "padlock with a cross"}[i],
        light="#ff5a4a",
    )
P.put("browse_knob", "mixer.browse", dn(T["browse"], 12), "mixer", "Browse, push to enter", label="BROWSE", sublabel="ENTER")
RED, AMB, GRN = "#e8504a", "#f0b83a", "#dcea3a"
for i, n, k in (("mL", "left", "leda0"), ("mR", "right", "ledb0")):
    P.put(
        "meter_lens",
        f"mixer.meter_{n}",
        T[i],
        "mixer",
        f"Level meter, {n}",
        leds=dict(
            count=10,
            pitch=6.02,
            y0=T[k].y,
            columns=[plain(T[k].x)],
            w=2.2,
            d=5.0,
            colors=[RED, AMB, AMB] + [GRN] * 7,
            shape="rect",
        ),
    )
XS = T["xslot"]
P.put(
    "fader_cap",
    "mixer.crossfader",
    (photo(262.4, "TP", "middle", 0.4), XS.y),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(w=22.6, d=10.0, h=CH, color="#111112", finish="satin", line=True, line_color="#f6f6f6"),
    slot=dict(y=XS.y, x0=XS.x0, x1=XS.x1, w=XS.h),
    scale=dict(x0=239.9, x1=284.9, y0=Y(306), y1=Y(333.4), ticks=4, major_every=3),
)

# ---- front wall (x from the left edge, height above the desk) ----
f = lambda x, z, tol=0.4: (
    photo(x, "FR", "front wall laid flat through the solved camera", tol),
    photo(z, "FR", "front wall laid flat through the solved camera", tol + 0.1),
)
for p, i, x, z, n, l in (
    ("jack_635", "mic", 68.2, 15.9, "Microphone in", "MIC"),
    ("push_knob", "mic_level", 88.3, 16.2, "Microphone level", "LEVEL"),
    ("push_knob", "mic_tone", 112.1, 16.2, "Microphone tone", "TONE"),
    ("slide_switch", "mic_routing", 132.2, 14.6, "Microphone routing: software or master", "INPUT ROUTING MIC"),
    ("slide_switch", "line_routing", 152.3, 14.6, "Phono/line routing: software or master", "INPUT ROUTING PHONO/LINE"),
    ("push_knob", "line_level", 172.3, 16.2, "Phono/line level", "LEVEL"),
    ("assign_switch", "assign_3", 199.4, 14.6, "Crossfader assign, channel 3", "CH-3"),
    ("assign_switch", "assign_1", 227.3, 14.6, "Crossfader assign, channel 1", "CH-1"),
    ("curve_knob", "cf_curve", 262.4, 15.9, "Crossfader curve", "CF CURVE"),
    ("assign_switch", "assign_2", 297.3, 14.6, "Crossfader assign, channel 2", "CH-2"),
    ("assign_switch", "assign_4", 325.3, 14.6, "Crossfader assign, channel 4", "CH-4"),
    ("push_knob", "phones_tone", 410.4, 16.0, "Headphones tone", "TONE"),
    ("jack_35", "phones_35", 438.6, 15.6, "Headphones, 3.5 mm", "PHONES"),
    ("jack_635", "phones_63", 456.8, 15.3, "Headphones, 6.35 mm", "PHONES"),
):
    P.put(p, "front." + i, f(x, z), "front", n, face="front", label=l)
# ---- rear wall ----
r = lambda x, z, tol=0.35: (photo(x, "SR", "level rear view laid flat", tol), photo(z, "SR", "level rear view laid flat", tol))
P.put("dc_in", "rear.dc_in", r(478.1, 13.4), "rear", "DC input 6 V 1.5 A", face="rear", label="DC IN 6 V / 1.5 A")
P.put("power_button", "rear.power", r(460.9, 14.5), "rear", "Power", face="rear", label="POWER")
P.put("usb_b", "rear.usb", r(436.1, 13.5), "rear", "USB", face="rear", label="USB")
for i, x in (("r", 408.3), ("l", 387.8)):
    P.put(
        "jack_out",
        f"rear.master_bal_{i}",
        r(x, 14.2),
        "rear",
        f"Master out balanced, {i.upper()}",
        face="rear",
        label=i.upper(),
        group_label="MASTER BALANCED",
    )
for g, n, a, b in (
    ("master_rca", "Master out unbalanced", 360.8, 347.0),
    ("booth", "Booth out", 331.3, 317.3),
    ("aux", "Aux in", 79.9, 65.9),
):
    for i, x in (("r", a), ("l", b)):
        P.put(
            "rca",
            f"rear.{g}_{i}",
            r(x, 14.45),
            "rear",
            f"{n}, {i.upper()}",
            face="rear",
            label=i.upper(),
            style="rca_red" if i == "r" else "rca_white",
        )
P.put("curve_knob", "rear.led_dimmer", r(146.2, 14.6), "rear", "LED dimmer", face="rear", label="LED DIMMER")
P.put("slide_switch", "rear.led_chain", r(123.2, 13.3), "rear", "LED chain: PFL or master", face="rear", label="LED CHAIN")
P.put("slide_switch", "rear.line_phono", r(98.0, 13.2), "rear", "Line / phono", face="rear", label="LN / PH")
P.put("gnd_screw", "rear.gnd", r(46.9, 21.8, 0.8), "rear", "Ground", face="rear", label="GND")
P.place(
    "cable_clip",
    "rear.cable_clip",
    photo(506.4, "SR", "level rear view", 0.5),
    0,
    photo(15.2, "SR", "level rear view", 0.5),
    face="rear",
)
for i, (x, z) in enumerate(((491.1, 12.3), (354.0, 22.2), (324.5, 22.2), (159.2, 12.8), (73.2, 21.4))):
    P.place(
        "rear_screw",
        f"rear.screw_{i + 1}",
        photo(x, "SR", "level rear view", 0.35),
        0,
        photo(z, "SR", "level rear view", 0.35),
        face="rear",
    )
P.place(
    "usb_screw",
    "rear.usb_screw",
    photo(426.0, "SR", "level rear view", 0.35),
    0,
    photo(13.6, "SR", "level rear view", 0.35),
    face="rear",
)
ENDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ends.py")
if os.path.exists(ENDS):
    exec(open(ENDS).read())


# ---- printing on the top (y as read on the ruler picture, turned with Y) ----
def say(t, x0, y0, x1, y1, face="top", src="TP", **k):
    b = [x0, Y(y0), x1, Y(y1)] if face == "top" else [x0, y0, x1, y1]
    P.print("printed_text", b, src, face=face, text=t, size_mm=round(b[3] - b[1], 2), color=k.pop("color", WHITE), **k)


def tag(t, x0, y0, x1, y1, **k):
    P.print(
        "printed_box",
        [x0, Y(y0), x1, Y(y1)],
        "TP",
        text=t,
        text_color="#141416",
        color=SILVER,
        note="silver field with black letters: second use of the key with SHIFT",
        **k,
    )


def lines(p, w=0.45, c=WHITE, face="top", src="TP", **k):
    p = [[a, Y(b), c_, Y(d)] for a, b, c_, d in p] if face == "top" else p
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in p),
            min(min(q[1], q[3]) for q in p),
            max(max(q[0], q[2]) for q in p),
            max(max(q[1], q[3]) for q in p),
        ],
        src,
        face=face,
        points=p,
        line_mm=w,
        color=c,
        **k,
    )


def path(p, w=0.45, c=WHITE, face="top", src="TP", **k):
    p = [[a, Y(b)] for a, b in p] if face == "top" else p
    P.print(
        "printed_path",
        [min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p)],
        src,
        face=face,
        points=p,
        line_mm=w,
        color=c,
        **k,
    )


def dots(x0, y0, x1, y1, face="top", src="TP", c="#9aa0a0", keep=None, **k):
    a, b = (Y(y0), Y(y1)) if face == "top" else (y0, y1)
    p = 0.705
    nx, ny = int((x1 - x0) / p), int((b - a) / p)
    P.print(
        "printed_dots",
        [x0, a, x1, b],
        src,
        face=face,
        points=[[round(x0 + 0.2 + i * p, 2), round(a + 0.2 + j * p, 2)] for j in range(ny + 1) for i in range(nx + 1)],
        dot_mm=0.36,
        pitch_mm=p,
        color=c,
        note="halftone field; the letters lie on it",
        **k,
    )


def tone(x0, y0, x1, y1, c="#383b3b"):
    P.print(
        "printed_fill",
        [x0, Y(y0), x1, Y(y1)],
        "TP",
        color=c,
        pattern=dict(kind="square dot grid", pitch_mm=0.705, dot_mm=0.36, dot_color="#8f9696", ground="#161617"),
        note="a field of fine light dots; the colour given is its mean",
    )


def ring(cx, cy, r_, n, c, skip=()):
    cy = Y(cy)
    P.print(
        "printed_dots",
        [round(cx - r_, 2), round(cy - r_, 2), round(cx + r_, 2), round(cy + r_, 2)],
        "TP",
        centre=[cx, cy],
        r_mm=r_,
        dot_mm=1.05 if c == WHITE else 0.95,
        angles_deg=[a for a in (range(-150, 151, 30) if n == 11 else range(0, 360, 30))],
        color=c,
    )


for s, dx in (("L", 0.0), ("R", 291.65)):
    tone(53.6 if s == "L" else 345.2, 54.7, 180.2 if s == "L" else 472.3, 141.2)
    P.print(
        "printed_fill",
        [T["sil" + s].x0, T["sil" + s].y0 + 0.3, T["sil" + s].x1, T["sil" + s].y1],
        "TP",
        color="#bfc5c8",
        corner_r=1.8,
        note="silver field round the loop controls",
    )
    a = -1 if s == "L" else 463.9
    dots(14.0 if s == "L" else 480.0, 16.2, 46.2 if s == "L" else 512.1, 20.8)
    say("DECK FX ASSIGN", *((14.7, 16.9, 45.0, 19.9) if s == "L" else (480.9, 17.0, 511.2, 20.0)))
    for t, x0, x1 in (
        ("RANGE", *((13.4, 26.7) if s == "L" else (479.4, 492.8))),
        ("KEY", *((33.1, 46.4) if s == "L" else (499.1, 512.5))),
    ):
        tag(t, x0, 35.7, x1, 38.9)
    for i in range(3):
        x = FXK[s][i]
        ring(x, 20.95, 11.3, 11, BLUE)
        lines([[x + 0.1, 31.8, x + 0.1, 37.1]], 0.45, BLUE)
        tag("FX SEL", round(81.1 + 30.55 * i + (dx if i < 9 else 0), 2), 37.3, round(84.2 + 30.55 * i + dx, 2), 49.8, turn=90)
    lx = {"L": 162.73, "R": 454.42}[s]
    ring(lx, 20.75, 10.85, 12, "#0c0c0c")
    say("< LOOP SIZE >", lx - 9.9, 6.8, lx + 10.0, 8.7, color="#1a1a1c")
    say("LOOP ROLL", lx - 4.7, 33.2, lx + 7.2, 34.8, color="#1a1a1c")
    P.print("printed_icon", [lx - 7.1, Y(33.1), lx - 5.4, Y(34.8)], "TP", icon="push knob: a ring with a dot", color="#1a1a1c")
    tag("BEATS", *((177.0, 15.6, 180.1, 26.0) if s == "L" else (469.0, 15.9, 472.2, 26.4)), turn=90)
    tag("TAP", *((177.0, 38.1, 180.1, 48.6) if s == "L" else (469.1, 38.5, 472.3, 48.9)), turn=90)
    lines([[62.3 + dx, 56.4, 94.0 + dx, 56.4], [139.3 + dx, 56.4, 171.4 + dx, 56.4]], 0.6)
    say("PERFORMANCE MODE", 96.4 + dx, 55.2, 137.3 + dx, 57.9)
    path([(101.4 + dx, 72.2), (101.4 + dx, 74.4), (102.6 + dx, 75.7), (106.4 + dx, 75.7)], 0.55)
    lines(
        [[114.9 + dx, 75.7, 142.9 + dx, 75.7], [151.6 + dx, 75.7, 161.4 + dx, 75.7], [131.9 + dx, 72.2, 131.9 + dx, 75.7]], 0.55
    )
    path([(161.3 + dx, 75.7), (162.5 + dx, 74.6), (162.5 + dx, 72.2)], 0.55)
    say("DUAL", 107.0 + dx, 74.8, 114.3 + dx, 76.9)
    say("MODE", 143.3 + dx, 74.8, 151.3 + dx, 76.9)
    px = 30.1 if s == "L" else 495.9
    lines(
        [
            q_
            for i in range(0, 21, 2)
            for q_ in ([px - 13.8, 56 + 5 * i, px - 3.1, 56 + 5 * i], [px + 3.0, 56 + 5 * i, px + 13.4, 56 + 5 * i])
        ],
        0.5,
    )
    lines(
        [
            q_
            for i in range(1, 21, 2)
            for q_ in ([px - 13.8, 56 + 5 * i, px - 3.1, 56 + 5 * i], [px + 3.0, 56 + 5 * i, px + 13.4, 56 + 5 * i])
        ],
        0.33,
    )
    ex = 16.1 if s == "L" else 509.5
    for t, y in (("−", 56.0), ("+", 156.1)):
        P.print(
            "printed_dots",
            [ex - 1.8, Y(y) - 1.8, ex + 1.8, Y(y) + 1.8],
            "TP",
            points=[[ex, Y(y)]],
            dot_mm=3.6,
            color=WHITE,
            text=t,
            text_color="#141416",
            note="white disc with a black sign",
        )
        lines([[ex - 1, y, ex + 1, y]] + ([[ex, y - 1, ex, y + 1]] if t == "+" else []), 0.3, "#141416")
    zx = 43.4 if s == "L" else 482.2
    P.print(
        "printed_dots",
        [zx - 2.9, Y(106) - 2.9, zx + 2.9, Y(106) + 2.9],
        "B_PITCH",
        points=[[zx, Y(106)]],
        dot_mm=5.8,
        color=WHITE,
        note="white ring round the centre lamp",
    )
    jx = 164.0 if s == "L" else 361.0
    dots(jx - 6.6, 144.3, jx + 6.6, 148.3)
    say("JOG", jx - 3.8, 145.0, jx + 3.9, 147.6)
    tag("SLIP", jx - 6.6, 163.2, jx + 6.6, 166.4)
    k = -1 if s == "L" else 1
    path([(jx, 167.2), (jx, 173.9), (jx + k, 174.8), (jx + k * 6.6, 174.8)], 0.5)
    tag("SHIFT", *((15.7, 311.2, 31.9, 314.4) if s == "L" else (493.9, 311.1, 510.1, 314.2)))
    say(*(("MIDI", 21.3, 298.8, 25.5, 300.2) if s == "L" else ("POWER", 498.4, 298.8, 505.6, 300.3)))
    for t, x0, x1 in (
        ("|<", *((109.8, 120.2) if s == "L" else (436.0, 446.4))),
        ("REV", *((140.3, 150.7) if s == "L" else (466.8, 477.3))),
    ):
        tag(t, x0, 330.7, x1, 333.9)
    dxk = 175.2 if s == "L" else 349.9
    dots(dxk - 8.1, 311.0, dxk + 8.3, 314.9)
    say("DECK", dxk - 4.7, 311.7, dxk + 4.7, 314.4)
    jc = (99.2, Y(229.8)) if s == "L" else (425.7, Y(230.1))
    m = -1 if s == "L" else 1
    am = 246.2 if s == "L" else 113.8
    P.print(
        "printed_arc",
        [round(jc[0] - 90, 2), round(jc[1] + 10, 2), round(jc[0] + 90, 2), round(jc[1] + 60, 2)],
        "TP",
        centre=[jc[0], round(jc[1], 2)],
        r_outer=86.0,
        w_centre=3.3,
        w_ends=3.3,
        arcs=[dict(a0=am - 5.2, a1=am + 5.2, w0=3.3, w1=3.3), dict(a0=am - 11, a1=am + 11, w0=0.3, w1=0.3)],
        color=SILVER,
        text="SKIP",
        text_color="#141416",
        arrows="a thin line with an arrow head leaves both ends of the field",
        note="silver field that follows the jog",
    )
    P.print(
        "printed_arc_text",
        [round(jc[0] - 86, 2), round(jc[1] + 10, 2), round(jc[0] + 86, 2), round(jc[1] + 60, 2)],
        "TP",
        centre=[jc[0], round(jc[1], 2)],
        r_mm=83.2,
        from_deg=am - 3.6,
        to_deg=am + 3.6,
        size_mm=2.4,
        text="SKIP",
        color="#141416",
    )
P.print(
    "recess_ring",
    [19.3, 151, 179.1, 311],
    "TP",
    dia=159.7,
    inner_dia=155.6,
    finish="black, glossy lip",
    note="the same round both jogs",
)
P.brand([21.8, 6.5, 53.3, Y(14.2)], "TP", "software partner logo")
P.brand([474.0, 6.4, 507.0, Y(12.6)], "TP", "product line sign with a symbol")
P.brand([242.4, Y(297), 282.3, Y(303.5)], "TP", "maker logo under the meters")
for c in ((98.9, 230.3), (425.8, 230.6)):
    P.brand([c[0] - 20.7, c[1] - 20.7, c[0] + 20.7, c[1] + 20.7], "TP", "maker mark on the jog hub", level=J + 0.05)

# mixer print
lines([[182.5, 6.5, 182.5, 8.9], [182.5, 14.0, 182.5, 287.6]], 0.9)
lines([[342.6, 6.5, 342.6, 9.8], [342.6, 13.3, 342.6, 287.4]], 0.9)
lines(
    [
        [214.5, 6.5, 214.5, 55.6],
        [214.5, 58.4, 214.5, 85.4],
        [214.5, 93.5, 214.5, 123.6],
        [214.5, 127.7, 214.5, 172.3],
        [310.6, 6.5, 310.6, 55.6],
        [310.6, 58.4, 310.6, 85.4],
        [310.6, 93.6, 310.6, 123.7],
        [310.6, 127.9, 310.6, 172.3],
        [246.5, 6.5, 246.5, 172.3],
        [278.6, 6.5, 278.6, 172.3],
        [212.0, 58.0, 217.1, 58.0],
        [212.0, 124.2, 217.1, 124.2],
        [308.1, 58.1, 313.2, 58.1],
        [308.1, 124.3, 313.2, 124.3],
    ],
    0.5,
)
for x in (214.5, 310.6):
    say("EQ/", x - 2.4, 86.8, x + 2.7, 89.2)
    P.print("printed_box", [x - 3.1, Y(89.9), x + 3.1, Y(92.3)], "TP", text="KILL", text_color="#141416", color="#e6e8ea")
for c, x in CX.items():
    for n, y in (("GAIN", 24.92), ("HIGH", 57.97), ("MID", 91.03), ("LOW", 124.12)):
        ring(x, y, 11.3, 11, WHITE)
        w = {"GAIN": 3.8, "HIGH": 3.6, "MID": 2.8, "LOW": 3.8}[n]
        say(n, round(x - w, 2), round(y - 14.7, 2), round(x + w, 2), round(y - 12.4, 2))
        say("-∞", round(x - 9.7, 2), round(y + 11.1, 2), round(x - 5.0, 2), round(y + 12.8, 2))
        say("max", round(x + 4.4, 2), round(y + 11.1, 2), round(x + 10.2, 2), round(y + 12.8, 2))
    tone(
        *{
            3: (183.2, 140.4, 214.0, 172.3),
            1: (215.2, 140.4, 246.0, 172.3),
            2: (279.4, 140.4, 310.1, 172.3),
            4: (311.4, 140.4, 341.9, 172.3),
        }[c]
    )
    say("FILTER", round(x - 5.9, 2), 142.5, round(x + 6.2, 2), 145.0, color=ICE)
    P.print(
        "printed_arc",
        [round(x - 11.75, 2), Y(145.4), round(x + 11.75, 2), Y(167.5)],
        "TP",
        centre=[x, Y(157.15)],
        r_outer=11.75,
        w_centre=0.45,
        w_ends=0.45,
        arcs=[dict(a0=-150, a1=150)],
        color=ICE,
        note="a small round mark at the top",
    )
    P.print("printed_dots", [x - 0.5, Y(145.0), x + 0.5, Y(146.1)], "TP", points=[[x, Y(145.6)]], dot_mm=1.1, color=ICE)
    say("LPF", round(x - 10.2, 2), 168.2, round(x - 5.7, 2), 170.0, color=ICE)
    say("HPF", round(x + 5.8, 2), 168.2, round(x + 10.6, 2), 170.0, color=ICE)
    fx = {3: 208.0, 1: 217.5, 2: 304.3, 4: 313.7}[c]
    tag("F.START", fx, 185.6, round(fx + 3.2, 2), 197.1, turn=90 if c in (3, 2) else -90)
    b0 = {3: 184.1, 1: 216.2, 2: 280.3, 4: 312.4}[c]
    dots(b0, 222.6, b0 + 28.6, 229.2)
    say(f"CH-{c}", round(b0 + 9.4, 2), 224.4, round(b0 + 19.4 - (0.9 if c == 1 else 0), 2), 227.5)
    sx = {3: 198.4, 1: 230.4, 2: 294.4, 4: 326.4}[c]
    L_ = lambda i: (
        [round(sx - 14.4, 2), 242 + 5 * i, round(sx - 2.9, 2), 242 + 5 * i],
        [round(sx + 2.7, 2), 242 + 5 * i, round(sx + 14.2, 2), 242 + 5 * i],
    )
    lines([q_ for i in (0, 9) for q_ in L_(i)], 0.6)
    lines([q_ for i in range(1, 9) for q_ in L_(i)], 0.4)
dots(252.0, 6.2, 273.6, 10.6)
say("MASTER", 255.2, 7.0, 270.1, 9.9)
P.print(
    "printed_arc",
    [250.7, 12.1, 274.2, 34.3],
    "TP",
    centre=[262.45, Y(23.9)],
    r_outer=11.75,
    w_centre=0.5,
    w_ends=0.5,
    arcs=[dict(a0=-149, a1=149)],
    color=WHITE,
)
say("-∞", 251.3, 34.8, 256.9, 36.9)
say("MAX", 267.9, 34.8, 273.6, 36.9)
for n, y, w, a_, b_ in (
    ("BOOTH", 54.39, 5.6, "-∞", "max"),
    ("PHONES", 84.96, 6.4, "-∞", "max"),
    ("CUE MIX", 115.55, 6.8, "cue", "mst"),
):
    ring(262.5, y, 11.3, 11, WHITE)
    say(n, 262.5 - w, round(y - 14.8, 2), 262.6 + w, round(y - 12.4, 2))
    say(a_, 252.8, round(y + 10.9, 2), 257.5, round(y + 12.7, 2))
    say(b_, 266.9, round(y + 10.9, 2), 272.7, round(y + 12.7, 2))
say("SAMPLER VOL", 251.8, 130.2, 273.5, 132.6)
say("OUTPUT", 259.2, 133.2, 268.6, 135.0)
path([(252.8, 133.3), (252.8, 134.4), (256.2, 134.4)], 0.4)
P.print("printed_icon", [257.0, Y(133.2), 258.7, Y(134.9)], "TP", icon="push knob: a ring with a dot", color=WHITE)
P.print("printed_frame", [249.2, Y(155.8), 259.0, Y(159.0)], "TP", line_mm=0.45, corner_r=1.6, color=WHITE)
say("AREA", 251.2, 156.5, 257.0, 158.3)
say("VIEW", 268.1, 156.5, 274.1, 158.3)
say("BACK", 250.4, 224.1, 257.7, 226.2)
say("PREPARE", 265.2, 224.1, 276.8, 226.2)
bc, br = (262.5, Y(191.35)), 17.45
arcp = lambda a0, a1: [
    [round(bc[0] + br * math.sin(math.radians(a)), 2), round(191.35 - br * math.cos(math.radians(a)), 2)]
    for a in range(a0, a1 + 1, 6)
]
path(
    [
        (247.2, 183.4),
        (193.0, 183.4),
        (190.0, 184.5),
        (188.3, 187.5),
        (188.3, 195.2),
        (190.0, 198.2),
        (193.0, 199.3),
        (247.2, 199.3),
    ],
    0.6,
    SILVER,
)
path(
    [
        (277.9, 183.4),
        (332.0, 183.4),
        (335.2, 184.5),
        (337.0, 187.5),
        (337.0, 195.2),
        (335.2, 198.2),
        (332.0, 199.3),
        (277.9, 199.3),
    ],
    0.6,
    SILVER,
)
path([(247.2, 183.4)] + arcp(-60, 60) + [(277.9, 183.4)], 0.6, SILVER)
path([(277.9, 199.3)] + arcp(120, 240) + [(247.2, 199.3)], 0.6, SILVER)
P.print(
    "printed_arc_text",
    [247, Y(197), 262, Y(208)],
    "TP",
    centre=list(bc),
    r_mm=15.4,
    from_deg=231,
    to_deg=200,
    size_mm=1.7,
    text="BROWSE",
    color=SILVER,
    reads="from outside",
)
P.print(
    "printed_arc_text",
    [266, Y(197), 278, Y(208)],
    "TP",
    centre=list(bc),
    r_mm=15.4,
    from_deg=149,
    to_deg=122,
    size_mm=1.7,
    text="ENTER",
    color=SILVER,
    reads="from outside",
)
P.print("printed_icon", [248.2, Y(198.8), 249.8, Y(200.4)], "TP", icon="turn: a small ring", color=SILVER)
P.print("printed_icon", [268.0, Y(205.2), 269.8, Y(207.0)], "TP", icon="push knob: a ring with a dot", color=SILVER)
for i, t in enumerate(("CLIP", "4", "1", "0", "-1", "-3", "-5", "-10", "-15", "-24")):
    w = {"CLIP": 2.4, "-10": 1.4, "-15": 1.4, "-24": 1.6}.get(t, 0.6 if len(t) == 1 else 0.9)
    say(t, 262.5 - w, round(235.9 + 6.0 * i, 2), 262.5 + w, round(237.4 + 6.0 * i, 2))
lines(
    [[239.9, 306.0, 239.9, 316.1], [239.9, 323.3, 239.9, 333.4], [284.9, 306.0, 284.9, 316.1], [284.9, 323.3, 284.9, 333.4]], 0.6
)
lines(
    [
        [254.9, 308.6, 254.9, 316.1],
        [254.9, 323.3, 254.9, 330.8],
        [269.9, 308.6, 269.9, 316.1],
        [269.9, 323.3, 269.9, 330.8],
        [262.4, 306.0, 262.4, 316.1],
        [262.4, 323.3, 262.4, 333.4],
    ],
    0.45,
)
say("A", 226.1, 317.7, 228.9, 321.5)
say("B", 296.3, 317.6, 298.6, 321.4)
path([(225.5, 318.2), (224.2, 319.7), (225.5, 321.1)], 0.45)
path([(299.2, 318.2), (300.6, 319.6), (299.2, 321.1)], 0.45)

# ---- front print ----
F_ = dict(face="front", src="FR")
P.print(
    "printed_frame",
    [42.1, 16.9, 52.7, 29.5],
    "FR",
    face="front",
    line_mm=0.4,
    corner_r=1.0,
    color=SILVER,
    title=None,
    note="sign: four discs in a frame over a silver field",
)
P.print(
    "printed_dots",
    [44.4, 22.6, 50.4, 28.4],
    "FR",
    face="front",
    points=[[45.9, 24.0], [49.0, 24.0], [45.9, 27.1], [49.0, 27.1]],
    dot_mm=2.7,
    color=SILVER,
)
P.print("printed_box", [42.3, 17.1, 52.5, 22.1], "FR", face="front", text="4 DECK CONTROL", text_color="#141416", color=SILVER)
dots(107.0, 31.9, 135.5, 36.2, **F_)
say("MIC / AUX", 112.2, 32.7, 129.6, 35.4, **F_)
say("MIC", 66.0, 25.8, 69.9, 27.6, **F_)
say("LEVEL", 84.6, 25.9, 91.4, 27.6, **F_)
say("TONE", 109.3, 25.9, 115.0, 27.6, **F_)
lines(
    [
        [75.7, 26.8, 84.1, 26.8],
        [92.1, 26.8, 108.1, 26.8],
        [116.1, 26.8, 123.1, 26.8],
        [88.0, 21.9, 88.0, 25.2],
        [112.1, 21.9, 112.1, 25.2],
    ],
    0.4,
    **F_,
)
for x, l in ((132.2, "MIC"), (152.3, "PHONO/LINE")):
    say("INPUT ROUTING", x - 8.7, 26.4, x + 8.7, 28.3, **F_)
    w = 1.9 if l == "MIC" else 7.0
    say(l, x - w, 24.1, x + w, 25.9, **F_)
    say("SW", x - 4.7, 17.6, x - 1.6, 19.2, **F_)
    say("MST", x + 1.5, 17.6, x + 5.9, 19.2, **F_)
lines([[161.5, 26.8, 168.2, 26.8], [172.3, 21.9, 172.3, 25.2]], 0.4, **F_)
say("LEVEL", 168.8, 25.7, 175.7, 27.5, **F_)
for x, a_, b_ in ((88.0, "0", "10"), (112.1, "LOW", "HI"), (172.3, "0", "10"), (262.2, "LONG", "CUT"), (410.4, "LOW", "HI")):
    P.print(
        "printed_dots",
        [x - 3.3, 10.9, x + 3.3, 12.1],
        "FR",
        face="front",
        points=[[x - 2.75, 11.5], [x + 2.75, 11.5]],
        dot_mm=1.0,
        color=WHITE,
    )
    say(a_, x - 3.2 - 0.55 * len(a_), 9.3, x - 2.4 + 0.5 * len(a_) - 0.3, 10.6, **F_)
    say(b_, x + 2.3, 9.3, x + 2.7 + 0.85 * len(b_), 10.6, **F_)
for c, x in ((3, 199.3), (1, 227.3), (2, 297.4), (4, 325.4)):
    dots(x - 12.9, 21.9, x + 12.9, 28.2, **F_)
    say(f"CH-{c}", x - 4.7, 23.3, x + 4.6, 26.4, **F_)
    say("THRU", x - 3.5, 18.8, x + 3.5, 20.9, **F_)
    say("A", x - 8.6, 13.4, x - 6.9, 15.2, **F_)
    say("B", x + 6.8, 13.4, x + 8.4, 15.2, **F_)
    [path([(x + k * 7.6, 16.2), (x + k * 7.6, 18.6), (x + k * 7.0, 19.3), (x + k * 5.4, 19.3)], 0.4, **F_) for k in (-1, 1)]
say("CF CURVE", 256.7, 25.3, 267.6, 27.4, **F_)
lines([[262.2, 20.6, 262.2, 24.6]], 0.4, **F_)
P.brand([244.3, 32.4, 280.0, 38.0], "FR", "model name", face="front")
P.brand([349.3, 27.5, 389.6, 34.3], "FR", "maker logo", face="front")
P.brand([349.4, 12.3, 389.8, 22.4], "FR", "software partner logo", face="front")
lines([[349.4, 23.9, 389.2, 23.9]], 0.4, "#6d9fb0", **F_)
dots(410.2, 31.7, 439.0, 36.0, **F_)
say("CUE SECTION", 412.8, 32.3, 436.3, 35.0, **F_)
say("TONE", 407.7, 25.4, 413.4, 27.2, **F_)
say("PHONES", 424.7, 26.9, 435.4, 29.0, **F_)
lines([[414.6, 26.3, 435.6, 26.3], [410.4, 21.2, 410.4, 24.7], [442.6, 15.6, 451.0, 15.6]], 0.4, **F_)
P.print("printed_icon", [435.6, 23.0, 441.6, 29.0], "FR", face="front", icon="headphones", color=WHITE)
# ---- rear print ----
R_ = dict(face="rear", src="SR")
fr_ = lambda x0, z0, x1, z1: P.print("printed_frame", [x0, z0, x1, z1], "SR", face="rear", line_mm=0.5, corner_r=2.0, color=WHITE)
fr_(39.8, 4.3, 105.1, 32.0)
fr_(308.6, 4.7, 370.0, 32.4)
fr_(375.1, 4.8, 421.1, 35.1)
for t, *b in (
    ("AUX", 69.8, 26.9, 75.6, 29.1),
    ("R", 78.9, 21.3, 80.6, 23.2),
    ("L", 65.1, 21.3, 66.5, 23.2),
    ("LN", 100.0, 15.9, 103.1, 17.8),
    ("PH", 92.4, 15.7, 95.7, 17.6),
    ("GND", 43.0, 14.7, 48.3, 16.8),
    ("LED CHAIN", 115.6, 20.6, 130.1, 22.7),
    ("PFL", 124.9, 15.9, 129.6, 17.9),
    ("MST", 116.0, 15.9, 121.4, 17.9),
    ("LED DIMMER", 137.1, 19.2, 154.8, 21.4),
    ("0", 149.0, 7.9, 150.2, 9.5),
    ("10", 141.2, 7.9, 143.3, 9.5),
    ("MASTER UNBALANCED", 339.2, 27.4, 368.4, 29.7),
    ("BOOTH RCA", 316.9, 27.5, 331.8, 29.7),
    ("R", 360.0, 21.8, 361.6, 23.8),
    ("L", 346.3, 21.8, 347.6, 23.8),
    ("R", 330.5, 21.8, 332.2, 23.8),
    ("L", 316.8, 21.8, 318.0, 23.8),
    ("MASTER BALANCED", 379.0, 29.3, 416.9, 32.4),
    ("R", 407.4, 25.0, 409.1, 27.0),
    ("L", 387.4, 24.8, 388.7, 26.7),
    ("USB", 433.8, 20.7, 438.7, 22.7),
    ("POWER", 456.5, 22.0, 465.3, 24.1),
    ("ON", 450.7, 18.3, 454.4, 20.2),
    ("OFF", 450.4, 13.6, 454.8, 15.6),
    ("DC IN", 474.8, 23.4, 481.8, 25.4),
    ("6 V / 1.5 A", 472.7, 20.9, 483.7, 22.9),
    ("ASSEMBLED IN CHINA", 485.4, 33.2, 508.2, 34.7),
):
    say(t, *b, **R_)
P.print(
    "printed_dots",
    [142.8, 9.7, 149.4, 10.8],
    "SR",
    face="rear",
    points=[[143.5, 10.25], [148.6, 10.25]],
    dot_mm=0.95,
    color=WHITE,
)
lines([[86.0, 13.1, 94.7, 13.1]], 0.4, **R_)
for z in (16.6, 11.0):
    P.print(
        "printed_icon",
        [450.4, z, 454.6, z + (1.4 if z > 12 else 2.0)],
        "SR",
        face="rear",
        icon="button pressed in" if z > 12 else "button standing out",
        color=WHITE,
        outline=[
            [450.4, z],
            [454.6, z],
            [454.6, z + 0.5],
            [453.8, z + 0.5],
            [453.8, z + (1.2 if z > 12 else 2.0)],
            [451.2, z + (1.2 if z > 12 else 2.0)],
            [451.2, z + 0.5],
            [450.4, z + 0.5],
        ],
    )
P.brand([484.7, 35.4, 508.2, 37.8], "SR", "maker web address", face="rear")
P.brand([457.2, 28.2, 508.2, 32.7], "SR", "maker name and address lines", face="rear")
P.brand([231.8, 18.8, 282.4, 26.4], "SR", "model name", face="rear")
P.brand([164.4, 26.7, 205.1, 33.5], "SR", "maker logo", face="rear")
P.brand([164.7, 11.5, 205.2, 21.3], "SR", "software partner logo", face="rear")
lines([[165.0, 23.6, 205.0, 23.6]], 0.45, "#2fb3cc", **R_)
P.print("printed_icon", [10.4, 20.2, 18.3, 25.8], "SR", face="rear", icon="CE mark", color=WHITE)
P.print("printed_icon", [10.4, 8.0, 18.4, 19.6], "SR", face="rear", icon="crossed-out bin with a bar under it", color=WHITE)

P.check("case depth plus rear parts and front knobs (346 + 9.5 + 3.3)", 358.8, 362, "SPEC", 1.0)
P.check("jog wheel: lower rim", 153.7, 155, "SPEC", 1.0)
P.check("pitch fader scale, first to last line", Y(156) - Y(56), 100, "SPEC", 1.0)
P.gaps = [
    "No picture of the underside, the feet or the inside was found (searched: maker page, Serato, bonedo, Thomann, marktplaats, reviews, spare part list; eBay, zZounds, Fullcompass, Sweetwater refused the tool). Feet, bottom plate and its screws are estimates.",
    "The foot height 2.6 mm is what is left of the published 63 mm; it is not measured.",
    "No service manual, exploded view or spare part page for this unit was found.",
    "No straight picture of the left or right end was found; both ends are laid flat from angled pictures (right end about 1 mm, left end about 3 mm sure).",
    "The case edges read 345 to 346 mm apart in four solved pictures; the front and rear wall print solves 1.5 mm in front of and 2.9 mm behind the edges of the straight-on picture, so y of the outer edges is sure to about 1.5 mm.",
    "Places near the front edge can be up to 1 mm off in y: the straight-on picture is slightly stretched there; it was corrected with y + 8.5e-6 y^2 from circles and three solved views.",
    "Heights of the round knobs differ by 0.8 mm between the pictures (17.1 to 18.2).",
    "Width and depth of the wells round the keys are read on black against black (about 0.4 mm).",
]
P.brief = dict(
    summary="Four-deck, four-channel controller in satin black with two large silver jog wheels, 16 lit pads and light blue filter knobs.",
    start_from="Any four-channel controller with a flat top. The knobs, keys and pads repeat many times: seven key shapes and six knob shapes make almost everything.",
    new_shapes=[
        "Black shell bent from one sheet, with sunk front and rear wall.",
        "Silver jog rim with 28 finger scoops round a grooved vinyl disc.",
        "Clear smoky keys with a black printed top in wide dark wells.",
        "Filter knobs with a light blue collar that runs up into the pointer.",
        "Saddle-shaped pitch caps.",
    ],
)
P.play = [
    "Deck FX assign 1/2 send an effect unit to the deck; FX1 to FX3 switch the effects, the knobs above set their amount.",
    "LOOP SIZE: turn for the length, push for loop roll; ON starts the loop.",
    "Mode keys choose what the eight pads do: slicer, sampler, hot cues, loops.",
    "Jog: scratch on the top, nudge on the rim. JOG key: vinyl mode.",
    "SYNC, STUTTER, CUE, PLAY/PAUSE: transport.",
    "DECK 3 / 4: switches the side to the second pair of decks.",
    "GAIN, HIGH, MID, LOW, FILTER and fader per channel; crossfader with assign levers on the front wall.",
    "BROWSE turns through the library, push to enter; the numbered keys load a deck.",
]
P.flat_file("TP", "work/flat.json", note="The straight-on maker picture.") if os.path.exists(P.raw + "/work/flat.json") else None
MARKS = "printed marks of the straight-on picture found again by pattern matching; wall marks taken from another solved view at the depth both agree on"
for k, n, m in (
    ("PP", "hero", None),
    ("AB5", "low", None),
    ("FR", "front-pts", MARKS),
    ("BA", "rear-pts", MARKS),
    ("SA", "serato-pts", MARKS),
    ("B_FRONT", "left", "marks read by hand; used only for the left end"),
):
    if os.path.exists(f"{P.raw}/work/cam-{n}.json"):
        P.camera_file(k, f"work/cam-{n}.json", name=k, note=m)
