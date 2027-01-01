# ---- 4. places -------------------------------------------------------------------------------------------------------------
# every place on the top is the middle of its outline in the maker's vector drawing (TOP_D); the straight photo TP agrees to 0.2 mm
WALL_F, WALL_R = Y1, Y0
P.place("case_shell", "body", X0 + CASE_W / 2, Y0 + CASE_D / 2, FOOT)
P.place(
    "rear_panel",
    "rear_panel",
    r(126.99, "middle of the case", 0.1),
    Y0 + 1.0,
    r(46.75, "middle between its upper and lower edge", 0.3),
    face="rear",
    parent="body",
)
P.place("top_cover", "cover", W / 2, D / 2, H - PLATE, parent="body")
for side, x, turn in (("left", NOTCH_X, None), ("right", 254.0 - NOTCH_X, 180)):
    for row, y in (("rear", 51.46), ("front", 301.46)):
        P.place(
            "rack_notch",
            f"cover.notch_{side}_{row}",
            t(x, "middle of the notch piece", 0.15),
            t(y, "middle of the notch", 0.1),
            H - PLATE,
            rot=turn,
            parent="cover",
        )
for n, x in ((1, 52.0), (2, 202.0)):
    P.place(
        "plate_tab",
        f"cover.tab_front_{n}",
        f(x, "tab in the notch", 0.3),
        WALL_F - 2.05,
        H - PLATE - 2.0,
        face="front",
        parent="cover",
    )
P.place(
    "plate_tab",
    "cover.tab_rear",
    r(52.0, "tab in the notch, over the screw", 0.5),
    WALL_R + 2.05,
    H - PLATE - 2.0,
    face="rear",
    parent="cover",
)
for side_, x in (("left", 56.99), ("right", 197.0)):
    for row, y in (("rear", 56.1), ("front", 296.5)):
        P.place(
            "foot",
            f"foot_{side_}_{row}",
            f(x, "middle of the foot"),
            photo(
                y,
                "S33_R",
                "both side photos of the sister mixer with the same case: 47.0 in from the rear wall and from the front wall",
                1.5,
            ),
            0,
            parent="body",
        )
for side, x in (("left", X0), ("right", X1)):
    for n, y in ((1, 51.9), (2, 181.7), (3, 301.3)):
        P.place(
            "screw_dish",
            f"side_{side}.dish_screw_{n}",
            x,
            photo(y, "S33_R", "both side photos of the sister mixer agree to 0.5", 1.0),
            photo(74.2, "S33_R", "middle of the dish above the desk", 0.8),
            face=side,
            parent="body",
        )
    P.place(
        "screw_wall",
        f"side_{side}.small_screw",
        round(float(x) + (1.32 if side == "left" else -1.32), 2),
        photo(14.7, "S33_R", "small screw near the rear edge, both sides of the sister mixer", 1.0),
        f(
            42.6,
            "middle of its head, which stands only 0.68 out of the side in the front and rear view: it is let into a shallow dish, the wall bends inward there on BA; its foot is given 1.32 inside the wall",
        ),
        face=side,
        parent="body",
    )

# screws of the plate
for n, (x, y) in enumerate(
    (
        (26.99, 16.49),
        (127.0, 16.49),
        (226.98, 16.49),
        (26.99, 166.51),
        (226.98, 166.51),
        (127.0, 191.48),
        (127.0, 294.64),
        (26.99, 336.49),
        (226.98, 336.49),
    ),
    1,
):
    P.place("screw_top", f"cover.screw_{n}", t(x, "head"), t(y, "head"), H, face="top", parent="cover")
P.place("crossfader_plate", "crossfader.plate", t(127.0, "outline"), t(326.055, "outline"), H - 0.1 - 1.5, parent="cover")
for n, x in ((1, 74.51), (2, 179.51)):
    P.place("screw_top", f"crossfader.screw_{n}", t(x, "head"), t(326.04, "head"), H - 0.1, face="top", parent="crossfader.plate")

TEN = [-150, -120, -90, -60, -30, 30, 60, 90, 120, 150]
DOTS = lambda: dict(dots=11, r_mm=10.02, dot_mm=0.80, first_deg=-150, last_deg=150, note="the middle one is a small triangle")
ARC = lambda color: dict(arc=True, arc_r_mm=11.3, first_deg=-150, last_deg=150, color=color)
at = lambda x, y: (t(x, "middle of its hole and scale"), t(y, "middle of its hole and scale"))
MIDDLE = "stands in the middle (pointer to the rear) on the maker's photos"

