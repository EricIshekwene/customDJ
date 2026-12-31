# ---- 4. places --------------------------------------------------------------------------------------------------------------
P.place("upper_case", "case_upper", 354.0, 176.64, 0)
P.place("bottom_case", "case_bottom", 354.0, 176.64, 0)
P.place(
    "deck_plate_left",
    "plate_left",
    drw(123.55, "M5", "middle of the plate"),
    drw(176.8, "M5", "middle of the plate"),
    round(HF - 1.0, 2),
)
P.place(
    "mixer_sheet",
    "mixer_sheet",
    drw(354.15, "M5", "middle of the sheet"),
    drw(176.8, "M5", "middle of the sheet"),
    round(HF - 2.0, 2),
)
P.place(
    "mixer_glass",
    "mixer_glass",
    drw(354.15, "M5", "middle of the sheet"),
    drw(176.8, "M5", "middle of the sheet"),
    round(HF - 1.0, 2),
    parent="mixer_sheet",
)
P.place(
    "deck_plate_right",
    "plate_right",
    drw(584.6, "M5", "middle of the plate"),
    drw(176.8, "M5", "middle of the plate"),
    round(HF - 1.0, 2),
)
P.place("front_sheet", "front_sheet", drw(354.0, "M11", "middle of the panel"), 352.3, 27.57, face="front", parent="case_upper")
P.place("rear_sheet", "rear_sheet", drw(354.0, "M10", "middle of the panel"), 1.0, 27.4, face="rear", parent="case_upper")
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bottom.py")).read())

MIRROR = "mean of the left and the right deck (the right one is 460.93 mm further)"


def pt(x, y, dx=0.0, tol=0.12):
    return (
        photo(round(x + dx, 2), "TOP", "centre on the straight top picture, " + MIRROR, tol),
        photo(y, "TOP", "centre on the straight top picture, " + MIRROR, tol),
    )


