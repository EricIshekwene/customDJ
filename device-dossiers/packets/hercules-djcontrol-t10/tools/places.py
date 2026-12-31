# ---------------------------------------------------------------- 5. places
# The drawing puts the left control group 0.57 mm too far to the right: its platter circles stand at x 163.29, but its own tick lines (162.76) and the
# front elevation (162.70) say 162.73; both decks are the same part and their plates lie 589.63 apart, the drawn groups only 589.03.
LSH = -0.57
PLX, PLY = dict(left=162.73, right=752.36), 170.2


def moved(s, dx):
    d = dict(s.d)
    for k in ("x", "x0", "x1"):
        d[k] = s.d[k] + dx
    return Shape(d, s.src, s.tag, s.tol, s.name + (" %+.2f" % dx if dx else ""))


LX = lambda x, n: x + (LSH if n == "left" else LSH + 589.63)  # a reading taken on the left deck of the picture, for deck n
TOPZ = lambda dz, why: est(float(H) + dz, why, 0.6)
yc = drw(176.68, "TOP", "middle of the depth", 0.6)
UND = "underside of the case, on eight pips"
P.place(
    "base_deck_l",
    "case.base_left",
    drw(185.03, "TOP", "middle of x 17.9 to 352.15", 0.5),
    drw(176.5, "S_FRONT", "middle of y 7.5 to 345.5", 1.0),
    GAP,
    note=UND,
)
P.place(
    "base_deck_r",
    "case.base_right",
    drw(764.83, "TOP", "middle of x 597.66 to 932.0", 0.5),
    drw(176.5, "S_FRONT", "as left", 1.0),
    GAP,
    note=UND + "; same moulding as base_left",
)
P.place(
    "base_mixer",
    "case.base_mixer",
    drw(474.91, "TOP", "middle of x 352.15 to 597.66", 0.5),
    ph(168.3, "S_FRONT", "middle of y 4.3 to 332.3", 0.8),
    GAP,
    note=UND + "; same moulding as the deck blocks",
)
BAND = el(33.1 + G, "lower edge of the band, z0 33.1", 0.5)
P.place(
    "deck_housing", "case.housing_left", drw(180.19, "TOP", "middle of x 6.51 to 353.86", 0.6), yc, BAND, parent="case.base_left"
)
P.place(
    "deck_housing",
    "case.housing_right",
    drw(769.83, "TOP", "middle of x 596.15 to 943.5", 0.6),
    yc,
    BAND,
    rot=180,
    parent="case.base_right",
    note="the left housing turned by 180 degrees",
)
P.place(
    "mixer_housing",
    "case.housing_mixer",
    drw(475.0, "TOP", "middle of x 353.86 to 596.15", 0.6),
    drw(177.28, "TOP", "middle of y 1.2 to 353.35", 0.6),
    GAP,
    parent="case.base_mixer",
    note="its rear wall reaches down to the underside of the case; the rest hangs from z0 33.1 up",
)
P.place(
    "top_cover",
    "case.top_cover",
    drw(475.0, "TOP", "middle of the unit", 0.4),
    yc,
    el(float(H) - 2.0, "its top is the deck top", 0.6),
    note="its top face is the deck top",
)
FL = "flush with the deck top (written 0.05 lower so that the print of the cover stays visible in the test build)"
for n, x0, x1, y0, y1, part in (
    ("left_deck", 9.51, 350.87, 4.49, 348.86, "deck_plate"),
    ("right_deck", 599.13, 940.49, 4.49, 348.86, "deck_plate"),
    ("mixer_upper", 354.37, 595.63, 4.48, 123.84, "mixer_plate"),
    ("fx_strip", 354.37, 595.63, 124.35, 165.29, "fx_strip"),
    ("centre", 354.37, 595.63, 165.78, 348.85, "removable_plate"),
):
    P.place(
        part,
        "plate." + n,
        drw((x0 + x1) / 2, "TOP", "middle of x %g to %g" % (x0, x1), 0.6),
        drw((y0 + y1) / 2, "TOP", "middle of y %g to %g" % (y0, y1), 0.6),
        el(float(H) - 1.05, "sheet of 1.0 " + FL, 0.6),
        parent="case.top_cover",
        note=FL,
    )
for n, dx in DECKS:
    P.place(
        "slip_stems_panel",
        f"plate.slip_stems_{n}",
        T["F428"].x + LSH if n == "left" else T["F345"].x,
        T["F428"].y if n == "left" else T["F345"].y,
        el(float(H) - 1.02, FL, 0.6),
        parent=f"plate.{n}_deck",
        note=FL,
    )
    P.place(
        "tempo_frame",
        f"plate.tempo_{n}",
        ph(LX(331.5, n), "S_TOP", "middle of the panel", 0.4),
        ph(189.3, "S_TOP", "middle of y 129 to 249.6", 0.3),
        el(float(H) - 1.42, FL, 0.6),
        parent=f"plate.{n}_deck",
        note=FL,
    )
