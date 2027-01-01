# ---- 4. places -------------------------------------------------------------------------------------------------------------
P.place("lower_shell", "body", CX, CY, 0)
P.place("top_cover", "cover", CX, CY, SEAM + 0.3)
P.place("cover_rim", "cover_edge", CX, CY, SEAM + 0.3, parent="cover")
FEET_Y = lambda y: est(
    y, "outer end 2 to 5 mm from the wall: there both pictures give the published 26 mm; the inner end is a guess", 10
)
for side, x, flip in (("left", 31.65, None), ("right", 96.4, True)):
    for end, y in (("rear", 10.0), ("front", 296.5)):
        P.place(
            "foot",
            f"foot_{side}_{end}",
            b(x, "both straight pictures, carried back to the end of the block", 0.8),
            FEET_Y(y),
            0,
            parent="body",
            mirror=flip,
        )
SEEN_AT = "stands as on the maker's photos"
SCALE = lambda: dict(dots=11, r_mm=10.27, dot_mm=1.0, first_deg=-150, last_deg=150)
for n, x in ((1, 27.88), (2, 101.14)):  # x of the printed scale; the knobs stand 0.3 mm to the left of it
    s = f"deck_{n}"
    P.put("knob_small", f"{s}.gain", T[f"hole_gain{n}"], s, f"Gain, deck {n}", label="GAIN", scale=SCALE(), manual_ref="5")
    for k in ("high", "mid", "low"):
        P.put(
            "knob_small",
            f"{s}.{k}",
            T[f"hole_{k}{n}"],
            s,
            f"{k.capitalize()}, deck {n}",
            label=k.upper(),
            scale=SCALE(),
            manual_ref="6",
        )
    P.put(
        "key_mode",
        f"{s}.mode_t",
        T[f"t{n}"],
        s,
        f"Transport mode, deck {n}",
        cap_text="T",
        group_label="MODE",
        manual_ref="13 to 16",
    )
    P.put(
        "key_mode_c",
        f"{s}.mode_c",
        T[f"c{n}"],
        s,
        f"Hot cue mode, deck {n}",
        cap_text="C",
        group_label="MODE",
        light=ORANGE,
        manual_ref="13 to 16",
    )
    for i, (k, w, sub) in enumerate(
        (
            ("loop", "LOOP", "HALF LOOP"),
            ("sync", "SYNC", "DOUBLE LOOP"),
            ("cue", "CUE", "SET GRID"),
            ("play", "PLAY", "GO TO BEG."),
        )
    ):
        P.put(
            "pad",
            f"{s}.{k}",
            T[f"pad{n}_{i}"],
            s,
            f"{w.capitalize()} or hot cue {i + 1}, deck {n}",
            cap_text=w,
            sublabel=sub,
            manual_ref=str(13 + i),
        )
    P.put("led_filter", f"{s}.filter_lamp", T[f"filterled{n}"], s, f"Filter lamp, deck {n}", manual_ref="7")
    P.put("key_fx", f"{s}.fx", T[f"fx{n}"], s, f"Filter FX, deck {n}", cap_text="FX", sublabel="SEL", manual_ref="8")
    P.put(
        "knob_filter",
        f"{s}.filter",
        T[f"hole_filter{n}"],
        s,
        f"Filter, deck {n}",
        label="FILTER / FX",
        scale=dict(arc=True, arc_r_mm=11.42, color=BLUE),
        manual_ref="7",
    )
    P.put("key_load", f"{s}.load", T[f"load{n}"], s, f"Load, deck {n}", cap_text="LOAD", sublabel="TAB", manual_ref="12")
    P.put(
        "key_cue",
        f"{s}.monitor",
        T[f"cue{n}"],
        s,
        f"Headphones cue, deck {n}",
        cap_icon="headphones",
        sublabel=("PREVIEW", "QUEUE")[n - 1],
        manual_ref="4",
    )
    q = T[f"slot{n}"]
    P.put(
        "fader_cap",
        f"{s}.fader",
        (q.x, m((261.2, 235.4)[n - 1], "white line on three pictures; the caps can stand anywhere", 0.4)),
        s,
        f"Channel fader {n}",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
        scale=dict(
            x0=(13.7, 87.3)[n - 1],
            x1=(41.9, 115.35)[n - 1],
            y0=226.38,
            y1=270.55,
            ticks=11,
            major_every=10,
            line_mm=0.25,
            major_line_mm=0.45,
        ),
        note=SEEN_AT,
        manual_ref="9",
    )
    P.place("slot_floor", f"{s}.fader_floor", q.x, q.y, HV - 4.6, parent="cover")
