# ---------------------------------------------------------------- 5. places
Hf = float(H)
S_ = lambda v, how="", tol=0.4: ph(round(float(v), 2), "S_TOP", how, tol)
BOT = lambda v, how="", tol=0.8: ph(round(float(v), 2), "T_BOT", how, tol)
zz = lambda dz, how, tol=0.6, src="T_REAR": ph(round(Hf + dz, 2), src, how, tol)
P.place(
    "base",
    "case.base",
    BOT(326.0, "middle of the unit", 0.5),
    BOT(156.4, "middle of y 4.2 to 308.6"),
    LEG,
    note="underside 35.0 above the desk, on four swung-out legs",
)
BAND_Z = zz(-BAND, "lower edge of the band")
P.place(
    "deck_housing",
    "case.housing_left",
    S_(131.6, "middle of x 7.1 to 256.1"),
    S_(158.2, "middle of the depth"),
    BAND_Z,
    parent="case.base",
)
P.place(
    "deck_housing",
    "case.housing_right",
    S_(520.6, "middle of x 396.3 to 644.9"),
    S_(158.2, "middle of the depth"),
    BAND_Z,
    parent="case.base",
    mirror=True,
)
P.place(
    "mixer_housing",
    "case.housing_mixer",
    S_(326.2, "middle of the two seams"),
    S_(158.2, "middle of the depth"),
    BAND_Z,
    parent="case.base",
)
P.place(
    "top_cover",
    "case.top_cover",
    S_(326.0, "middle of the unit"),
    S_(158.2, "middle of the depth"),
    zz(-2.0, "its top is the deck top"),
    parent="case.base",
)
FLUSH = "flush with the deck top (written 0.05 lower so that the print of the cover stays visible in the test build)"
RX = lambda x, n: x if n == "left" else x + DX - 0.05
PLATES = [
    ("mixer_plate", "mixer_upper", 256.8, 1.7, 395.6, 156.0),
    ("fx_strip", "fx", 256.8, 156.05, 395.6, 192.95),
    ("fader_plate", "gold", 257.1, 193.2, 395.1, 313.2),
]
for n, dx in DECKS:
    x0, x1 = (7.3, 255.3) if n == "left" else (396.9, 644.7)
    PLATES += [
        ("deck_plate", n + "_deck", x0, 1.6, x1, 220.9),
        ("deck_strip", n + "_strip", x0, 220.9, x1, 231.7),
        ("pad_field", n + "_field", x0, 231.7, x1, 313.3),
    ]
for part, n, x0, y0, x1, y1 in PLATES:
    P.place(
        part,
        "plate." + n,
        S_((x0 + x1) / 2, "middle of x %g to %g" % (x0, x1)),
        S_((y0 + y1) / 2, "middle of y %g to %g" % (y0, y1)),
        est(round(Hf - 0.05 - float(P.parts[part]["size"]["h"]), 2), FLUSH, 0.6),
        parent="case.top_cover",
        note=FLUSH,
    )
for n, dx in DECKS:
    P.place(
        "tempo_frame",
        f"plate.tempo_{n}",
        S_(234.4 + dx, "middle of the panel"),
        S_(155.2, "middle of y 97.6 to 212.8"),
        est(Hf - 1.03, FLUSH, 0.6),
        parent=f"plate.{n}_deck",
        note=FLUSH,
    )
    P.place(
        "motor_lid",
        f"plate.motor_lid_{n}",
        S_(41.0 + dx, "middle of the eight corners"),
        S_(39.75, "middle of the eight corners"),
        est(Hf - 1.03, FLUSH, 0.6),
        parent=f"plate.{n}_deck",
        note=FLUSH + "; part of it lies under the platter edge",
    )
    P.place(
        "motor_pulley",
        f"motor.pulley_{n}",
        est(41.0 + dx, "about under the middle of the lid", 6.0),
        est(39.75, "about under the middle of the lid", 6.0),
        est(Hf - 11.0, "below the lid", 5.0),
        parent="case.base",
        note="hidden under the lid",
    )
