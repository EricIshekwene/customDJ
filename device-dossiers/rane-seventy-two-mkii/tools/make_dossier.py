"""Build dossier.json for the 2-channel battle mixer (id rane-seventy-two-mkii).
usage: python3 -I tools/make_dossier.py            (run from the device folder; writes dossier.json)
All top positions come from the user guide v1.4 p.4 vector drawing (tools/p4_shapes.py, tools/raster_shapes.py),
face positions from p.7 / p.8 (tools/face_shapes.py); heights from the maker's side render; see REPORT.md."""
import json, math, os, datetime

GUIDE = "raw/manuals/seventy-two-mkii-user-guide-v1.4.pdf"
P4, P7, P8 = GUIDE + "#page=4", GUIDE + "#page=7", GUIDE + "#page=8"
P5, P6 = GUIDE + "#page=5", GUIDE + "#page=6"
P102, P103 = GUIDE + "#page=102", GUIDE + "#page=103"
ZTOP = "raw/photos-retailer/zzounds-rane-seventy-two-mkii-top-down-HiRes.jpg"
ZSIDE = "raw/photos-retailer/zzounds-rane-seventy-two-mkii-side-left-HiRes.jpg"
ZFRONT = "raw/photos-retailer/zzounds-rane-seventy-two-mkii-side-front-HiRes.jpg"
ZREAR = "raw/photos-retailer/zzounds-rane-seventy-two-mkii-side-back-HiRes.jpg"
DJTT = "raw/photos-other/djtt-review-top-real-unit.jpg"
RANE = "raw/pages/rane-com-seventy-two-mk2.txt"
RANE0 = "raw/pages/rane-com-seventy-two-original.txt"
FAQ0 = "raw/pages/rane-support-rs-faq.txt"
PARTS = "raw/pages/internals-instrumentalparts-seventy-two-mkii-parts.txt"
PARTS0 = "raw/pages/internals-instrumentalparts-seventy-two-original-parts.txt"
PR = "raw/pages/press-release-2020-dreamnews-jp.txt"

W, D = 285.0, 413.9
TOPZ = 89.3


def T(v, c, src, note=None):
    o = {"v": v, "c": c, "src": src}
    if note: o["note"] = note
    return o


def conf(pos="drw", size="drw", h="photo", tp=0.4, ts=0.4, th=1.0):
    return {"pos": pos, "size": size, "h": h, "tol_mm": {"pos": tp, "size": ts, "h": th}}


WHITE_L = "#e9eaec"; DIM = "#a7abb0"
C_WHITE, C_GREY, C_BLUE = "#f3f3f1", "#8e979a", "#4f9de8"
KEY_WHITE, KEY_ORANGE, KEY_GREEN, KEY_BLUE = "#eef3f5", "#ffb347", "#6cf07a", "#6aa8ff"
controls = []


def add(**c):
    c.setdefault("surface", "top")
    controls.append(c)
    return c


def knob(id, section, name, ref, x, y, cap, label=None, sub=None, side=None, ring=False, h=16.0, scale="dots", light=None, extra=None):
    style = {"white": "white_cap", "grey": "grey_cap", "blue": "cap"}[cap] + ("_ring" if ring else "")
    c = add(id=id, section=section, type="knob", name=name, manual_ref=ref, x=x, y=y, dia=15.05, h=h, style=style,
            cap_color={"white": C_WHITE, "grey": C_GREY, "blue": C_BLUE}[cap], body_color="#1b1b1d",
            light=light, label=label, sublabel=sub,
            conf=conf(h="photo", th=1.0), src=P4)
    if ring: c["ring_outer_dia"] = 17.76
    if side: c["side_labels"] = side
    if scale: c["scale"] = {"dots": 11, "gap_mm": 1.3 if not ring else 0.2}
    if extra: c.update(extra)
    return c


def key(id, section, name, ref, x, y, light, label=None, sub=None, side=None, w=11.6, d=6.5, style="rect", hole=(12.4, 7.3), h=2.2, cap_text=None, extra=None):
    c = add(id=id, section=section, type="button", name=name, manual_ref=ref, x=x, y=y, w=w, d=d, h=h, shape="rounded_rect",
            style=style, light=light, label=label, sublabel=sub, hole={"w": hole[0], "d": hole[1]}, corner_r=0.8,
            conf=conf(h="photo", th=0.6), src=P4)
    if side: c["side_labels"] = side
    if cap_text: c["cap_text"] = cap_text
    if extra: c.update(extra)
    return c


# ---------------- left column: MIC 1, SESSION IN, SAMPLER ----------------
knob("mic1.level", "mic_1", "Mic 1 level", "top 36", 26.6, 22.63, "white", sub="LEVEL", h=16.8)
knob("mic1.tone", "mic_1", "Mic 1 tone", "top 37", 26.6, 47.72, "grey", sub="TONE", side=["LOW", "HI"], h=16.8)
key("mic1.on_duck", "mic_1", "Mic 1 on / duck", "top 38", 26.64, 67.0, KEY_GREEN, sub="ON", side=["", "DUCK"])
key("mic1.echo", "mic_1", "Mic 1 echo", "top 39", 26.64, 79.04, KEY_BLUE, sub="ECHO")
knob("session_in.level", "session", "Session in level", "top 34", 26.6, 100.55, "grey", sub="SESSION IN", h=16.8)
key("session_in.cue", "session", "Session in cue", "top 35", 26.64, 119.83, KEY_ORANGE, side=["", "CUE"])
knob("sampler.level", "sampler", "Sampler level", "top 22", 26.6, 141.41, "white", sub="SAMPLER LEVEL", h=16.8)
knob("sampler.lp_hp", "sampler", "Sampler LP/HP filter", "top 23", 26.6, 167.51, "blue", sub="LP/HP", side=["LOW", "HI"], h=16.8)
key("sampler.effects", "sampler", "Sampler effects", "top 24", 26.64, 186.77, KEY_BLUE, sub="EFFECTS")

# ---------------- right column: MIX (main, booth), SESSION OUT, CUE ----------------
knob("mix.main", "mix", "Main level", "top 31", 258.4, 22.69, "grey", sub="MAIN", h=16.8)
knob("mix.booth", "mix", "Booth level", "top 32", 258.4, 61.61, "grey", sub="BOOTH", h=16.8)
knob("session_out.level", "session", "Session out level", "top 33", 258.4, 100.55, "grey", sub="SESSION OUT", h=16.8)
knob("cue.level", "cue", "Cue (headphone) level", "top 25", 258.4, 141.41, "white", sub="CUE LEVEL", h=16.8)
knob("cue.mix", "cue", "Cue mix (cue / main)", "top 26", 258.4, 167.51, "grey", sub="CUE MIX", side=["CUE", "MAIN"], h=16.8)
key("cue.split", "cue", "Split cue", "top 27", 258.44, 186.77, KEY_ORANGE, sub="SPLIT CUE")