JOG = (123.54, 143.89)
for s, dx, a, b in (("deck_left", 0.0, "3", "1"), ("deck_right", DX, "2", "4")):
    cov = "plate_left" if dx == 0 else "plate_right"
    jx = JOG[0] + (dx and 460.91)
    P.place(
        "jog_ring",
        f"{s}.jog_ring",
        drw(jx, "M6", "centre of the circles", 0.1),
        drw(JOG[1], "M6", "centre of the circles", 0.1),
        round(HF - 2.0, 2),
        parent=cov,
    )
    P.put(
        "jog_rim",
        f"{s}.jog",
        (drw(jx, "M6", "centre of the circles", 0.1), drw(JOG[1], "M6", "centre of the circles", 0.1)),
        s,
        "Jog wheel, touch top",
        display_dia=80.08,
    )
    for part, z in (("jog_body", 15.0), ("jog_plate", 17.0), ("jog_window", 14.35), ("jog_display", 13.25)):
        P.place(
            part,
            f"{s}.{part}",
            drw(jx, "M6", "centre of the jog", 0.15),
            drw(JOG[1], "M6", "centre of the jog", 0.15),
            round(HF + z, 2),
            parent=f"{s}.jog",
        )
    for i, x, n, lb, sub in (
        ("loop_in", 18.68, "Loop in, half", "IN 1/2X", "IN ADJUST"),
        ("loop_out", 44.18, "Loop out, double", "OUT 2X", "OUT ADJUST / RELOOP"),
    ):
        P.put("key_loop", f"{s}.{i}", pt(x, 20.75, dx), s, n, label=lb, sublabel=sub)
        P.place("loop_ring", f"{s}.{i}_ring", *pt(x, 20.75, dx), round(HF - 2.0, 2), parent=cov)
    P.put(
        "key_4beat",
        f"{s}.loop_4beat",
        pt(77.18, 20.81, dx),
        s,
        "4 beat loop / exit",
        cap_text="4 BEAT LOOP / EXIT",
        sublabel="ACTIVE LOOP",
    )
    P.put(
        "key_square",
        f"{s}.quantize",
        pt(162.06, 20.80, dx),
        s,
        "Quantize",
        cap_text="QUANTIZE",
        sublabel="WAKE UP" if dx == 0 else None,
    )
    P.put("key_square", f"{s}.slip", pt(183.05, 20.80, dx), s, "Slip", cap_text="SLIP", sublabel="VINYL")
    P.put("browse_knob", f"{s}.browse", pt(219.2, 20.85, dx), s, "Browse, press to load", label="LOAD / INST. DOUBLES")
    P.place("browse_ring", f"{s}.browse_ring", *pt(219.2, 20.85, dx), round(HF - 2.0, 2), parent=cov)
    P.put(
        "key_slip_reverse",
        f"{s}.slip_reverse",
        pt(23.70, 47.79, dx),
        s,
        "Slip reverse",
        cap_text="SLIP REVERSE",
        sublabel="REVERSE",
    )
    P.put("key_back_view", f"{s}.back", pt(209.64, 47.77, dx), s, "Back", cap_text="BACK", sublabel="PLAYLIST PALETTE")
    P.put(
        "key_back_view",
        f"{s}.view",
        pt(228.64, 47.77, dx),
        s,
        "View, hold to tag a track",
        cap_text="VIEW",
        label="TAG TRACK",
        sublabel="RELATED TRACKS",
    )
    P.put(
        "key_deck",
        f"{s}.deck_select",
        pt(18.68, 77.85, dx),
        s,
        f"Deck select {a} / {b}",
        cap_text=f"{a} / {b}",
        label="DECK SELECT",
    )
    P.place("deck_ring", f"{s}.deck_select_ring", *pt(18.68, 77.85, dx), round(HF - 2.0, 2), parent=cov)
    P.put(
        "jog_adjust_knob",
        f"{s}.jog_adjust",
        pt(228.66, 76.78, dx),
        s,
        "Jog adjust (light to heavy)",
        label="JOG ADJUST",
        side_labels=["LIGHT", "HEAVY"],
    )
    P.put("key_shift", f"{s}.shift", pt(16.20, 203.57, dx), s, "Shift", label="SHIFT")
    P.put(
        "key_memory",
        f"{s}.memory",
        pt(23.67, 219.29, dx),
        s,
        "Cue/loop memory",
        cap_text="MEMORY",
        label="CUE / LOOP",
        sublabel="DEL",
    )
    P.place("search_well", f"{s}.search_well", *pt(31.6, 240.0, dx), round(HF - 2.0, 2), parent=cov)
    P.put(
        "key_search",
        f"{s}.search_back",
        pt(23.6, 239.95, dx),
        s,
        "Search back",
        cap_text="◄◄",
        label="SEARCH",
        sublabel="CUE / LOOP CALL",
    )
    P.put(
        "key_search",
        f"{s}.search_fwd",
        pt(39.6, 239.95, dx),
        s,
        "Search forward",
        cap_text="►►",
        label="SEARCH",
        sublabel="CUE / LOOP CALL",
    )
    for i, y, t, col, n in (("cue", 275.77, "CUE", AMB, "Cue"), ("play", 321.78, "►/II", GRN, "Play / pause")):
        P.put(
            "key_transport",
            f"{s}.{i}",
            pt(31.70, y, dx),
            s,
            n,
            cap_text=t,
            light=col,
            label="PLAY/PAUSE" if i == "play" else None,
        )
        P.place("ring_lens", f"{s}.{i}_ring", *pt(31.70, y, dx), round(HF - 2.0, 2), parent=cov, note=f"glows {col}")
    P.put("key_beat_sync", f"{s}.beat_sync", pt(231.67, 202.57, dx), s, "Beat sync", cap_text="BEAT SYNC", sublabel="MASTER")
    for i, x, t, sub in (
        ("hot_cue", 71.20, "HOT CUE", "KEYBOARD"),
        ("pad_fx1", 95.55, "PAD FX1", "PAD FX 2"),
        ("beat_jump", 119.89, "BEAT JUMP", "BEAT LOOP"),
        ("sampler", 144.22, "SAMPLER", "KEY SHIFT"),
    ):
        P.put(
            "key_mode", f"{s}.mode_{i}", pt(x, 264.37, dx), s, f"Pad mode {t}", cap_text=t, sublabel=sub, group_label="PAD MODE"
        )
    P.place("page_well", f"{s}.page_well", *pt(171.67, 264.36, dx), round(HF - 2.0, 2), parent=cov)
    for i, x, t in (("page_left", 164.42, "◄"), ("page_right", 178.93, "►")):
        P.put(
            "key_page",
            f"{s}.{i}",
            pt(x, 264.36, dx),
            s,
            "Pad page " + ("back" if t == "◄" else "forward"),
            cap_text=t,
            group_label="PAGE",
            sublabel="SAMPLER BANK",
        )
    LIT = (("#1f9bff", "#45d321", "#a05cff", "#27d3ff"), ("#5fd3e0", "#7a5cff", "#8fe6ff", "#3a63ff"))
    for r in (0, 1):
        for k in range(4):
            P.put(
                "pad",
                f"{s}.pad{r * 4 + k + 1}",
                pt((75.76, 107.70, 139.60, 171.65)[k], (293.71, 325.80)[r], dx),
                s,
                f"Pad {r * 4 + k + 1}",
                light=LIT[r][k],
                photo_color=LIT[r][k],
            )
    P.put(
        "key_master_tempo",
        f"{s}.master_tempo",
        pt(199.94, 263.33, dx),
        s,
        "Master tempo",
        cap_text="MASTER TEMPO",
        sublabel="TEMPO RANGE",
    )
    P.place("key_well", f"{s}.key_well", *pt(199.95, 309.8, dx), round(HF - 2.0, 2), parent=cov)
    P.put("key_key_sync", f"{s}.key_sync", pt(199.95, 299.72, dx), s, "Key sync", cap_text="KEY SYNC")
    P.put("key_key_reset", f"{s}.key_reset", pt(199.95, 319.72, dx), s, "Key reset", cap_text="KEY RESET")
    P.place("tempo_panel", f"{s}.tempo_panel", *pt(223.72, 278.3, dx), round(HF - 4.75, 2), parent=cov)
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        pt(223.72, 277.5, dx),
        s,
        "Tempo slider",
        sublabel="TEMPO",
        slot=dict(x=round(223.85 + dx, 2), y0=225.15, y1=331.28, w=1.83),
        note="place as in the maker's picture; the middle line of the scale is y 278.44",
    )

