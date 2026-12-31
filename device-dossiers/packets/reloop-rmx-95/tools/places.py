# ---- 4. where everything stands ----------------------------------------------------------------------------------------------
P.place(
    "case_base",
    "case",
    t(161.0, "middle of the plate"),
    t(186.1, "middle of the plate"),
    0.0,
    note="the profile counts from the desk",
)
P.place(
    "front_wall",
    "case.front_wall",
    t(161.0, "middle of the plate"),
    t(186.1, "middle of the plate"),
    0.0,
    parent="case",
    note="the profile counts from the desk",
)
P.place("top_cover", "cover", t(161.0, "plate"), t(186.1, "plate"), f(86.79, "underside of the plate"), parent="case")
UNDERSIDE = "underside laid flat by its four edges, 8.5 px per mm"
b_ = lambda v, tol=0.6: photo(v, "TH_BOTTOM", UNDERSIDE, tol)
for n, (x, y) in enumerate(((60.38, 54.5), (261.62, 54.5), (60.38, 317.7), (261.62, 317.7)), 1):
    how = UNDERSIDE + "; the foot stands 6.3 nearer to the camera, so its place is brought back by 0.6 %"
    P.place(
        "foot",
        f"case.foot_{n}",
        f(x, "both feet in the front and rear drawing"),
        photo(y, "TH_BOTTOM", how, 0.7),
        0.0,
        parent="case",
    )
    P.place(
        "screw_foot",
        f"case.foot_screw_{n}",
        f(x, "middle of the foot"),
        photo(y, "TH_BOTTOM", how, 0.7),
        est(3.0, "floor of the recess in the foot, by its shadow", 1.0),
        face="bottom",
        parent=f"case.foot_{n}",
    )
for n, (x, y) in enumerate(((159.6, 59.6), (293.6, 136.7), (190.2, 144.9), (52.7, 145.0)), 1):
    P.place(
        "bottom_dish_screw", f"case.bottom_dish_{n}", b_(x), b_(y), r(6.33, "underside of the case"), face="bottom", parent="case"
    )
for n, (x, y) in enumerate(((281.1, 221.2), (139.8, 221.2), (281.1, 279.5), (139.8, 279.5)), 1):
    P.place("bottom_screw", f"case.bottom_nut_{n}", b_(x), b_(y), r(6.33, "underside of the case"), face="bottom", parent="case")
for n, (x, y) in enumerate(((262.0, 34.2), (60.4, 34.2), (262.0, 337.8), (60.4, 337.8)), 1):
    P.place("bottom_hole", f"case.bottom_hole_{n}", b_(x), b_(y), r(6.33, "underside of the case"), face="bottom", parent="case")
P.place("rating_label", "case.rating_label", b_(156.7), b_(23.7), r(6.33, "underside of the case"), face="bottom", parent="case")
for n, k in enumerate(("scr1", "scr2", "scr3", "scr4", "scr5", "scr6", "scr7", "scr8", "scr9", "scr10", "scr11"), 1):
    P.place("screw_top", f"cover.screw_{n}", T[k].x, T[k].y, f(89.84, "top face"), face="top", parent="cover")
P.place(
    "screw_top",
    "cover.screw_12",
    photo(161.0, "TPS_TOP", "real unit laid flat; not in the drawing", 0.15),
    photo(69.3, "TPS_TOP", "real unit laid flat; not in the drawing", 0.15),
    f(89.84, "top face"),
    face="top",
    parent="cover",
    note="between the GAIN and the HIGH knob of channel 3; neither the drawing nor the manual shows it, the real unit and the maker's render do",
)
for n in (1, 2, 3):
    P.place("dish_screw", f"case.front_screw_{n}", F[f"dish{n}"].x, FY, F[f"dish{n}"].y, face="front", parent="case.front_wall")
    P.place("dish_screw", f"case.rear_screw_{n}", R[f"dish{n}"].x, RY, R[f"dish{n}"].y, face="rear", parent="case")