P.place("end_panel", "case.end_left", drw(3.0, "TOP", "x 0 to 6.0", 0.4), yc, BAND, parent="case.housing_left")
P.place("end_panel", "case.end_right", drw(947.0, "TOP", "x 944 to 950", 0.4), yc, BAND, rot=180, parent="case.housing_right")
for side, xx, face in (("left", 0.0, "left"), ("right", 950.0, "right")):
    for i, y in enumerate((31, 331)):
        for j, z in enumerate((43, 54.5)):
            P.place(
                "end_screw",
                f"case.end_{side}.screw_{i}{j}",
                drw(xx + (0.9 if side == "left" else -0.9), "TOP", "flush in the outer face", 0.5),
                ph(y, "T_END" if side == "right" else "S_ANG", "read on an angled picture", 6),
                ph(z + G, "T_END" if side == "right" else "S_ANG", "read on an angled picture", 2),
                parent=f"case.end_{side}",
                face=face,
            )
SCREWS = [(16.6, 11.2), (342.5, 11.1), (22.9, 74.4), (303.4, 74.4), (22.9, 250.0), (303.2, 250.1), (61.6, 341.5), (277.2, 341.8)]
MSCREWS = [
    ("mixer_upper", 358.1, 11.3),
    ("mixer_upper", 592.2, 11.2),
    ("mixer_upper", 358.2, 119.2),
    ("mixer_upper", 592.3, 118.8),
    ("centre", 358.2, 169.8),
    ("centre", 592.3, 170.1),
    ("centre", 475.2, 227.0),
    ("centre", 358.1, 342.4),
    ("centre", 592.3, 342.4),
]
TOPSCREWS = [(f"{n}_deck", round(LX(x, n), 1), y) for n, dx in DECKS for x, y in SCREWS] + MSCREWS
for i, (pl, x, y) in enumerate(TOPSCREWS):
    P.place(
        "plate_screw",
        f"plate.{pl}.screw_{i + 1}",
        ph(x, "S_TOP", "centre of the dark hole", 0.6),
        ph(y, "S_TOP", "centre of the dark hole", 0.6),
        el(float(H) - 1.35, "head about flush with the plate", 0.5),
        parent="plate." + pl,
        face="top",
    )

U = 0.8312
bx, by = lambda px: 475 - (px - 400) / U, lambda py: 176.5 + (py - 156.5) / U
HOLES = [
    (82, 31),
    (206.4, 30.8),
    (40.2, 113.8),
    (222.8, 143.2),
    (39.8, 197),
    (80.8, 280.2),
    (205.4, 280.6),
    (302, 43.2),
    (493.8, 43.2),
    (397.6, 109.8),
    (397.6, 197.4),
    (301.4, 268.2),
    (493.8, 268.6),
    (590, 30.4),
    (715.8, 30.4),
    (758.2, 114),
    (573.2, 143.2),
    (758.4, 197.8),
    (590.6, 281.4),
    (716.8, 281.4),
]
for i, (u, v) in enumerate(HOLES):
    x = bx(u)
    P.place(
        "base_screw",
        f"case.base_screw_{i + 1}",
        ph(x, "T_BOT", "centre of the hole", 1.0),
        ph(by(v), "T_BOT", "centre of the hole", 1.0),
        est(G + 8.0, "head at the bottom of a deep hole, depth not visible", 4.0),
        parent="case.base_left" if x < 352 else "case.base_right" if x > 598 else "case.base_mixer",
        face="bottom",
        note="hole 9.6 mm wide",
    )
for i, (x, y, r) in enumerate(((178.6, 65.6, 0), (178.6, 274.9, 0), (771.4, 65.6, 180), (771.4, 274.9, 180))):
    n = ("left_rear", "left_front", "right_rear", "right_front")[i]
    P.place(
        "leg",
        f"case.leg_{n}",
        ph(x, "T_BOT", "middle of the folded leg: hinge at the outer end of its well", 1.5),
        ph(y, "T_BOT", "middle of the leg", 1.0),
        ph(G + 20.1, "T_BOT", "folded: its visible face lies about flush with the underside; the foot is the deepest point", 1.0),
        rot=r,
        parent="case.base_left" if x < 400 else "case.base_right",
        face="bottom",
        note="folded: the piece hangs from this height down to the underside; swung out by 120 degrees its foot stands 34.8 below the case",
    )
for i, x in enumerate((129.7, 360.7, 594.1, 823.9)):
    for j, y in enumerate((92.0, 258.9)):
        P.place(
            "pip",
            f"case.pip_{i + 1}{'rf'[j]}",
            ph(x, "T_BOT", "small round dot", 1.0),
            ph(y, "T_BOT", "small round dot", 1.0),
            GAP,
            face="bottom",
            parent="case.base_left" if x < 352 else "case.base_right" if x > 597.7 else "case.base_mixer",
            note="points down, 0.6 high",
        )
