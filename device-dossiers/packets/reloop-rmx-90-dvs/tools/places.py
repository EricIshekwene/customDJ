# ---- 5. places ---------------------------------------------------------------------------------------------------------------
# Solid pieces stand where the maker's drawing shows them (mean of this mixer's drawing and the same case drawn for the RMX-80).
# What can be moved (caps, levers, switch knobs, pointers) stands as on the maker's photos.
X = {n: t(x, "column of the channel's knobs, three rows, mean") for n, x in ((1, 72.13), (2, 116.38), (3, 160.63), (4, 204.88))}
CH = [44.247 * (n - 1) for n in (1, 2, 3, 4)]
ON_PHOTO = "stands as on the maker's photos"
P.place("case_shell", "body", X0 + CASE_W / 2, Y0 + CASE_D / 2, 0)
P.place("top_cover", "cover", W / 2, D / 2, H - PLATE)
for x, a in ((60.4, "left"), (261.6, "right")):
    for y, b in ((54.7, "rear"), (318.9, "front")):
        P.place(
            "foot",
            f"foot_{a}_{b}",
            f(x, "front view", 0.15),
            est(
                y,
                "no picture shows the underside: row as on the RMX-44 BT and RMX-95, sister mixers with the same feet at the same distance from the ends",
                4,
            ),
            0,
            parent="body",
        )
for n, x in ((1, 241.45), (2, 283.7)):
    P.place(
        "screw_bottom",
        f"bottom.screw_{n}",
        f(x, "drawn below the case in front and rear view", 0.15),
        est(186.0, "not visible in any picture", 180),
        FOOT,
        face="bottom",
        parent="body",
    )
TOP_SCREWS = [
    (10.26, 9.1),
    (310.9, 9.1),
    (160.62, 69.4),
    (10.27, 198.12),
    (160.6, 202.6),
    (310.92, 198.12),
    (90.2, 298.68),
    (231.0, 298.67),
    (138.45, 324.3),
    (10.26, 363.53),
    (310.91, 363.53),
]
for n, (x, y) in enumerate(TOP_SCREWS, 1):
    P.place("screw_top", f"screw_top_{n}", t(x, "head"), t(y, "head"), H, face="top", parent="cover")
P.place(
    "screw_top",
    "screw_aux",
    t(28.0, "small ring round the screw"),
    t(33.9, "small ring round the screw"),
    H,
    face="top",
    parent="cover",
)
P.place(
    "crossfader_plate",
    "crossfader.plate",
    t(138.575, "middle of plate and cut-out"),
    t(349.0, "middle of plate and cut-out"),
    H - 2.0,
    parent="cover",
)
for n, x in ((1, 85.6), (2, 191.2)):
    P.place("screw_xf", f"crossfader.screw_{n}", t(x, "head"), t(348.85, "head"), H, face="top", parent="crossfader.plate")