for side, x in (("left", X0), ("right", X1)):
    for n, y in enumerate(DISH_Y, 1):
        P.place(
            "dish_screw",
            f"case.{side}_screw_{n}",
            x,
            photo(y, "AB1+PP+REAL", "end wall seen with the solved cameras", 0.4),
            photo(76.77, "AB1+PP+REAL", "end wall seen with the solved cameras", 0.3),
            face=side,
            parent="case",
        )
    P.place(
        "screw_wall",
        f"case.{side}_screw_4",
        x,
        photo(7.0, "AB1+REAL", "end wall seen with the solved cameras", 0.5),
        photo(63.7, "AB1+REAL", "end wall seen with the solved cameras", 0.5),
        face=side,
        parent="case",
        note="near the rear edge",
    )
    P.place(
        "screw_wall",
        f"case.{side}_screw_5",
        f(2.1 if side == "left" else 319.9, "face of the flange"),
        photo(360.0, "AB1+REAL", "flange of the front wall seen with the solved cameras", 0.5),
        photo(63.5, "AB1+REAL", "end wall seen with the solved cameras", 0.5),
        face=side,
        parent="case.front_wall",
        note="on the flange of the front wall",
    )
for n, k in enumerate(
    (
        "scr_out",
        "scr_ch4",
        "scr_ch3",
        "scr_ch2",
        "scr_ch1",
        "scr1",
        "scr2",
        "scr3",
        "scr4",
        "scr5",
        "scr6",
        "scr7",
        "iec_scr1",
        "iec_scr2",
    ),
    1,
):
    P.place("screw_wall", f"case.rear_wall_screw_{n}", R[k].x, RY, R[k].y, face="rear", parent="case")
for n, k in enumerate(("usb_scr1", "usb_scr2"), 1):
    P.place("screw_usb", f"case.usb_screw_{n}", R[k].x, RY, R[k].y, face="rear", parent="case")
P.place("screw_earth", "case.earth_screw", R["earth"].x, RY, R["earth"].y, face="rear", parent="case")
P.place(
    "lock_slot",
    "case.security_slot",
    photo(14.9, "TPS_REAR", "real unit laid flat", 0.15),
    RY,
    photo(LOCK[1], "TPS_REAR", "real unit laid flat; the drawing has 43.75", 0.2),
    face="rear",
    parent="case",
)
for n in (1, 2):
    P.place("lock_dimple", f"case.lock_dimple_{n}", R[f"rivet{n}"].x, RY, R[f"rivet{n}"].y, face="rear", parent="case")
for n, x in enumerate((72.65, 249.6), 1):
    P.place(
        "wall_tab",
        f"case.front_tab_{n}",
        f(x, "middle between the notches"),
        FY,
        f(85.7, "bend whose upper edge is at 86.25", 0.3),
        face="front",
        parent="case.front_wall",
    )
for n, x in enumerate((236.0, 85.3), 1):
    P.place(
        "wall_tab",
        f"case.rear_tab_{n}",
        r(x, "middle between the notches"),
        RY,
        r(85.7, "bend whose upper edge is at 86.25", 0.3),
        face="rear",
        parent="case",
    )
P.place(
    "crossfader_plate",
    "cover.crossfader_plate",
    T["xf_plate"].x,
    T["xf_plate"].y,
    photo(87.59, "REAL+TPS_XF", "its top 0.25 below the top face", 0.3),
    parent="cover",
)
for n, k in enumerate(("xf_scr1", "xf_scr2"), 1):
    P.place(
        "screw_crossfader",
        f"cover.crossfader_screw_{n}",
        T[k].x,
        T[k].y,
        photo(89.59, "REAL+TPS_XF", "top of the crossfader plate", 0.3),
        face="top",
        parent="cover.crossfader_plate",
    )
TOP_ = f(89.84, "top face")

CX = [float(T[f"k_gain{n}"].x) for n in (1, 2, 3, 4)]