# mixer ------------------------------------------------------------------------------------------------------------------
CH = (("3", 300.11), ("1", 336.11), ("2", 372.10), ("4", 408.09))
XM, XR = 264.12, 444.08


def mp(x, y, tol=0.1):
    return (
        drw(x, "M8", "centre in the mixer drawing, equal to the picture within 0.05 mm", tol),
        drw(y, "M8", "centre in the mixer drawing, equal to the picture within 0.05 mm", tol),
    )


KS, cov = dict(dots=11, r_mm=9.8, dot_mm=1.0), "mixer_sheet"
P.put(
    "input_switch",
    "mixer.mic_switch",
    (photo(264.27, "TOP", "cap in the middle position", 0.15), photo(26.12, "TOP", "cap", 0.15)),
    "mixer",
    "Microphone off / on / talk over",
    label="OFF ON TALK OVER",
    position=1,
)
P.place(
    "switch_well",
    "mixer.mic_switch_well",
    photo(264.13, "TOP", "middle of the opening", 0.1),
    photo(26.11, "TOP", "middle of the opening", 0.1),
    round(HF - 3.5, 2),
    parent=cov,
)
P.put("mic_lamp", "mixer.mic_lamp", mp(XM, 14.21), "mixer", "Microphone lamp", group_label="MIC")
for n, x in CH:
    P.place(
        "switch_well",
        f"mixer.input_{n}_well",
        photo(round(x + 0.02, 2), "TOP", "middle of the opening", 0.1),
        photo(26.11, "TOP", "middle of the opening", 0.1),
        round(HF - 3.5, 2),
        parent=cov,
    )
    P.put(
        "input_switch",
        f"mixer.input_{n}",
        (photo(round(x - 2.9, 2), "TOP", "cap in the left position", 0.15), photo(26.12, "TOP", "cap", 0.15)),
        "mixer",
        f"Input select, channel {n}",
        label="USB A LINE USB B" if n in "12" else "USB A PHONO/ LINE USB B",
        position=0,
    )
for i, y, t, part in (
    ("mic1", 47.82, "MIC 1", "knob_small"),
    ("mic2", 76.88, "MIC 2", "knob_small"),
    ("mic_hi", 105.72, "HI", "knob_small"),
    ("mic_low", 134.75, "LOW", "knob_small"),
    ("sampler_vol", 224.78, "SAMPLER VOL", "knob_small"),
    ("phones_mix", 259.28, "MIXING", "knob_small"),
    ("phones_level", 290.77, "LEVEL", "knob_small"),
):
    P.put(
        part, f"mixer.{i}", mp(XM, y), "mixer", t, label=t, scale=dict(KS, centre_mark=i in ("mic_hi", "mic_low", "phones_mix"))
    )