# ---------------- deck channel strips ----------------
for n, X, Xm, Xc in ((1, 58.65, 70.87, 91.6), (2, 226.36, 214.13, 193.54)):
    s = "deck_%d" % n; dx = "deck%d." % n
    knob(dx + "source", s, "Deck %d source selector (USB A / PH-CD / AUX / USB B)" % n, "top 7", X, 22.63, "white", h=16.8, scale=None,
         extra={"type": "rotary_switch", "style": "selector_pointer", "cap_color": None, "positions": 4,
                "scale_legends": ["A (USB icon)", "PH/CD", "AUX", "B (USB icon)"], "angle_deg": -20,
                "note": "black knurled selector with a white pointer line; legends A, PH/CD, AUX, B around it, the USB A/B pair marked with USB icons"})
    knob(dx + "level", s, "Deck %d level (gain)" % n, "top 8", X, 51.91, "white", sub="LEVEL", h=16.8)
    for b, yy, ref in (("high", 82.52, "top 9"), ("mid", 113.13, "top 10"), ("low", 143.74, "top 11")):
        knob(dx + "eq_" + b, s, "Deck %d EQ %s" % (n, b), ref, X, yy, "white", sub=b.upper(), side=["OFF", "+6"], ring=True, h=15.5)
    knob(dx + "lp_hp", s, "Deck %d LP/HP filter" % n, "top 12", X, 174.35, "blue", sub="LP/HP", side=["LOW", "HI"], ring=True, h=15.5)
    add(id=dx + "meter", section=s, type="led_meter", name="Deck %d level meter" % n, x=Xm, y=41.81, w=2.2, d=37.3,
        leds={"count": 8, "pitch": 5.02, "y0": 24.24, "dia": 2.1, "colors": ["#ff3b30", "#ffd23a", "#ffd23a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a"], "lit": 5},
        light="#3ee86a", conf=conf(h="est", tp=0.3, ts=0.3), src=P4, note="8 LEDs, top 1 red, 2 yellow, 5 green (lit in the maker renders)")
    # navigation column
    key(dx + "back", "nav_%d" % n, "Back (deck %d)" % n, "top 5", Xc, 18.92, KEY_WHITE, label="BACK")
    add(id=dx + "load_scroll", section="nav_%d" % n, type="encoder", name="Load / Scroll encoder (deck %d)" % n, manual_ref="top 6",
        x=Xc - 0.06, y=37.06, dia=12.04, h=14.2, style="encoder_small", label="LOAD", sublabel="SCROLL", conf=conf(h="photo"), src=P4)
    add(id=dx + "parameter", section="fx_%d" % n, type="encoder", name="Parameter knob / Bank (deck %d)" % n, manual_ref="top 18",
        x=Xc - 0.06, y=61.95, dia=12.04, h=14.2, style="encoder_small", sublabel="BANK " + ("A" if n == 1 else "B"), conf=conf(h="photo"), src=P4)
    for i, yy in enumerate((79.58, 91.64, 103.69)):
        key(dx + "fx%d" % (i + 1), "fx_%d" % n, "FX %d select (deck %d)" % (i + 1, n), "top 19", Xc, yy, "#ffd27a", sub="FX %d" % (i + 1))
    key(dx + "flex_fx", "fx_%d" % n, "Flex FX (deck %d)" % n, "top 20", Xc, 115.73, KEY_BLUE, sub="FLEX FX")
    knob(dx + "depth", "fx_%d" % n, "FX depth (deck %d)" % n, "top 21", Xc - 0.06, 137.86, "blue", sub="DEPTH", h=16.0)

# ---------------- centre: touchscreen, view / tap keys, effects paddles ----------------
add(id="screen", section="centre", type="display", name="4.3 in colour touchscreen", manual_ref="top 1", x=142.49, y=80.1, w=77.87, d=138.3, h=0.8,
    style="lcd_touch_glass", screen={"x": 142.49, "y": 94.66, "w": 54.04, "d": 95.38}, accent="#2f8cff",
    housing={"rect": [103.56, 10.95, 181.43, 149.25], "glass_x": [108.45, 176.55], "color": "#0c0c0e", "finish": "glossy black glass"},
    conf=conf(h="est", tp=0.3, ts=0.3), src=P4,
    note="screen 54.04 x 95.38 mm on the drawing vs published 54 x 95 mm (4.3 in, 109 mm diagonal); glossy black glass panel carries the View/Menu and Tap/Effects keys and a printed maker logo (brand_mark)")
key("centre.view_menu", "centre", "View / Menu", "top 3", 130.48, 32.12, KEY_WHITE, label="MENU \u2191", sub="VIEW")
key("centre.tap_effects", "centre", "Effects / Tap", "top 4", 154.62, 32.12, KEY_WHITE, label="TAP \u2191", sub="EFFECTS")
key("centre.touch_fx", "centre", "Touch FX", "top 16", 142.5, 174.40, "#7dff8a", sub="TOUCH FX", w=11.6, d=11.6, hole=(13.08, 13.08), h=2.4)
for n, X in ((1, 104.86), (2, 180.13)):
    add(id="deck%d.fx_paddle" % n, section="centre", type="paddle_lever", name="Effects toggle paddle (deck %d), 3-position: latch up, off, momentary down" % n,
        manual_ref="top 17", x=X, y=174.43, w=19.05, d=8.6, h=6.0, style="paddle_alu_led", light="#59f86c",
        cap={"color": "#d9dcdf", "finish": "brushed aluminium with a clear green-lit lens bar", "lens": {"w": 15.55, "d": 1.5}},
        housing={"w": 33.1, "d": 33.1, "well_floor": [23.1, 25.4], "color": "#111113"},
        conf=conf(h="est", th=3.0), src=P4,
        note="lever sits in a chamfered well inside a 33.1 mm square black housing; small lit bar above (y 160.5) and lit dot below (y 188); removable/replaceable (guide p.6)")

# ---------------- pads and pad-mode keys ----------------
PM_X = [26.84, 49.84, 72.84, 95.84, 118.84]
PM_L = ["CUE", "AUTO LOOP", "ROLL", "SAMPLER", "SLICER"]
PM_S = ["PITCH PLAY", "MAN LOOP", "PAD FX", "FADER FX", "TRANSPORT"]
PM_C = ["#e3eef0", "#93fc99", "#85e5fe", "#fe8586", "#fefeb1"]
PAD_X = [31.46, 59.05, 86.65, 114.24]
PAD_C = [["#93e9fe", "#e0eced", "#92a7fe", "#fe88d7"], ["#8ca2fe", "#fe88d7", "#92e9fe", "#fe8587"]]
for n, off in ((1, 0.0), (2, 139.29)):
    for i in range(5):
        key("deck%d.pad_mode_%d" % (n, i + 1), "pads_%d" % n, "Pad mode %d: %s / %s (deck %d)" % (i + 1, PM_L[i].title(), PM_S[i].title(), n), "top 13",
            round(PM_X[i] + off, 2), 206.9, PM_C[i], label=PM_L[i], sub=PM_S[i], w=10.84, d=10.39, hole=(12.44, 11.99), h=2.2,
            extra={"conf": conf(h="photo", th=0.6, ts=0.3)})
    for r, yy in enumerate((228.66, 254.75)):
        for i in range(4):
            add(id="deck%d.pad_%d" % (n, r * 4 + i + 1), section="pads_%d" % n, type="performance_pad", name="Performance pad %d (deck %d)" % (r * 4 + i + 1, n),
                manual_ref="top 14", x=round(PAD_X[i] + (139.3 if n == 2 else 0), 2), y=yy, w=20.07, d=20.07, h=2.3, style="pad_rgb",
                hole={"w": 22.07, "d": 22.07}, corner_r=1.2, velocity=True, light=PAD_C[r][i], photo_color=PAD_C[r][i],
                conf=conf(h="photo", th=0.6, ts=0.3), src=P4)
key("centre.shift", "centre", "Shift", "top 2", 142.5, 241.77, "#dfe3e6", sub="SHIFT \u2191", w=11.6, d=11.6, hole=(12.4, 12.4), h=2.2)
for n, xs in ((1, (26.64, 50.73)), (2, (234.3, 258.4))):
    key("deck%d.param_left" % n, "pads_%d" % n, "Parameter \u25c4 (deck %d)" % n, "top 15", xs[0], 285.08, KEY_WHITE, label="\u25c4 PARAMETER" if False else None)
    key("deck%d.param_right" % n, "pads_%d" % n, "Parameter \u25ba (deck %d)" % n, "top 15", xs[1], 285.08, KEY_WHITE)
key("deck1.cue", "fader_plate", "Deck 1 cue", "top 28", 130.52, 285.08, KEY_ORANGE, label="CUE")
key("deck2.cue", "fader_plate", "Deck 2 cue", "top 28", 154.6, 285.08, KEY_ORANGE, label="CUE")

# ---------------- faders ----------------
FAD_CAP = {"w": 22.2, "d": 11.9, "h": 12.9, "color": "#26262a", "finish": "satin black plastic, white line on top", "line_color": "#f2f2f2"}
for n, X in ((1, 92.33), (2, 192.68)):
    add(id="deck%d.channel_fader" % n, section="fader_plate", type="channel_fader", name="Deck %d channel fader (MAG FOUR)" % n, manual_ref="top 29",
        x=X, y=305.6, w=22.2, d=11.9, h=12.9, orientation="vertical", travel_mm=T(45, "est", P4, "slot 51.7 mm long; printed scale 38.6 mm (11 ticks, 3.855 pitch); the maker gives no travel"),
        slot={"x": X, "y0": 299.73, "y1": 351.41, "w": 3.36}, cap=dict(FAD_CAP),
        scale={"ticks_n": 11, "pitch_mm": 3.855, "x0": round(X - 12.23, 2), "x1": round(X + 12.17, 2), "y0": 306.34, "y1": 344.89, "drawn_as": "prints fader_ticks_*"},
        conf=conf(h="photo", th=1.0), src=P4, note="cap drawn at the top of its travel, as in the maker renders and the real-unit photo")