END_Z = zz(-27.25, "lower edge, its top is flush with the deck top", 0.5, "P_CORNER")
P.place("end_panel", "case.end_left", S_(2.95, "x 0 to 5.9"), S_(158.2, "middle of the depth"), END_Z, parent="case.housing_left")
P.place(
    "end_panel",
    "case.end_right",
    S_(649.05, "mirror of the left one"),
    S_(158.2, "middle of the depth"),
    END_Z,
    parent="case.housing_right",
    mirror=True,
)
for side, xx in (("left", 1.35), ("right", 650.65)):
    for i, y in enumerate((8.0, 309.0)):
        for j, dz in enumerate((-10.0, -20.0)):
            P.place(
                "end_screw",
                f"case.end_{side}.screw_{i}{j}",
                S_(xx, "head flush in the outer face"),
                ph(y, "T_END", "read on the corner photo; the left end of the Premium Edition agrees", 2.0),
                zz(dz, "read on the corner photo", 1.2, "T_END"),
                parent=f"case.end_{side}",
                face=side,
            )
TOPSCREWS = [
    ("mixer_upper", 262.3, 7.0),
    ("mixer_upper", 390.0, 7.0),
    ("mixer_upper", 262.3, 150.2),
    ("mixer_upper", 390.0, 150.2),
] + [("gold", mx(u), my(v)) for u, v in ((5.5, 5.6), (132.6, 5.6), (5.4, 114.6), (132.6, 114.6))]
for i, (pl, x, y) in enumerate(TOPSCREWS):
    P.place(
        "plate_screw",
        f"plate.{pl}.screw_{i + 1}",
        S_(x, "centre of the head", 0.5),
        S_(y, "centre of the head", 0.5),
        est(Hf - 1.38, "head flush with the plate", 0.4),
        parent="plate." + pl,
        face="top",
    )
HOLES = [
    (624, 238),
    (1284, 322),
    (1008, 516),
    (328, 486),
    (322, 824),
    (966, 868),
    (382, 1414),
    (932, 1414),
    (1486, 1416),
    (2110, 1416),
    (2668, 1418),
    (2746, 984),
    (2090, 868),
    (2112, 514),
    (2654, 484),
    (2352, 234),
]
HOLE_AT = [(round(637.6 - (u - 107.5) / 4.447, 1), round(13.3 + (v - 150) / 4.455, 1)) for u, v in HOLES]
for i, (x, y) in enumerate(HOLE_AT):
    P.place(
        "base_screw",
        f"case.base_screw_{i + 1}",
        BOT(x, "centre of the hole"),
        BOT(y, "centre of the hole"),
        est(float(LEG) + 8.0, "head at the bottom of a deep hole, depth not visible", 4.0),
        parent="case.base",
        face="bottom",
        note="hole 8.1 mm wide",
    )
for n, x, y, m in (
    ("left_rear", 48.5, 53.0, False),
    ("left_front", 48.5, 261.0, False),
    ("right_rear", 603.5, 53.0, True),
    ("right_front", 603.5, 261.0, True),
):
    P.place(
        "leg",
        "case.leg_" + n,
        BOT(x, "middle of the leg, swung out: foot x 32.9 to 54.3, mirrored on the right"),
        BOT(y, "middle of the leg"),
        0.0,
        parent="case.base",
        mirror=m,
        note="shown swung out; it also folds into its well",
    )
bx, by = lambda u: 637.6 - (u - 107.5) / 4.447, lambda v: 13.3 + (v - 150) / 4.455
P.place(
    "rating_label", "case.rating_label", BOT(bx(1485.7), "middle"), BOT(by(805), "middle"), LEG, face="bottom", parent="case.base"
)
P.place("seal", "case.seal", BOT(bx(1645), "middle"), BOT(by(528), "middle"), LEG, face="bottom", parent="case.base")
P.place("qc_sticker", "case.qc_sticker", BOT(bx(1506), "middle"), BOT(by(944), "middle"), LEG, face="bottom", parent="case.base")
P.place(
    "fader_module",
    "mixer.fader_module",
    S_(326.2, "under the gold plate", 1.5),
    est(253.0, "under the gold plate, between its four screws", 5.0),
    est(Hf - 26.5, "hangs below the plate", 6.0),
    parent="plate.gold",
    note="not visible with the plate on",
)

# ---- decks
TOPS = {}  # how far each key top stands above the top face (corner lights, bars and the print on the keys lie there)