DOTS = lambda **k: dict(dict(dots=11, r_mm=10.25, dot_mm=1.35, first_deg=-150, last_deg=150), **k)
TURN = json.load(
    open(f"{HERE}/pointers.json")
)  # where the pointers stand on the maker's photo from above, degrees clockwise from the rear
POINT = dict(note="pointer as on the maker's photo from above (within 3 degrees)")
LEAN = {1: 0, 2: 0, 3: 0, 4: 0}  # TP and BA show all four levers upright; AB1 shows the lever of channel 2 leaning
FADER_Y = {1: 290.9, 2: 278.8, 3: 266.7, 4: 255.0}
ASSIGN_X = {1: 70.6, 2: 114.3, 3: 162.95, 4: 207.15}
METER_X = {1: 50.05, 2: 94.33, 3: 138.59, 4: 182.76}
leds = lambda x: dict(
    count=12,
    pitch=6.02,
    y0=49.75,
    w=2.0,
    d=5.0,
    columns=[x],
    colors=METER,
    shape="rect",
    note="from the rear: 2 red, 2 amber, 8 yellow-green; all but the two red ones are lit on the maker's photo",
)
for n in (1, 2, 3, 4):
    s, C, x = f"channel_{n}", f"channel {n}", X[n]
    a, b = "CD", "LINE" if n in (1, 4) else "PHONO"
    usb = ("USB 1/2", "USB 3/4", "USB 5/6", "USB 7/8")[n - 1]
    lx, ly = t(72.15 + CH[n - 1], "middle of the slot"), t(21.4, "middle of the slot")
    P.place("lever_well", f"{s}.input_well", lx, ly, H - 5.0, parent="cover")
    P.place(
        "lever",
        f"{s}.input_lever",
        lx,
        ly,
        H - 3.0,
        axis=(0, 0, 1),
        parent="cover",
        note="upright = USB, as on the maker's photos from above and behind; the other two places lean 29 degrees to the left (CD) and to the right (LINE or PHONO), turned about a point 10 mm below the panel",
    )
    P.control_of(
        [f"{s}.input_well", f"{s}.input_lever"],
        f"{s}.input",
        (lx, ly),
        s,
        f"Input select, {C}",
        "switch",
        src="TOP",
        w=20.8,
        d=7.0,
        h=11.0,
        style="toggle",
        position=1,
        positions=[a, usb, b],
        label=a,
        sublabel=b,
        group_label=usb,
        manual_ref="1",
    )
    P.put(
        "knob_grey",
        f"{s}.gain",
        (x, t(55.05, "knob")),
        s,
        f"Gain, {C}",
        label="GAIN",
        scale=DOTS(),
        rot_deg=TURN[f"gain{n}"],
        manual_ref="2",
        **POINT,
    )
    for k, y in (("high", 86.21), ("mid", 117.37), ("low", 148.55)):
        P.put(
            "knob_white",
            f"{s}.{k}",
            (x, t(y, "knob")),
            s,
            f"{k.capitalize()}, {C}",
            label=k.upper(),
            group_label="EQ",
            scale=DOTS(),
            rot_deg=TURN[f"{k}{n}"],
            manual_ref="3",
            **POINT,
        )
    P.put(
        "knob_filter",
        f"{s}.filter",
        (x, t(186.1, "knob")),
        s,
        f"Sound filter, {C}",
        label="SOUND FILTER",
        scale=dict(arc=True, arc_r_mm=11.2, color=BLUE),
        rot_deg=TURN[f"filter{n}"],
        manual_ref="5",
        **POINT,
    )
    P.put(
        "led_filter",
        f"{s}.filter_lamp",
        (t(64.12 + CH[n - 1], "lens"), t(172.5, "lens")),
        s,
        f"Sound filter lamp, {C}",
        manual_ref="5",
    )
    P.put("key_cue", f"{s}.cue", (x + 0.03, t(216.78, "key")), s, f"Headphones cue, {C}", cap_text="CUE", manual_ref="6")
    mx = t(METER_X[n], "window")
    P.put(
        "meter_lens",
        f"{s}.meter",
        (mx, t(82.42, "window")),
        s,
        f"Level, {C}",
        label="PEAK",
        leds=leds(METER_X[n]),
        manual_ref="4",
    )
    sx = t(72.38 + CH[n - 1], "slot")
    P.put(
        "fader_cap",
        f"{s}.fader",
        (sx, p(FADER_Y[n], "white line of the cap, view from above, corrected for its height", 0.4)),
        s,
        f"Channel fader {n}",
        slot=dict(x=sx, y0=t(237.6, "slot"), y1=t(306.3, "slot"), w=t(3.24, "slot across", 0.1)),
        scale=dict(
            x0=57.82 + CH[n - 1],
            x1=86.33 + CH[n - 1],
            y0=242.05,
            y1=302.37,
            ticks=11,
            major_every=10,
            line_mm=0.66,
            major_line_mm=1.28,
        ),
        note=ON_PHOTO,
        manual_ref="7",
    )