add(id="crossfader", section="fader_plate", type="crossfader", name="Crossfader (MAG FOUR, external tension knob on the front)", manual_ref="top 30",
    x=142.5, y=383.78, w=11.9, d=22.2, h=12.9, orientation="horizontal", travel_mm=T(45, "est", P4, "slot 52.2 mm long"),
    slot={"y": 383.78, "x0": 116.41, "x1": 168.59, "w": 3.36}, cap=dict(FAD_CAP, w=11.9, d=22.2),
    scale={"tick_x": [123.22, 127.08, 130.93, 134.78, 150.22, 154.07, 157.92, 161.78], "y0": 373.4, "y1": 394.2, "color": "#d6d8db", "note": "vertical tick bars either side of the centre"},
    conf=conf(h="photo", th=1.0), src=P4)

# ---------------- meters seen only in the photos ----------------
add(id="mic1.meter", section="mic_1", type="led_meter", name="Mic 1 level meter", x=38.57, y=41.65, w=2.2, d=37.3,
    leds={"count": 8, "pitch": 5.04, "y0": 24.01, "dia": 2.0, "colors": ["#ff3b30", "#ffd23a", "#ffd23a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a"], "lit": 0},
    light="#3ee86a", conf=conf(pos="photo", size="photo", h="est", tp=0.6, ts=0.5), src=ZTOP, note="not on the p.4 drawing; seen in every top photo")
add(id="sampler.meter", section="sampler", type="led_meter", name="Sampler level meter", x=38.83, y=160.6, w=2.2, d=37.3,
    leds={"count": 8, "pitch": 5.02, "y0": 143.02, "dia": 2.0, "colors": ["#ff3b30", "#ffd23a", "#ffd23a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a"], "lit": 0},
    light="#3ee86a", conf=conf(h="est", tp=0.3, ts=0.3), src=P4)
add(id="mix.meter", section="mix", type="led_meter", name="Main L/R level meter", x=243.29, y=41.73, w=7.1, d=37.3,
    leds={"count": 8, "pitch": 5.02, "y0": 24.15, "dia": 2.0, "columns": [240.84, 245.74], "colors": ["#ff3b30", "#ffd23a", "#ffd23a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a"], "lit": 4},
    light="#3ee86a", conf=conf(pos="photo", size="photo", h="est", tp=0.6, ts=0.5), src=ZTOP, note="two columns; not on the p.4 drawing")

# ---------------- prints ----------------
prints = []


def pr(**p):
    p.setdefault("src", P4); prints.append(p); return p


BOX = "#2c2e31"
for idn, rect, title in (("session_in_box", [0.39, 87.93, 43.61, 126.59], None), ("sampler_box", [0.39, 128.60, 43.61, 195.00], None),
                         ("session_out_box", [241.36, 87.93, 284.59, 126.59], None), ("cue_box", [241.36, 128.60, 284.59, 195.00], None),
                         ("nav_box", [76.52, 0.50, 208.46, 51.00], None), ("fx_select_box", [76.51, 53.02, 208.47, 194.25], None)):
    pr(id=idn, kind="printed_fill", rect=rect, r=2.0, color=BOX, note="darker printed group panel with a rounded outline (darker than the plate in the maker renders and the real-unit photos)")
pr(id="effects_plate", kind="raised_inset", rect=[75.77, 153.76, 209.23, 194.91], r=1.5, color="#1f2022",
   screws=[], screw_positions=[[79.5, 173.8], [205.5, 173.8]],
   note="separate darker steel plate around the paddles and Touch FX; two black screws")
pr(id="effects_plate_frame", kind="printed_frame", rect=[75.77, 153.76, 209.23, 194.91], r=1.5, color="#1a1b1d", line_mm=0.6)
for n, R, tab in ((1, [45.41, 6.02, 74.72, 195.20], [45.41, 2.63, 74.72, 7.48]), (2, [210.25, 6.02, 239.56, 195.20], [210.25, 2.63, 239.56, 7.48])):
    pr(id="deck%d_frame" % n, kind="printed_frame", rect=R, r=1.2, color="#6fb6e6", line_mm=0.55)
    pr(id="deck%d_tab" % n, kind="printed_box", rect=tab, r=0.8, color="#81c1e9", text="DECK %d" % n, text_color="#16181a", text_size=2.4)
    x0 = 14.26 if n == 1 else 153.56
    pr(id="deck%d_pad_mode_band" % n, kind="printed_fill", rect=[x0, 204.15, x0 + 117.17, 209.67], r=2.7, color="#4aa6de",
       note="light blue band behind the five pad-mode keys, numbered 1-5")
    for i in range(5):
        cx = PM_X[i] + (139.29 if n == 2 else 0) - 8.2
        pr(id="deck%d_pm_num_%d" % (n, i + 1), kind="printed_text", rect=[cx - 1.6, 205.0, cx + 1.6, 208.8], text="%d" % (i + 1), color="#0d2230", text_size=2.0)
    px = (38.7, 246.35)[n - 1]
    pr(id="deck%d_parameter_legend" % n, kind="printed_text", rect=[px - 14, 277.4, px + 14, 280.4], text="\u25c4  PARAMETER  \u25ba", text_size=1.9)
pr(id="mic1_heading", kind="printed_text", rect=[16.6, 2.4, 36.6, 6.0], text="MIC 1", text_size=2.3)
pr(id="mix_heading", kind="printed_text", rect=[248.4, 2.4, 268.4, 6.0], text="MIX", text_size=2.3)
pr(id="effects_legend_l", kind="printed_text", rect=[121.9, 158.3, 135.9, 161.7], text="EFFECTS", text_size=1.9)
pr(id="effects_legend_r", kind="printed_text", rect=[147.7, 158.3, 161.7, 161.7], text="EFFECTS", text_size=1.9)
pr(id="flex_fx_heading_l", kind="printed_text", rect=[82.0, 121.6, 101.0, 124.6], text="", note="spare")
for n, X in ((1, 58.65), (2, 226.36)):
    for t, a in (("A", 215), ("PH/CD", 250), ("AUX", 290), ("B", 325)):
        rad = 12.3; ax = X + rad * math.cos(math.radians(a)); ay = 22.63 + rad * math.sin(math.radians(a))
        pr(id="deck%d_src_%s" % (n, t.replace("/", "")), kind="printed_text", rect=[round(ax - 4, 2), round(ay - 1.3, 2), round(ax + 4, 2), round(ay + 1.3, 2)], text=t, text_size=1.6)
# fader scale bars, crossfader ticks
for X in (92.33, 192.68):
    pr(id="fader_ticks_%d" % int(X), kind="printed_lines", rect=[X - 12.23, 0, X + 12.17, 0], y_list=[round(306.34 + i * 3.855, 2) for i in range(11)], color="#b9bcc0", line_mm=0.3,
       note="tick bars x 80.1-90.7 and 94.0-104.5 either side of the slot")
pr(id="xf_ticks", kind="printed_lines", x=[123.22, 127.08, 130.93, 134.78, 150.22, 154.07, 157.92, 161.78], y=[373.4, 394.2], color="#b9bcc0", line_mm=0.3)
# knob numerals (0 2 4 6 8 10) for the dot scales that carry them
for c in controls:
    if c["type"] == "knob" and c.get("scale") and not c.get("ring_outer_dia") and c.get("side_labels") is None:
        r = c["dia"] / 2 + 4.3
        for i, num in ((0, "0"), (2, "2"), (4, "4"), (6, "6"), (8, "8"), (10, "10")):
            a = math.radians(135 + 27 * i); ax = c["x"] + r * math.cos(a); ay = c["y"] + r * math.sin(a)
            pr(id=c["id"] + ".num" + num, kind="printed_text", rect=[round(ax - 1.8, 2), round(ay - 0.9, 2), round(ax + 1.8, 2), round(ay + 0.9, 2)], text=num, text_size=1.5, color=DIM)
prints = [p for p in prints if p.get("text", "x") != ""]
# brand marks: never drawn
for idn, rect, note in (("screen_logo", [132.0, 13.5, 153.0, 22.5], "maker logo printed on the screen glass"),
                        ("maker_logo", [13.71, 378.30, 44.59, 389.32], "maker logo, bottom left"),
                        ("model_name", [48.5, 380.5, 94.0, 387.2], "model name lettering next to the maker logo"),
                        ("partner_logo", [238.39, 379.06, 271.37, 386.92], "software partner logo, bottom right"),
                        ("fader_logo", [124.5, 341.5, 160.5, 353.0], "fader brand logo and its 'tension adjustable' tagline")):
    pr(id=idn, kind="brand_mark", rect=rect, note=note + ". Never reproduce.")