def seen(k, h):
    """a piece read on the straight top picture, its parallax taken off for the height of its top"""
    s = T[k]
    x, y = fl(float(s.x), float(s.y), h)
    return ph(round(x, 2), "S_TOP", f"middle of its outline; {float(s.x) - x:+.2f} of parallax taken off", 0.35), ph(
        round(y, 2), "S_TOP", f"middle of its outline; {float(s.y) - y:+.2f} of parallax taken off", 0.35
    )


def keyput(part, id, at, section, name, **kw):
    TOPS[id] = float(P.parts[part]["size"]["h"])
    P.put(part, id, seen(at, TOPS[id]) if isinstance(at, str) else at, section, name, **kw)


def lens(part, id, at, section, name, **kw):
    TOPS[id] = 0.06
    P.put(part, id, at, section, name, z_base=round(Hf - float(P.parts[part]["size"]["h"]) + 0.05, 2), **kw)


MODES = ("hot cue 1", "loop 2", "stems 3", "sampler 4")
PADC = ("#4a74ff", "#19b6ff", "#1fd08a", "#4ee79b", "#ff5c6c", "#e569ff", "#ff9c6a", "#ffdf73")
PLX, PLY = dict(left=116.4, right=506.1), 114.5
CUE = dict(left=48, right=0)
for i, (n, dx) in enumerate(DECKS):
    S, N, G_ = f"deck_{n}", f"{n} deck", f"deck_{n}"
    at = (S_(PLX[n], "circle fit of the opening", 0.2), S_(PLY, "circle fit of the opening", 0.2))
    P.put(
        "platter",
        f"{S}.platter",
        at,
        S,
        f"Platter, {N}",
        z_base=Hf,
        vinyl_rpm="33 1/3 / 45",
        manual_ref="p.15",
        note="turned as on the top picture; it is free to turn",
    )
    zp = Hf + float(HP)
    P.put(
        "platter_disc",
        f"{S}.platter_disc",
        at,
        S,
        f"Hub disc of the bare platter, {N}",
        z_base=round(zp - 0.35, 2),
        inside=True,
        hidden_by="slipmat",
    )
    P.put("spindle", f"{S}.spindle", at, S, f"Spindle, {N}", z_base=zp, inside=True)
    P.put("slipmat", f"{S}.slipmat", at, S, f"Slipmat, {N}", z_base=round(zp, 2), inside=True)
    P.put("record", f"{S}.record", at, S, f"Control disc, {N}", z_base=round(zp + float(HM), 2), inside=True)
    P.put(
        "record_label",
        f"{S}.record_label",
        at,
        S,
        f"Label of the control disc, {N}",
        z_base=round(zp + float(HM) + 1.3, 2),
        inside=True,
        rot_deg=CUE[n],
        note="white cue line at %d degrees from the rear" % CUE[n],
    )
    bat = (
        S_(230.3 + dx + (0.05 if n == "right" else 0), "middle of the light ring", 0.4),
        S_(22.9, "middle of the light ring", 0.4),
    )
    P.put(
        "browser_ring",
        f"{S}.browser_ring",
        bat,
        S,
        f"Light ring of the browse encoder, {N}",
        z_base=round(Hf - 0.1, 2),
        inside=True,
        light="#ff2338",
    )
    P.put("enc_browser", f"{S}.browser", bat, S, f"Browse encoder, {N}", manual_ref="p.23")
    keyput(
        "key_21_tri",
        f"{S}.assist_prep",
        f"{S}.assist_prep",
        S,
        f"ASSIST / PREP, {N}",
        cap_text="assist / prep",
        label="assist / prep",
    )
    keyput("key_21", f"{S}.back", f"{S}.back", S, f"BACK, {N}", cap_text="back", label="back")
    keyput(
        "key_21_tri",
        f"{S}.range",
        f"{S}.range",
        S,
        f"RANGE (shift: keylock), {N}",
        cap_text="range",
        label="range",
        sublabel="keylock",
    )
    tx = 234.6 + dx
    P.put(
        "cap_tempo",
        f"{S}.pitch",
        (S_(tx, "middle of the slot"), S_(155.7, "white line of the cap, the middle of the scale")),
        S,
        f"Tempo fader, {N}",
        label="tempo",
        z_base=Hf,
        slot=dict(x=round(tx, 2), y0=104.8, y1=205.3, w=3.0),
        scale=dict(ticks=25, pitch_mm=4.16),
    )
    keyput("key_shift", f"{S}.shift", f"{S}.shift", S, f"SHIFT, {N}", cap_text="shift", label="shift")
    keyput("key_9_tri", f"{S}.sync", f"{S}.sync", S, f"SYNC, {N}", cap_text="sync", label="sync")
    for j, k in enumerate(("hotcue", "loop", "stems", "sampler")):
        keyput(
            "key_23_tri",
            f"{S}.mode_{k}",
            f"{S}.mode_{k}",
            S,
            f"Pad mode {MODES[j]} (shift: mode {j + 5}), {N}",
            cap_text=MODES[j],
            label=MODES[j],
            sublabel=f"mode {j + 5}",
        )
    keyput("key_cue", f"{S}.cue", f"{S}.cue", S, f"CUE, {N}", cap_text="CUE", label="CUE", light="#ff5a2a")
    keyput("key_play", f"{S}.play", f"{S}.play", S, f"PLAY / PAUSE, {N}", cap_icon="play_pause", light="#22d98a")
    for j in range(8):
        keyput(
            "pad",
            f"{S}.pad{j + 1}",
            f"{S}.pad{j + 1}",
            S,
            f"Pad {j + 1}, {N}",
            print_note="number in the front right corner",
            photo_color=PADC[j],
            light=PADC[j],
        )
    P.put(
        "enc_autoloop",
        f"{S}.autoloop",
        (S_(220.2 + dx + (0.3 if n == "right" else 0), "middle of the knob", 0.4), S_(246.4, "middle of the knob", 0.4)),
        S,
        f"Autoloop encoder, {N}",
        label="autoloop",
    )
    keyput(
        "key_23_tri",
        f"{S}.loop_in",
        f"{S}.loop_in",
        S,
        f"Loop IN (shift: 4 beat), {N}",
        cap_text="in",
        label="in",
        sublabel="4beat",
    )
    keyput("key_23_tri", f"{S}.loop_out", f"{S}.loop_out", S, f"Loop OUT, {N}", cap_text="out", label="out")
    keyput(
        "key_23_tri",
        f"{S}.instrumental",
        f"{S}.instrumental",
        S,
        f"INSTRUMENTAL stem, {N}",
        cap_text="instrumental",
        label="instrumental",
    )
    keyput("key_23_tri", f"{S}.vocal", f"{S}.vocal", S, f"VOCAL stem, {N}", cap_text="vocal", label="vocal")
    keyput(
        "key_23",
        f"{S}.pitch_bend_minus",
        f"{S}.pitch_bend_minus",
        S,
        f"Parameter down, {N}",
        cap_text="◀◀",
        cap_icon="arrows_left",
        group_label="< parameter >",
    )
    keyput(
        "key_23",
        f"{S}.pitch_bend_plus",
        f"{S}.pitch_bend_plus",
        S,
        f"Parameter up, {N}",
        cap_text="▶▶",
        cap_icon="arrows_right",
        group_label="< parameter >",
    )