def slide(id, k, section, name, words, ref, position, **kw):
    q, dx = T[k], {1: -1.85, 2: 1.85, 0: 0.0}[0 if position == "middle" else position]
    P.place("slide_frame", f"{id}_frame", q.x, q.y, photo(86.54, "TPS_XF+AB4", "floor 2.5 below the panel", 1.0), parent="cover")
    P.place(
        "slide_knob",
        f"{id}_knob",
        q.x + dx,
        q.y,
        TOP_,
        parent="cover",
        note={1: "stands at the left", 2: "stands at the right", "middle": "stands in the middle"}[position]
        + " as in the maker's straight picture",
    )
    P.control_of(
        [f"{id}_frame", f"{id}_knob"],
        id,
        q,
        section,
        name,
        "switch",
        src="TOP",
        tol=0.05,
        w=11.39,
        d=7.03,
        h=2.7,
        style="slide",
        position=2 if position == "middle" else position if len(words) == 2 else 3 if position == 2 else 1,
        positions=words,
        knob_x=round(float(q.x) + dx, 2),
        manual_ref=ref,
        **kw,
    )


SRC = [
    ["USB A", "CD", "LINE", "USB B"],
    ["USB A", "CD", "PHONO", "USB B"],
    ["USB A", "CD", "PHONO", "USB B"],
    ["USB A", "CD", "LINE", "USB B"],
]
ONES = ["ONE", "TWO", "THREE", "FOUR"]
SPOT = (-3.05, -1.1, 0.95, 2.95)  # pin from the middle of the slot, four places
for n in (1, 2, 3, 4):
    s, q = f"channel {n}", T[f"sel{n}"]
    P.place(
        "lever_well",
        f"mixer.source_{n}_well",
        q.x,
        q.y,
        est(85.0, "dark floor under the slot; no floor can be seen in the pictures", 2.0),
        parent="cover",
    )
    P.place(
        "lever",
        f"mixer.source_{n}_lever",
        photo(round(float(q.x) + SPOT[1], 2), "TP+USED_REAR", "pin on its second place, CD", 0.3),
        q.y,
        TOP_,
        parent="cover",
        note="stands on CD",
    )
    P.control_of(
        [f"mixer.source_{n}_well", f"mixer.source_{n}_lever"],
        f"mixer.source_{n}",
        q,
        s,
        f"Channel {n} input select",
        "switch",
        src="TOP",
        tol=0.05,
        w=20.15,
        d=7.09,
        h=1.8,
        style="toggle",
        position=2,
        positions=SRC[n - 1],
        label="USB A",
        sublabel="USB B",
        manual_ref="1",
    )
    P.put("knob_grey", f"mixer.gain_{n}", T[f"k_gain{n}"], s, f"Channel {n} gain", label="GAIN", manual_ref="2")
    P.put("knob_white", f"mixer.eq_high_{n}", T[f"k_high{n}"], s, f"Channel {n} EQ high", label="HIGH", manual_ref="3")
    P.put("knob_white", f"mixer.eq_mid_{n}", T[f"k_mid{n}"], s, f"Channel {n} EQ mid", label="MID", manual_ref="3")
    P.put("knob_white", f"mixer.eq_low_{n}", T[f"k_low{n}"], s, f"Channel {n} EQ low", label="LOW", manual_ref="3")
    P.put("led_filter", f"mixer.filter_lamp_{n}", T[f"led_f{n}"], s, f"Channel {n} sound filter lamp", manual_ref="5")
    P.put(
        "knob_big_blue",
        f"mixer.filter_{n}",
        T[f"k_filter{n}"],
        s,
        f"Channel {n} sound filter",
        label="SOUND FILTER",
        manual_ref="5",
    )
    P.put(
        "meter_lens",
        f"mixer.level_meter_{n}",
        T[f"vu{n}"],
        s,
        f"Channel {n} level",
        leds=dict(
            count=12, pitch=6.04, y0=49.5, w=2.05, d=4.9, columns=[plain(T[f"vu{n}"].x)], colors=METER, lit=8, shape="rect"
        ),
        manual_ref="4",
    )
    P.put(
        "key_cue",
        f"mixer.cue_{n}",
        T[f"key_cue{n}"],
        s,
        f"Channel {n} cue",
        sublabel=str(n),
        group_label=f"CHANNEL {ONES[n - 1]}",
        manual_ref="6",
    )
    q = T[f"fs{n}"]
    P.place("fader_bed", f"mixer.fader_bed_{n}", q.x, q.y, est(85.34, "black ground 4 below the panel", 1.5), parent="cover")
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{n}",
        (q.x, photo(243.85, "TPS_TOP", "fader 1 pushed to the rear; the caps can stand anywhere on the scale", 0.5)),
        s,
        f"Channel {n} fader",
        slot=dict(x=plain(q.x), y0=238.02, y1=306.17, w=3.0),
        scale=dict(
            x0=round(float(q.x) - 14.2, 2),
            x1=round(float(q.x) + 14.2, 2),
            y0=242.9,
            y1=301.2,
            ticks=11,
            major_every=10,
            line_mm=0.46,
            major_line_mm=1.06,
        ),
        manual_ref="7",
        note="stands at the rear end, fully open",
    )
    slide(f"mixer.xf_assign_{n}", f"s_assign{n}", s, f"Channel {n} crossfader assign", ["A", "THRU", "B"], "8", "middle")