screws = [[16.3, 7.5], [95.0, 7.0], [190.0, 7.0], [268.7, 7.5], [70.5, 132.5], [214.5, 132.5], [71.8, 280.0], [212.5, 280.0],
          [5.5, 288.3], [279.5, 288.3], [5.5, 300.0], [279.5, 300.0], [16.5, 405.8], [268.5, 405.8]]

top_panel = {
    "size_mm": [W, D],
    "print_source": P4 + " (vector legends) and " + ZTOP + " (colours)",
    "height_source": T("knob, encoder and fader-cap heights read off the maker side render at 9.98 px/mm", "photo", ZSIDE),
    "light_source": T("lit colours of keys and pads sampled on the maker top render", "photo", ZTOP),
    "controls": controls,
    "panels_and_prints": prints,
    "screw_positions": {"v": screws, "c": "photo", "src": ZTOP, "note": "black Phillips screws, +-1 mm; the two on the effects plate are listed with it"},
    "wells": [],
}

# ---------------- front panel (guide p.8, scaled by the 285 mm plate) ----------------
FC = lambda **k: dict(k, surface="front", conf=conf(h="est", tp=0.5, ts=0.5, th=2.0), src=P8)
front_controls = [
    FC(id="front.mic2_on", type="switch", x=39.13, z=46.95, manual_ref="front 2", name="Mic 2 on / off", style="mini_bat_toggle", w=5.4, hgt=6.6, protrude=9, label="MIC ON", positions=2, position=0),
    FC(id="front.mic2_level", type="knob", x=71.56, z=50.76, manual_ref="front 3", name="Mic 2 level", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="LEVEL", scale_numbers=True),
    FC(id="front.mic2_tone", type="knob", x=71.56, z=27.26, manual_ref="front 4", name="Mic 2 tone", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, sublabel="TONE", side_labels=["LOW", "HI"]),
    FC(id="front.mic1_echo", type="knob", x=39.13, z=27.26, manual_ref="front 5", name="Mic 1 echo", dia=15.2, protrude=14, style="cap", cap_color=C_BLUE, sublabel="MIC 1 ECHO"),
    FC(id="front.tension", type="knob", x=142.39, z=74.61, manual_ref="front 6", name="Crossfader tension", dia=9.1, protrude=9, style="smooth_no_pointer", label="TENSION", side_labels=["\u2013", "+"]),
    FC(id="front.contour_deck1", type="knob", x=107.03, z=50.76, manual_ref="front 7", name="Deck 1 fader contour", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="DECK 1", side_labels=["SLOW", "FAST"]),
    FC(id="front.contour_xf", type="knob", x=142.5, z=50.76, manual_ref="front 7", name="Crossfader contour", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="CROSSFADER", side_labels=["SLOW", "FAST"]),
    FC(id="front.contour_deck2", type="knob", x=177.97, z=50.76, manual_ref="front 7", name="Deck 2 fader contour", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="DECK 2", side_labels=["SLOW", "FAST"]),
    FC(id="front.reverse_deck1", type="switch", x=107.03, z=21.19, manual_ref="front 8", name="Deck 1 fader reverse", shape="slide", style="slide_2pos", w=6.1, hgt=3.2, protrude=2, label="REVERSE", side_labels=["OFF", "ON"]),
    FC(id="front.reverse_xf", type="switch", x=142.5, z=21.19, manual_ref="front 8", name="Crossfader reverse", shape="slide", style="slide_2pos", w=6.1, hgt=3.2, protrude=2, label="REVERSE", side_labels=["OFF", "ON"]),
    FC(id="front.reverse_deck2", type="switch", x=177.97, z=21.19, manual_ref="front 8", name="Deck 2 fader reverse", shape="slide", style="slide_2pos", w=6.1, hgt=3.2, protrude=2, label="REVERSE", side_labels=["OFF", "ON"]),
    FC(id="front.deck_swap", type="switch", x=206.14, z=44.69, manual_ref="front 9", name="Deck swap", shape="slide", style="slide_2pos", w=6.1, hgt=3.2, protrude=2, label="DECK SWAP", side_labels=["OFF", "ON"]),
    FC(id="front.footswitch", type="socket", x=206.15, z=23.72, manual_ref="front 10", name="Footswitch input 6.35 mm TRS", dia=15.2, style="jack_6_35_nut", label="FOOTSWITCH"),
    FC(id="front.phones_3_5", type="socket", x=231.69, z=43.18, manual_ref="front 1", name="Headphones 3.5 mm TRS", dia=6.6, style="jack_3_5", protrude=1.0),
    FC(id="front.phones_6_35", type="socket", x=250.94, z=47.22, manual_ref="front 1", name="Headphones 6.35 mm TRS", dia=15.2, style="jack_6_35_nut"),
]
front_prints = [
    {"id": "front.mic2_frame", "kind": "printed_frame", "rect_xz": [22.35, 10.45, 86.93, 68.4], "r": 1.5, "title": "MIC 2", "color": WHITE_L, "src": P8},
    {"id": "front.mic1_echo_frame", "kind": "printed_frame", "rect_xz": [22.35, 10.45, 55.99, 41.2], "r": 1.5, "color": WHITE_L, "src": P8},
    *[{"id": "front.t_%s_%d" % (t.replace(" ", "_").lower(), i), "kind": "printed_text", "x": x, "z": z, "text": t, "size": sz, "src": P8} for i, (t, x, z, sz) in enumerate([
        ("SLOW", 99.0, 41.3, 1.6), ("FAST", 115.2, 41.3, 1.6), ("SLOW", 134.5, 41.3, 1.6), ("FAST", 150.7, 41.3, 1.6), ("SLOW", 170.0, 41.3, 1.6), ("FAST", 186.2, 41.3, 1.6),
        ("CONTOUR CONTROLS", 142.5, 35.9, 1.8), ("OFF", 99.6, 21.2, 1.5), ("ON", 113.6, 21.2, 1.5), ("OFF", 135.1, 21.2, 1.5), ("ON", 149.1, 21.2, 1.5),
        ("OFF", 170.6, 21.2, 1.5), ("ON", 184.6, 21.2, 1.5), ("OFF", 198.8, 44.7, 1.5), ("ON", 212.8, 44.7, 1.5), ("HEADPHONES", 241.4, 35.9, 1.8),
        ("MIC 1 ECHO", 39.13, 13.6, 1.7), ("TONE", 71.56, 13.6, 1.7), ("LOW", 63.0, 18.8, 1.4), ("HI", 80.3, 18.8, 1.4), ("\u2013", 134.9, 74.6, 2.0), ("+", 150.0, 74.6, 2.0),
        ("0", 33.6, 18.6, 1.4), ("10", 45.2, 18.6, 1.4), ("2", 29.2, 29.8, 1.4), ("8", 49.2, 29.8, 1.4), ("4", 34.9, 37.4, 1.4), ("6", 43.4, 37.4, 1.4),
        ("0", 66.0, 42.1, 1.4), ("10", 77.6, 42.1, 1.4), ("2", 61.6, 53.3, 1.4), ("8", 81.6, 53.3, 1.4), ("4", 67.3, 60.9, 1.4), ("6", 75.8, 60.9, 1.4)])],
    {"id": "front.contour_bracket", "kind": "printed_line", "rect_xz": [97.0, 37.9, 188.0, 38.2], "color": WHITE_L, "src": P8},
    {"id": "front.headphones_bracket", "kind": "printed_line", "rect_xz": [222.6, 35.8, 262.0, 36.1], "color": WHITE_L, "src": P8},
    {"id": "front.logo", "kind": "brand_mark", "rect_xz": [232.6, 63.9, 262.0, 75.9], "note": "maker logo. Never reproduce.", "src": P8},
    {"id": "front.screws", "kind": "note", "text": "black screws at (28.99, 45.7) drawn, (124.9, 22.0) and (218.4, 46.0) from the maker front render", "src": ZFRONT},
]
front_panel = {"face_mm": {"x0": 1.53, "x1": 283.48, "z0": 7.73, "z1": 84.71, "note": "flat face between the bumper handles; the top plate edge (2.8 mm double steel plate) runs above it"},
               "controls": front_controls, "prints": front_prints,
               "handles": {"count": 2, "part": "front bumper handle bar MT1220501 (dealer listing)", "x": [11.1, 273.91], "bar_w_mm": 6.08, "z0": 14.0, "z1": 80.7,
                           "projection_mm": T(17.0, "photo", ZSIDE, "U-shaped round bar standing proud of the front face"), "src": P8, "conf": conf(h="photo", tp=0.4, ts=0.5)}}