P.place(
    "hatch",
    "case.hatch",
    ph(615.7, "T_BOT", "middle of the square", 1.0),
    ph(175.3, "T_BOT", "middle of the square", 1.0),
    est(G + 1.95, "flush with the underside", 0.4),
    face="bottom",
    parent="case.base_right",
)
P.place(
    "rating_label",
    "case.rating_label",
    ph(477.6, "T_BOT", "middle of the label", 1.0),
    ph(175.8, "T_BOT", "middle of the label", 1.0),
    GAP,
    face="bottom",
    parent="case.base_mixer",
)
P.place(
    "induxfader_module",
    "mixer.induxfader_module",
    ph(475.0, "S_TOP", "under the crossfader slot", 1.5),
    ph(322.6, "S_TOP", "under the crossfader slot", 1.5),
    est(float(H) - 2.0 - 45.0, "hangs under the centre plate; size of the Innofader that fits there", 8.0),
    parent="plate.centre",
    note="not visible; space only",
)

# ---- decks
TR = lambda a, b: {"left": moved(T[a], LSH), "right": T[b]}
TOPS = {}  # how far each key top stands above the top face (the light bars and the print on the keys lie there)


def keyput(part, id, at, section, name, top=None, **kw):
    """a key: top = how much of it shows above the plate; the same cap may be set deeper (z_base)"""
    full = float(P.parts[part]["size"]["h"])
    TOPS[id] = top = full if top is None else top
    if abs(top - full) > 0.01:
        kw.update(z_base=round(float(H) - (full - top), 2), shows_mm=top)
    P.put(part, id, at, section, name, **kw)


def lens(part, id, at, section, name, **kw):
    """a window that lies flush in its opening"""
    TOPS[id] = 0.06
    P.put(part, id, at, section, name, z_base=round(float(H) - float(P.parts[part]["size"]["h"]) + 0.05, 2), **kw)


def bar(id, at, section, name, dy=2.7, part="led_bar_w", color=OFF, src="S_TOP"):
    x, y = (at.x, at.y) if isinstance(at, Shape) else at
    P.put(
        part,
        id + "_light",
        (ph(float(x), src, "middle of the key", 0.6), ph(float(y) + dy, src, "bar in front of the middle of the key", 0.6)),
        section,
        name + ", light bar",
        z_base=round(float(H) + TOPS[id] - 0.26, 2),
        inside=True,
        light=color,
        on=id,
    )


