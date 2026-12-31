# ---- 4. places -------------------------------------------------------------------------------------------------------------
IN_PICTURES = "drawn in the middle of its travel; placed here as on the maker's three photos"
P.place("case_shell", "body", X0 + CASE_W / 2, Y0 + CASE_D / 2, 0)
P.place("top_cover", "cover", W / 2, D / 2, H - PLATE)
for i, x in enumerate((f(60.05, "front view"), f(260.01, "front view"))):
    for j, y in enumerate((55.4, 318.4)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rear front'.split()[j]}",
            x,
            est(
                y,
                "row as on the RMX-44 BT, whose underside is known: the same plate, the same feet, the same distance from the ends",
                4,
            ),
            0,
            parent="body",
        )
for n, x in ((1, 240.1), (2, 281.9)):
    P.place(
        "screw_bottom",
        f"bottom.screw_{n}",
        f(x, "head drawn below the case, front and rear view", 0.2),
        est(150.0, "the drawings of the front and the rear do not tell how far back it sits", 100),
        FOOT,
        face="bottom",
        parent="body",
    )
for n in range(1, 12):
    P.place("screw_top", f"screw_top_{n}", T[f"scr{n}"].x, T[f"scr{n}"].y, H, face="top", parent="cover")
P.place("screw_top", "screw_aux", T["aux_scr"].x, T["aux_scr"].y, H - 0.2, face="top", parent="cover")
P.place("crossfader_plate", "crossfader.plate", T["xf_plate"].x, T["xf_plate"].y, H - 2.0, parent="cover")
for n in (1, 2):
    P.place("screw_top", f"crossfader.screw_{n}", T[f"xf_scr{n}"].x, T[f"xf_scr{n}"].y, H, face="top", parent="crossfader.plate")
P.place("aux_plate", "aux.carrier", T["aux_l"].x + 7.0, T["aux_l"].y + 3.2, H, parent="cover")

DOTS = lambda **k: dict(dict(dots=9, r_mm=9.47, dot_mm=0.94, first_deg=-150, last_deg=150), **k)
for n in (1, 2, 3, 4):
    s, C = f"channel_{n}", f"channel {n}"
    a, b = ("CD", "LINE" if n in (1, 4) else "PHONO")
    x = T[f"tog{n}"].x0 + 10.1
    P.place("lever_well", f"{s}.input_well", x, T[f"tog{n}"].y, H - 5.0, parent="cover")
    P.place(
        "lever",
        f"{s}.input_lever",
        x,
        T[f"tog{n}"].y,
        H - 3.0,
        axis=(-0.5, 0, 0.866),
        parent="cover",
        note="leans to the left (CD) as on the maker's three photos; the drawing shows it at the right",
    )
    P.control_of(
        [f"{s}.input_well", f"{s}.input_lever"],
        f"{s}.input",
        (x, T[f"tog{n}"].y),
        s,
        f"Input select, {C}",
        "switch",
        src="TOP",
        w=20.2,
        d=6.9,
        h=11.0,
        style="toggle",
        position=0,
        label=a,
        sublabel=b,
        positions=[a, b],
        manual_ref="1",
    )
    P.put("knob_grey", f"{s}.gain", T[f"k_gain{n}"], s, f"Gain, {C}", label="GAIN", scale=DOTS(), manual_ref="2")
    for k in ("high", "mid", "low"):
        P.put(
            "knob_white", f"{s}.{k}", T[f"k_{k}{n}"], s, f"{k.capitalize()}, {C}", label=k.upper(), scale=DOTS(), manual_ref="3"
        )
    P.put(
        "knob_big_blue",
        f"{s}.filter",
        T[f"k_filter{n}"],
        s,
        f"Filter, {C}",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=11.5, color=BLUE),
        manual_ref="5",
    )
    P.put("led_filter", f"{s}.filter_lamp", T[f"led_f{n}"], s, f"Filter lamp, {C}")
    P.put("key_cue", f"{s}.cue", T[f"cue_{n}"], s, f"Headphones cue, {C}", cap_text="CUE", manual_ref="6")
    P.put(
        "meter_lens",
        f"{s}.meter",
        T[f"vu{n}"],
        s,
        f"Level, {C}",
        leds=dict(count=12, pitch=5.993, y0=49.06, w=1.87, d=5.2, columns=[plain(T[f"vu{n}"].x)], colors=METER, shape="rect"),
        manual_ref="4",
    )
    P.put(
        "fader_cap",
        f"{s}.fader",
        (T[f"fs{n}"].x, FADER_Y[n]),
        s,
        f"Channel fader {n}",
        slot=dict(x=T[f"fs{n}"].x, y0=T[f"fs{n}"].y0, y1=T[f"fs{n}"].y1, w=T[f"fs{n}"].w),
        scale=dict(
            x0=T[f"fs{n}"].x - 14.17,
            x1=T[f"fs{n}"].x + 14.04,
            y0=241.36,
            y1=293.5,
            ticks=10,
            major_every=9,
            line_mm=0.6,
            major_line_mm=0.72,
        ),
        note=IN_PICTURES,
        manual_ref="7",
    )
