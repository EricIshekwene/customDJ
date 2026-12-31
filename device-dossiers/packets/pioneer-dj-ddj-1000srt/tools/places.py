# ---- 4. places --------------------------------------------------------------------------------------------------------------
P.place("upper_case", "case_upper", W2, D2, 0)
P.place("bottom_case", "case_bottom", W2, D2, 0)
P.place(
    "top_cover",
    "cover",
    pl(354.02, "middle of the plates"),
    pl(176.75, "middle of the plates"),
    round(HF - float(DECKD), 2),
    parent="case_upper",
)
for x in (244.95, 462.9):
    P.place(
        "divider_gap",
        f"gap_{'left' if x < 354 else 'right'}",
        top(x, "middle of the gap between two plates"),
        pl(176.75, "middle of the plates"),
        HF - 13.0,
        parent="case_upper",
    )
P.place("front_sheet", "front_sheet", W2, round(DF - float(STEP_D), 2), 27.65, face="front", parent="case_upper")
P.place("rear_sheet", "rear_sheet", W2, float(STEP_D), 27.65, face="rear", parent="case_upper")
UNDER = "straight photo of the underside, solved with a flat camera"
for i, (x, y, z) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", photo(x, "BOTTOM", UNDER, 1.0), photo(y, "BOTTOM", UNDER, 1.0), z, parent="case_bottom")
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "bottom_screw",
        f"bottom_screw_{i + 1}",
        photo(x, "BOTTOM", UNDER, 1.0),
        photo(y, "BOTTOM", UNDER, 1.0),
        12.0,
        face="bottom",
        parent="case_bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    photo(565.5, "BOTTOM", UNDER, 1.0),
    photo(110.3, "BOTTOM", UNDER, 1.0),
    2.0,
    face="bottom",
    parent="case_bottom",
)

MIRROR = "centre by mirror symmetry on the straight top picture, mean of the left and the right deck (the right one lies 460.95 mm further)"


def pt(x, y, dx=0.0, tol=0.1):
    return (photo(round(x + dx, 2), "TOP", MIRROR, tol), photo(y, "TOP", MIRROR, tol))