P.put("knob_small", "master.level", T["hole_master"], "master", "Master level", label="MASTER", manual_ref="1")
P.put("key_small", "browse.shift", T["shift"], "browse", "Shift", cap_text="SHIFT", manual_ref="20")
P.put(
    "knob_cue",
    "headphones.volume",
    T["hole_cuevol"],
    "headphones",
    "Headphones level",
    label="CUE VOL",
    rot_deg=-145,
    note=SEEN_AT + ": turned to the left end",
    manual_ref="2",
)
P.put(
    "knob_cue",
    "headphones.mix",
    T["hole_cuemix"],
    "headphones",
    "Headphones mix, cue to master",
    label="CUE MIX",
    rot_deg=-145,
    note=SEEN_AT + ": turned to the left end",
    manual_ref="3",
)
P.put("knob_browse", "browse.track", T["hole_browse"], "browse", "Track select", label="HOLD T TO SEEK", manual_ref="11")
P.put("key_small", "browse.back", T["back"], "browse", "Back", cap_text="BACK", manual_ref=None)
METER = ["#8c919c", "#f2c832", "#c8de55", "#c8de55", "#c8de55"]  # from the rear: OVR is off in every picture
for c in (1, 2):
    for i, w in enumerate(("over", "4", "0", "minus_6", "minus_24")):
        P.place(
            "led_segment",
            f"meter.{'left' if c == 1 else 'right'}_{w}",
            T[f"led{c}_{i}"].x,
            T[f"led{c}_{i}"].y,
            HV - 0.0,
            parent="cover",
        )
P.control_of(
    [f"meter.{s_}_{w}" for s_ in ("left", "right") for w in ("over", "4", "0", "minus_6", "minus_24")],
    "meter.level",
    (a(64.35, "middle of the two columns"), T["led1_2"].y),
    "meter",
    "Level of the master or of both decks",
    "led_meter",
    c="photo",
    src="TP",
    w=15.3,
    d=33.15,
    h=0.1,
    leds=dict(count=5, pitch=7.02, y0=234.29, w=2.19, d=5.04, columns=[57.8, 70.83], colors=METER, shape="rect"),
    manual_ref="18",
)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (m(64.35, "white line on three pictures; the cap can stand anywhere", 0.3), T["slotx"].y),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["slotx"].y, x0=a(38.3, "left end of the slot"), x1=a(89.8, "right end of the slot", 0.4), w=T["slotx"].h),
    note="stands in the middle on the maker's photos",
    manual_ref="10",
)
P.place("slot_floor", "mixer.crossfader_floor", 64.05, T["slotx"].y, HV - 4.6, rot=90, parent="cover")
# ---- front wall: both controls sit on the upright floor of their recess
RY_F, RY = m(305.6, "floor of the recess", 0.6), m(0.9, "rear wall", 0.4)
fz = lambda z: round(HV + z + 0.2, 2)  # the front camera reads the top face 0.2 too low at the front edge
P.place("meter_switch_frame", "front.meter_window", f(17.2, "window"), RY_F, f(fz(-11.5), "window"), face="front", parent="body")
P.place(
    "meter_switch_knob",
    "front.meter_slider",
    f(18.45, "slider at the right end: PFL", 0.5),
    RY_F,
    f(fz(-11.4), "slider"),
    face="front",
    parent="front.meter_window",
)
P.control_of(
    ["front.meter_window", "front.meter_slider"],
    "front.meter_switch",
    (f(17.2, "window"), f(fz(-11.5), "window")),
    "front",
    "Level meter shows master or decks",
    "switch",
    face="front",
    c="photo",
    src="FR",
    w=8.8,
    hgt=5.4,
    h=1.0,
    z=f(fz(-11.5), "window"),
    style="slide",
    position=1,
    positions=["MST", "PFL"],
    knob_x=18.45,
    face_y=305.6,
    manual_ref="19",
)
P.put(
    "jack_35",
    "front.phones",
    (f(111.1, "collar"), f(fz(-9.95), "collar")),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    face_y=RY_F,
    manual_ref="3.5 mm phones",
)
# ---- rear wall
mid = lambda q: (b((q[0] + q[1]) / 2, "middle of the opening"), b((q[2] + q[3]) / 2, "middle of the opening"))
P.put(
    "power_button",
    "rear.power",
    (b(113.2, "button"), b(rz_(-10.65), "button")),
    "rear",
    "Power",
    face="rear",
    label="POWER",
    face_y=RY,
)
P.put(
    "dc_in",
    "rear.dc_in",
    (b(97.3, "block"), b(rz_(-10.8), "block")),
    "rear",
    "DC in, 12 V",
    face="rear",
    label="DC IN",
    face_y=RY,
)
P.put(
    "rca_red",
    "rear.master_right",
    (b(78.45, "sleeve"), b(rz_(-9.85), "sleeve")),
    "rear",
    "Master out, right",
    face="rear",
    label="MASTER OUT",
    face_y=RY,
)
P.put(
    "rca_white",
    "rear.master_left",
    (b(63.55, "sleeve"), b(rz_(-9.85), "sleeve")),
    "rear",
    "Master out, left",
    face="rear",
    label="MASTER OUT",
    face_y=RY,
)
P.put("usb_b", "rear.usb", (b(43.15, "shell"), b(rz_(-10.85), "shell")), "rear", "USB", face="rear", label="USB", face_y=RY)
P.put(
    "ios_din",
    "rear.ios",
    (b(20.7, "ring"), b(rz_(-10.15), "ring")),
    "rear",
    "iOS connection",
    face="rear",
    label="iOS Connection",
    face_y=RY,
)
# ---- left end
P.place(
    "lock_slot",
    "left.lock",
    photo(1.65, "AB3", "end wall at that height", 0.5),
    m(38.9, "below the lock sign", 0.7),
    photo(9.5, "AB3", "below the lock sign", 0.6),
    face="left",
    parent="body",
)
