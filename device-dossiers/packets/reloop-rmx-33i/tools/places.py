# ---- 4. places -------------------------------------------------------------------------------------------------------------
# every place on the top is the middle of the printed scale or outline in the manual's drawing (TOP_D); the straight photos HEN and OFF_TOP agree to 0.1 mm at 126 printed dots
WALL_F, WALL_R = Y1, Y0
P.place("case_shell", "body", X0 + CASE_W / 2, Y0 + CASE_D / 2, FOOT)
P.place(
    "rear_panel",
    "rear_panel",
    photo(126.85, "BA", "middle between its side edges", 0.3),
    Y0 + 1.0,
    photo(46.83, "BA", "middle between its upper and lower edge", 0.3),
    face="rear",
    parent="body",
)
P.place("top_cover", "cover", W / 2, D / 2, H - PLATE, parent="body")
for side, x, turn in (("left", NOTCH_X, None), ("right", 254.0 - NOTCH_X, 180)):
    for row, y in (("rear", 51.2), ("front", 301.6)):
        P.place(
            "rack_notch",
            f"cover.notch_{side}_{row}",
            t(x, "middle of the notch piece", 0.15),
            t(y, "middle of the notch", 0.15),
            H - PLATE,
            rot=turn,
            parent="cover",
        )
for n, x in ((1, 52.4), (2, 202.3)):
    P.place(
        "plate_tab",
        f"cover.tab_front_{n}",
        photo(x, "B_FRONT", "bright strip in the notch", 0.5),
        WALL_F - 1.0,
        H - PLATE - 2.0,
        face="front",
        parent="cover",
    )