JOG = (123.55, 144.0)
RINGZ = round(HF - 2.5, 2)
PADCOL = (("#f98b78", "#fdc895", "#66cbff", "#dde15c"), ("#6ee987", "#e8bcff", "#72e1ff", "#b1a7ff"))
MODES = (
    ("hot_cue", 71.04, "HOT CUE", "CUE LOOP", "#d8d8d8"),
    ("roll", 95.38, "ROLL", "SAVED LOOP", "#148c6e"),
    ("slicer", 119.72, "SLICER", "SLICER LOOP", "#dd3a2e"),
    ("sampler", 144.08, "SAMPLER", "PITCH PLAY", "#9857ff"),
)
for s, dx, a, b in (("deck_left", 0.0, "3", "1"), ("deck_right", DX, "2", "4")):
    J = pt(*JOG, dx)
    P.place("jog_ring", f"{s}.jog_ring", *J, HF - 3.0, parent="cover")
    P.put("jog_rim", f"{s}.jog", J, s, "Jog wheel, touch top", display_dia=80.09)
    for part, z in (("jog_body", 15.0), ("jog_plate", 17.5), ("jog_window", 14.85), ("jog_display", 13.75)):
        P.place(part, f"{s}.{part}", *J, round(HF + z, 2), parent=f"{s}.jog")
    for i, x, n, lb, sub in (("loop_in", 18.52, "Loop in", "IN", "1/2X"), ("loop_out", 44.03, "Loop out", "OUT", "2X")):
        P.put("key_loop", f"{s}.{i}", pt(x, 20.95, dx), s, n, label=lb, sublabel=sub)
        P.place("loop_ring", f"{s}.{i}_ring", *pt(x, 20.95, dx), RINGZ, parent="cover")
    P.put("key_4beat", f"{s}.loop_4beat", pt(77.04, 21.02, dx), s, "4 beat loop", cap_text="4 BEAT LOOP", sublabel="LOOP ACTIVE")
    P.put(
        "key_square",
        f"{s}.quantize",
        pt(161.94, 21.02, dx),
        s,
        "Quantize",
        cap_text="QUANTIZE",
        sublabel="WAKE UP" if dx == 0 else None,
    )
    P.put("key_square", f"{s}.slip", pt(182.93, 21.01, dx), s, "Slip", cap_text="SLIP", sublabel="VINYL")
    P.put(
        "browse_knob", f"{s}.browse", pt(219.06, 21.0, dx), s, "Rotary selector, press to load", sublabel="LOAD / INST. DOUBLES"
    )
    P.place("browse_ring", f"{s}.browse_ring", *pt(219.06, 21.0, dx), RINGZ, parent="cover")
    P.put("key_censor", f"{s}.censor", pt(23.58, 48.01, dx), s, "Censor", cap_text="CENSOR", sublabel="REVERSE")
    P.put("key_back", f"{s}.back", pt(209.53, 48.0, dx), s, "Back", label="BACK", sublabel="VIEW")
    P.put("key_back", f"{s}.load_prepare", pt(228.53, 48.0, dx), s, "Load prepare", label="LOAD PREPARE", sublabel="AREA")
    P.put(
        "key_deck",
        f"{s}.deck_select",
        pt(18.54, 78.07, dx),
        s,
        f"Deck select {a} / {b}",
        cap_text=f"{a}/{b}",
        label="DECK SELECT",
    )
    P.place("deck_ring", f"{s}.deck_select_ring", *pt(18.54, 78.07, dx), RINGZ, parent="cover")
    P.put(
        "jog_adjust_knob",
        f"{s}.jog_adjust",
        pt(228.56, 76.98, dx),
        s,
        "Jog adjust (light to heavy)",
        label="JOG ADJUST",
        side_labels=["LIGHT", "HEAVY"],
    )
    P.put("key_grid", f"{s}.grid", pt(16.04, 203.76, dx), s, "Grid adjust, slide with SHIFT", label="GRID ADJ./SLIDE")
    P.put("key_shift", f"{s}.shift", pt(23.53, 219.44, dx), s, "Shift", cap_text="SHIFT")
    P.place("jump_well", f"{s}.beat_jump_well", *pt(31.46, 240.19, dx), RINGZ, parent="cover")
    P.put(
        "key_jump",
        f"{s}.beat_jump_back",
        pt(23.46, 240.19, dx),
        s,
        "Beat jump back",
        cap_text="◄",
        label="BEAT JUMP",
        sublabel="1/2X",
    )
    P.put(
        "key_jump",
        f"{s}.beat_jump_fwd",
        pt(39.46, 240.19, dx),
        s,
        "Beat jump forward",
        cap_text="►",
        label="BEAT JUMP",
        sublabel="2X",
    )
    for i, y, t, col, n in (("cue", 275.99, "CUE", RINGAMB, "Cue"), ("play", 321.99, "►/II", GRN, "Play / pause")):
        P.put(
            "key_transport",
            f"{s}.{i}",
            pt(31.55, y, dx),
            s,
            n,
            cap_text=t,
            light=col,
            label="PLAY/PAUSE" if i == "play" else None,
        )
        P.place("ring_lens", f"{s}.{i}_ring", *pt(31.55, y, dx), RINGZ, parent="cover", note=f"glows {col}")
    P.put("key_sync", f"{s}.sync", pt(231.54, 202.73, dx), s, "Sync", cap_text="SYNC", sublabel="SYNC OFF")
    for i, x, t, sub, col in MODES:
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            pt(x, 264.61, dx),
            s,
            f"Pad mode {t}",
            cap_text=t,
            sublabel=sub,
            group_label="PAD MODE",
            light=col,
        )
    P.place("param_well", f"{s}.param_well", *pt(171.47, 264.61, dx), HF - 2.0, parent="cover")
    for i, x, t in (("param_left", 164.22, "◄"), ("param_right", 178.72, "►")):
        P.put(
            "key_param",
            f"{s}.{i}",
            pt(x, 264.61, dx),
            s,
            "Pad parameter " + ("back" if t == "◄" else "forward"),
            cap_text=t,
            group_label="PARAMETER 1",
            sublabel="PARAMETER 2",
        )
    for r in (0, 1):
        for k in range(4):
            P.put(
                "pad",
                f"{s}.pad{r * 4 + k + 1}",
                pt((75.54, 107.55, 139.48, 171.53)[k], (293.92, 325.97)[r], dx),
                s,
                f"Pad {r * 4 + k + 1}",
                light=PADCOL[r][k],
                photo_color=PADCOL[r][k],
            )
    P.put("key_lock", f"{s}.key_lock", pt(199.83, 263.54, dx), s, "Key lock", cap_text="KEY LOCK", sublabel="TEMPO RANGE")
    P.place("key_well", f"{s}.key_well", *pt(199.84, 309.93, dx), HF - 2.0, parent="cover")
    P.put("key_sync_key", f"{s}.key_sync", pt(199.84, 299.93, dx), s, "Key sync", cap_text="KEY SYNC", sublabel="KEY UP")
    P.put("key_reset_key", f"{s}.key_reset", pt(199.84, 319.93, dx), s, "Key reset", cap_text="KEY RESET", sublabel="KEY DOWN")
    P.place("tempo_panel", f"{s}.tempo_panel", *pt(223.73, 278.62, dx), HF - 3.0, parent="cover")
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        pt(223.63, 277.55, dx),
        s,
        "Tempo slider",
        sublabel="TEMPO",
        slot=dict(x=round(223.63 + dx, 2), y0=225.5, y1=331.8, w=2.0),
    )