P.put(
    "knob_grey",
    "mic.level_1",
    (t(27.82, "knob"), t(97.82, "knob")),
    "mic",
    "Level, microphone 1 or AUX",
    label="MIC 1 / AUX",
    group_label="VOL",
    scale=DOTS(),
    rot_deg=TURN["mic1"],
    manual_ref="15",
    **POINT,
)
P.put(
    "knob_grey",
    "mic.level_2",
    (t(27.8, "knob"), t(124.45, "knob")),
    "mic",
    "Level, microphone 2",
    label="MIC 2",
    group_label="VOL",
    scale=DOTS(),
    rot_deg=TURN["mic2"],
    manual_ref="17",
    **POINT,
)
P.put(
    "led_peak",
    "mic.peak_1",
    (t(14.02, "lens"), t(86.8, "lens")),
    "mic",
    "Peak lamp, microphone 1 or AUX",
    label="PEAK",
    manual_ref="16",
)
P.put(
    "led_peak",
    "mic.peak_2",
    (t(13.99, "lens"), t(113.4, "lens")),
    "mic",
    "Peak lamp, microphone 2",
    label="PEAK",
    manual_ref="18",
)
P.put(
    "knob_white",
    "mic.high",
    (t(27.79, "knob"), t(151.09, "knob")),
    "mic",
    "High, microphones",
    label="HIGH",
    group_label="EQ",
    scale=DOTS(),
    rot_deg=TURN["mic_high"],
    manual_ref="19",
    **POINT,
)
P.put(
    "knob_white",
    "mic.low",
    (t(27.78, "knob"), t(177.72, "knob")),
    "mic",
    "Low, microphones",
    label="LOW",
    group_label="EQ",
    scale=DOTS(),
    rot_deg=TURN["mic_low"],
    manual_ref="19",
    **POINT,
)
P.put(
    "key_cue",
    "mic.cue",
    (t(27.93, "key"), t(216.78, "key")),
    "mic",
    "Headphones cue, microphones",
    cap_text="CUE",
    manual_ref="6",
)
P.put(
    "knob_white",
    "headphones.cue_eq",
    (t(27.78, "knob"), t(259.61, "knob")),
    "headphones",
    "Headphones tone",
    label="CUE EQ",
    scale=DOTS(),
    rot_deg=TURN["cue_eq"],
    manual_ref="22",
    **POINT,
)
P.put(
    "knob_white",
    "headphones.cue_mix",
    (t(27.79, "knob"), t(290.75, "knob")),
    "headphones",
    "Headphones mix, cue to master",
    label="CUE MIX",
    scale=DOTS(),
    rot_deg=TURN["cue_mix"],
    manual_ref="23",
    **POINT,
)
P.put(
    "knob_grey",
    "headphones.cue_level",
    (t(27.81, "knob"), t(321.89, "knob")),
    "headphones",
    "Headphones level",
    label="CUE VOL",
    scale=DOTS(),
    rot_deg=TURN["cue_vol"],
    manual_ref="24",
    **POINT,
)
P.put(
    "jack_635", "headphones.jack", (t(27.95, "rings"), t(349.02, "rings")), "headphones", "Headphones 1, 6.35 mm", manual_ref="45"
)
P.put(
    "knob_big_grey",
    "master.level",
    (t(247.66, "knob"), t(21.2, "knob")),
    "master",
    "Master level",
    label="MASTER",
    scale=dict(arc=True, arc_r_mm=11.5),
    rot_deg=TURN["master"],
    manual_ref="25",
    **POINT,
)
for x, side in ((239.62, "left"), (255.7, "right")):
    P.put(
        "meter_lens",
        f"master.meter_{side}",
        (t(x, "window"), t(82.42, "window")),
        "master",
        f"Master level, {side}",
        label="PEAK",
        leds=leds(x),
        manual_ref="26",
    )