P.place(
    "plate_tab",
    "cover.tab_rear",
    photo(51.7, "DW_REAR", "bright strip in the notch", 0.5),
    WALL_R + 1.0,
    H - PLATE - 2.0,
    face="rear",
    parent="cover",
)
for i, x in ((0, 57.0), (1, 197.1)):
    for row, y in (("rear", 56.1), ("front", 296.5)):
        P.place(
            "foot",
            f"foot_{'left right'.split()[i]}_{row}",
            f(x, "middle of the foot in the front view; the side photos of a used unit give the same", 0.4),
            photo(
                y,
                "U_R",
                "both side photos of a used unit solved together: 47.0 in from the rear wall and from the front wall",
                1.0,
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
            photo(y, "U_R", "both side photos of a used unit agree to 0.5", 0.6),
            photo(74.2, "U_R", "middle of the dish above the desk", 0.6),
            face=side,
            parent="body",
        )
    P.place(
        "screw_top",
        f"side_{side}.small_screw",
        x,
        photo(14.7, "U_R", "small screw near the rear edge, both sides", 0.6),
        photo(42.7, "AB1", "above the desk; the side photos give 42.5", 0.6),
        face=side,
        parent="body",
    )
for n, x in ((1, 52.0), (2, 202.0)):
    P.place(
        "screw_wall",
        f"bottom.screw_{n}",
        est(
            x,
            "one head near each rear corner shows in both side photos of a used unit at a very flat angle; taken in line with the upper wall screws",
            12,
        ),
        est(14.0, "the same flat view", 6),
        FOOT,
        face="bottom",
        parent="body",
    )

# screws of the plate
for n, (x, y) in enumerate(
    (
        (26.90, 16.45),
        (127.03, 16.62),
        (226.79, 16.4),
        (26.97, 166.25),
        (226.77, 166.35),
        (127.04, 191.28),
        (126.85, 294.3),
        (26.91, 336.08),
        (226.77, 336.2),
    ),
    1,
):
    P.place(
        "screw_top",
        f"cover.screw_{n}",
        t(x, "head", 0.15),
        t(
            y,
            "head, middle between the drawing and a straight photo of the two-channel sister mixer, which differ by 0.2 to 0.4; HEN agrees",
            0.2,
        ),
        H,
        face="top",
        parent="cover",
    )
P.place(
    "crossfader_plate", "crossfader.plate", t(127.03, "outline", 0.15), t(325.80, "outline", 0.15), H - 0.15 - 1.5, parent="cover"
)
for n, (x, y) in enumerate(((74.23, 325.9), (179.46, 325.9)), 1):
    P.place(
        "screw_top",
        f"crossfader.screw_{n}",
        t(x, "head", 0.15),
        t(y, "head", 0.2),
        H - 0.15,
        face="top",
        parent="crossfader.plate",
    )

SEVEN = [-150, -100, -50, 0, 50, 100, 150]
DOTS = lambda: dict(dots=7, r_mm=9.48, dot_mm=0.98, first_deg=-150, last_deg=150)
ARC = lambda color: dict(arc=True, arc_r_mm=11.5, first_deg=-150, last_deg=150, color=color)
at = lambda x, y: (t(x, "middle of its seven printed dots"), t(y, "middle of its seven printed dots"))
big = lambda x, y: (t(x, "middle of its printed arc"), t(y, "middle of its printed arc"))
MIDDLE = "stands in the middle (pointer to the rear) on the maker's photos"

# input levers: they stand as in PP: MIC, CH-1 and CH-2 upright (second place), CH-3 to the right
LEVER_Y = t(38.58, "middle of the slot")


def lever(where, sec, x, name, words, ref, two=False):
    x = t(x, "middle of the slot")
    P.place("lever_well", f"{where}_well", x, LEVER_Y, H - 6.0, parent="cover")
    if two:
        P.place(
            "lever",
            f"{where}_lever",
            photo(
                float(x) + 1.37,
                "PP",
                "the end of the lever stands 5.9 beside the middle of the slot and 11.7 above the panel in PP and AB1",
                0.6,
            ),
            LEVER_Y,
            H - 7.9,
            axis=(0.225, 0, 0.974),
            parent="cover",
            note="only two places: it leans 13 degrees to the right (CD) as in PP, AB1 and TP; the other place is 13 degrees to the left. How it turns under the plate is not visible: the base is only set so that the visible part is right",
        )
    else:
        P.place(
            "lever",
            f"{where}_lever",
            x,
            LEVER_Y,
            H - 9.3,
            parent="cover",
            note="the base is the turning point under the plate; upright as in PP; the other two places lean 31 degrees to the left and to the right, as in AB1",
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
        w=20.1,
        d=7.0,
        h=11.7 if two else 10.85,
        style="toggle",
        position=1,
        positions=words,
        label=words[0],
        sublabel=words[-1],
        manual_ref=ref,
    )


lever("mic.input", "mic", 45.15, "Input select, microphone channel", ["MIC", "AUX", "iPAD (S)"], "1.1")
lever("channel_1.input", "channel_1", 85.09, "Input select, channel 1", ["PHONO", "CD", "iPAD (L)"], "1")
lever("channel_2.input", "channel_2", 169.05, "Input select, channel 2", ["PHONO", "CD", "iPAD (R)"], "1")
lever("channel_3.input", "channel_3", 209.05, "Input select, channel 3", ["LINE", "CD"], "1", two=True)

# microphone, headphones
P.put(
    "led_peak",
    "channel_3.peak",
    (t(219.04, "lens", 0.15), t(52.28, "lens", 0.15)),
    "channel_3",
    "Level lamp of channel 3: signal and peak",
    label="SG/PK",
    note="channel 3 has no meter of its own, only this lamp",
    manual_ref="14",
)
P.put(
    "led_peak",
    "mic.peak",
    (t(35.11, "lens", 0.15), t(52.28, "lens", 0.15)),
    "mic",
    "Level lamp of the microphone channel: signal and peak",
    label="SG/PK",
    manual_ref="14",
)
P.put(
    "knob_grey",
    "mic.level",
    at(45.07, 64.14),
    "mic",
    "Level, microphone, AUX or iPAD (S)",
    label="MIC / AUX",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="13",
)
P.put(
    "knob_white",
    "mic.high",
    at(45.05, 93.12),
    "mic",
    "High, microphone channel",
    label="HIGH",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="15",
)
P.put(
    "knob_white",
    "mic.low",
    at(45.03, 122.11),
    "mic",
    "Low, microphone channel",
    label="LOW",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="15",
)
P.put(
    "knob_white",
    "headphones.cue_mix",
    at(45.00, 170.90),
    "headphones",
    "Headphones mix, cue to master",
    label="CUE MIX",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="16",
)
P.put(
    "knob_grey",
    "headphones.cue_level",
    at(44.96, 200.37),
    "headphones",
    "Headphones level",
    label="CUE LEVEL",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="17",
)

# the three channels
FADER_AT = {1: 283.8, 2: 240.6, 3: 283.8}
for n, gx, y0 in ((1, 85.04, 64.19), (2, 169.06, 64.23), (3, 209.03, 64.16)):
    s, C = f"channel_{n}", f"channel {n}"
    P.put("knob_grey", f"{s}.gain", at(gx, y0), s, f"Gain, {C}", label="GAIN", scale=DOTS(), note=MIDDLE, manual_ref="2")
    for k, (kx, ky) in zip(
        ("high", "mid", "low"),
        (
            ((85.04, 93.16), (85.03, 122.15), (85.01, 151.14))
            if n == 1
            else (
                ((169.06, 93.22), (169.07, 122.21), (169.07, 151.20))
                if n == 2
                else ((209.05, 93.19), (209.07, 122.22), (209.07, 151.19))
            )
        ),
    ):
        P.put(
            "knob_white",
            f"{s}.{k}",
            at(kx, ky),
            s,
            f"{k.capitalize()}, {C}",
            label=k.upper(),
            scale=DOTS(),
            note=MIDDLE,
            manual_ref="3",
        )
    P.put(
        "led_fx",
        f"{s}.fx_lamp",
        (t({1: 73.75, 2: 157.5, 3: 197.5}[n], "lens", 0.15), t(176.33, "lens, drawing 176.55, photo 176.12", 0.25)),
        s,
        f"Effect lamp, {C}",
        manual_ref="5.1",
    )
    P.put(
        "knob_big_blue",
        f"{s}.fx",
        big({1: 85.07, 2: 169.00, 3: 209.0}[n], 191.38),
        s,
        f"INSTANT FX, {C}",
        label="INSTANT FX",
        scale=ARC(BLUE),
        note=MIDDLE,
        manual_ref="5.1",
    )
    P.put(
        "key_cue",
        f"{s}.cue",
        (t({1: 85.06, 2: 168.94, 3: 208.94}[n], "key"), t(214.68, "key")),
        s,
        f"Headphones cue, {C}",
        cap_text="CUE",
        manual_ref="6",
    )
    P.put(
        "fader_cap",
        f"{s}.fader",
        (t({1: 85.06, 2: 169.04, 3: 209.05}[n], "slot"), photo(FADER_AT[n], "PP", "white line of the cap", 0.4)),
        s,
        f"Channel fader {n}",
        slot=dict(x={1: 85.06, 2: 169.04, 3: 209.05}[n], y0=235.96, y1=287.34, w=3.3),
        scale=dict(
            x0={1: 70.94, 2: 154.88, 3: 194.94}[n],
            x1={1: 99.16, 2: 183.08, 3: 223.11}[n],
            y0=239.65,
            y1=283.61,
            ticks=11,
            major_every=10,
            line_mm=0.37,
            major_line_mm=0.48,
        ),
        manual_ref="7",
        note={
            1: "at 0 as in PP and AB1; also at 0 in TP",
            2: "at 10 as in PP and AB1; at 5 in TP",
            3: "at 0 as in PP and AB1; at 10 in TP",
        }[n]
        + "; the drawing shows the caps in the middle, y 261.6",
    )

# effect keys between the two large knobs
for k, x, y in (
    ("white_noise", 114.81, 181.87),
    ("filter", 139.25, 181.87),
    ("bit_crush", 114.81, 200.87),
    ("gate", 139.25, 200.87),
):
    word = k.replace("_", " ").upper()
    P.put(
        "key_fx",
        f"effects.{k}",
        (t(x, "key"), t(y, "key")),
        "effects",
        f"Effect choice, {word}",
        cap_text=word,
        lit=(k == "filter"),
        note="lit on HEN, the brightest of the four on TP" if k == "filter" else "off on HEN, lit weakly on TP",
        manual_ref="5",
    )

# master, meters
P.put(
    "knob_big_grey",
    "master.level",
    big(127.03, 38.71),
    "master",
    "Master level",
    label="MASTER",
    scale=ARC(PRINT),
    note=MIDDLE,
    manual_ref="18",
)
P.put(
    "knob_grey",
    "master.booth",
    at(127.04, 160.67),
    "master",
    "Booth level",
    label="BOOTH",
    scale=DOTS(),
    note=MIDDLE,
    manual_ref="20",
)
for k, x, name, word, sec, ref in (
    ("channel_1.meter", 115.56, "Level, channel 1", "CH1", "channel_1", "4"),
    ("master.meter", 127.06, "Level, master", "MST", "master", "19"),
    ("channel_2.meter", 138.53, "Level, channel 2", "CH2", "channel_2", "4"),
):
    P.put(
        "meter_lens",
        k,
        (t(x, "window"), t(104.65, "window")),
        sec,
        name,
        label=word,
        leds=dict(count=12, pitch=5.995, y0=71.68, w=2.3, d=5.0, columns=[x], colors=METER, shape="rect"),
        manual_ref=ref,
    )

# slide switches and trimmers
for k, x, y, step, sec, name, words, pos, ref in (
    ("headphones.eq_curve", 45.06, 144.8, 2.0, "headphones", "Equaliser curve", ["KILL", "CLASSIC"], 1, "12"),
    ("crossfader.reverse", 127.06, 216.7, -2.0, "crossfader", "Crossfader reverse", ["OFF", "ON"], 0, "8"),
):
    x_, y_ = t(x, "window"), t(y, "window")
    P.place("slide_frame", f"{k}_frame", x_, y_, H - 3.5, parent="cover")
    P.place("slide_knob", f"{k}_knob", x_ + step, y_, H, parent="cover", note="stands as on the maker's photos PP, AB1 and TP")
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
        h=2.75,
        style="slide",
        position=pos,
        positions=words,
        knob_x=round(x + step, 2),
        label="EQ CURVE" if step > 0 else "XFADER REVERSE",
        manual_ref=ref,
    )