for n, dx in DECKS:
    S, N = f"deck_{n}", f"{n} deck"
    a = {
        k: v[n]
        for k, v in dict(
            prepare=TR("F446", "F416"),
            back=TR("F445", "F415"),
            range=TR("F444", "F414"),
            window=TR("F443", "F413"),
            prev=TR("F432", "F368"),
            next=TR("F433", "F369"),
            slip=TR("F423", "F322"),
            vocal=TR("F425", "F324"),
            instr=TR("F424", "F323"),
            shift=TR("F426", "F343"),
            sync=TR("F431", "F367"),
            cue=TR("F429", "F346"),
            play=TR("F430", "F347"),
            align=TR("F427", "F344"),
        ).items()
    }
    px, py = drw(PLX[n], "TOP+EL_F", "tick lines of the plate and front elevation", 0.35), drw(
        PLY, "TOP", "tick lines and circles", 0.35
    )
    # platter group
    P.put(
        "platter",
        f"{S}.platter",
        (px, py),
        S,
        f"Platter, {N}",
        z_base=float(H),
        rot_deg=40.8 if n == "left" else -66.8,
        vinyl_rpm="33 1/3 / 45",
        manual_ref="p.18",
        note="turned as on the drawing: first finger slot at this angle; it is free to turn",
    )
    P.put(
        "platter_ring",
        f"{S}.platter_ring",
        (px, py),
        S,
        f"Light ring round the platter, {N}",
        z_base=round(float(H) - 1.15, 2),
        inside=True,
        light="#f4f6ff",
    )
    zp = float(H) + float(HP)
    P.put(
        "platter_disc",
        f"{S}.platter_disc",
        (px, py),
        S,
        f"Centre disc of the bare platter, {N}",
        z_base=round(zp - 0.45, 2),
        inside=True,
        hidden_by="slipsheet",
    )
    P.put("spindle", f"{S}.spindle", (px, py), S, f"Spindle, {N}", z_base=zp, inside=True)
    P.put("slipsheet", f"{S}.slipsheet", (px, py), S, f"Slipsheet, {N}", z_base=round(zp, 2), inside=True)
    P.put("slipmat", f"{S}.slipmat", (px, py), S, f"Slipmat, {N}", z_base=round(zp + float(HS), 2), inside=True)
    P.put("record", f"{S}.record", (px, py), S, f"Control disc, {N}", z_base=round(zp + float(HS) + float(HM), 2), inside=True)
    P.put(
        "record_label",
        f"{S}.record_label",
        (px, py),
        S,
        f"Label of the control disc, {N}",
        z_base=round(zp + float(HS) + float(HM) + float(HR) - 0.05, 2),
        inside=True,
    )
    # browser
    bxy = (
        ph(
            320.35 if n == "left" else 909.98,
            "S_TOP",
            "middle of the light ring; the drawing says %.1f" % (321.0 if n == "left" else 910.6),
            0.5,
        ),
        ph(33.75, "S_TOP", "middle of the light ring", 0.4),
    )
    P.put(
        "browser_ring",
        f"{S}.browser_ring",
        bxy,
        S,
        f"Light ring of the browser encoder, {N}",
        z_base=round(float(H) - 0.55, 2),
        inside=True,
        light="#f0607a",
    )
    P.put(
        "browser_disc",
        f"{S}.browser_disc",
        bxy,
        S,
        f"Black disc under the browser encoder, {N}",
        z_base=round(float(H) - 0.5, 2),
        inside=True,
    )
    P.put("enc_browser", f"{S}.browser", bxy, S, f"Browser encoder, {N}", manual_ref="p.28")
    # keys right of the platter
    keyput("key_256", f"{S}.prepare", a["prepare"], S, f"PREPARE, {N}", cap_text="prepare", label="prepare")
    keyput("key_256", f"{S}.back", a["back"], S, f"BACK, {N}", cap_text="back", label="back")
    keyput(
        "key_256_bar",
        f"{S}.range",
        a["range"],
        S,
        f"RANGE (shift: keylock), {N}",
        cap_text="range",
        label="range",
        sublabel="keylock",
    )
    bar(f"{S}.range", a["range"], S, f"RANGE, {N}", color="#6dbe7a")
    lens("tempo_window", f"{S}.tempo_window", a["window"], S, f"Tempo window, {N}", cap_text="tempo", label="tempo")
    P.put(
        "cap_tempo",
        f"{S}.tempo",
        (
            ph(LX(331.6, n), "S_TOP", "middle of the slot", 0.4),
            ph(189.4, "S_TOP", "middle of the cap; its white line stands at 189.1, the middle of the scale", 0.5),
        ),
        S,
        f"Tempo fader, {N}",
        label="tempo",
        z_base=round(float(H) - 0.3, 2),
        shows_mm=12.8,
        slot=dict(x=round(LX(331.6, n), 2), y0=139.6, y1=239.3, w=2.8),
        scale=dict(ticks=25, pitch_mm=4.14, note="ticks are listed one by one in the prints"),
    )
    for k, x, t, s in (
        ("minus_33", 325.35 if n == "left" else 914.98, "−", "33"),
        ("plus_45", 337.47 if n == "left" else 927.1, "+", "45"),
    ):
        keyput(
            "key_9",
            f"{S}.{k}",
            (
                ph(x, "S_TOP", "key in the picture; the drawing puts it 0.8 to 1.7 further apart", 0.4),
                ph(263.5, "S_TOP", "key in the picture", 0.4),
            ),
            S,
            f"{t} (pitch bend, shift: {s} rpm), {N}",
            top=1.5,
            cap_text=t,
            sublabel=s,
        )
    # slip and stems
    keyput("key_9", f"{S}.slip_prev", a["prev"], S, f"Slip release shorter, {N}", cap_icon="arrow_left", cap_text="<")
    keyput("key_9", f"{S}.slip_next", a["next"], S, f"Slip release longer, {N}", cap_icon="arrow_right", cap_text=">")
    for k, t, c in (("slip", "slip", "#59ba73"), ("vocal", "vocal", "#59ba73"), ("instr", "instrumental", WARM)):
        keyput(
            "key_251_bar",
            f"{S}.{t}",
            a[k],
            S,
            f"{t.upper()}, {N}",
            cap_text=t,
            label=t,
            group_label="stems" if k != "slip" else "slip release",
        )
        bar(f"{S}.{t}", a[k], S, f"{t.upper()}, {N}", color=c)
    # transport
    keyput("key_214", f"{S}.shift", a["shift"], S, f"SHIFT, {N}", cap_text="shift", label="shift")
    keyput("key_9_bar", f"{S}.sync", a["sync"], S, f"SYNC, {N}", cap_text="sync", label="sync")
    bar(f"{S}.sync", a["sync"], S, f"SYNC, {N}", dy=2.9, part="led_bar_s")
    keyput("key_cue", f"{S}.cue", a["cue"], S, f"CUE, {N}", cap_text="cue", label="cue", light="#ff8a2a")
    keyput("key_play", f"{S}.play", a["play"], S, f"PLAY / PAUSE, {N}", cap_icon="play_pause", light="#38e06a")
    lens(
        "align_window",
        f"{S}.align",
        a["align"],
        S,
        f"Align window, {N}",
        cap_text="align",
        label="align",
        light="#38e06a",
        rot_deg=0 if n == "left" else 180,
    )