# input levers: three places each; upright on all maker's photos
LEVER_Y = t(38.69, "middle of the slot")


def lever(where, sec, x, name, words, ref):
    x = t(x, "middle of the slot")
    P.place("lever_well", f"{where}_well", x, LEVER_Y, H - 6.0, parent="cover")
    P.place(
        "lever",
        f"{where}_lever",
        x,
        LEVER_Y,
        H - 9.3,
        parent="cover",
        note="the base is the turning point under the plate; stands upright as on the maker's photos, the two other places lean about 31 degrees to the left and to the right",
    )
    P.control_of(
        [f"{where}_well", f"{where}_lever"],
        where,
        (x, LEVER_Y),
        sec,
        name,
        "switch",
        src="TOP_D",
        tol=0.15,
        w=20.2,
        d=7.0,
        h=LEVER_UP,
        style="toggle",
        position=1,
        positions=words,
        label=words[1],
        sublabel=words[2],
        manual_ref=ref,
    )


lever("mic.input", "mic", 44.99, "Input select, AUX / MIC section", ["AUX", "MIC", "TLK OVR"], "1.1")
lever("channel_1.input", "channel_1", 85.0, "Input select, channel 1", ["PHONO", "LINE", "USB 1/2"], "1")
lever("channel_2.input", "channel_2", 169.0, "Input select, channel 2", ["PHONO", "LINE", "USB 3/4"], "1")

# microphone, headphones
P.put(
    "led_peak",
    "mic.peak",
    (t(34.99, "lens"), t(52.20, "lens")),
    "mic",
    "Level lamp of the AUX / MIC section: signal and peak",
    label="SG/PK",
    manual_ref="14",
)
P.put(
    "knob_small",
    "mic.level",
    at(45.0, 64.19),
    "mic",
    "Level, AUX or microphone",
    label="AUX/MIC",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="13",
)
P.put(
    "knob_small",
    "mic.high",
    at(45.0, 93.19),
    "mic",
    "High, AUX / MIC section",
    label="HIGH",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="15",
)
P.put(
    "knob_small",
    "mic.low",
    at(45.0, 122.20),
    "mic",
    "Low, AUX / MIC section",
    label="LOW",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="15",
)
P.put(
    "knob_small",
    "headphones.cue_mix",
    at(45.0, 171.0),
    "headphones",
    "Headphones mix, cue to master",
    label="CUE MIX",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="16",
)
P.put(
    "knob_small",
    "headphones.cue_vol",
    at(45.0, 200.48),
    "headphones",
    "Headphones level",
    label="CUE VOL",
    scale=DOTS(),
    rot_deg=photo(83, "TP", "pointer, clockwise from the rear", 4),
    note="on the straight photo TP the pointer stands at about 83 degrees, on the others in the middle",
    manual_ref="17",
)

# the two channels
for n, gx, fy in ((1, 85.0, 261.6), (2, 169.0, 261.6)):
    s, C = f"channel_{n}", f"channel {n}"
    for k, ky, word, ref in (
        ("gain", 64.19, "GAIN", "2"),
        ("high", 93.19, "HIGH", "3"),
        ("mid", 122.20, "MID", "3"),
        ("low", 151.21, "LOW", "3"),
    ):
        P.put(
            "knob_small",
            f"{s}.{k}",
            at(gx, ky),
            s,
            f"{k.capitalize()}, {C}",
            label=word,
            scale=DOTS(),
            note=MIDDLE,
            manual_ref=ref,
        )
    P.put("led_fx", f"{s}.fx_lamp", (t(gx - 11.51, "lens"), t(176.50, "lens")), s, f"Effect lamp, {C}", manual_ref="5.1")
    P.put(
        "knob_gold",
        f"{s}.fx",
        at(gx, 191.50),
        s,
        f"DYNAMIC FX, {C}",
        label="DYNAMIC FX",
        scale=ARC("#8f867d"),
        note=MIDDLE,
        manual_ref="5.1",
    )
    P.put("key_cue", f"{s}.cue", (t(gx, "key"), t(214.78, "key")), s, f"Headphones cue, {C}", cap_text="CUE", manual_ref="6")
    P.put(
        "fader_cap",
        f"{s}.fader",
        (t(gx, "slot"), t(fy + 0.18, "black line of the cap")),
        s,
        f"Channel fader {n}",
        label=("ONE", "TWO")[n - 1],
        slot=dict(x=gx, y0=236.29, y1=287.30, w=3.0),
        scale=dict(x0=gx - 13.82, x1=gx + 13.82, y0=239.79, y1=283.80, ticks=5, major_every=2, line_mm=0.38, major_line_mm=0.38),
        manual_ref="7",
        note="stands in the middle as in the drawing and near it on TP; on PP, AB1 and AB2 both stand near the rear end",
    )