for k, x, name, sec, word, turn, ref in (
    ("faders.curve", 31.96, "Curve of the channel faders", "faders", "CH FADER CURVE", 223, "10"),
    ("crossfader.curve", 58.16, "Curve of the crossfader", "crossfader", "XFADER CURVE", 225, "11"),
):
    P.put(
        "trimmer",
        k,
        (t(x, "collar"), t(226.88, "collar")),
        sec,
        name,
        label=word,
        rot_deg=photo(
            turn, "PP", "white dot, seen from the middle of the trimmer, in PP and AB1; 211 and 214 in TP, near 0 in OFF_TOP", 8
        ),
        manual_ref=ref,
    )

# crossfader
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (t(127.1, "white line of the cap", 0.2), t(325.80, "middle of the slot", 0.2)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=325.4, x0=98.4, x1=155.9, w=3.5),
    scale=dict(ticks_x=[105.57, 116.28, 127.0, 137.77, 148.51], line_mm=0.45),
    note="stands in the middle on all the maker's photos; the narrow side of the cap faces the player, its white line runs from the rear to the front",
    manual_ref="9",
)

# ---- front wall: x as on the top, z above the desk
P.put(
    "jack_635",
    "front.phones_1",
    (f(48.04, "washer"), f(40.62, "washer")),
    "front",
    "Headphones 1, 6.35 mm",
    face="front",
    note="a headphones sign is printed over it, no word",
    face_y=WALL_F,
    manual_ref="21",
)
P.put(
    "jack_35",
    "front.phones_2",
    (f(65.65, "ring"), f(40.60, "ring")),
    "front",
    "Headphones 2, 3.5 mm",
    face="front",
    face_y=WALL_F,
    manual_ref="21",
)
P.put(
    "combo_mic",
    "front.mic",
    (f(188.05, "body"), f(40.6, "body")),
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
    (f(218.05, "ring"), f(40.61, "ring")),
    "front",
    "AUX in, 3.5 mm",
    face="front",
    label="AUX",
    face_y=WALL_F,
    manual_ref="23",
)
for n, x, z in ((1, 178.02, 52.12), (2, 198.01, 29.15)):
    P.place("screw_wall", f"front.mic_screw_{n}", f(x, "head"), WALL_F, f(z, "head"), face="front", parent="body")