# ---- mixer: knobs
RINGS = json.load(open(f"{RAW}/work/dotrings.json"))
ring_at = lambda x, y: min(
    (RINGS.values() if isinstance(RINGS, dict) else RINGS), key=lambda q: math.hypot(q["x"] - x, q["y"] - y)
)
KN = [
    ("gain_1", 387.25, 17.15, "Gain, channel 1", "gain"),
    ("aux", 387.25, 47.26, "AUX level", "aux"),
    ("mic", 387.25, 76.99, "MIC level", "mic"),
    ("mic_tone", 387.25, 107.39, "MIC tone, low to high", "mic tone"),
    ("high_1", 429.05, 16.91, "High, channel 1", "high"),
    ("mid_1", 429.05, 47.05, "Mid, channel 1", "mid"),
    ("low_1", 429.05, 76.99, "Low, channel 1", "low"),
    ("master", 474.99, 17.17, "Master level", "master"),
    ("booth", 474.99, 39.61, "Booth level", "booth"),
    ("sampler", 475.08, 61.54, "Sampler level", "sampler"),
    ("high_2", 521.03, 16.91, "High, channel 2", "high"),
    ("mid_2", 521.03, 47.04, "Mid, channel 2", "mid"),
    ("low_2", 521.03, 76.99, "Low, channel 2", "low"),
    ("gain_2", 563.09, 17.16, "Gain, channel 2", "gain"),
    ("cue_mix", 563.09, 47.03, "Headphone cue / mix", "cue mix"),
    ("phones_vol", 563.11, 76.89, "Headphone volume", "vol"),
    ("fx_depth", 475.10, 136.04, "FX depth", "depth"),
]
KNOBS = {}
for k, x, y, nm, lab in KN:
    q = ring_at(x, y)
    KNOBS["mixer." + k] = q
    at = (
        ph(q["x"], "S_TOP", "centre of its ring of printed dots", 0.3),
        ph(q["y"], "S_TOP", "centre of its ring of printed dots", 0.3),
    )
    P.put(
        "knob_small",
        "mixer." + k,
        at,
        "fx" if k == "fx_depth" else "mixer",
        nm,
        label=lab,
        scale=dict(dots=11, r_mm=round(q["r"], 2)),
    )
    lit = k in ("aux", "mic")
    P.put(
        "knob_light" if lit else "knob_ring",
        f"mixer.{k}_ring",
        at,
        "fx" if k == "fx_depth" else "mixer",
        nm + (", light ring" if lit else ", white ring"),
        z_base=float(H),
        inside=True,
    )
for k, x, y, nm in (("filter_1", 429.05, 107.39, "Filter, channel 1"), ("filter_2", 520.82, 107.39, "Filter, channel 2")):
    q = ring_at(x, y)
    KNOBS["mixer." + k] = q
    P.put(
        "knob_filter",
        "mixer." + k,
        (
            ph(q["x"], "S_TOP", "centre of its ring of printed dots", 0.3),
            ph(q["y"], "S_TOP", "centre of its ring of printed dots", 0.3),
        ),
        "mixer",
        nm,
        label="filter",
        scale=dict(dots=11, r_mm=round(q["r"], 2)),
    )
for k, f, nm in (("usb_1", "F316", "USB source, channel 1"), ("usb_2", "F318", "USB source, channel 2")):
    s = T[f]
    P.put("usb_switch_well", f"mixer.{k}_frame", s, "mixer", nm + ", frame", z_base=round(float(H) - 0.9, 2), inside=True)
    P.put(
        "usb_switch",
        f"mixer.{k}",
        (
            ph(
                float(s.x) + (-1.1 if k == "usb_1" else 1.1),
                "S_TOP",
                "nub in the picture, 1.1 beside the middle of the pill",
                0.4,
            ),
            s.y,
        ),
        "mixer",
        nm,
        label="USB 1·2",
        position="USB 1 (left)" if k == "usb_1" else "USB 2 (right)",
        travel_axis="x",
        z_base=round(float(H) - 0.9, 2),
        pill_middle_x=round(float(s.x), 2),
    )
keyput(
    "key_251_bar",
    "mixer.sampler_fx",
    T["F320"],
    "mixer",
    "SAMPLER FX",
    top=1.1,
    cap_text="sampler fx",
    label="sampler fx",
    light=WARM,
)
bar("mixer.sampler_fx", T["F320"], "mixer", "SAMPLER FX", color=WARM)
keyput(
    "key_214_phones", "mixer.phones_master", T["F326"], "mixer", "Headphone cue, master", cap_icon="headphones", label="master"
)
keyput("key_214_phones", "mixer.phones_1", T["F328"], "mixer", "Headphone cue, channel 1", cap_icon="headphones")
keyput("key_214_phones", "mixer.phones_2", T["F364"], "mixer", "Headphone cue, channel 2", cap_icon="headphones")
for k, f, lab in (
    ("filter", "F357", "filter"),
    ("reverb", "F359", "reverb"),
    ("dub_echo", "F379", "dub echo"),
    ("noise", "F358", "noise"),
):
    keyput("key_9_bar", f"mixer.cfx_{k}", T[f], "mixer", f"Channel FX: {lab}", label=lab, group_label="channel fx")
    bar(f"mixer.cfx_{k}", T[f], "mixer", f"Channel FX: {lab}", dy=2.9, part="led_bar_s")