# mixer ------------------------------------------------------------------------------------------------------------------
CH = (("3", 300.05), ("1", 336.02), ("2", 372.03), ("4", 408.06))
SLIDE = {"3": 300.1, "1": 336.1, "2": 372.1, "4": 408.1}  # fader slots, CUE keys, switches
XM, XR = 264.02, 444.03
CMIX = "centre in the drawing, which lies on the maker's straight top picture within 0.1 mm"


def mp(x, y, tol=0.1):
    return (pl(x, CMIX, tol), pl(y, CMIX, tol))


KS = dict(dots=11, r_mm=9.8, dot_mm=1.0)
P.put(
    "input_switch",
    "mixer.mic_switch",
    mp(264.1, 26.35, 0.2),
    "mixer",
    "Microphone off / on / talk over",
    label="OFF ON TALK OVER",
    position=1,
    z_base=HF - 2.0,
)
P.put("mic_lamp", "mixer.mic_lamp", mp(264.1, 14.35, 0.2), "mixer", "Microphone lamp", group_label="MIC")
for n, x in SLIDE.items():
    P.put(
        "input_switch",
        f"mixer.input_{n}",
        (photo(round(x - 3.7, 2), "TOP", "cap in the left position", 0.3), mp(x, 26.35, 0.2)[1]),
        "mixer",
        f"Input select, channel {n}",
        label="USB A LINE USB B" if n in "12" else "USB A PHONO/LINE USB B",
        position=0,
        z_base=HF - 2.0,
    )
for i, y, t, part in (
    ("mic1", 47.96, "MIC 1", "knob_small"),
    ("mic2", 76.95, "MIC 2", "knob_small"),
    ("mic_hi", 105.97, "HI", "knob_small"),
    ("mic_low", 135.0, "LOW", "knob_small"),
    ("sampler_vol", 225.0, "SAMPLER VOL", "knob_small"),
    ("phones_mix", 259.5, "MIX", "knob_small"),
    ("phones_level", 291.0, "LEVEL", "knob_small"),
):
    P.put(
        part, f"mixer.{i}", mp(XM, y), "mixer", t, label=t, scale=dict(KS, centre_mark=i in ("mic_hi", "mic_low", "phones_mix"))
    )