# ---- mixer
KNOBS = json.load(open(f"{RAW}/work/dots.json"))
NAMES = dict(
    mic_vol=("Microphone volume", "vol"),
    master=("Master volume", "master"),
    cue_mix=("Headphone cue / mix", "cue mix"),
    phones_vol=("Headphone volume", "vol"),
    fx_depth=("FX depth", "depth"),
)
for k, q in KNOBS.items():
    s = k.split(".")[1]
    nm, lab = NAMES.get(s, (f"{s[:-2].capitalize()}, channel {s[-1]}", s[:-2]))
    at = (S_(q["x"], "centre of its ring of printed dots", 0.25), S_(q["y"], "centre of its ring of printed dots", 0.25))
    P.put(
        "knob_filter" if s.startswith("filter") else "knob_small",
        k,
        at,
        "mixer",
        nm,
        label=lab,
        scale=dict(dots=len(q["deg"]), r_mm=round(q["r"], 2)),
    )
    if not s.startswith("filter") and s != "fx_depth":
        P.put(
            "knob_light" if s == "mic_vol" else "knob_ring",
            k + "_ring",
            at,
            "mixer",
            nm + (", light ring" if s == "mic_vol" else ", white ring"),
            z_base=Hf,
            inside=True,
        )
for n, xs, y, part, cnt, y0, pitch in (
    ("vu_1", 316.7, 78.7, "channel_window", 9, 48.8, 7.51),
    ("vu_2", 335.7, 78.7, "channel_window", 9, 48.8, 7.51),
    ("master_vu_l", 373.8, 78.75, "master_window", 5, 64.0, 7.52),
    ("master_vu_r", 388.7, 78.75, "master_window", 5, 64.0, 7.52),
):
    cols = ["#ff3a3a", "#ff8a3a", "#ff8a3a"] + ["#23e06a"] * 6 if cnt == 9 else ["#ff3a3a", "#ff8a3a"] + ["#23e06a"] * 3
    lens(
        part,
        "mixer." + n,
        (S_(xs, "middle of the window"), S_(y, "middle of the window")),
        "mixer",
        dict(
            vu_1="Level meter, channel 1",
            vu_2="Level meter, channel 2",
            master_vu_l="Level meter, master left",
            master_vu_r="Level meter, master right",
        )[n],
        leds=dict(columns=[xs], count=cnt, pitch=pitch, y0=y0, w=1.6, d=1.6, colors=cols, shape="round"),
    )