# ---------------- rear panel (guide p.7) ----------------
def RC(xrv, **k):
    return dict(k, surface="rear", x=round(W - xrv, 2), x_rear_view=xrv, conf=conf(h="est", tp=0.5, ts=0.5), src=P7)

rear_controls = [
    RC(31.42, id="rear.power_switch", type="button", z=42.2, manual_ref="rear 2", name="Power switch (rocker, in the power-entry module)", style="rocker_unlit", w=12.5, d=5.1, hgt=5.1, protrude=2.5, label=None),
    RC(31.42, id="rear.ac_in", type="socket", z=21.5, manual_ref="rear 1", name="AC inlet IEC C14 (100-240 V, 50/60 Hz, 30 W)", w=24.3, hgt=18.2, flange_w=31.4, style="iec_c14_module",
       note="power-entry module 31.4 x 38.6 mm holding the rocker above the inlet"),
    RC(69.92, id="rear.main_out_r", type="socket", z=28.44, manual_ref="rear 3", name="Main out right XLR male", dia=22.5, style="xlr_male", label="RIGHT"),
    RC(97.84, id="rear.main_out_l", type="socket", z=28.44, manual_ref="rear 3", name="Main out left XLR male", dia=22.5, style="xlr_male", label="LEFT"),
    RC(122.95, id="rear.booth_l", type="socket", z=41.71, manual_ref="rear 4", name="Booth out L 6.35 mm TRS", dia=17.2, style="jack_6_35_nut"),
    RC(122.95, id="rear.booth_r", type="socket", z=22.34, manual_ref="rear 4", name="Booth out R 6.35 mm TRS", dia=17.2, style="jack_6_35_nut"),
    RC(142.43, id="rear.session_out_l", type="socket", z=36.58, manual_ref="rear 6", name="Session out L RCA", dia=11.7, style="rca_white"),
    RC(142.43, id="rear.session_out_r", type="socket", z=22.34, manual_ref="rear 6", name="Session out R RCA", dia=11.7, style="rca_red"),
    RC(156.62, id="rear.session_in_l", type="socket", z=36.58, manual_ref="rear 5", name="Session in L RCA", dia=11.7, style="rca_white"),
    RC(156.62, id="rear.session_in_r", type="socket", z=22.34, manual_ref="rear 5", name="Session in R RCA", dia=11.7, style="rca_red"),
    RC(176.38, id="rear.deck2_aux_l", type="socket", z=36.58, manual_ref="rear 10", name="Deck 2 aux in L RCA", dia=11.7, style="rca_white"),
    RC(176.38, id="rear.deck2_aux_r", type="socket", z=22.34, manual_ref="rear 10", name="Deck 2 aux in R RCA", dia=11.7, style="rca_red"),
    RC(190.57, id="rear.deck2_phcd_l", type="socket", z=36.58, manual_ref="rear 7", name="Deck 2 PH/CD in L RCA", dia=11.7, style="rca_white"),
    RC(190.57, id="rear.deck2_phcd_r", type="socket", z=22.34, manual_ref="rear 7", name="Deck 2 PH/CD in R RCA", dia=11.7, style="rca_red"),
    RC(190.57, id="rear.deck2_phcd_sel", type="switch", z=50.61, manual_ref="rear 8", name="Deck 2 PH/CD selector", shape="slide", style="slide_2pos", w=6.1, hgt=3.25, protrude=2, side_labels=["PH", "CD"]),
    RC(210.34, id="rear.deck1_aux_l", type="socket", z=36.58, manual_ref="rear 10", name="Deck 1 aux in L RCA", dia=11.7, style="rca_white"),
    RC(210.34, id="rear.deck1_aux_r", type="socket", z=22.34, manual_ref="rear 10", name="Deck 1 aux in R RCA", dia=11.7, style="rca_red"),
    RC(224.52, id="rear.deck1_phcd_l", type="socket", z=36.58, manual_ref="rear 7", name="Deck 1 PH/CD in L RCA", dia=11.7, style="rca_white"),
    RC(224.52, id="rear.deck1_phcd_r", type="socket", z=22.34, manual_ref="rear 7", name="Deck 1 PH/CD in R RCA", dia=11.7, style="rca_red"),
    RC(224.53, id="rear.deck1_phcd_sel", type="switch", z=50.62, manual_ref="rear 8", name="Deck 1 PH/CD selector", shape="slide", style="slide_2pos", w=6.1, hgt=3.25, protrude=2, side_labels=["PH", "CD"]),
    RC(165.61, id="rear.ground_deck2", type="socket", z=64.18, manual_ref="rear 9", name="Phono ground (deck 2) thumb screw", dia=12.9, style="ground_thumbscrew", protrude=8),
    RC(197.68, id="rear.ground_deck1", type="socket", z=64.18, manual_ref="rear 9", name="Phono ground (deck 1) thumb screw", dia=12.9, style="ground_thumbscrew", protrude=8),
    RC(249.1, id="rear.mic1_in", type="socket", z=59.42, manual_ref="rear 11", name="Mic 1 combo XLR / 6.35 mm", dia=24.3, style="xlr_combo", label="MIC 1"),
    RC(249.1, id="rear.mic2_in", type="socket", z=27.41, manual_ref="rear 11", name="Mic 2 combo XLR / 6.35 mm", dia=24.3, style="xlr_combo", label="MIC 2"),
    RC(268.63, id="rear.mic1_line_mic", type="switch", z=65.52, manual_ref="rear 12", name="Mic 1 line / mic selector", shape="slide", style="slide_2pos_vertical", w=3.24, hgt=6.1, protrude=2, label="LINE", sublabel="MIC"),
    RC(268.63, id="rear.mic2_line_mic", type="switch", z=33.51, manual_ref="rear 12", name="Mic 2 line / mic selector", shape="slide", style="slide_2pos_vertical", w=3.24, hgt=6.1, protrude=2, label="LINE", sublabel="MIC"),
    RC(110.54, id="rear.ctrl_usb_deck2", type="socket", z=63.75, manual_ref="rear 13", name="Twelve / controller USB-A (deck 2)", style="usb_a_vertical", w=5.1, hgt=12.5, opening={"w": 5.1, "hgt": 12.5}, label="DECK 2"),
    RC(135.37, id="rear.ctrl_usb_deck1", type="socket", z=63.75, manual_ref="rear 13", name="Twelve / controller USB-A (deck 1)", style="usb_a_vertical", w=5.1, hgt=12.5, opening={"w": 5.1, "hgt": 12.5}, label="DECK 1"),
    RC(67.25, id="rear.usb_b_b", type="socket", z=62.22, manual_ref="rear 14", name="Computer USB-B port 'USB B'", style="usb_b_orange", w=12.2, hgt=11.0, opening={"w": 12.2, "hgt": 11.0}, label="USB B"),
    RC(87.56, id="rear.usb_b_a", type="socket", z=62.22, manual_ref="rear 14", name="Computer USB-B port 'USB A'", style="usb_b_orange", w=12.2, hgt=11.0, opening={"w": 12.2, "hgt": 11.0}, label="USB A"),
]
rear_prints = [
    {"id": "rear.logo", "kind": "brand_mark", "rect_xz_rear_view": [15.3, 68.5, 46.7, 79.8], "note": "maker logo. Never reproduce.", "src": P7},
    {"id": "rear.model_name", "kind": "brand_mark", "rect_xz_rear_view": [14.1, 61.2, 48.6, 64.9], "note": "model name lettering. Never reproduce.", "src": P7},
    {"id": "rear.ac_text", "kind": "printed_text", "x": round(W - 31.4, 2), "x_rear_view": 31.4, "z": 56.4, "text": "AC INPUT: 100-240V~ 50/60Hz 30W", "size": 1.4, "src": P7},
    {"id": "rear.section_lines", "kind": "printed_lines", "x_rear_view": [98.0, 112.1, 134.21, 150.26, 166.21, 200.24, 234.55], "z": [12.6, 76.5], "note": "vertical divider lines between the I/O groups (lengths vary); one horizontal line at z 54.4", "src": P7},
    {"id": "rear.divider_h", "kind": "printed_line", "rect_xz_rear_view": [58.4, 54.15, 234.5, 54.7], "color": WHITE_L, "src": P7},
    *[{"id": "rear.t_%d" % i, "kind": "printed_text", "x": round(W - xr, 2), "x_rear_view": xr, "z": z, "text": t, "size": sz, "src": P7, "conf": {"pos": "est", "tol_mm": {"pos": 1.5}}} for i, (t, xr, z, sz) in enumerate([
        ("TWELVE / CONTROLLER", 123.0, 80.6, 1.7), ("PHONO GROUNDS", 181.6, 77.2, 1.7), ("MAIN OUT", 83.9, 51.7, 1.7), ("BOOTH", 122.95, 51.7, 1.7),
        ("SESSION I/O", 149.5, 51.7, 1.7), ("OUT", 142.43, 45.2, 1.6), ("IN", 156.62, 45.2, 1.6), ("DECK-2", 176.0, 51.7, 1.7), ("AUX", 176.38, 45.2, 1.6), ("PH/CD", 190.57, 45.2, 1.6),
        ("DECK-1", 210.0, 51.7, 1.7), ("AUX", 210.34, 45.2, 1.6), ("PH/CD", 224.52, 45.2, 1.6), ("PH", 184.4, 50.6, 1.4), ("CD", 196.6, 50.6, 1.4), ("PH", 218.4, 50.6, 1.4), ("CD", 230.6, 50.6, 1.4),
        ("L", 117.0, 41.7, 1.5), ("R", 117.0, 22.3, 1.5), ("L", 149.5, 36.6, 1.4), ("R", 149.5, 22.3, 1.4), ("L", 183.5, 36.6, 1.4), ("R", 183.5, 22.3, 1.4), ("L", 217.4, 36.6, 1.4), ("R", 217.4, 22.3, 1.4)])],
    {"id": "rear.headings", "kind": "note", "text": "TWELVE / CONTROLLER, PHONO GROUNDS, MAIN OUT, BOOTH, SESSION I/O, DECK-2, DECK-1 group headings", "src": P7},
]
rear_panel = {"face_mm": {"x0": 1.53, "x1": 283.48, "z0": 7.23, "z1": 85.23}, "controls": rear_controls, "prints": rear_prints}