s = "mic"
for side, k in (("l", "aux_l"), ("r", "aux_r")):
    P.put(
        "rca_white" if side == "l" else "rca_red",
        f"io.aux_{side}",
        T[k],
        s,
        f"AUX input, {'left' if side == 'l' else 'right'}",
        group_label="AUX",
        manual_ref="43",
    )
P.put("combo_mic", "mic.input_1", T["combo"], s, "Microphone 1 input, XLR or 6.35 mm", label="MIC 1", manual_ref="44")
slide("mic.source", "s_src", s, "AUX or microphone 1", ["AUX", "MIC"], "15", 1, label="SRC")
P.put("led_peak", "mic.peak_1", T["led_peak1"], s, "Microphone 1 / AUX peak lamp", sublabel="PEAK", manual_ref="16")
P.put("knob_grey", "mic.level_1", T["k_mic1"], s, "Microphone 1 / AUX level", label="MIC 1 / AUX LEVEL", manual_ref="15")
P.put("led_peak", "mic.peak_2", T["led_peak2"], s, "Microphone 2 peak lamp", sublabel="PEAK", manual_ref="18")
P.put("knob_grey", "mic.level_2", T["k_mic2"], s, "Microphone 2 level", label="MIC 2 LEVEL", manual_ref="17")
P.put("knob_white", "mic.eq_high", T["k_mhigh"], s, "Microphone EQ high", label="HIGH", group_label="EQ", manual_ref="19")
P.put("knob_white", "mic.eq_low", T["k_mlow"], s, "Microphone EQ low", label="LOW", group_label="EQ", manual_ref="19")
slide("mic.talkover", "s_tlk", s, "Talkover on, off", ["ON", "OFF"], "20a", 2, label="TLKOVR")
P.put("key_mic_on", "mic.on", T["key_mic"], s, "Microphones on", label="MIC ON", manual_ref="20b")
s = "cue"
slide("cue.split", "s_split", s, "Cue split on, off", ["ON", "OFF"], "21", 2, label="SPLIT")
P.put("knob_white", "cue.eq", T["k_cueeq"], s, "Cue EQ", label="CUE EQ", manual_ref="22")
P.put("knob_white", "mixer.cue_mix", T["k_cuemix"], s, "Cue mix", label="CUE MIX", manual_ref="23")
P.put("knob_grey", "mixer.cue_level", T["k_cuevol"], s, "Cue volume", label="CUE VOL", manual_ref="24")
P.put("jack_phones_top", "phones.jack_1", T["phones"], s, "Headphones 1, 6.35 mm", manual_ref="45")
s = "master"
P.put("knob_big_grey", "mixer.master", T["k_master"], s, "Master level", label="MASTER LEVEL", manual_ref="25")
for side in "LR":
    q = T[f"vu{side}"]
    P.put(
        "meter_lens",
        f"mixer.master_meter_{side.lower()}",
        q,
        s,
        f"Master level, {'left' if side == 'L' else 'right'}",
        leds=dict(count=12, pitch=6.04, y0=49.5, w=2.05, d=4.9, columns=[plain(q.x)], colors=METER, lit=8, shape="rect"),
        group_label="MASTER",
        manual_ref="26",
    )