for n, x, z in ((1, 52.02, 74.18), (2, 202.03, 74.16)):
    P.place("screw_wall", f"front.screw_{n}", f(x, "head"), WALL_F, f(z, "head"), face="front", parent="body")


# ---- rear wall: x as on the top (seen from behind it runs from right to left), z above the desk
def wall(part, id, x, z, name, **kw):
    return P.put(
        part, id, (r(x, "middle of its rings"), r(z, "middle of its rings")), "rear", name, face="rear", face_y=WALL_R, **kw
    )


ROWS = (("left", "white", "L"), ("right", "red", "R"))
for n, cd, phono, ctl in ((1, 70.95, 56.96, 42.43), (2, 128.45, 114.46, 99.94)):
    for (word, colour, letter), z in zip(ROWS, (59.12, 45.12)):
        wall(
            f"rca_{colour}",
            f"rear.ch{n}_cd_{word}",
            cd,
            z,
            f"Channel {n}, CD in, {word}",
            label="CD" if letter == "L" else letter,
            group_label=f"CH-{n}",
            manual_ref="25",
        )
        wall(
            f"rca_{colour}",
            f"rear.ch{n}_phono_{word}",
            phono,
            z,
            f"Channel {n}, PHONO in, {word}",
            label="PHONO" if letter == "L" else letter,
            group_label=f"CH-{n}",
            manual_ref="25",
        )
    wall(
        "jack_black",
        f"rear.ch{n}_ipad",
        {1: 85.45, 2: 142.95}[n],
        45.12,
        f"Channel {n}, iPAD in, {'left' if n == 1 else 'right'} channel of the split cable, 3.5 mm",
        label="iPAD (" + "LR"[n - 1] + ")",
        group_label=f"CH-{n}",
        manual_ref="28",
    )
    wall(
        "jack_black",
        f"rear.ch{n}_control",
        ctl,
        45.12,
        f"Channel {n}, fader start, 3.5 mm",
        label="CONTROL",
        group_label=f"CH-{n}",
        manual_ref="27",
    )
    wall(
        "gnd_post", f"rear.ch{n}_ground", ctl, 59.12, f"Channel {n}, ground", label="GND", group_label=f"CH-{n}", manual_ref="26"
    )