# ---------------- end faces ----------------
def end_panel(side):
    return {"size_mm": [D, 83.6], "controls": [], "prints": [
        {"id": side + ".grooves_rear", "kind": "printed_lines", "y": [18.3, 134.3], "z_list": [64.0, 45.5, 27.3], "note": "three pressed horizontal grooves about 116 mm long, 1.2 mm high", "src": ZSIDE},
        {"id": side + ".grooves_front", "kind": "printed_lines", "y": [278.2, 394.2], "z_list": [64.0, 45.5, 27.3], "src": ZSIDE},
        {"id": side + ".logo", "kind": "brand_mark", "rect_yz": [149.7, 26.2, 262.1, 67.0], "note": "large maker logo in an outlined box on the steel side. Never reproduce.", "src": ZSIDE},
        {"id": side + ".screw", "kind": "note", "text": "one black screw near the front top corner at y 401.6, z 79.0", "src": ZSIDE}],
        "note": "plain black steel side, no controls; y from the rear edge, z up from the desk. Measured on the left-side render (9.98 px/mm); the right side is assumed to mirror it.",
        "conf": {"pos": "photo", "tol_mm": {"pos": 1.0}}}


dossier = {
    "schema_version": "1.1",
    "id": "rane-seventy-two-mkii",
    "generated": datetime.date(2026, 12, 18).isoformat(),
    "identity": {
        "brand": "RANE", "model": "SEVENTY-TWO MKII", "maker": "RANE (inMusic Brands, Inc.)", "category": "mixer",
        "decks": 2, "mixer_channels": 2,
        "year_released": T(2020, "pub", PR, "inMusic Japan press release 2020-08-07 (Japan release 2020-08-13); launch news 6-11 Aug 2020 (Mixmag, DJ TechTools, DJ Mag)"),
        "status": "discontinued (per the batch list); rane.com still hosts the product page",
        "item_no": None,
        "naming": "Show as \"In the style of a 2-channel battle mixer with a touchscreen\"; never with the maker's name or marks, never as affiliated.",
        "sibling": "rane-seventy-two (original SEVENTY-TWO, announced NAMM January 2018, shipping May 2018)",
        "variants": [
            {"model": "SEVENTY-TWO (original, 2018)", "differences": [
                "MAG THREE faders (MKII: MAG FOUR, lighter) - " + RANE0 + ", " + FAQ0,
                "no external crossfader tension knob on the front; tension was set by removing the faceplate (DJ TechTools 2019 review) - MKII adds the TENSION knob above the contour knobs",
                "same 285 mm (11.2 in) width, 4.3 in touchscreen, 16 pads, steel chassis, same top layout and I/O; rane.com gives the original 11.2 x 17.5 x 4.25 in and 12.0 lb (5.46 kg) while the original user guides give 4.13 in and 12.3 lb like the MKII (per raw/NOT-FOUND.md)",
                "the maker FAQ gives the original as 11.2 x 16.2 x 3.5 in (28.4 x 41.1 x 8.9 cm): body without handles and knobs, which matches the MKII drawing (413.9 x 89.3 mm)",
                "launch price US$1,899 for both (2018 JP press release; DJ Mag / DJ TechTools 2020)",
                "MKII firmware features (DVS on aux, parameter-key remapping) were offered to the original by update (Digital DJ Tips 2020)"],
             "src": [RANE0, FAQ0, "raw/pages/sibling-review-djtechtools-2019-seventy-two-four-months.txt", "raw/pages/review-digitaldjtips-2020-launch.txt"]}],
    },
    "coordinate_system": {"units": "mm",
                          "top": "origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ",
                          "front_panel": "x as on top, z up from the desk", "rear_panel": "x in the unit frame (mirrored when seen from behind); x_rear_view from the viewer's left when looking at the back; z up from the desk",
                          "left_panel": "y from the rear edge, z up from the desk", "right_panel": "y from the rear edge, z up from the desk",
                          "heights": "h is height above the top face; the top face is 89.3 mm above the desk"},
    "confidence_tags": {"pub": "stated by the maker", "3p": "stated by a third party", "drw": "measured on the maker's to-scale vector drawing in the user guide (p.4 top, p.7 rear, p.8 front), scaled so the plate is the published 285 mm wide",
                        "photo": "measured on a maker render or photo scaled by a published size", "est": "estimate", "mem": "model memory, not checked"},
}