P.put(
    "knob_grey",
    "mic.level_1",
    T["k_mic1"],
    "mic",
    "Level, microphone 1 or AUX",
    label="MIC 1 / AUX",
    scale=DOTS(),
    manual_ref="15",
)
P.put("knob_grey", "mic.level_2", T["k_mic2"], "mic", "Level, microphone 2", label="MIC 2", scale=DOTS(), manual_ref="17")
P.put("led_peak", "mic.peak_1", T["led_mic1"], "mic", "Peak lamp, microphone 1 or AUX", label="PEAK", manual_ref="16")
P.put("led_peak", "mic.peak_2", T["led_mic2"], "mic", "Peak lamp, microphone 2", label="PEAK", manual_ref="18")
P.put("knob_white", "mic.high", T["k_mic_high"], "mic", "High, microphones", label="HIGH", scale=DOTS(), manual_ref="19")
P.put("knob_white", "mic.low", T["k_mic_low"], "mic", "Low, microphones", label="LOW", scale=DOTS(), manual_ref="19")
P.put("key_cue", "mic.cue", T["cue_mic"], "mic", "Headphones cue, microphones", cap_text="CUE", manual_ref="6")
P.put(
    "knob_white",
    "headphones.cue_eq",
    T["k_cue_eq"],
    "headphones",
    "Headphones equaliser",
    label="CUE EQ",
    scale=DOTS(),
    manual_ref="22",
)
P.put(
    "knob_white",
    "headphones.cue_mix",
    T["k_cue_mix"],
    "headphones",
    "Headphones mix, cue to master",
    label="CUE MIX",
    scale=DOTS(),
    manual_ref="23",
)
P.put(
    "knob_grey",
    "headphones.cue_level",
    T["k_cue_level"],
    "headphones",
    "Headphones level",
    label="CUE LEVEL",
    scale=DOTS(),
    manual_ref="24",
)
P.put("jack_635", "headphones.jack", T["jack"], "headphones", "Headphones 1, 6.35 mm", manual_ref="44")
P.put(
    "knob_big_grey",
    "master.level",
    T["k_master"],
    "master",
    "Master level",
    label="MASTER",
    scale=dict(arc=True, arc_r_mm=11.5),
    manual_ref="25",
)
for k, side in (("ml", "left"), ("mr", "right")):
    P.put(
        "meter_lens",
        f"master.meter_{side}",
        T["vu" + k],
        "master",
        f"Master level, {side}",
        leds=dict(count=12, pitch=5.993, y0=49.06, w=1.87, d=5.2, columns=[plain(T["vu" + k].x)], colors=METER, shape="rect"),
        manual_ref="26",
    )