# ---- FX strip
for i, x, xi, xo in ((1, 374.5, 368.56, 380.68), (2, 575.6, 569.26, 581.44)):
    at = (
        ph(
            x,
            "S_ANG",
            "knob and ring in the angled and the straight picture; the drawing says %.1f" % (375.4 if i == 1 else 574.8),
            0.4,
        ),
        ph(136.9, "S_ANG", "knob and ring", 0.4),
    )
    P.put(
        "autoloop_ring",
        f"fx.autoloop_{i}_ring",
        at,
        "fx",
        f"Light ring of the autoloop encoder, deck {i}",
        z_base=float(H) - 0.2,
        inside=True,
        light="#eafff0",
    )
    P.put("enc_autoloop", f"fx.autoloop_{i}", at, "fx", f"Autoloop encoder, deck {i}", label="autoloop", sublabel="loop move")
    for t, xx in (("in", xi), ("out", xo)):
        keyput(
            "key_9_loop",
            f"fx.loop_{t}_{i}",
            (ph(xx, "S_TOP", "key in the picture", 0.3), ph(157.1, "S_TOP", "key in the picture", 0.3)),
            "fx",
            f"Loop {t}, deck {i}",
            cap_text=t,
            label=t,
        )
for i, f in ((1, "F387"), (2, "F391")):
    at = (T[f].x, ph(144.95, "S_TOP", "middle of the frame, y 131.4 to 158.5", 0.4))
    P.put("paddle_well", f"fx.paddle_{i}_frame", at, "fx", f"Frame of FX paddle {i}", inside=True)
    P.put(
        "paddle",
        f"fx.paddle_{i}",
        (T[f].x, ph(145.15, "S_ANG", "middle of the ridge", 0.4)),
        "fx",
        f"FX paddle, deck {i}: hold / off / on",
        label="hold",
        sublabel="on",
        z_base=round(float(H) - 2.6, 2),
        shows_mm=9.1,
    )
for t, k, x in (("−", "beat_minus", 432.96), ("+", "beat_plus", 448.18)):
    keyput(
        "key_9",
        f"fx.{k}",
        (ph(x, "S_TOP", "key in the picture", 0.3), ph(135.75, "S_TOP", "key in the picture", 0.3)),
        "fx",
        f"FX beat {t}",
        top=1.1,
        cap_text=t,
        group_label="beat",
    )
keyput(
    "key_tap", "fx.tap", (ph(508.8, "S_TOP", "key in the picture", 0.3), T["F375"].y), "fx", "TAP", cap_text="tap", label="tap"
)
for i, x in enumerate((433.05, 448.31, 463.53, 486.30, 501.29, 516.54)):
    keyput(
        "key_9_bar",
        f"fx.fx_{i + 1}",
        (ph(x, "S_TOP", "key in the picture", 0.3), ph(153.65, "S_TOP", "key in the picture", 0.3)),
        "fx",
        f"FX {i + 1}",
        cap_text=str(i + 1),
        label=str(i + 1),
    )
    bar(f"fx.fx_{i + 1}", (x, 153.65), "fx", f"FX {i + 1}", dy=2.9, part="led_bar_s")

# ---- centre plate
MODES = ("hot cue 1", "loop 2", "stems 3", "sampler 4")
PADC = (("#82c1ff", "#83ffff", "#88ffc7", "#b7fbc5"), ("#ff99b6", "#fec5ff", "#ffdeaa", "#fffebe"))
for i, mk, pk in (
    (1, ("F327", "F329", "F330", "F331"), (("F332", "F333", "F334", "F335"), ("F336", "F337", "F338", "F339"))),
    (2, ("F340", "F341", "F342", "F348"), (("F349", "F350", "F351", "F352"), ("F353", "F354", "F355", "F356"))),
):
    for j, f in enumerate(mk):
        c = WARM if j == 0 else OFF
        keyput(
            "key_214_bar",
            f"pads_{i}.mode_{j + 1}",
            T[f],
            f"pads_{i}",
            f"Pad mode {MODES[j]} (shift: mode {j + 5}), deck {i}",
            cap_text=MODES[j],
            label=MODES[j],
            sublabel=f"mode {j + 5}",
            light=c,
        )
        bar(f"pads_{i}.mode_{j + 1}", T[f], f"pads_{i}", f"Pad mode {MODES[j]}, deck {i}", color=c)
    for r in (0, 1):
        for j, f in enumerate(pk[r]):
            keyput(
                "pad",
                f"pads_{i}.pad_{r * 4 + j + 1}",
                T[f],
                f"pads_{i}",
                f"Pad {r * 4 + j + 1}, deck {i}",
                photo_color=PADC[r][j],
                light=PADC[r][j],
            )
    for t, k, x in (("<", "prev", 368.57 if i == 1 else 569.0), (">", "next", 380.62 if i == 1 else 581.07)):
        keyput(
            "key_9",
            f"pads_{i}.param_{k}",
            (ph(x, "S_TOP", "key in the picture", 0.3), ph(238.0, "S_TOP", "key in the picture", 0.3)),
            f"pads_{i}",
            f"Pad parameter {k}, deck {i}",
            top=1.1,
            cap_text=t,
            cap_icon="arrow_left" if t == "<" else "arrow_right",
            group_label="parameters",
        )