dossier["body"] = {
    "published": {
        "width_mm": T(285, "pub", P103), "depth_mm": T(445, "pub", P103, "includes the front bumper handles and the rear jacks; the top face is 413.9 mm"),
        "height_mm": T(105, "pub", P103, "includes the knobs: top face 89.3 + tallest knob 16.8 = 106.1 mm"),
        "weight_kg": T(5.6, "pub", P103, "12.3 lb"),
        "conflicts": [
            "Depth: 445 mm (maker, MKII and original) vs 16.2 in / 411.5 mm (maker FAQ, original). The drawing gives a 413.9 mm top face; 413.9 + 17 mm handles + about 8 mm rear jacks and ground screws = 439-444 mm, so 445 is the overall depth and 411-414 the body.",
            "Height: 105 mm / 4.13 in (MKII), 4.25 in / 108 mm (original, rane.com), 3.5 in / 88.9 mm (original, FAQ). The drawings give 89.3 mm to the top face (p.7 89.6, p.8 89.1) plus 16.8 mm knobs = 106.1 mm.",
            "Weight: 5.6 kg / 12.3 lb (maker, MKII); 12.0 lb / 5.46 kg (maker, original); 6.5 kg (Gear4music listing, likely shipping weight).",
            "USB: the maker lists '2x USB Type-B ports' while the rear legends read 'USB B' and 'USB A'; both are Type-B sockets (computer A and computer B)."]},
    "measured": {
        "top_face_width_mm": T(285.0, "pub", P4, "the drawing is scaled so the outline equals the published width"),
        "top_face_depth_mm": T(413.9, "drw", P4),
        "top_face_above_desk_mm": T(TOPZ, "drw", P7, "p.7 rear drawing 89.6 mm, p.8 front drawing 89.1 mm (to the bottom of the feet)"),
        "top_plate_mm": T(2.8, "drw", P7, "two stacked steel plates about 1.4 mm each (p.7 lines at 151.0, 152.45, 153.54 pt)"),
        "body_wall_height_mm": T(77.9, "drw", P7, "face from z 7.2 to 85.2 under the plate edge band"),
        "feet_height_mm": T(5.7, "drw", P7),
        "tallest_part_above_top_mm": T(16.8, "photo", ZSIDE, "column knobs (Mic 1 / Main column); EQ knobs with rings 15.5, encoders 14.2, fader caps 12.9"),
        "handle_projection_mm": T(17.0, "photo", ZSIDE),
        "rear_projection_mm": T(8.3, "photo", ZTOP, "jacks and ground screws beyond the rear edge in the top render"),
        "end_cheek_overhang_mm": T(1.4, "drw", P7, "the face drawings show the side panels' outer lines 1.4 mm outside the plate on each side; the top outline (p.4) is taken as the 285 mm overall"),
        "scale_checks": [
            "Touchscreen active area on p.4: 54.04 x 95.38 mm; maker: 54 x 95 mm (2.1 x 3.7 in), 109 mm diagonal (drawing 109.6).",
            "Maker top render (" + ZTOP + "): body 1721.5 px wide at 6.0403 px/mm gives a depth of 413.6 mm (drawing 413.9).",
            "LED meter positions on the render and the drawing agree within 0.2 mm (deck 2 meter x 214.01 vs 214.13).",
            "Front (p.8) and rear (p.7) drawings scaled by the same 285 mm plate width: feet at x 38.5 / 246.5 on both; knob caps 15.2 mm vs 15.05 mm on top.",
            "Using 445 mm as the drawn depth would make the screen 58 x 103 mm, so 445 is not the top face.",
            "Side render (" + ZSIDE + ", 9.98 px/mm): plate to body bottom 82.5 mm; drawing 83.4-83.9 mm."]},
    "silhouette_top": {"shape": "rounded rectangle", "corner_radius_mm": T(1.5, "drw", P4), "outline_mm": [[0, 0], [W, 0], [W, D], [0, D]],
                       "extras": "two U-shaped bumper handles stand 17 mm out of the front face near each end; rear jacks and ground screws up to about 8 mm proud of the rear face"},
    "modules": [
        {"id": "upper_plate", "rect": [0, 0, W, 295.2], "note": "upper steel plate: channel strips, screen, FX, pads", "pcb": "TWPC17C00101 top assembly, TWPC17C00201 top host (dealer names)"},
        {"id": "fader_plate", "rect": [0, 295.2, W, D], "color": "#1d1e20", "note": "lower black fader plate (dealer: lower faceplate MT123001101)", "pcb": "fader boards TWVRMAGF03S (dealer names)"},
        {"id": "fader_plate_notch", "rect": [62.82, 273.88, 222.18, 296.0], "r": 1.5, "color": "#1d1e20", "note": "the fader plate reaches up between the parameter keys to hold the deck cue keys"}],
    "seams": [
        {"y": 295.2, "x0": 0, "x1": 62.82, "c": "drw", "width_mm": 0.6}, {"x": 63.57, "y0": 273.88, "y1": 295.2, "c": "drw", "width_mm": 0.6},
        {"y": 273.88, "x0": 63.57, "x1": 221.43, "c": "drw", "width_mm": 0.6}, {"x": 221.43, "y0": 273.88, "y1": 295.2, "c": "drw", "width_mm": 0.6},
        {"y": 295.2, "x0": 221.43, "x1": W, "c": "drw", "width_mm": 0.6},
        {"note": "the top is a double steel plate (2.8 mm) laid on a steel tray; the fader plate is nearly flush (about 0.3 mm step)", "c": "photo"}],
    "end_caps": None,
    "front_fascia": {"print": "printed white legends; maker logo top right (brand_mark)", "handles": "two front bumper handle bars (dealer part MT1220501)", "controls": "see front_panel"},
    "feet": {"count": 4, "shape": "rectangular rubber feet with a stepped edge", "size_mm": T([20.3, 20.3], "drw", P7, "width 20.3 mm on the face drawings; depth not seen (no underside image), assumed square"),
             "height_mm": T(5.7, "drw", P7), "centres_mm": [{"x": 38.5, "y": 30.0}, {"x": 246.5, "y": 30.0}, {"x": 38.5, "y": 384.0}, {"x": 246.5, "y": 384.0}],
             "conf": {"pos": "est", "tol_mm": {"pos": 10.0}}, "src": P7, "note": "x from the front and rear drawings (drw); y is an estimate: no underside view exists"},
    "underside": {"v": None, "c": "est", "src": "raw/NOT-FOUND.md", "note": "no underside photo or drawing found"},
    "side_insets": [],
    "top_plate_finish": "matte dark-grey powder-coated steel with white and grey legends; lighter rounded group panels; black lower fader plate",
    "engine": {"body_color": "#1c1d20", "face_color": "#1f2023", "top_color": "#3e4145", "legend_color": WHITE_L, "legend_dim_color": DIM,
               "top_plate_mm": 2.8, "top_plate_color": "#2a2c30", "top_roughness": 0.74, "body_roughness": 0.62,
               "note": "bumper handles, screen glass, paddle housings, dark screws, side grooves and the rear-panel extras are drawn by model/extra.js"},
}
dossier["materials"] = [
    {"part": "chassis, side panels, top plates", "material": T("steel", "pub", RANE, "\"Solid steel construction - built like a tank\""), "finish": "matte black (sides) and dark grey (top) powder coat",
     "color_hex": T("#3e4145", "photo", DJTT, "top plate; maker renders read #4c4e53-#5b5f64 under studio light, the real-unit photos darker")},
    {"part": "lower fader plate", "material": T("steel", "est", None), "finish": "matte black", "color_hex": T("#1d1e20", "photo", DJTT)},
    {"part": "side panels and faces", "material": T("steel", "pub", RANE), "finish": "matte black", "color_hex": T("#1c1d20", "photo", ZSIDE)},
    {"part": "knobs", "material": T("plastic, knurled black body with coloured caps", "3p", PARTS, "dealer parts: knob Pantone 424C (grey), 429C (light grey), 285C (blue)"),
     "finish": "black rubber-feel body; white, grey or blue cap", "color_hex": T({"white": C_WHITE, "grey": C_GREY, "blue": C_BLUE, "body": "#1b1b1d"}, "photo", ZTOP)},
    {"part": "EQ / filter knob rings", "material": T("silver ring", "photo", ZTOP), "finish": "brushed silver", "color_hex": T("#9aa1a8", "photo", ZTOP)},
    {"part": "keys", "material": T("translucent plastic, back-lit", "photo", ZTOP), "finish": "white, orange, green, blue when lit", "color_hex": T({"white": KEY_WHITE, "orange": KEY_ORANGE, "green": KEY_GREEN, "blue": KEY_BLUE}, "photo", ZTOP)},
    {"part": "pads", "material": T("silicone rubber pads (velocity-sensitive, FSR)", "3p", PARTS, "dealer parts: rubber button pads RU1210601/03, FSR 8KEY"), "finish": "white when unlit, RGB back-lit", "color_hex": T("#e6eaec", "photo", DJTT)},
    {"part": "effects paddles", "material": T("aluminium", "pub", RANE, "\"aluminium paddles\""), "finish": "brushed with a clear lens bar lit green", "color_hex": T("#d9dcdf", "photo", ZTOP)},
    {"part": "screen surround", "material": T("glass over a 4.3 in TFT (TFTUMSH-9214MD)", "3p", PARTS), "finish": "glossy black", "color_hex": T("#0c0c0e", "photo", ZTOP)},
    {"part": "fader caps", "material": T("plastic", "est", None), "finish": "satin black with a white line", "color_hex": T("#26262a", "photo", ZTOP)},
    {"part": "bumper handles", "material": T("steel bar", "est", None, "dealer: front bumper handle bar MT1220501"), "finish": "matte black", "color_hex": T("#151618", "photo", ZSIDE)},
]
dossier["specs"] = {
    "release": dossier["identity"]["year_released"],
    "price_launch": [T("US$1,899", "3p", "raw/pages/review-djtechtools-2020-news.txt"), T("US$1,899", "3p", "raw/pages/review-djmag-news-2020.txt"), T("GBP 1,749.99", "3p", "raw/pages/review-mixmag-2020-launch.txt")],
    "software": [T("Serato DJ Pro (DVS included)", "pub", RANE)],
    "channels": 2,
    "display": T("full-colour capacitive multi-touch display, 54 x 95 mm (2.1 x 3.7 in), 4.3 in / 109 mm diagonal", "pub", P103),
    "pads": T("16 velocity-sensitive multi-colour back-lit pads (8 per deck, 10 modes each)", "pub", P103),
    "faders": T("3 MAG FOUR tension-adjustable faders (2 channel, 1 crossfader); external and internal crossfader tension adjust; reverse and contour per fader", "pub", P103),
    "fader_travel_mm": T(45, "est", P4, "slots 51.7 / 52.2 mm long; no published travel"),
    "fx": T("Serato DJ Pro FX plus one internal Flex FX engine per channel; Touch FX X/Y; two aluminium effect paddles", "pub", RANE),
    "audio": {
        "converters": T("AKM, 24-bit PCM, 48 kHz; DSP 32-bit floating point, double precision", "pub", P102),
        "dynamic_range_db": T({"ADC": 114, "DAC": 114, "CD_in_to_analog_out": 111, "CD_in_to_USB_out": 114, "USB_in_to_analog_out": 114}, "pub", P102),
        "mic_inputs": T("2 combo XLR / 6.35 mm, mic/line switch; gain 30 dB mic, 4.75 dB line; max 0.126 Vrms mic, 2.3 Vrms line; trim off to +20 dB", "pub", P102),
        "aux_cd_session_inputs": T("4 Vrms max, 114 dB DR", "pub", P102),
        "phono": T("RIAA +0.1/-0.2 dB, 30 dB gain at 1 kHz, 126 mV max", "pub", P102),
        "main_out": T("XLR, 20 Hz-20 kHz +-0.2 dB, 8 Vrms max, THD+N 0.002 %", "pub", P102),
        "booth_out": T("6.35 mm TRS, 8 Vrms max, THD+N 0.002 %", "pub", P102),
        "session_out": T("RCA, 4 Vrms max, THD+N 0.002 %", "pub", P102),
        "headphones": T("6.35 mm and 3.5 mm TRS, 4 V no load, 96 mW into 50 ohm, THD+N 0.003 %", "pub", P102)},
    "power": T("IEC inlet, 100-240 V 50/60 Hz, 30 W", "pub", P103),
    "box_contents": T(["SEVENTY-TWO MKII", "power cable", "2 control vinyl records", "2 control CDs", "Pitch 'n Time download card", "2 USB cables", "stickers", "user guide", "safety & warranty manual"], "pub", GUIDE + "#page=2"),
}
dossier["io"] = [
    {"panel": "rear", "type": "XLR male", "count": 2, "role": "Main out L/R"},
    {"panel": "rear", "type": "6.35 mm TRS", "count": 2, "role": "Booth out L/R"},
    {"panel": "rear", "type": "RCA pair", "count": 1, "role": "Session out"},
    {"panel": "rear", "type": "RCA pair", "count": 1, "role": "Session in"},
    {"panel": "rear", "type": "RCA pair", "count": 2, "role": "Deck 1/2 PH/CD in (switchable phono/line)"},
    {"panel": "rear", "type": "RCA pair", "count": 2, "role": "Deck 1/2 aux in"},
    {"panel": "rear", "type": "slide switch", "count": 2, "role": "PH/CD selectors"},
    {"panel": "rear", "type": "ground thumb screw", "count": 2, "role": "Phono grounds"},
    {"panel": "rear", "type": "combo XLR / 6.35 mm", "count": 2, "role": "Mic 1, Mic 2 in"},
    {"panel": "rear", "type": "slide switch", "count": 2, "role": "Mic 1/2 line / mic"},
    {"panel": "rear", "type": "USB-A", "count": 2, "role": "Controller ports deck 1/2"},
    {"panel": "rear", "type": "USB-B", "count": 2, "role": "Computer ports 'USB A' and 'USB B'"},
    {"panel": "rear", "type": "IEC C14 + rocker", "count": 1, "role": "Power in and switch"},
    {"panel": "front", "type": "6.35 mm TRS", "count": 1, "role": "Headphones"},
    {"panel": "front", "type": "3.5 mm TRS", "count": 1, "role": "Headphones"},
    {"panel": "front", "type": "6.35 mm TRS", "count": 1, "role": "Footswitch"}]