# effect keys between the two gold knobs
for k, x, y, words in (
    ("phase_flange", 114.76, 182.0, "PHASE / FLANGE"),
    ("white_noise", 139.25, 182.0, "WHITE NOISE"),
    ("filter", 114.76, 200.99, "LPF/HPF FILTER"),
    ("gate_crush", 139.25, 200.99, "GATE / CRUSH"),
):
    P.put(
        "key_fx",
        f"effects.{k}",
        (t(x, "key"), t(y, "key")),
        "effects",
        f"Effect choice, {words}",
        cap_text=words,
        lit=True,
        note="lit green on the maker's photos",
        manual_ref="5",
    )

# master, meters
P.put(
    "knob_master",
    "master.level",
    at(127.01, 38.69),
    "master",
    "Master level",
    label="MASTER",
    scale=ARC(PRINT),
    note=MIDDLE,
    manual_ref="18",
)
P.put(
    "knob_small",
    "master.booth",
    at(127.0, 160.71),
    "master",
    "Booth level",
    label="BOOTH",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="20",
)
for k, x, name, word, sec, ref in (
    ("channel_1.meter", 115.50, "Level, channel 1", "CH1", "channel_1", "4"),
    ("master.meter", 127.0, "Level, master", "MST", "master", "19"),
    ("channel_2.meter", 138.50, "Level, channel 2", "CH2", "channel_2", "4"),
):
    P.put(
        "meter_lens",
        k,
        (t(x, "window"), t(104.70, "window")),
        sec,
        name,
        label=word,
        leds=dict(count=12, pitch=6.0, y0=71.70, w=2.0, d=5.0, columns=[x], colors=METER, shape="rect"),
        manual_ref=ref,
    )

# slide switches and trimmers
for k, x, y, sec, name, words, label, ref in (
    ("headphones.eq_preset", 45.0, 144.85, "headphones", "Equaliser curve", ["KILL", "CLASSIC"], "EQUALIZER PRESET", "12"),
    ("crossfader.reverse", 127.0, 216.785, "crossfader", "Crossfader reverse", ["OFF", "ON"], "XF REVERSE", "8"),
):
    x_, y_ = t(x, "window"), t(y, "window")
    P.place("slide_frame", f"{k}_frame", x_, y_, H - 3.5, parent="cover")
    P.place(
        "slide_knob",
        f"{k}_knob",
        x_ + 2.0,
        y_,
        H,
        parent="cover",
        note="stands at the right (" + words[1] + ") as in the drawing and on TP; the other place lies 4.0 to the left",
    )
    P.control_of(
        [f"{k}_frame", f"{k}_knob"],
        k,
        (x_, y_),
        sec,
        name,
        "switch",
        src="TOP_D",
        w=11.3,
        d=7.0,
        h=SLIDE_H,
        style="slide",
        position=1,
        positions=words,
        knob_x=round(x + 2.0, 2),
        label=label,
        manual_ref=ref,
    )
for k, x, name, sec, word, ref in (
    ("faders.curve", 31.89, "Curve of the channel faders", "faders", "CH", "10"),
    ("crossfader.curve", 58.09, "Curve of the crossfader", "crossfader", "XF", "11"),
):
    P.put(
        "trimmer",
        k,
        (t(x, "knob"), t(226.78, "knob")),
        sec,
        name,
        label=word,
        rot_deg=photo(225, "TP", "white dot, seen from the middle of the trimmer", 10),
        manual_ref=ref,
    )

# crossfader
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (t(127.0, "black line of the cap"), t(326.04, "middle of the slot")),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=326.04, x0=98.0, x1=156.0, w=4.0),
    scale=dict(ticks_x=[106.25, 116.62, 127.0, 137.38, 147.75], line_mm=0.39),
    note="stands in the middle in the drawing and on TP; the narrow side of the cap faces the player, its black line runs from the rear to the front",
    manual_ref="9",
)