slide("booth.mono_stereo", "s_mono", s, "Booth mono, stereo", ["MONO", "STEREO"], "27", 2, group_label="BOOTH")
P.put("knob_grey", "mixer.booth", T["k_booth"], s, "Booth level", label="LEVEL", group_label="BOOTH", manual_ref="28")
P.put("knob_white", "mixer.filter_resonance", T["k_reson"], s, "Filter resonance", label="FILTER RESONANCE", manual_ref="29")
P.put("key_cue", "mixer.cue_master", T["key_master"], s, "Master cue", sublabel="M", group_label="CHANNEL MASTER", manual_ref="6")
slide("mixer.eq_curve", "s_eqp", s, "EQ curve kill, classic", ["KILL", "CLASSIC"], "14", 2, label="EQ PRESET")
s = "bpm and curves"
P.put(
    "key_auto", "bpm.auto_tap", T["rk_auto"], s, "Automatic BPM, tap", label="AUTO / TAP", group_label="UTILITY", manual_ref="13"
)
P.put("key_tap", "bpm.tap", T["rk_tap"], s, "Tap", label="TAP", group_label="UTILITY", manual_ref="11")
P.put(
    "trimmer",
    "mixer.fader_curve",
    T["trim_line"],
    s,
    "Line fader curve",
    label="LINE FADER",
    group_label="CURVE",
    manual_ref="12",
)
P.put("trimmer", "mixer.xf_curve", T["trim_x"], s, "Crossfader curve", label="X-FADER", group_label="CURVE", manual_ref="10")
s = "display"
LENS_TOP = photo(88.24, "PP+AB1+TPS_DISP", "underside of a 1.5 mm plate whose surface lies 0.1 below the panel", 0.3)
P.place("display_lens", "display.lens", T["lens"].x, T["lens"].y, LENS_TOP, parent="cover")
P.place(
    "lcd_text",
    "display.text",
    WIN1.x,
    WIN1.y,
    photo(83.8, "TPS_DISP+AB3", "its surface 5.4 under the lens", 1.0),
    parent="display.lens",
)
P.place(
    "lcd_fx",
    "display.figures",
    WIN2.x,
    WIN2.y,
    photo(87.74, "TPS_DISP", "its surface 0.5 under the inner face of the lens", 0.8),
    parent="display.lens",
)
P.control_of(
    ["display.lens", "display.text", "display.figures"],
    "fx.display",
    T["lens"],
    s,
    "Display: effect name, parameter, tempo",
    "display",
    src="TOP",
    tol=0.05,
    w=46.49,
    d=128.56,
    h=0.0,
    label="FX / PARAM",
    manual_ref="37",
)
s = "effects"
P.put("key_fx_cue", "fx.cue", T["key_fx"], s, "Effect cue", group_label="FX SECTION", manual_ref="6")
P.put(
    "encoder",
    "fx.select",
    T["e_select"],
    s,
    "Effect select, push to select",
    label="FX SELECT",
    sublabel="PUSH 2 SELECT",
    manual_ref="30",
)
P.put(
    "knob_grey",
    "fx.routing",
    T["k_routing"],
    s,
    "Effect routing, nine places",
    label="FX ROUTING",
    steps=9,
    positions=["CH1", "CH2", "CH3", "CH4", "MIC1/AUX", "MIC2", "C.F.A.", "C.F.B.", "MST"],
    manual_ref="31",
)
P.put("encoder", "fx.time", T["e_time"], s, "Effect time, push for BPM", label="TIME", sublabel="BPM ADJ", manual_ref="32")
P.put("knob_big_grey", "fx.level_depth", T["k_level"], s, "Effect level and depth", label="LEVEL / DEPTH", manual_ref="35")
P.put("key_beats", "fx.beats_up", T["rk_up"], s, "Beats up", group_label="BEATS", manual_ref="33")
P.put("key_beats", "fx.beats_down", T["rk_down"], s, "Beats down", group_label="BEATS", manual_ref="33")
P.put("knob_fx_frequency", "fx.frequency", T["k_freq"], s, "Effect frequency", label="FX FREQUENCY", manual_ref="34")
P.place("fx_dish", "fx.on_ring", T["fxdish"].x, T["fxdish"].y, TOP_, parent="cover")
P.put("key_fx_on", "fx.on", T["fxon"], s, "Effect on", label="FX ON", manual_ref="36")
q = T["xfs"]
P.place(
    "crossfader_bed",
    "mixer.crossfader_bed",
    q.x,
    q.y,
    est(85.34, "black ground 4 below the panel", 1.5),
    parent="cover.crossfader_plate",
)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (q.x, q.y),
    "crossfader",
    "Crossfader",
    orientation="horizontal",
    rot=90,
    slot=dict(y=plain(q.y), x0=110.28, x1=167.46, w=3.0),
    label="A",
    sublabel="B",
    manual_ref="9",
    note="stands in the middle",
)