dossier["top_panel"] = top_panel
dossier["left_panel"] = end_panel("left")
dossier["right_panel"] = end_panel("right")
dossier["front_panel"] = front_panel
dossier["rear_panel"] = rear_panel
dossier["internals"] = {
    "known": [
        T("PCB top assembly TWPC17C00101; top host TWPC17C00201; front top TWPC17C003A01S; front bottom TWPC17C003B01; bottom assembly TWPC17C00401; digital assembly TWPC17C00501; mic TWPC17C003C01; mic switch TWPC17C003D01; toggle switch boards L/R TWPC17C001B01 / C01; control TWPC17C001A01", "3p", PARTS),
        T("4.3 in TFT touchscreen UMSH-9214MD (480 px class)", "3p", PARTS),
        T("MAG FOUR fader board TWVRMAGF03S, fader carrier TWPT1204410, end block TWPT1204413, magnet BAD22-N52, crossfader plate screws M3x6", "3p", PARTS),
        T("paddle MT1210601, paddle lens PT1210612, fixed paddle PT1204401; Touch FX / Shift key PT1204412; rectangle key PT1210615", "3p", PARTS),
        T("knobs PT1210626 (Pantone 424C), PT1210627 (429C), PT1210628 (285C), EQ knob PT1210625, browse knob PT1210623, PH/CD knob PT121061001, fader knobs PT1210624 / PT1210643", "3p", PARTS),
        T("front bumper handle bar MT1220501; lower faceplate MT123001101; name plate (logo) NP212RAN28", "3p", PARTS)],
    "not_known": ["internal layout and board positions", "underside: feet positions, screws, label", "fader travel (not published)", "exact knob and paddle heights (no orthographic side drawing with knobs)"],
    "note": "part names are a dealer's listing, not the maker's"}
dossier["models_3d"] = {"exact": None,
                        "nearest": [{"what": "user-made model of this mixer on Sketchfab (not downloadable); recorded only, never used", "src": "raw/photos-other/sketchfab-thumb-ddman1000-seventy-two-mkii.jpg"}],
                        "searched": "see raw/NOT-FOUND.md", "technique_refs": ["engine parts in /home/user/engine-dev/engine/src/parts.js", "rane-performer/model/extra.js (screen glass, dark screws)"]}

# reference files and links from raw/sources.json
src = json.load(open("raw/sources.json"))
dossier["reference_files"] = [{k: s.get(k) for k in ("file", "url", "page_url", "kind", "view", "source_type", "owner", "pixels", "notes")} for s in src if s.get("file")]
links = [{"url": s.get("url") or s.get("page_url"), "owner": s.get("owner"), "notes": s.get("notes")} for s in src if not s.get("file")]
links += [{"url": "https://www.rane.com/seventy-two-mk2/", "owner": "RANE", "notes": "product page (saved as " + RANE + ")"},
          {"url": "https://cdn.inmusicbrands.com/rane/seventy-twoMKII/Seventy-Two_MKII-UserGuide-v1.4.pdf", "owner": "RANE", "notes": "user guide v1.4: p.4 top, p.7 rear, p.8 front vector drawings; p.102-103 specs"}]
dossier["reference_links"] = links
dossier["gaps"] = [
    "No underside image: feet depth and y positions are estimates.",
    "Fader travel is not published (45 mm estimated; slots 51.7-52.2 mm).",
    "Knob, encoder and fader cap heights are read off one side render (+-1 mm); paddle height is an estimate.",
    "Mic 1 and Main meters are not on the p.4 drawing; placed from the maker top render (+-0.6 mm).",
    "Knob numerals, small arrows and icon legends are simplified; the source-selector USB icons are text.",
    "Right end face assumed to mirror the left (no straight right-side view).",
    "Top screw positions from the render (+-1 mm).",
    "Exact pad colours depend on the selected pad mode; the colours here are those in the maker top render."]

json.dump(dossier, open("dossier.json", "w"), indent=1, ensure_ascii=False)
print("controls", len(controls), "prints", len(prints), "front", len(front_controls), "rear", len(rear_controls))