for n, x in CH:
    for i, y, t, part in (
        ("trim", 47.96, "TRIM", "knob_small"),
        ("hi", 76.95, "HI", "knob_eq"),
        ("mid", 105.97, "MID", "knob_eq"),
        ("low", 135.0, "LOW", "knob_eq"),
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
    q = SLIDE[n]
    P.put("key_cue", f"mixer.cue_{n}", mp(q, 203.05), "mixer", f"Headphones cue, channel {n}", cap_text="CUE")
    P.put(
        "channel_cap",
        f"mixer.fader_{n}",
        (mp(q, 0)[0], photo(248.6, "TOP", "place of the cap in the picture", 0.2)),
        "mixer",
        f"Channel fader {n}",
        slot=dict(x=q, y0=222.3, y1=274.8, w=3.5),
        scale=dict(
            x0=round(q - 11.95, 2),
            x1=round(q + 11.95, 2),
            y0=226.46,
            y1=270.46,
            ticks=11,
            major_every=10,
            line_mm=0.3,
            major_line_mm=0.5,
        ),
    )
    P.place("assign_bezel", f"mixer.assign_{n}_bezel", *mp(q, 292.5), HF - 3.0, parent="cover")
    P.put(
        "assign_switch",
        f"mixer.assign_{n}",
        mp(q, 292.5),
        "mixer",
        f"Crossfader assign, channel {n}: A / THRU / B",
        label="A THRU B",
        position=1,
        z_base=HF - 2.0,
    )
P.put("key_cue", "mixer.cue_sampler", mp(264.1, 203.05), "mixer", "Headphones cue, sampler", cap_text="CUE")
P.put("key_cue", "mixer.cue_master", mp(444.1, 154.55), "mixer", "Headphones cue, master", cap_text="CUE")
for i, x, y, t in (
    ("d_echo", 256.85, 159.0, "D.ECHO"),
    ("pitch", 271.32, 159.0, "PITCH"),
    ("noise", 256.85, 177.0, "NOISE"),
    ("filter", 271.32, 177.0, "FILTER"),
):
    P.put("key_color_fx", f"mixer.fx_{i}", mp(x, y), "mixer", f"Sound color FX {t}", cap_text=t, group_label="SOUND COLOR FX")
P.put(
    "knob_small",
    "mixer.master_level",
    mp(XR, 27.95),
    "mixer",
    "Master level",
    label="LEVEL",
    group_label="MASTER",
    scale=dict(KS),
)
P.put("knob_small", "mixer.booth", mp(XR, 135.0), "mixer", "Booth level", label="BOOTH LEVEL", scale=dict(KS))
P.put(
    "fx_display",
    "mixer.fx_display",
    mp(444.02, 180.97),
    "mixer",
    "Beat FX display",
    group_label="BEAT FX",
    z_base=round(HF - 3.4, 2),
)
for i, x, t, sub in (("beat_left", 436.77, "◄", "AUTO"), ("beat_right", 451.26, "►", "TAP")):
    P.put(
        "key_beat",
        f"mixer.{i}",
        mp(x, 202.9),
        "mixer",
        "Beat " + ("down" if t == "◄" else "up"),
        cap_text=t,
        label="BEAT",
        sublabel=sub,
    )
P.put("knob_fx_select", "mixer.fx_select", mp(444.0, 227.98), "mixer", "Beat FX select", angle_deg=-146.25)
P.put("knob_ch_select", "mixer.ch_select", mp(444.0, 259.46), "mixer", "Beat FX channel select", angle_deg=-15)
P.put(
    "knob_level_depth",
    "mixer.level_depth",
    mp(XR, 291.0),
    "mixer",
    "Beat FX level / depth",
    label="LEVEL / DEPTH",
    scale=dict(KS, centre_mark=True),
)
P.put("key_fx_on", "mixer.fx_on", mp(444.01, 329.2), "mixer", "Beat FX on / off", label="ON/OFF")
P.place("fx_ring", "mixer.fx_on_ring", *mp(444.01, 329.2), RINGZ, parent="cover")
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (photo(354.0, "TOP", "cap in the middle of its scale", 0.15), photo(333.7, "TOP", "cap from above", 0.15)),
    "mixer",
    "Crossfader (MAGVEL)",
    orientation="horizontal",
    slot=dict(y=333.8, x0=326.2, x1=382.0, w=3.8),
    scale=dict(x0=332.04, x1=376.03, y0=322.3, y1=345.09, ticks=11, major_every=5, line_mm=0.3, major_line_mm=0.5),
)
for i, x in (("3", 285.55), ("1", 321.54), ("2", 357.53), ("4", 393.53), ("master_l", 436.02), ("master_r", 452.02)):
    P.put(
        "meter_strip",
        f"mixer.meter_{i}",
        (pl(x, "centre of the lamps", 0.05), pl(81.05, "middle of the column", 0.1)),
        "mixer",
        f"Level meter {i.replace('_', ' ')}",
        leds=dict(count=18, y0=48.7, colors=["#ff2d2d"] * 4 + ["#f99a06"] * 6 + ["#a9ff00"] * 8, pairs=True),
    )