# ---- front wall: x as on the top, z above the desk
P.put(
    "jack_635",
    "front.phones_1",
    (f(48.0, "washer"), f(40.62, "washer")),
    "front",
    "Headphones 1, 6.35 mm",
    face="front",
    label="HEADPHONES",
    face_y=WALL_F,
    manual_ref="21",
)
P.put(
    "jack_35",
    "front.phones_2",
    (f(65.60, "ring"), f(40.61, "ring")),
    "front",
    "Headphones 2, 3.5 mm",
    face="front",
    face_y=WALL_F,
    manual_ref="21",
)
P.put(
    "combo_mic",
    "front.mic",
    (f(188.0, "body"), f(40.61, "body")),
    "front",
    "Microphone, XLR or 6.35 mm",
    face="front",
    label="MIC",
    face_y=WALL_F,
    manual_ref="22",
)
P.put(
    "jack_35",
    "front.aux",
    (f(217.98, "ring"), f(40.61, "ring")),
    "front",
    "AUX in, 3.5 mm",
    face="front",
    label="AUX",
    face_y=WALL_F,
    manual_ref="23",
)
for n, x, z in ((1, 178.01, 52.13), (2, 198.0, 29.11)):
    P.place("screw_wall", f"front.mic_screw_{n}", f(x, "head"), WALL_F, f(z, "head"), face="front", parent="body")
for n, x in ((1, 51.99), (2, 201.99)):
    P.place("screw_wall", f"front.screw_{n}", f(x, "head"), WALL_F, f(74.11, "head"), face="front", parent="body")


# ---- rear wall: x as on the top (seen from behind it runs from right to left), z above the desk
def wall(part, id, x, z, name, **kw):
    return P.put(
        part, id, (r(x, "middle of its rings"), r(z, "middle of its rings")), "rear", name, face="rear", face_y=WALL_R, **kw
    )


ROWS = (("left", "white", "L"), ("right", "red", "R"))
for n, line, phono, ctl in ((1, 71.0, 56.99, 42.49), (2, 128.50, 114.50, 100.0)):
    for (word, colour, letter), z in zip(ROWS, (59.11, 45.11)):
        wall(
            f"rca_{colour}",
            f"rear.ch{n}_line_{word}",
            line,
            z,
            f"Channel {n}, LINE in, {word}",
            label="LINE" if letter == "L" else letter,
            group_label=f"CHANNEL {n}",
            manual_ref="25",
        )
        wall(
            f"rca_{colour}",
            f"rear.ch{n}_phono_{word}",
            phono,
            z,
            f"Channel {n}, PHONO in, {word}",
            label="PHONO" if letter == "L" else letter,
            group_label=f"CHANNEL {n}",
            manual_ref="25",
        )
    wall(
        "jack_black",
        f"rear.ch{n}_control",
        ctl,
        45.11,
        f"Channel {n}, fader start, 3.5 mm",
        label="CONTROL",
        group_label=f"CHANNEL {n}",
        manual_ref="27",
    )
    wall(
        "gnd_post",
        f"rear.ch{n}_ground",
        ctl,
        59.11,
        f"Channel {n}, ground",
        label="GND",
        group_label=f"CHANNEL {n}",
        manual_ref="26",
    )
for (word, colour, letter), z in zip(ROWS, (59.11, 45.11)):
    wall(
        f"rca_{colour}",
        f"rear.master_2_{word}",
        201.99,
        z,
        f"Master 2 out (unbalanced), {word}",
        label=letter,
        group_label="MASTER 2",
        manual_ref="33",
    )
for (word, colour, letter), x in zip(ROWS, (116.90, 130.90)):
    wall(
        f"rca_{colour}", f"rear.booth_{word}", x, 23.13, f"Booth out, {word}", label=letter, group_label="BOOTH", manual_ref="31"
    )
for word, letter, x in (("right", "R", 180.61), ("left", "L", 153.41)):
    wall(
        "xlr_male",
        f"rear.master_1_{word}",
        x,
        23.51,
        f"Master 1 out (balanced), {word}",
        label=letter,
        group_label="MASTER 1 (BAL)",
        manual_ref="32",
    )