P.put(
    "knob_white",
    "master.balance",
    (t(247.6, "knob"), t(155.05, "knob")),
    "master",
    "Master balance",
    label="MST BAL",
    scale=DOTS(),
    rot_deg=TURN["bal"],
    manual_ref="28",
    **POINT,
)
P.put(
    "knob_grey",
    "master.booth",
    (t(247.61, "knob"), t(186.22, "knob")),
    "master",
    "Booth level",
    label="BOOTH",
    scale=DOTS(),
    rot_deg=TURN["booth"],
    manual_ref="29",
    **POINT,
)
P.put(
    "key_cue",
    "master.cue",
    (t(247.66, "key"), t(216.78, "key")),
    "master",
    "Headphones cue, master",
    cap_text="CUE",
    manual_ref="6",
)
for i, x, y, k, sec, name, pos, words, ref, over in [
    ("mic.source", 28.05, 79.8, 25.6, "mic", "Source, AUX or MIC", 0, ("AUX", "MIC"), "1.1", "SOURCE"),
    ("mic.on", 28.05, 198.4, 30.35, "mic", "Microphones off, on or talk-over", 2, ("OFF", "ON", "TLKOVR"), "20", None),
    ("headphones.split", 28.05, 235.6, 29.7, "headphones", "Headphones split", 1, ("ON", "OFF"), "21", "SPLIT"),
    ("master.booth_mode", 247.65, 134.55, 250.2, "master", "Booth mono or stereo", 1, ("MN", "ST"), "27", "BOOTH"),
    ("master.eq_curve", 247.8, 359.8, 249.9, "master", "Equaliser curve", 1, ("KILL", "CLSSC"), "14", "EQUALIZER PRESET"),
] + [
    (
        f"channel_{n}.assign",
        72.35 + CH[n - 1],
        324.7,
        ASSIGN_X[n],
        f"channel_{n}",
        f"Crossfader assign, channel {n}",
        (0, 0, 2, 2)[n - 1],
        ("A", "THRU", "B"),
        "8",
        "XFADER ASSIGN",
    )
    for n in (1, 2, 3, 4)
]:
    P.place("slide_frame", f"{i}_frame", t(x, "window"), t(y, "window"), H - 3.5, parent="cover")
    P.place("slide_knob", f"{i}_knob", p(k, "white mark of the knob", 0.3), t(y, "window"), H, parent="cover", note=ON_PHOTO)
    P.control_of(
        [f"{i}_frame", f"{i}_knob"],
        i,
        (t(x, "window"), t(y, "window")),
        sec,
        name,
        "switch",
        src="TOP",
        w=11.35,
        d=7.0,
        h=2.95,
        style="slide",
        position=pos,
        positions=list(words),
        knob_x=k,
        manual_ref=ref,
        **({"group_label": over} if over else {}),
    )
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (p(134.6, "white line of the cap, view from above, corrected for its height", 0.4), t(348.99, "slot")),
    "crossfader",
    "Crossfader",
    type="crossfader",
    slot=dict(y=349.0, x0=109.9, x1=167.2, w=3.02),
    note=ON_PHOTO + "; its slot is cut in the crossfader plate, not in the top plate",
    manual_ref="9",
)
P.put(
    "key_round_green",
    "start.channel",
    (t(276.32, "key"), t(154.92, "key")),
    "start",
    "Channel fader start",
    label="FADER START",
    manual_ref="13",
)
P.put(
    "key_round_blue",
    "start.crossfader",
    (t(295.93, "key"), t(154.92, "key")),
    "start",
    "Crossfader start",
    label="XF START",
    manual_ref="11",
)
P.put(
    "trimmer",
    "start.channel_curve",
    (t(276.33, "knob"), t(175.05, "knob")),
    "start",
    "Channel fader curve",
    rot_deg=5,
    manual_ref="12",
    **POINT,
)
P.put(
    "trimmer",
    "start.crossfader_curve",
    (t(295.94, "knob"), t(175.04, "knob")),
    "start",
    "Crossfader curve",
    rot_deg=212,
    manual_ref="10",
    **POINT,
)
P.put(
    "key_cue",
    "effects.cue",
    (t(286.13, "key"), t(196.18, "key")),
    "effects",
    "Headphones cue, effect",
    cap_text="CUE",
    manual_ref="6",
)
P.put(
    "encoder",
    "effects.select",
    (t(286.12, "knob"), t(223.35, "knob")),
    "effects",
    "Effect select, press to choose",
    label="CHOOSE FX",
    sublabel="PUSH2SELECT",
    scale=dict(dots=16, r_mm=11.2, dot_mm=0.97),
    manual_ref="30",
)
P.put(
    "knob_grey",
    "effects.channel",
    (t(286.12, "knob"), t(256.5, "knob")),
    "effects",
    "Effect channel select, 8 places",
    type="rotary_switch",
    label="FX ROUTING",
    scale=dict(ticks_deg=[-120, -90, -60, -30, 0, 30, 60, 90]),
    rot_deg=TURN["fx_routing"],
    manual_ref="31",
    **POINT,
)
P.put(
    "encoder",
    "effects.time",
    (t(286.12, "knob"), t(289.7, "knob")),
    "effects",
    "Time or length, press to tap the tempo",
    label="TIME",
    sublabel="BPM TAP",
    scale=dict(dots=16, r_mm=11.2, dot_mm=0.97),
    manual_ref="32",
)
P.put(
    "key_round_green",
    "effects.beat_up",
    (t(247.66, "key"), t(255.49, "key")),
    "effects",
    "Beats, one step up",
    cap_icon="arrow_up",
    group_label="BEATS",
    manual_ref="33",
)
P.put(
    "key_round_green",
    "effects.beat_down",
    (t(247.66, "key"), t(287.67, "key")),
    "effects",
    "Beats, one step down",
    cap_icon="arrow_down",
    group_label="BEATS",
    sublabel="BPM ADJUST",
    manual_ref="33",
)
P.put(
    "knob_big_grey",
    "effects.level_depth",
    (t(286.12, "knob"), t(322.88, "knob")),
    "effects",
    "Effect level or depth",
    label="LEVEL / DEPTH",
    scale=dict(arc=True, arc_r_mm=11.6),
    rot_deg=TURN["level"],
    manual_ref="35",
    **POINT,
)
P.place("fx_dish", "effects.on_ring", t(286.12, "ring"), t(349.02, "ring"), H, parent="cover")
P.put(
    "key_fx_on", "effects.on", (t(286.12, "key"), t(349.02, "key")), "effects", "Effect on or off", cap_text="ON", manual_ref="36"
)
P.place(
    "display_window",
    "display.window",
    t(285.9, "window, x 262.2 to 309.6"),
    t(77.1, "window, y 12.5 to 141.7"),
    H,
    parent="cover",
)
P.put(
    "lcd_text",
    "display.text",
    (p(286.14, "dark field"), p(26.6, "dark field")),
    "display",
    "Effect name, 2 lines of 8 characters",
    label="EFFECTS / PARAM",
    screen=dict(x=286.14, y=26.6, w=34.78, d=16.6),
    accent="#eef0ef",
    inside="display.window",
    z_base=H + 0.05,
    manual_ref="38",
)
P.put(
    "lcd_fx",
    "display.screen",
    (p(286.04, "glass"), p(93.52, "glass")),
    "display",
    "Effect display",
    screen=dict(x=286.04, y=93.52, w=26.1, d=74.9),
    accent="#d46e5a",
    inside="display.window",
    z_base=H + 0.05,
    manual_ref="37 to 42",
)
# ---- sockets on the top: their black feet lie in openings of the plate, 5.3 mm of the barrels show
P.put(
    "rca_top_white",
    "mic.aux_left",
    (t(20.9, "rings"), t(26.75, "rings")),
    "mic",
    "AUX in, left",
    label="AUX",
    h=5.3,
    z_base=H - 1.0,
    manual_ref="43",
)
P.put(
    "rca_top_blue",
    "mic.aux_right",
    (t(34.97, "rings"), t(26.75, "rings")),
    "mic",
    "AUX in, right",
    label="AUX",
    h=5.3,
    z_base=H - 1.0,
    manual_ref="43",
)
P.put(
    "combo_mic",
    "mic.input_1",
    (t(28.0, "rings"), t(55.65, "rings")),
    "mic",
    "Microphone 1, XLR or 6.35 mm",
    label="MIC 1",
    manual_ref="44",
)
# ---- front wall
Z = lambda z, how="rings", tol=0.2: f(z, how, tol)
P.put(
    "jack_35_front",
    "front.phones_2",
    (f(28.4, "rings; the photo has 28.0", 0.4), Z(37.75)),
    "front",
    "Headphones 2, 3.5 mm",
    face="front",
    label="HEADPHONES 2",
    face_y=FY,
    manual_ref="46",
)
P.put(
    "jack_635_nut",
    "front.mic_2",
    (f(286.65, "rings; the photo has 286.9", 0.3), Z(37.75)),
    "front",
    "Microphone 2, 6.35 mm",
    face="front",
    label="MIC 2",
    face_y=FY,
    rot_deg=5,
    manual_ref="47",
)
for n, x in enumerate(DISH_FRONT, 1):
    P.place(
        "dish_screw",
        f"front.dish_screw_{n}",
        x,
        FY - 1.0,
        Z(77.0, "middle of the dish", 0.15),
        face="front",
        parent="body",
        note="its head stands on the floor of the dish",
    )