# front and rear (x as on the top, z above the desk) -----------------------------------------------------------------------
fz = lambda x, z: (fr(x, "centre", 0.15), fr(round(z - Z0, 2), "centre", 0.2))
P.put("phones_63", "front.phones_63", fz(260.47, 26.63), "front", "Headphones 6.35 mm", face="front", label="PHONES")
P.put("phones_35", "front.phones_35", fz(280.47, 26.63), "front", "Headphones 3.5 mm", face="front", label="PHONES")


def rp(x, z):
    return (bk(x, "centre in the rear drawing", 0.15), bk(round(z - Z0, 2), "centre in the rear drawing", 0.2))


P.put("lock_plate", "rear.lock", rp(635.5, 25.13), "rear", "Security slot", face="rear")
P.put(
    "xlr_male", "rear.master1_r", rp(597.5, 28.43), "rear", "Master 1 out, right", face="rear", label="R", group_label="MASTER 1"
)
P.put(
    "xlr_male", "rear.master1_l", rp(571.5, 28.43), "rear", "Master 1 out, left", face="rear", label="L", group_label="MASTER 1"
)
for i, g, xr, xl in (
    ("master2", "MASTER 2", 539.5, 525.5),
    ("ch4", "CH4 LINE/PHONO", 410.56, 396.56),
    ("ch2", "CH2 LINE", 377.49, 363.49),
    ("ch1", "CH1 LINE", 344.42, 330.42),
    ("ch3", "CH3 LINE/PHONO", 311.59, 297.59),
):
    for c, x in (("r", xr), ("l", xl)):
        P.put(
            "rca_red" if c == "r" else "rca",
            f"rear.{i}_{c}",
            rp(x, 22.43),
            "rear",
            f"{g}, {'right' if c == 'r' else 'left'}",
            face="rear",
            label=c.upper(),
            group_label=g,
        )
P.put("trs_jack", "rear.booth_r", rp(503.5, 22.43), "rear", "Booth out, right", face="rear", label="R", group_label="BOOTH")
P.put("trs_jack", "rear.booth_l", rp(483.5, 22.43), "rear", "Booth out, left", face="rear", label="L", group_label="BOOTH")
P.put("ground_terminal", "rear.ground", rp(449.0, 23.03), "rear", "Signal ground", face="rear", label="SIGNAL GND")
P.put("phono_switch", "rear.phono_ch4", rp(426.34, 20.93), "rear", "CH4 line / phono", face="rear", label="LINE PHONO")
P.put("phono_switch", "rear.phono_ch3", rp(281.75, 20.93), "rear", "CH3 line / phono", face="rear", label="LINE PHONO")
P.put("usb_b", "rear.usb_b", rp(229.0, 21.57), "rear", "USB B", face="rear", label="B", group_label="USB")
P.put("usb_b", "rear.usb_a", rp(200.0, 21.57), "rear", "USB A", face="rear", label="A", group_label="USB")
P.put("trs_jack", "rear.mic2", rp(170.0, 22.43), "rear", "Microphone 2 in", face="rear", label="MIC 2", sublabel="BALANCED")
P.put("combo", "rear.mic1", rp(136.0, 30.93), "rear", "Microphone 1 in", face="rear", label="MIC 1", sublabel="BALANCED")
P.put("power_key", "rear.power", rp(97.5, 21.13), "rear", "Power", face="rear")
P.place("power_bezel", "rear.power_frame", rp(97.5, 0)[0], 0.0, rp(0, 21.13)[1], face="rear")
P.put("dc_in", "rear.dc_in", rp(69.0, 22.13), "rear", "DC in", face="rear", label="DC IN", sublabel="12 V")
P.place(
    "cord_hook",
    "rear.cord_hook",
    bk(34.0, "middle", 0.2),
    0.0,
    bk(round(30.65 - Z0, 2), "middle of the outline", 0.3),
    face="rear",
)
for i, (x, z) in enumerate(((617.0, 20.03), (466.5, 22.13), (155.3, 22.13), (34.0, 25.13))):
    P.place("rear_screw", f"rear.screw_{i + 1}", bk(x, "centre", 0.2), 0.0, bk(round(z - Z0, 2), "centre", 0.2), face="rear")