P.put("knob_white", "master.balance", T["k_bal"], "master", "Master balance", label="MST BAL", scale=DOTS(), manual_ref="28")
P.put("knob_grey", "master.booth", T["k_booth"], "master", "Booth level", label="BOOTH", scale=DOTS(), manual_ref="29")
P.put("key_cue", "master.cue", T["cue_master"], "master", "Headphones cue, master", cap_text="CUE", manual_ref="6")
for i, k, x, sec, name, pos, words, ref in (
    ("mic.source", "s_source", -1, "mic", "Source, AUX or MIC", 0, ("AUX", "MIC"), "1"),
    ("mic.on", "s_talk", SLIDE["talk"], "mic", "Microphone off, on or talk-over", 0, ("OFF", "ON", "TLKOVR"), "20"),
    ("headphones.split", "s_split", 1, "headphones", "Headphones split", 1, ("ON", "OFF"), "21"),
    ("master.booth_mode", "s_booth_mode", 1, "master", "Booth mono or stereo", 1, ("MN", "ST"), "27"),
    ("crossfader.eq_curve", "s_eq_curve", 1, "crossfader", "Equaliser curve", 1, ("KILL", "CLASSIC"), "14"),
) + tuple(
    (f"channel_{n}.assign", f"s_assign{n}", 0, f"channel_{n}", f"Crossfader assign, channel {n}", 1, ("A", "THRU", "B"), "8")
    for n in (1, 2, 3, 4)
):
    P.place("slide_frame", f"{i}_frame", T[k].x, T[k].y, H - 3.5, parent="cover")
    P.place(
        "slide_knob", f"{i}_knob", T[k].x + x * SLIDE["half"], T[k].y, H, parent="cover", note="stands as on the maker's photos"
    )
    P.control_of(
        [f"{i}_frame", f"{i}_knob"],
        i,
        (T[k].x, T[k].y),
        sec,
        name,
        "switch",
        src="TOP",
        w=11.26,
        d=7.04,
        h=2.95,
        style="slide",
        position=pos,
        positions=list(words),
        knob_x=round(float(T[k].x + x * SLIDE["half"]), 2),
        manual_ref=ref,
    )