for (word, colour, letter), z in zip(ROWS, (59.11, 45.13)):
    wall(
        f"rca_{colour}",
        f"rear.ch3_cd_{word}",
        185.9,
        z,
        f"Channel 3, CD in, {word}",
        label="CD" if letter == "L" else letter,
        group_label="CH-3",
        manual_ref="25",
    )
    wall(
        f"rca_{colour}",
        f"rear.ch3_line_{word}",
        171.92,
        z,
        f"Channel 3, LINE in, {word}",
        label="LINE" if letter == "L" else letter,
        group_label="CH-3",
        manual_ref="25",
    )
wall(
    "jack_black",
    "rear.ch3_control",
    157.44,
    45.12,
    "Channel 3, fader start, 3.5 mm",
    label="CONTROL",
    group_label="CH-3",
    manual_ref="27",
    note="no GND post stands over it, unlike in the manual's drawing: seen on the maker's photo BA, in the DJWORX test and on a used unit",
)
for (word, colour, letter), z, x in zip(ROWS, (59.11, 45.12), (201.96, 201.97)):
    wall(
        f"rca_flange_{colour}",
        f"rear.master_2_{word}",
        x,
        z,
        f"Master 2 out (unbalanced), {word}",
        label=letter,
        group_label="MASTER-2",
        manual_ref="33",
    )