Y0 = dict(face="rear", face_y=RY)
for ch, src, k in [
    (1, "cd", "cd1"),
    (1, "line", "line1"),
    (2, "cd", "cd2"),
    (2, "phono", "phono2"),
    (3, "cd", "cd3"),
    (3, "phono", "phono3"),
    (4, "cd", "cd4"),
    (4, "line", "line4"),
    (0, "master_2", "mst2"),
    (0, "rec", "rec"),
]:
    for side in "LR":
        q, lr = R[f"rca_{k}_{side}"], "left" if side == "L" else "right"
        name = (
            f"Channel {ch} {'CD' if src == 'cd' else src} input, {lr}"
            if ch
            else f"{'Master out 2' if src == 'master_2' else 'Record out'}, {lr}"
        )
        P.put(
            "rca_white" if side == "L" else "rca_red",
            f"io.ch{ch}_{src}_{side.lower()}" if ch else f"io.{src}_{side.lower()}",
            q,
            f"channel {ch} in" if ch else "outputs",
            name,
            side_label=side,
            label={"cd": "CD", "line": "LINE", "phono": "PHONO", "master_2": "MST 2", "rec": "REC"}[src] if side == "L" else None,
            group_label=f"CH{ch}" if ch else None,
            manual_ref="53" if ch else "49" if src == "master_2" else "52",
            **Y0,
        )
for n in (2, 3):
    P.put("gnd_post", f"io.ground_{n}", R[f"gnd{n}"], "ground", f"Ground post, channel {n}", label="GND", manual_ref="54", **Y0)
for side in "LR":
    lr = "left" if side == "L" else "right"
    P.put(
        "xlr_male",
        f"io.master_1_{side.lower()}",
        R[f"xlr_{side}"],
        "outputs",
        f"Master out 1 balanced, {lr}",
        side_label=side,
        group_label="MST 1 (BALANCED)",
        manual_ref="50",
        **Y0,
    )
    P.put(
        "jack_booth",
        f"io.booth_{side.lower()}",
        R[f"booth_{side}"],
        "outputs",
        f"Booth out balanced, {lr}",
        side_label=side,
        group_label="BOOTH (TRS)",
        manual_ref="51",
        **Y0,
    )
P.put(
    "usb_b",
    "io.usb_b",
    R["usb_b"],
    "usb",
    "USB port B, computer 2",
    label="USB B",
    group_label="USB INTERFACE",
    manual_ref="56",
    **Y0,
)
P.put(
    "usb_b",
    "io.usb_a",
    R["usb_a"],
    "usb",
    "USB port A, computer 1",
    label="USB A",
    group_label="USB INTERFACE",
    manual_ref="55",
    **Y0,
)
for n in (2, 3):
    P.put(
        "usb_hub_port",
        f"io.usb_hub_{n}",
        R[f"hub_ch{n}"],
        "usb",
        f"USB hub, channel {n}",
        label=f"CH{n}",
        group_label="SMART LINK ACTIVE USB HUB",
        manual_ref="57",
        **Y0,
    )
P.put("power_switch", "io.power", R["rocker"], "power", "Power on, off", label="POWER", manual_ref="59", **Y0)
P.put("iec_inlet", "io.mains", R["iec"], "power", "Mains inlet", label="AC IN ~", manual_ref="48", **Y0)
P.put("jack_35", "phones.jack_2", F["phones35"], "cue", "Headphones 2, 3.5 mm", face="front", face_y=FY, manual_ref="46")
P.put(
    "jack_booth",
    "io.mic_2",
    F["mic2"],
    "mic",
    "Microphone 2, 6.35 mm",
    face="front",
    face_y=FY,
    label="MIC 2 (TRS)",
    manual_ref="47",
)