P.put(
    "crossfader_cap",
    "crossfader.fader",
    (XF_X, T["xf_slot"].y),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["xf_slot"].y, x0=T["xf_slot"].x0, x1=T["xf_slot"].x1, w=T["xf_slot"].h),
    note="stands in the middle on the maker's photos",
    manual_ref="9",
)
P.put("key_round", "start.channel", T["rk_ch"], "start", "Channel fader start", label="CH START", manual_ref="13")
P.put("key_round", "start.crossfader", T["rk_xf"], "start", "Crossfader start", label="XF START", manual_ref="11")
P.put("trimmer", "start.channel_curve", T["trim_ch"], "start", "Channel fader curve", rot_deg=TRIM["ch"], manual_ref="12")
P.put("trimmer", "start.crossfader_curve", T["trim_xf"], "start", "Crossfader curve", rot_deg=TRIM["xf"], manual_ref="10")
P.put("key_cue", "effects.cue", T["cue_fx"], "effects", "Headphones cue, effect", cap_text="CUE", manual_ref="6")
P.put(
    "knob_grey",
    "effects.select",
    T["k_beatfx"],
    "effects",
    "Effect select, 9 places",
    type="rotary_switch",
    label="BEATFX",
    scale=dict(ticks_deg=[-165, -135, -105, -75, -45, -15, 15, 45, 75]),
    manual_ref="30",
)
P.put(
    "knob_grey",
    "effects.channel",
    T["k_chsel"],
    "effects",
    "Effect channel select, 8 places",
    type="rotary_switch",
    label="CH SELECT",
    scale=dict(ticks_deg=[-120, -90, -60, -30, 0, 30, 60, 90]),
    manual_ref="31",
)
P.put(
    "encoder_time",
    "effects.time",
    T["k_time"],
    "effects",
    "Time, press to tap the tempo",
    label="TIME",
    sublabel="BPM TAP",
    scale=dict(dots=16, r_mm=11.13, dot_mm=0.94),
    manual_ref="32",
)
P.put("key_round", "effects.beat_up", T["rk_up"], "effects", "Beat, one step up", cap_icon="arrow_up", manual_ref="33")
P.put(
    "key_round",
    "effects.beat_down",
    T["rk_down"],
    "effects",
    "Beat, one step down",
    cap_icon="arrow_down",
    group_label="BEAT",
    sublabel="BPM ADJUST",
    manual_ref="34",
)
P.put(
    "knob_big_grey",
    "effects.level_depth",
    T["k_level"],
    "effects",
    "Effect level or depth",
    label="LEVEL/DEPTH",
    scale=dict(arc=True, arc_r_mm=11.5),
    manual_ref="35",
)
P.place("fx_dish", "effects.on_ring", T["fxon"].x, T["fxon"].y, H, parent="cover")
P.put("key_fx_on", "effects.on", T["fxon"], "effects", "Effect on or off", cap_text="FX ON", manual_ref="36")
P.place("display_window", "display.window", T["window"].x, T["window"].y, H, parent="cover")
P.put(
    "lcd",
    "display.screen",
    T["lcd"],
    "display",
    "Effect display",
    screen=dict(x=T["lcd"].x, y=T["lcd"].y, w=25.94, d=75.04),
    accent="#ff2a1c",
    inside="display.window",
    manual_ref="37 to 41",
)
# ---- sockets on the top: the sockets stand on their carrier under the plate, 5.3 mm of them show
P.put("rca_white", "mic.aux_left", T["aux_l"], "mic", "AUX in, left", label="AUX", h=5.3, z_base=H - 1.22, manual_ref="42")
P.put("rca_red", "mic.aux_right", T["aux_r"], "mic", "AUX in, right", h=5.3, z_base=H - 1.22, manual_ref="42")
P.put("combo_mic", "mic.input_1", T["combo"], "mic", "Microphone 1, XLR or 6.35 mm", label="MIC 1", manual_ref="43")
# ---- front wall
FY, RY = Y1, Y0
P.put(
    "jack_35",
    "front.phones_2",
    F["phones2_out"],
    "front",
    "Headphones 2, 3.5 mm",
    face="front",
    label="PHONES 2",
    face_y=FY,
    manual_ref="45",
)
P.put(
    "jack_booth",
    "front.mic_2",
    F["mic2_washer"],
    "front",
    "Microphone 2, 6.35 mm",
    face="front",
    label="MIC 2",
    face_y=FY,
    manual_ref="46",
)
for n in (1, 2, 3):
    P.place("dish_screw", f"front.dish_screw_{n}", F[f"washer{n}"].x, FY, F[f"washer{n}"].z, face="front", parent="body")
for n, x in ((1, 72.15), (2, 247.95)):
    P.place(
        "wall_notch",
        f"front.notch_{n}",
        f(x, "notch under the edge of the plate", 0.2),
        FY,
        f(85.7, "notch under the edge of the plate", 0.3),
        face="front",
        parent="body",
    )