keyput("key_phones", "mixer.master_cue", "mixer.master_cue", "mixer", "Headphone cue, master", cap_icon="headphones")
keyput("key_phones", "mixer.cue_1", "mixer.cue_1", "mixer", "Headphone cue, channel 1", cap_icon="headphones")
keyput("key_phones", "mixer.cue_2", "mixer.cue_2", "mixer", "Headphone cue, channel 2", cap_icon="headphones")
keyput(
    "key_beatmatch",
    "mixer.beatmatch_guide",
    "mixer.beatmatch_guide",
    "mixer",
    "BEATMATCH GUIDE",
    label="beatmatch guide",
    cap_icon="arrows_outward",
    light="#ff2e4d",
)
keyput("key_fx", "mixer.fx_minus", "mixer.fx_minus", "mixer", "FX minus", cap_text="-")
keyput("key_fx", "mixer.fx_plus", "mixer.fx_plus", "mixer", "FX plus", cap_text="+")
for g in (1, 2):
    for j in (1, 2, 3):
        keyput(
            "key_fx_bar",
            f"mixer.fx{g}_{j}",
            f"mixer.fx{g}_{j}",
            "mixer",
            f"FX{g}, effect {j}",
            cap_text=str(j),
            label=str(j),
            group_label=f"fx{g}",
        )
for i, x in ((1, 272.6), (2, 379.5)):
    P.put(
        "paddle_well",
        f"mixer.fx_paddle_{i}_frame",
        (S_(x, "middle of the frame"), S_(174.45, "middle of the frame")),
        "mixer",
        f"Frame of FX paddle {i}",
        inside=True,
    )
    P.put(
        "paddle",
        f"mixer.fx_paddle_{i}",
        (S_(x + 0.15, "middle of the paddle"), S_(174.9, "gold line on its ridge")),
        "mixer",
        f"FX paddle, deck {i}: hold / off / on",
        label="hold",
        sublabel="on",
        z_base=round(Hf - 2.6, 2),
        shows_mm=8.6,
    )
P.put(
    "curve_switch",
    "mixer.xf_curve",
    (S_(mx(69.03), "opening in the gold plate", 0.3), S_(my(40.6), "opening in the gold plate", 0.3)),
    "mixer",
    "Crossfader curve, three positions",
    position="left",
    travel_axis="x",
)
for i, u in ((1, 15.56), (2, 122.62)):
    x = mx(u)
    P.put(
        "cap_channel",
        f"mixer.channel_fader_{i}",
        (S_(x, "middle of the slot in the gold plate", 0.3), S_(my(65.65), "middle of the scale", 0.5)),
        "mixer",
        f"Channel fader {i}",
        slot=dict(x=x, y0=my(44.75), y1=my(87.05), w=3.2),
        scale=dict(ticks=9, pitch_mm=4.7),
    )
P.put(
    "cap_cross",
    "mixer.crossfader",
    (S_(mx(69.12), "middle of the slot in the gold plate", 0.3), S_(my(100.7), "middle of the slot in the gold plate", 0.3)),
    "mixer",
    "Crossfader",
    slot=dict(y=my(100.7), x0=mx(48.25), x1=mx(90.0), w=2.94),
    travel_axis="x",
)