keyput("key_251", "mixer.shift", T["F321"], "mixer", "SHIFT, mixer", cap_text="shift", label="shift")
keyput(
    "key_beatmatch",
    "mixer.beatmatch",
    T["F325"],
    "mixer",
    "BEATMATCH GUIDE",
    label="beatmatch guide",
    cap_icon="arrows_outward",
    cap_text="<  >",
    light="#dd4d41",
)
lens(
    "vu_window",
    "mixer.level_meter",
    T["F402"],
    "mixer",
    "Level meter: channel 1, master left and right, channel 2",
    label="1 master 2",
    leds=dict(
        columns=[464.91, 471.94, 477.95, 484.94],
        count=9,
        pitch=5.555,
        y0=246.97,
        w=1.3,
        d=1.3,
        colors=["#ff4a3a", "#ff9a3a", "#ff9a3a"] + ["#35e07a"] * 6,
        shape="round",
    ),
)
for i, x, y in ((1, 435.1, 265.6), (2, 514.98, 260.2)):
    P.put(
        "cap_channel",
        f"mixer.fader_{i}",
        (ph(x, "S_TOP", "middle of the slot", 0.3), ph(y, "S_ANG", "white line of the cap in the picture", 0.5)),
        "mixer",
        f"Channel fader {i}",
        slot=dict(x=x, y0=245.2, y1=286.9, w=3.0),
        scale=dict(ticks=9, pitch_mm=4.675, note="ticks are listed one by one in the prints"),
    )
P.put(
    "cap_cross",
    "mixer.crossfader",
    (ph(475.1, "S_FRONT", "middle of the travel", 0.4), ph(323.0, "S_TOP", "middle of the cap; angled picture 322.9", 0.5)),
    "mixer",
    "Crossfader (InduXfader)",
    label="INDUXFADER",
    slot=dict(y=322.7, x0=454.1, x1=496.2, w=2.6),
    travel_axis="x",
)

# ---- front
FY = 332.3
FF = lambda x, z, how, tol=0.3: (ph(x, "S_FRONT", how, tol), fz(z, "S_FRONT", how, 0.5))
P.put(
    "knob_front",
    "front.cut_lag",
    FF(378.54, 19.25, "centre of its ring of dots"),
    "front",
    "Crossfader CUT-LAG, min to max",
    face="front",
    face_y=FY,
    label="CUT-LAG",
    scale=dict(dots=11, r_mm=9.07),
)
RG = FF(378.54, 19.25, "centre of its ring of dots")
P.place(
    "knob_front_ring",
    "front.cut_lag_ring",
    RG[0],
    ph(FY, "S_FRONT", "the recess wall", 0.5),
    RG[1],
    parent="front.cut_lag",
    face="front",
    note="CUT-LAG, white ring round the foot of the knob",
)
RW = FF(405.78, 19.25, "middle of the oval")
P.place(
    "reverse_well",
    "front.reverse_recess",
    RW[0],
    ph(FY, "S_FRONT", "the recess wall", 0.5),
    RW[1],
    parent="case.base_mixer",
    face="front",
    note="REVERSE: sunk into the recess wall, nothing stands out",
)
P.put(
    "reverse_switch",
    "front.reverse",
    FF(403.3, 19.25, "left position; the middle of the oval is 405.78", 0.8),
    "front",
    "Crossfader REVERSE, no / yes",
    face="front",
    face_y=FY - 3.0,
    label="REVERSE",
    position="no (left)",
    travel_axis="x",
)
P.put(
    "knob_front",
    "front.curve",
    FF(447.39, 19.28, "centre of its ring of dots"),
    "front",
    "Crossfader CURVE, slow to fast",
    face="front",
    face_y=FY,
    label="CURVE",
    scale=dict(dots=11, r_mm=9.07),
)
RG = FF(447.39, 19.28, "centre of its ring of dots")
P.place(
    "knob_front_ring",
    "front.curve_ring",
    RG[0],
    ph(FY, "S_FRONT", "the recess wall", 0.5),
    RG[1],
    parent="front.curve",
    face="front",
    note="CURVE, white ring round the foot of the knob",
)
P.put(
    "feeling_wheel",
    "front.feeling",
    (
        ph(475.5, "S_FRONT", "middle of the rim that shows below the band", 1.5),
        est(33.1 - 1.0 + 12.0 + G, "its rim shows about 1 mm below the band; the diameter is an estimate", 4.0),
    ),
    "front",
    "Crossfader FEELING, light to heavy",
    face="front",
    face_y=339.2,
    label="FEELING XFADER",
    note="only the lower rim shows, in a slot in the underside of the band",
)
P.put(
    "jack_635_front",
    "front.phones_635",
    FF(545.19, 19.0, "centre"),
    "front",
    "HEADPHONES OUT, 6.35 mm",
    face="front",
    face_y=FY,
    label="HEADPHONES OUT",
)
P.put("jack_35_front", "front.phones_35", FF(562.83, 18.9, "centre"), "front", "HEADPHONES OUT, 3.5 mm", face="front", face_y=FY)