for n, x in CH:
    for i, y, t, part in (
        ("trim", 47.82, "TRIM", "knob_small"),
        ("hi", 76.82, "HI", "knob_eq"),
        ("mid", 105.81, "MID", "knob_eq"),
        ("low", 134.80, "LOW", "knob_eq"),
        ("color", 169.0, "COLOR", "knob_color"),
    ):
        P.put(
            part,
            f"mixer.{i}_{n}",
            mp(x, y),
            "mixer",
            f"{t}, channel {n}",
            label=t,
            scale=dict(KS, centre_mark=i in ("hi", "mid", "low")),
        )
    P.put("key_cue", f"mixer.cue_{n}", mp(x, 202.79), "mixer", f"Headphones cue, channel {n}", cap_text="CUE", sublabel="TAP")
    P.put(
        "channel_cap",
        f"mixer.fader_{n}",
        (mp(x, 0)[0], photo(248.66, "TOP", "place of the cap in the picture", 0.2)),
        "mixer",
        f"Channel fader {n}",
        slot=dict(x=x, y0=222.3, y1=274.25, w=3.0),
        scale=dict(
            x0=round(x - 11.9, 2),
            x1=round(x + 11.9, 2),
            y0=226.29,
            y1=270.28,
            ticks=11,
            major_every=10,
            line_mm=0.35,
            major_line_mm=0.55,
        ),
    )
    P.place("assign_bezel", f"mixer.assign_{n}_bezel", *mp(x, 292.27), round(HF - 2.5, 2), parent=cov)
    P.put(
        "assign_switch",
        f"mixer.assign_{n}",
        mp(x, 292.27),
        "mixer",
        f"Crossfader assign, channel {n}: A / THRU / B",
        label="A THRU B",
        position=1,
        z_base=round(HF - 3.9, 2),
    )
P.put("key_cue", "mixer.cue_sampler", mp(XM, 202.79), "mixer", "Headphones cue, sampler", cap_text="CUE")
P.put("key_cue", "mixer.cue_master", mp(XR, 154.30), "mixer", "Headphones cue, master", cap_text="CUE")
for i, x, y, t in (
    ("d_echo", 256.87, 158.80, "D.ECHO"),
    ("pitch", 271.37, 158.80, "PITCH"),
    ("noise", 256.87, 176.79, "NOISE"),
    ("filter", 271.37, 176.79, "FILTER"),
):
    P.put("key_color_fx", f"mixer.fx_{i}", mp(x, y), "mixer", f"Sound color FX {t}", cap_text=t, group_label="SOUND COLOR FX")
P.put(
    "knob_small",
    "mixer.master_level",
    mp(XR, 27.82),
    "mixer",
    "Master level",
    label="LEVEL",
    group_label="MASTER",
    scale=dict(KS),
)
P.put("knob_small", "mixer.booth", mp(XR, 134.80), "mixer", "Booth monitor", label="BOOTH MONITOR", scale=dict(KS))
P.put(
    "fx_display", "mixer.fx_display", mp(XR, 180.79), "mixer", "Beat FX display", group_label="BEAT FX", z_base=round(HF - 3.4, 2)
)
for i, x, t, sub in (("beat_left", 436.84, "◄", "AUTO"), ("beat_right", 451.33, "►", "TAP")):
    P.put(
        "key_beat",
        f"mixer.{i}",
        mp(x, 202.79),
        "mixer",
        "Beat " + ("down" if t == "◄" else "up"),
        cap_text=t,
        label="BEAT",
        sublabel=sub,
    )
P.put("knob_fx_select", "mixer.fx_select", mp(XR, 227.9, 0.3), "mixer", "Beat FX select", angle_deg=-150)
P.put("knob_ch_select", "mixer.ch_select", mp(XR, 259.4, 0.3), "mixer", "Beat FX channel select", angle_deg=-15)
P.put(
    "knob_level_depth",
    "mixer.level_depth",
    mp(XR, 290.77),
    "mixer",
    "Beat FX level / depth",
    label="LEVEL / DEPTH",
    scale=dict(KS, centre_mark=True),
)
P.put("key_fx_on", "mixer.fx_on", mp(XR, 329.02), "mixer", "Beat FX on / off", label="ON/OFF", sublabel="RELEASE FX")
P.place("fx_ring", "mixer.fx_on_ring", *mp(XR, 329.02), round(HF - 2.0, 2), parent=cov)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (mp(354.03, 0)[0], mp(0, 333.67)[1]),
    "mixer",
    "Crossfader (MAGVEL)",
    orientation="horizontal",
    slot=dict(y=333.52, x0=326.6, x1=381.6, w=3.0),
    scale=dict(x0=332.11, x1=376.11, y0=322.12, y1=344.91, ticks=11, major_every=10, line_mm=0.25, major_line_mm=0.5),
)
for i, x in (("3", 285.6), ("1", 321.6), ("2", 357.6), ("4", 393.6), ("master_l", 436.1), ("master_r", 452.1)):
    P.put(
        "meter_strip",
        f"mixer.meter_{i}",
        (drw(x, "M8", "centre of the lamps", 0.15), drw(81.2, "M8", "middle of the column", 0.2)),
        "mixer",
        f"Level meter {i.replace('_', ' ')}",
        leds=dict(count=18, y0=48.85, colors=["#ff5a5f"] * 4 + ["#ffb648"] * 6 + ["#7ee04a"] * 8, pairs=True),
    )