# ---- rear wall
for n in (1, 2, 3, 4):
    a = "PHONO" if n in (2, 3) else "LINE"
    for k, word in (("ln", a), ("cd", "CD")):
        for side, col, w in (("L", "white", "left"), ("R", "red", "right")):
            P.put(
                f"rca_{col}",
                f"rear.ch{n}_{word.lower()}_{w}",
                R[f"rca_{k}{n}_{side}"],
                "rear",
                f"Channel {n}, {word} in, {w}",
                face="rear",
                label=word if side == "L" else side,
                group_label=f"CH-{n}",
                face_y=RY,
                manual_ref="52",
            )
    P.put(
        "jack_control",
        f"rear.ch{n}_control",
        R[f"control{n}"],
        "rear",
        f"Channel {n}, fader start",
        face="rear",
        label="CONTROL",
        face_y=RY,
        manual_ref="54",
    )
    P.place("screw_wall", f"rear.screw_ch{n}", R[f"scr_ch{n}"].x, RY, R[f"scr_ch{n}"].z, face="rear", parent="body")
    if n in (2, 3):
        P.put(
            "gnd_post",
            f"rear.ch{n}_ground",
            R[f"gnd{n}"],
            "rear",
            f"Channel {n}, ground",
            face="rear",
            label="GND",
            face_y=RY,
            manual_ref="53",
        )
    else:
        P.place("blank_hole", f"rear.hole_ch{n}", R[f"hole_ch{n}"].x, RY, R[f"hole_ch{n}"].z, face="rear", parent="body")
for k, word in (("rec", "REC"), ("mst", "MASTER")):
    for side, col, w in (("L", "white", "left"), ("R", "red", "right")):
        P.put(
            f"rca_{col}",
            f"rear.{word.lower()}_{w}",
            R[f"rca_{k}_{side}"],
            "rear",
            f"{word} out, {w}",
            face="rear",
            label=word if side == "L" else side,
            face_y=RY,
            manual_ref="51" if k == "rec" else "48",
        )
P.place("screw_wall", "rear.screw_master", R["scr_mst"].x, RY, R["scr_mst"].z, face="rear", parent="body")
for n in range(1, 9):
    P.place("screw_wall", f"rear.screw_{n}", R[f"scr{n}"].x, RY, R[f"scr{n}"].z, face="rear", parent="body")
for n in (1, 2, 3):
    P.place(
        "dish_screw", f"rear.dish_screw_{n}", R[f"washer{n}"].x, RY, r(76.3, "middle of the dish"), face="rear", parent="body"
    )
for n, x in ((1, 85.1), (2, 235.0)):
    P.place(
        "wall_notch",
        f"rear.notch_{n}",
        r(x, "notch under the edge of the plate", 0.2),
        RY,
        r(85.7, "notch under the edge of the plate", 0.3),
        face="rear",
        parent="body",
    )
for k, w in (("R", "right"), ("L", "left")):
    P.put(
        "xlr_male",
        f"rear.master_xlr_{w}",
        R[f"xlr_{k}_out"],
        "rear",
        f"Master out balanced, {w}",
        face="rear",
        label=k,
        group_label="MASTER OUTPUT (BALANCED)",
        face_y=RY,
        manual_ref="49",
    )
    P.put(
        "jack_booth",
        f"rear.booth_{w}",
        R[f"jack_{k}_washer"],
        "rear",
        f"Booth out, {w}",
        face="rear",
        label=k,
        group_label="BOOTH",
        face_y=RY,
        manual_ref="50",
    )
P.put("power_switch", "rear.power", R["z_bezel"], "rear", "Power", face="rear", label="POWER", face_y=RY, manual_ref="57")
P.put(
    "iec_inlet", "rear.mains", R["z_iec"], "rear", "Mains inlet", face="rear", label="AC ~ 100-240 V", face_y=RY, manual_ref="47"
)
P.put(
    "usb_b",
    "rear.usb",
    R["z_usb"],
    "rear",
    "USB, service port",
    face="rear",
    label="USB SERVICE PORT",
    face_y=RY,
    manual_ref="55",
)
P.put("lock_slot", "rear.lock", R["z_lock"], "rear", "Security slot", face="rear", face_y=RY, manual_ref="56")
P.place("screw_earth", "rear.screw_earth", R["earth_screw"].x, RY, R["earth_screw"].z, face="rear", parent="body")
P.place("screw_usb", "rear.screw_usb", R["usb_screw"].x, RY, R["usb_screw"].z, face="rear", parent="body")