# ---- rear
RY, RD = 1.3, 9.7
RR = lambda x, z, how="centre", tol=0.6: (
    drw(x, "EL_R", how + " on the rear elevation; the straight rear picture agrees within 0.9", tol),
    drw(z + G, "EL_R", how + ", counted from the underside, plus 0.6", 0.5),
)
P.put(
    "jack_635_rear",
    "rear.booth_r",
    RR(572.81, 18.38),
    "rear",
    "BOOTH OUT, right",
    face="rear",
    face_y=RY,
    label="BOOTH OUT",
    sublabel="balanced",
)
P.put("jack_635_rear", "rear.booth_l", RR(552.71, 18.38), "rear", "BOOTH OUT, left", face="rear", face_y=RY)
P.put(
    "xlr_rear",
    "rear.master_xlr_r",
    RR(524.6, 24.03),
    "rear",
    "MASTER OUT, XLR right",
    face="rear",
    face_y=RY,
    label="MASTER OUT",
    sublabel="balanced",
)
P.put("xlr_rear", "rear.master_xlr_l", RR(497.0, 24.03), "rear", "MASTER OUT, XLR left", face="rear", face_y=RY)
wallpiece = lambda part, id, at, y, parent, what: P.place(
    part,
    id,
    at[0],
    ph(y, "S_REAR", "the wall it is sunk into", 0.6),
    at[1],
    parent=parent,
    face="rear",
    note=what + ": sunk into the wall, nothing stands out",
)
wallpiece(
    "rca_recess",
    "rear.master_rca_recess",
    RR(458.6, 18.1, "middle of the oval"),
    RY,
    "case.housing_mixer",
    "MASTER OUT, RCA recess",
)
P.put(
    "rca_red",
    "rear.master_rca_r",
    RR(466.1, 18.1),
    "rear",
    "MASTER OUT, RCA right",
    face="rear",
    face_y=RY + 5.0,
    sublabel="unbalanced",
    note="face_y is the floor of the oval recess; the socket ends level with the wall, y 1.3",
)
P.put("rca_white", "rear.master_rca_l", RR(451.02, 18.1), "rear", "MASTER OUT, RCA left", face="rear", face_y=RY + 5.0)
P.put(
    "combo_rear",
    "rear.mic",
    RR(425.7, 26.6),
    "rear",
    "MIC IN, XLR / 6.35 mm combo",
    face="rear",
    face_y=RY,
    label="MIC IN",
    sublabel="balanced",
)
wallpiece(
    "rca_recess", "rear.aux_recess", RR(381.59, 18.15, "middle of the oval"), RY, "case.housing_mixer", "AUX IN, RCA recess"
)
P.put(
    "rca_red",
    "rear.aux_r",
    RR(389.13, 18.15),
    "rear",
    "AUX IN, right",
    face="rear",
    face_y=RY + 5.0,
    label="AUX IN",
    sublabel="unbalanced",
)
P.put("rca_white", "rear.aux_l", RR(374.04, 18.15), "rear", "AUX IN, left", face="rear", face_y=RY + 5.0)
wallpiece("usb_recess", "rear.usb_recess", RR(326.85, 13.07, "middle of the oval"), RD, "case.base_left", "USB, recess")
P.put("usb_c_rear", "rear.usb_2", RR(334.3, 13.1), "rear", "USB 2 (USB-C)", face="rear", face_y=RD + 2.0, label="USB2")
P.put("usb_c_rear", "rear.usb_1", RR(319.3, 13.1), "rear", "USB 1 (USB-C)", face="rear", face_y=RD + 2.0, label="USB1")
P.put("power_rocker", "rear.power", RR(291.15, 16.54), "rear", "Power switch", face="rear", face_y=RD, label="POWER")
P.put(
    "dc_jack",
    "rear.dc_in",
    RR(265.08, 17.03),
    "rear",
    "DC-IN 18.5 V 2.59 A",
    face="rear",
    face_y=RD,
    label="DC-IN",
    sublabel="18.5V 2.59A",
)
P.put("lock_slot", "rear.lock", RR(233.1, 18.2, "middle of the slot", 0.5), "rear", "Lock slot", face="rear", face_y=RD)
for i, (x, z, p) in enumerate(
    (
        (534.5, 34.1, "master_xlr_r"),
        (514.7, 14.3, "master_xlr_r"),
        (507.0, 34.1, "master_xlr_l"),
        (487.2, 14.3, "master_xlr_l"),
        (435.9, 38.4, "mic"),
        (415.9, 15.1, "mic"),
    )
):
    P.place(
        "socket_screw",
        f"rear.{p}.screw_{i + 1}",
        ph(x, "S_REAR", "centre of the head", 0.4),
        ph(RY + 1.0, "S_REAR", "in its round recess, head about flush with the socket wall", 0.6),
        fz(z, "S_REAR", "centre of the head", 0.5),
        parent="rear." + p,
        face="rear",
    )
for n, x, z in (("master", 458.7, 18.4), ("aux", 381.6, 18.3)):
    P.place(
        "rca_screw",
        f"rear.{n}_rca_screw",
        ph(x, "S_REAR", "centre of the head", 0.4),
        ph(RY + 5.0, "T_REAR", "on the floor of the recess", 1.5),
        fz(z, "S_REAR", "centre of the head", 0.5),
        parent=f"rear.{n}_rca_recess" if n == "master" else "rear.aux_recess",
        face="rear",
    )