# front and rear ---------------------------------------------------------------------------------------------------------
P.put(
    "phones_63",
    "front.phones_63",
    (fr(260.6, "centre", 0.2), fr(26.4, "centre", 0.3)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    label="PHONES",
)
P.put(
    "phones_35",
    "front.phones_35",
    (fr(280.6, "centre", 0.2), fr(26.4, "centre", 0.3)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    label="PHONES",
)


def rp(x, z):
    return (drw(x, "M10", "centre in the rear drawing", 0.15), drw(z, "M10", "centre in the rear drawing", 0.3))


P.put("lock_plate", "rear.lock", rp(635.36, 24.72), "rear", "Security slot", face="rear")
P.put(
    "xlr_male", "rear.master1_r", rp(597.36, 28.02), "rear", "Master 1 out, right", face="rear", label="R", group_label="MASTER 1"
)
P.put(
    "xlr_male", "rear.master1_l", rp(571.36, 28.02), "rear", "Master 1 out, left", face="rear", label="L", group_label="MASTER 1"
)
for i, g, xr, xl in (
    ("master2", "MASTER 2", 539.36, 525.36),
    ("ch4", "CH4", 410.43, 396.43),
    ("ch2", "CH2", 377.35, 363.35),
    ("ch1", "CH1", 344.28, 330.28),
    ("ch3", "CH3", 311.45, 297.45),
):
    for c, x in (("r", xr), ("l", xl)):
        P.put(
            "rca",
            f"rear.{i}_{c}",
            rp(x, 22.02),
            "rear",
            f"{g}, {'right' if c == 'r' else 'left'}",
            face="rear",
            label=c.upper(),
            group_label=g,
            style="rca_red" if c == "r" else "rca_white",
        )
P.put("trs_jack", "rear.booth_r", rp(503.36, 22.02), "rear", "Booth out, right", face="rear", label="R", group_label="BOOTH")
P.put("trs_jack", "rear.booth_l", rp(483.36, 22.02), "rear", "Booth out, left", face="rear", label="L", group_label="BOOTH")
P.put("ground_terminal", "rear.ground", rp(448.86, 22.62), "rear", "Signal ground", face="rear", label="SIGNAL GND")
P.put(
    "phono_switch", "rear.phono_ch4", rp(427.43, 20.69), "rear", "CH4 line / phono", face="rear", label="LINE", sublabel="PHONO"
)
P.put(
    "phono_switch", "rear.phono_ch3", rp(281.58, 20.69), "rear", "CH3 line / phono", face="rear", label="LINE", sublabel="PHONO"
)
P.put("usb_b", "rear.usb_b", rp(228.86, 21.2), "rear", "USB B", face="rear", label="B", group_label="USB")
P.put("usb_b", "rear.usb_a", rp(199.86, 21.2), "rear", "USB A", face="rear", label="A", group_label="USB")
P.put("trs_jack", "rear.mic2", rp(169.86, 22.02), "rear", "Microphone 2 in", face="rear", label="MIC 2", sublabel="BALANCED")
P.put("combo", "rear.mic1", rp(135.86, 30.52), "rear", "Microphone 1 in", face="rear", label="MIC 1", sublabel="BALANCED")
P.put("power_key", "rear.power", rp(97.31, 20.72), "rear", "Power", face="rear")
P.place("power_bezel", "rear.power_frame", *rp(97.36, 0)[:1], 0.0, rp(0, 20.72)[1], face="rear")
P.put("dc_in", "rear.dc_in", rp(68.86, 21.72), "rear", "DC in", face="rear", label="DC IN", sublabel="12 V")
P.place(
    "cord_hook",
    "rear.cord_hook",
    drw(33.86, "M10", "middle", 0.2),
    0.0,
    drw(30.25, "M10", "middle of the outline", 0.4),
    face="rear",
)
for i, (x, z) in enumerate(((616.86, 19.62), (466.36, 21.72), (155.16, 21.72), (33.86, 24.72))):
    P.place("rear_screw", f"rear.screw_{i + 1}", drw(x, "M10", "centre", 0.2), 0.0, drw(z, "M10", "centre", 0.3), face="rear")