P.put(
    "dc_inlet",
    "rear.dc_in",
    (r(213.33, "block"), r(24.30, "block")),
    "rear",
    "Power, 5 V DC, 3 A",
    face="rear",
    face_y=WALL_R,
    label="DC IN",
    manual_ref="24",
)
P.put(
    "usb_b",
    "rear.usb",
    (r(172.61, "shell"), r(44.11, "shell")),
    "rear",
    "USB, audio and MIDI",
    face="rear",
    face_y=WALL_R,
    label="USB INTERFACE",
    manual_ref="36",
)
P.put(
    "power_switch",
    "rear.power",
    (r(219.99, "frame"), r(52.21, "frame")),
    "rear",
    "Power on and off",
    face="rear",
    face_y=WALL_R,
    label="POWER",
    positions=["OFF", "ON"],
    position=0,
    manual_ref="34",
)
P.put(
    "lock_slot",
    "rear.lock",
    (r(36.68, "slot"), r(27.24, "slot")),
    "rear",
    "Security slot",
    face="rear",
    face_y=WALL_R,
    manual_ref="35",
)
for k, x, z, kx, name, word, pos, ref in (
    ("midi_all", 101.65, 21.63, 100.51, "All controls send MIDI, on or off", "ALL CONTROLS", ["OFF", "ON"], "30"),
    ("fader_start", 82.65, 21.63, 81.49, "Fader start on or off", "FADER START", ["OFF", "ON"], "29"),
    ("ch1_source", 85.49, 43.61, 84.35, "Channel 1, source of the USB signal: phono or line", "SOURCE", ["PH", "LN"], "28"),
    ("ch2_source", 143.26, 43.61, 142.10, "Channel 2, source of the USB signal: phono or line", "SOURCE", ["PH", "LN"], "28"),
):
    P.place("slide_rear_window", f"rear.{k}_window", r(x, "window"), WALL_R, r(z, "window"), face="rear", parent="body")
    P.put(
        "slide_rear_knob",
        f"rear.{k}",
        (r(kx, "ribbed knob at the right end of the window"), r(z, "ribbed knob")),
        "rear",
        name,
        face="rear",
        face_y=WALL_R,
        label=word,
        positions=pos,
        position=1,
        note="stands at " + pos[1] + " as in the drawing and on BA; the other place lies 2.3 to the left, seen from behind",
        manual_ref=ref,
    )
for n, x in ((1, 32.88), (2, 40.49)):
    P.place("dimple", f"rear.dimple_{n}", r(x, "circle"), WALL_R, r(19.98, "circle"), face="rear", parent="body")
CLAMP = (r(222.18, "its screw", 0.3), r(38.52, "its screw", 0.3))
P.place(
    "cable_clamp",
    "rear.cable_clamp",
    CLAMP[0] - 2.83,
    WALL_R,
    CLAMP[1] - 0.55,
    face="rear",
    parent="body",
    note="the place is the middle of the piece; seen from behind its screw sits 2.83 to the left of that middle and 0.55 above it",
)
P.place("screw_wall", "rear.clamp_screw", CLAMP[0], WALL_R - 1.2, CLAMP[1], face="rear", parent="rear.cable_clamp")
P.place("screw_small", "rear.usb_screw", r(172.60, "head"), WALL_R, r(53.11, "head"), face="rear", parent="body")
REAR_SCREWS = [
    (195.0, 52.11, "between the MASTER 2 sockets"),
    (223.78, 23.51, "left of the DC socket"),
    (200.88, 23.51, "right of the DC socket"),
    (170.71, 33.41, "XLR R"),
    (190.51, 13.60, "XLR R"),
    (143.51, 33.41, "XLR L"),
    (163.30, 13.60, "XLR L"),
    (121.50, 52.11, "between the RCA pairs of channel 2"),
    (64.0, 52.11, "between the RCA pairs of channel 1"),
    (123.90, 30.12, "between the BOOTH sockets"),
    (30.24, 43.21, "under the bin sign"),
    (69.64, 21.21, "beside FADER START"),
    (201.99, 74.11, "upper edge"),
    (51.99, 74.11, "upper edge, under the plate's tab"),
]
for n, (x, z, what) in enumerate(REAR_SCREWS, 1):
    P.place("screw_wall", f"rear.screw_{n}", r(x, "head, " + what), WALL_R, r(z, "head"), face="rear", parent="body")