for n, x in enumerate(NOTCH_FRONT, 1):
    P.place(
        "notch_tab",
        f"front.notch_tab_{n}",
        x,
        FY,
        photo(86.5, "FR+DSPP", "tab, z 86.0 to 86.95", 0.2),
        face="front",
        parent="body",
    )
# ---- rear wall: x = 322 - u
R_ = lambda u, z, how="rings", tol=0.2: (U(u, how, tol), r(z, how, tol))
PAIR = {4: (106.69, 120.77), 3: (149.94, 164.02), 2: (193.19, 207.27), 1: (236.44, 250.53)}
ROWS = (("L", "white", "left", 61.93), ("R", "red", "right", 47.79))
for n in (1, 2, 3, 4):
    a = "PHONO" if n in (2, 3) else "LINE"
    for u, word in zip(PAIR[n], (a, "CD")):
        for side, col, w, z in ROWS:
            P.put(
                f"rca_rear_{col}",
                f"rear.ch{n}_{word.lower()}_{w}",
                R_(u, z),
                "rear",
                f"Channel {n}, {word} in, {w}",
                face="rear",
                label=word if side == "L" else side,
                group_label=f"CH-{n}",
                face_y=RY,
                manual_ref="53",
            )
    P.put(
        "jack_control",
        f"rear.ch{n}_control",
        R_(CONTROL_U[n], CONTROL_Z),
        "rear",
        f"Channel {n}, fader start",
        face="rear",
        label="CONTROL",
        face_y=RY,
        manual_ref="55",
    )
    P.place(
        "screw_wall",
        f"rear.screw_ch{n}",
        *[(q[0], RY, q[1]) for q in [R_({4: 113.75, 3: 156.9, 2: 200.2, 1: 243.45}[n], 54.8, "head", 0.3)]][0],
        face="rear",
        parent="body",
    )