# ---- front
FY = 308.0  # front wall of the case at the height of the sockets
F_ = lambda x, z: (
    ph(x, "T_FRONT", "centre, common solution of the front pictures", 0.6),
    zz(z, "centre, common solution of the front pictures", 0.6, "T_FRONT"),
)
P.put(
    "jack_635_front",
    "front.phones_635",
    F_(373.6, -44.0),
    "front",
    "HEADPHONES OUT, 6.35 mm",
    face="front",
    face_y=FY,
    label="headphones out",
)
P.put("jack_35_front", "front.phones_35", F_(391.45, -44.1), "front", "HEADPHONES OUT, 3.5 mm", face="front", face_y=FY)

# ---- rear: RM = wall of the mixer block, RD = wall of the deck blocks, both on the sunk socket field
RM, RD = 5.0, 12.5
R_ = lambda x, z, how="centre", tol=0.7: (
    ph(x, "T_REAR", how + ", common solution of the rear pictures", tol),
    zz(z, how + ", common solution of the rear pictures", 0.6),
)


def wallpiece(part, id, x, z, y, what):
    a = R_(x, z)
    P.place(part, id, a[0], ph(y, "T_REAR", "the wall it stands in", 1.0), a[1], parent="case.base", face="rear", note=what)


P.put(
    "xlr_rear",
    "rear.master_xlr_r",
    R_(379.3, -41.5),
    "rear",
    "XLR master out, right",
    face="rear",
    face_y=RM,
    label="XLR master out",
    sublabel="(right/left)",
)
P.put("xlr_rear", "rear.master_xlr_l", R_(349.1, -41.5), "rear", "XLR master out, left", face="rear", face_y=RM)
for i, (x, z) in enumerate(((389.2, -31.6), (369.4, -51.6), (359.3, -31.7), (339.3, -51.6))):
    wallpiece("socket_screw", f"rear.xlr_screw_{i + 1}", x, z, RM + 1.0, "in its round recess, about flush with the wall")
wallpiece("rca_recess", "rear.rca_recess", 309.0, -42.15, RM, "sunk into the wall, nothing stands out")
P.put(
    "rca_red",
    "rear.master_rca_r",
    R_(316.4, -41.5),
    "rear",
    "RCA master out, right",
    face="rear",
    face_y=RM + 5.0,
    label="RCA master out",
    sublabel="(right/left)",
    note="face_y is the floor of the oval recess",
)
P.put("rca_white", "rear.master_rca_l", R_(301.25, -41.5), "rear", "RCA master out, left", face="rear", face_y=RM + 5.0)
wallpiece("rca_screw", "rear.rca_screw", 308.9, -41.5, RM + 5.0, "on the floor of the recess")
P.put("jack_635_rear", "rear.mic", R_(274.6, -41.6), "rear", "MIC IN, 6.35 mm", face="rear", face_y=RM, label="mic in")
P.put("usb_b_rear", "rear.usb", R_(236.45, -42.5, "middle of the frame"), "rear", "USB", face="rear", face_y=RD, label="usb")
P.put(
    "power_button", "rear.power", R_(198.1, -43.3, "middle of the frame"), "rear", "Power", face="rear", face_y=RD, label="power"
)
P.put(
    "dc_jack",
    "rear.dc_in",
    R_(165.75, -42.35, "middle of the frame"),
    "rear",
    "DC IN 18.5 V 2.59 A",
    face="rear",
    face_y=RD,
    label="dc in",
    sublabel="18.5V 2.59A",
)
P.put("lock_slot", "rear.lock", R_(614.35, -40.6, "middle of the slot"), "rear", "Lock slot", face="rear", face_y=12.0)

# ---- in the box: written beside the unit, not shown
loose = lambda v: est(v, "loose part, any place", 0)
for part, id, x, y in (
    ("bag", "box.bag", 326, 600),
    ("adapter", "box.adapter", 760, 60),
    ("mains_cable", "box.mains_cable", 760, 200),
    ("usb_cable", "box.usb_cable", 760, 380),
    ("thin_slipmat", "box.thin_slipmat_1", 960, 100),
    ("thin_slipmat", "box.thin_slipmat_2", 960, 300),
):
    P.place(part, id, loose(x), loose(y), 0.0, shown=False, note="accessory in the box")