for (word, colour, letter), x in zip(ROWS, (116.86, 130.88)):
    wall(
        f"rca_{colour}", f"rear.booth_{word}", x, 23.11, f"Booth out, {word}", label=letter, group_label="BOOTH", manual_ref="31"
    )
for word, letter, x, z in (("right", "R", 180.57, 23.48), ("left", "L", 153.37, 23.57)):
    wall(
        "xlr_male",
        f"rear.master_1_{word}",
        x,
        z,
        f"Master 1 out (balanced), {word}",
        label=letter,
        group_label="MASTER-1 (BALANCED)",
        manual_ref="32",
    )
P.put(
    "dc_inlet",
    "rear.dc_in",
    (photo(213.25, "BA", "middle of the black block", 0.2), photo(24.65, "BA", "middle of the black block", 0.2)),
    "rear",
    "Power, 5 V DC, 3 A",
    face="rear",
    face_y=WALL_R,
    label="DC IN ~ 5V/3A",
    manual_ref="24",
)
P.put(
    "power_switch",
    "rear.power",
    (r(220.0, "frame", 0.15), r(52.4, "frame", 0.15)),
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
    (r(36.45, "slot"), r(26.9, "slot")),
    "rear",
    "Security slot",
    face="rear",
    face_y=WALL_R,
    manual_ref="35",
)
for k, x, name, word, ref in (
    ("xfader_start", 101.95, "Crossfader start on or off", "XFADER START", "30"),
    ("ch_fader_start", 82.95, "Channel fader start on or off", "CH FADER START", "29"),
):
    P.place("slide_rear_window", f"rear.{k}_window", r(x, "window"), WALL_R, r(21.6, "window"), face="rear", parent="body")
    P.put(
        "slide_rear_knob",
        f"rear.{k}",
        (photo(x + 1.4, "BA", "knob at the OFF end of its window", 0.3), r(21.6, "middle of the window")),
        "rear",
        name,
        face="rear",
        face_y=WALL_R,
        label=word,
        positions=["OFF", "ON"],
        position=0,
        manual_ref=ref,
    )
for n, x in ((1, 32.84), (2, 40.44)):
    P.place("dimple", f"rear.dimple_{n}", r(x, "circle"), WALL_R, r(19.96, "circle"), face="rear", parent="body")
CLAMP = (photo(221.85, "BA", "its screw", 0.3), photo(38.51, "BA", "its screw", 0.3))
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
REAR_SCREWS = [
    (195.01, 52.15, "between the MASTER-2 sockets"),
    (178.93, 52.1, "between the RCA pairs of CH-3"),
    (223.77, 23.45, "left of the DC socket"),
    (200.83, 23.52, "right of the DC socket"),
    (170.70, 33.38, "XLR R"),
    (190.44, 13.58, "XLR R"),
    (143.50, 33.47, "XLR L"),
    (163.24, 13.67, "XLR L"),
    (121.42, 52.09, "between the RCA pairs of CH-2"),
    (63.93, 52.12, "between the RCA pairs of CH-1"),
    (123.82, 30.59, "between the BOOTH sockets"),
    (30.21, 43.24, "beside the security slot"),
    (69.50, 21.10, "beside CH FADER START"),
    (201.92, 74.16, "upper edge"),
    (51.96, 74.18, "upper edge, under the plate's tab"),
]
for n, (x, z, what) in enumerate(REAR_SCREWS, 1):
    P.place("screw_wall", f"rear.screw_{n}", r(x, "head, " + what), WALL_R, r(z, "head"), face="rear", parent="body")