P.put(
    "gnd_post",
    "rear.ch3_ground",
    R_(178.61, 61.93),
    "rear",
    "Channel 3, ground",
    face="rear",
    label="GND",
    face_y=RY,
    manual_ref="54",
    note="slot upright in the photo",
)
P.put(
    "gnd_post",
    "rear.ch2_ground",
    R_(221.86, 61.93),
    "rear",
    "Channel 2, ground",
    face="rear",
    label="GND",
    face_y=RY,
    rot_deg=-47.4,
    manual_ref="54",
    note="slot runs down to the right at 43 degrees in the photo",
)
for u, word, ref in ((74.0, "MASTER", "49"), (88.08, "REC", "52")):
    for side, col, w, z in ROWS:
        P.put(
            f"rca_rear_{col}",
            f"rear.{word.lower()}_{w}",
            R_(u, z),
            "rear",
            f"{word} out, {w}",
            face="rear",
            label=word if side == "L" else side,
            face_y=RY,
            manual_ref=ref,
        )
WALL_SCREWS = dict(
    master=(81.05, 54.9),
    hub=(119.6, 17.2),
    xlr_right_upper=(156.6, 32.45),
    xlr_right_lower=(131.4, 13.5),
    xlr_left_upper=(190.75, 32.4),
    xlr_left_lower=(165.45, 13.3),
    board=(280.15, 46.15),
    corner=(299.25, 17.3),
    mains_1=(12.3, 28.4),
    mains_2=(52.55, 28.4),
)
for k, (u, z) in WALL_SCREWS.items():
    x, z = R_(u, z, "head; mean of drawing and photo", 0.35)
    P.place("screw_wall", f"rear.screw_{k}", x, RY, z, face="rear", parent="body")
for n, u in enumerate(DISH_REAR, 1):
    P.place(
        "dish_screw",
        f"rear.dish_screw_{n}",
        322.0 - u,
        RY + 1.0,
        r(76.73, "middle of the dish", 0.1),
        face="rear",
        parent="body",
        note="its head stands on the floor of the dish",
    )
for n, u in enumerate(NOTCH_REAR, 1):
    P.place(
        "notch_tab",
        f"rear.notch_tab_{n}",
        322.0 - u,
        RY,
        photo(86.5, "BA", "tab, z 86.0 to 86.95", 0.2),
        face="rear",
        parent="body",
    )
for w, k in (("right", "R"), ("left", "L")):
    P.put(
        "xlr_male",
        f"rear.master_xlr_{w}",
        R_(XLR_U[w], XLR_Z),
        "rear",
        f"Master out balanced, {w}",
        face="rear",
        label=k,
        group_label="MASTER OUTPUT (BALANCED)",
        face_y=RY,
        manual_ref="50",
    )
    P.put(
        "jack_635_nut",
        f"rear.booth_{w}",
        R_(BOOTH_U[w], BOOTH_Z, "washer", 0.3),
        "rear",
        f"Booth out, {w}",
        face="rear",
        label=k,
        group_label="BOOTH",
        face_y=RY,
        rot_deg=-6 if k == "R" else 27,
        manual_ref="51",
        note="angle of the nut as in the photo",
    )
P.put(
    "power_switch",
    "rear.power",
    R_(*ROCKER, "frame", 0.25),
    "rear",
    "Power",
    face="rear",
    label="POWER",
    face_y=RY,
    positions=["OFF", "ON"],
    manual_ref="58",
)
P.put("iec_inlet", "rear.mains", R_(*IEC, "outer body", 0.25), "rear", "Mains inlet", face="rear", face_y=RY, manual_ref="48")
P.put(
    "usb_b",
    "rear.usb",
    R_(*USB_B, "shell; mean of drawing and photo", 0.4),
    "rear",
    "USB to the computer",
    face="rear",
    label="USB",
    face_y=RY,
    manual_ref="56a",
)
for k, (u, z) in USB_A.items():
    P.put(
        "usb_a",
        f"rear.usb_{k}",
        (322.0 - photo(u, "BA", "shell", 0.3), photo(z, "BA", "shell; the drawing shows the three hub sockets 0.9 lower", 0.3)),
        "rear",
        f"USB hub, socket {k[-1]}",
        face="rear",
        group_label="ACTIVE HUB",
        face_y=RY,
        manual_ref="56b",
    )
P.put(
    "lock_slot",
    "rear.lock",
    (322.0 - photo(SLOT[0], "BA", "slot", 0.3), photo(SLOT[1], "BA", "slot; the drawing shows it 2.6 higher", 0.3)),
    "rear",
    "Security slot",
    face="rear",
    face_y=RY,
    manual_ref="57",
)
x, z = R_(11.0, 45.35, "head and teeth", 0.3)
P.place("screw_earth", "rear.screw_earth", x, RY, z, face="rear", parent="body")
x, z = R_(67.45, 27.4, "head; mean of drawing and photo", 0.35)
P.place("screw_usb", "rear.screw_usb", x, RY, z, face="rear", parent="body")
# ---- both ends: the right end is the mirror of the left
for side, wx, s in (("left", X0, 1), ("right", X1, -1)):
    for n, y in enumerate(DISH_SIDE, 1):
        P.place(
            "dish_screw",
            f"{side}.dish_screw_{n}",
            wx + s * 1.0,
            y,
            photo(76.75, "PP+AB1", "middle of the dish", 0.4),
            face=side,
            parent="body",
            note="its head stands on the floor of the dish",
        )
    for n, y in ((1, 8.4), (2, 362.9)):
        P.place(
            "screw_side",
            f"{side}.screw_{n}",
            wx,
            photo(y, "PP+AB1+DSPP", "head", 1.0),
            photo(65.0, "PP+AB1+DSPP", "head", 0.8),
            face=side,
            parent="body",
        )
