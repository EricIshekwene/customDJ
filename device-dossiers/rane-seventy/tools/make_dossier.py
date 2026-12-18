"""Build dossier.json for the 2-channel battle mixer (id rane-seventy).
usage: python3 -I tools/make_dossier.py            (run from the device folder; writes dossier.json)
Top positions come from the user guide v1.3 p.5 vector drawing (tools/p5_shapes.py, tools/raster_shapes.py, tools/grid_view.py),
face positions from p.8 (rear) and p.9 (front) (tools/face_shapes.py, with the per-axis scale correction described in REPORT.md),
meters, screws, colours and group boxes from the maker's orthographic top render (tools/photo_blobs.py, tools/photo_grid.py).
Structure follows the rane-seventy-two-mkii worker's script (copied and adapted, not imported)."""
import json, math, datetime

GUIDE = "raw/manuals/Seventy_User_Guide_v1-3.pdf"
P3, P5, P6, P7, P8, P9 = (GUIDE + "#page=%d" % n for n in (3, 5, 6, 7, 8, 9))
P97, P98 = GUIDE + "#page=97", GUIDE + "#page=98"
ORTHO = "raw/photos-official/ddt_Seventy_Ortho_8x10.jpg"
FLAT = "raw/photos-official/serato_rane-seventy-top-down-flat-xl.jpg"
ANGLE = "raw/photos-official/serato_rane-seventy-top-down-angle-xl.jpg"
FRONTR = "raw/photos-official/ddt_Seventy_Front_Media8x10.jpg"
REARR = "raw/photos-official/ddt_Seventy_Back_Media8x10.jpg"
B02 = "raw/photos-other/bonedo_02_Rane_Seventy_Seitlich.jpg"
B03 = "raw/photos-other/bonedo_03_Rane_Seventy_Seite.jpg"
B04 = "raw/photos-other/bonedo_04_Rane_Seventy_Top.jpg"
BONEDO = "raw/pages/bonedo.de_rane-seventy-test.txt"
RANE = "raw/pages/rane.com_seventy_product_page.txt"
RANE24 = "raw/pages/wayback_20240622_rane.com_seventy.html.txt"
DDT = "raw/pages/digitaldjtips.com_rane-launches-seventy.txt"
DJTT = "raw/pages/djtechtools.com_rane-seventy-launch.txt"
MR = "raw/pages/musicradar.com_namm-2020-rane-seventy.txt"
XF = "raw/pages/wearecrossfader.co.uk_rane-seventy-first-look-review.txt"
SIB = "../rane-seventy-two-mkii/dossier.json"

W, D = 285.0, 414.22
TOPZ = 89.3


def T(v, c, src, note=None):
    o = {"v": v, "c": c, "src": src}
    if note: o["note"] = note
    return o


def conf(pos="drw", size="drw", h="est", tp=0.4, ts=0.4, th=1.5):
    return {"pos": pos, "size": size, "h": h, "tol_mm": {"pos": tp, "size": ts, "h": th}}


WHITE_L = "#ecedef"; DIM = "#a9adb2"
C_WHITE, C_GREY, C_BLUE = "#f3f3f1", "#9a9fa4", "#3f93e0"
KEY_WHITE, KEY_ORANGE, KEY_GREEN, KEY_BLUE, KEY_RED = "#f2f4f4", "#ffb43c", "#62f07e", "#7d9cff", "#ff5a4a"
HNOTE = "height estimated from the sibling rane-seventy-two-mkii, measured there on the maker side render (same knob family); no side view of this unit with known scale"
controls = []


def add(**c):
    c.setdefault("surface", "top")
    controls.append(c)
    return c


def knob(id, section, name, ref, x, y, cap, label=None, sub=None, side=None, ring=None, h=16.8, dia=15.1, scale=True, extra=None):
    style = {"white": "white_cap", "grey": "grey_cap", "blue": "cap", "black": "knob_pointer"}[cap]
    c = add(id=id, section=section, type="knob", name=name, manual_ref=ref, x=x, y=y, dia=dia, h=h, style=style,
            cap_color={"white": C_WHITE, "grey": C_GREY, "blue": C_BLUE, "black": None}[cap], body_color="#1b1b1d",
            label=label, sublabel=sub, conf=conf(h="est", th=1.5), src=P5, h_note=HNOTE)
    if c["cap_color"] is None: del c["cap_color"]
    if ring:
        c["ring_dia"] = ring[0]; c["ring_outer_dia"] = ring[0]; c["ring_note"] = ring[1]
    # legend offsets read off the maker render: the sublabel centre sits about 11.7 mm below the knob centre (13 mm for the lower knobs)
    c["sublabel_gap_mm"] = 5.1 if dia < 14 else (2.85 if ring else 4.15)
    if side: c["side_labels"] = side
    if scale: c["scale"] = {"dots": 11, "gap_mm": round((ring[0] - dia) / 2 + 0.9, 2) if ring else 1.3}
    if extra: c.update(extra)
    return c


def key(id, section, name, ref, x, y, light, label=None, sub=None, w=11.6, d=6.5, hole=(12.5, 7.4), h=2.2, extra=None):
    c = add(id=id, section=section, type="button", name=name, manual_ref=ref, x=x, y=y, w=w, d=d, h=h, shape="rounded_rect",
            style="rect", light=light, label=label, sublabel=sub, hole={"w": hole[0], "d": hole[1]}, corner_r=0.8,
            conf=conf(h="est", th=0.8), src=P5,
            note="drawn outline (mid-stroke) is the hole; the cap is taken 0.9 mm smaller, as on the sibling; lit colour from " + ORTHO)
    if extra: c.update(extra)
    return c


# ---------------- left column: SCROLL/LOAD 1, MIC 1, LOOP 1, PARAMETER 1 ----------------
# ---------------- right column: SCROLL/LOAD 2, SESSION, LOOP 2, PARAMETER 2 ----------------
for n, xl, xr, xc in ((1, 26.4, 45.94, 36.1), (2, 239.21, 258.69, 248.94)):
    s = "nav_%d" % n
    add(id="deck%d.scroll_load" % n, section=s, type="encoder", name="Scroll / Load encoder, push (deck %d)" % n, manual_ref="top 1",
        x=(36.1 if n == 1 else 248.98), y=(18.29 if n == 1 else 18.24), dia=11.0, h=14.2, style="encoder_small",
        conf=conf(size="photo", h="est", ts=0.8), src=P5,
        note="drawing circle 9.0 mm is the knob top; the knurled body reads 11 mm on " + ORTHO, h_note=HNOTE)
    key("deck%d.back" % n, s, "Back (deck %d)" % n, "top 2", xl, 36.54, KEY_RED, label="BACK")
    key("deck%d.load_prep" % n, s, "Load Prep (deck %d)" % n, "top 3", xr, 36.54, KEY_GREEN, label="LOAD PREP")
    lp = "loop_%d" % n
    key("deck%d.loop_on_off" % n, lp, "Loop On/Off / Reloop (deck %d)" % n, "top 10", (36.17 if n == 1 else 248.94), 125.5, KEY_ORANGE,
        label="LOOP ON/OFF", sub="RELOOP", w=31.2, d=8.6, hole=(32.1, 9.5), h=2.4)
    key("deck%d.loop_half" % n, lp, "Loop x1/2 / Loop In (deck %d)" % n, "top 10", xl, 144.67, KEY_ORANGE, label="x1/2", sub="LOOP IN")
    key("deck%d.loop_double" % n, lp, "Loop x2 / Loop Out (deck %d)" % n, "top 10", xr, 144.67, KEY_ORANGE, label="x2", sub="LOOP OUT")
    key("deck%d.param_left" % n, "param_%d" % n, "Parameter \u25c4 (deck %d)" % n, "top 15", xl, 185.38, KEY_WHITE)
    key("deck%d.param_right" % n, "param_%d" % n, "Parameter \u25ba (deck %d)" % n, "top 15", xr, 185.38, KEY_WHITE)

knob("mic1.level", "mic_1", "Mic 1 level", "top 35", 36.1, 57.93, "white", sub="LEVEL")
knob("mic1.tone", "mic_1", "Mic 1 tone", "top 36", 36.1, 84.11, "grey", sub="TONE", side=["LOW", "HI"])
key("mic1.on_duck", "mic_1", "Mic 1 on / duck", "top 37", 26.4, 105.48, KEY_GREEN, label="ON")
key("mic1.echo", "mic_1", "Mic 1 echo", "top 38", 45.94, 105.48, KEY_BLUE, label="ECHO")
knob("session.in_level", "session", "Session in level", "top 33", 248.87, 58.04, "grey", sub="IN")
knob("session.out_level", "session", "Session out level", "top 32", 248.82, 84.19, "grey", sub="OUT")
key("session.in_cue", "session", "Session in cue", "top 34", 258.69, 105.48, KEY_ORANGE, label="CUE")

# ---------------- deck channel strips ----------------
for n, Xs, Xeq, Xm in ((1, 70.59, 100.74, 87.2), (2, 214.37, 184.18, 197.8)):
    s = "deck_%d" % n; dx = "deck%d." % n
    knob(dx + "source", s, "Deck %d source selector (USB A / PH-CD / AUX / USB B)" % n, "top 4", 70.59 if n == 1 else 214.35, 23.87 if n == 1 else 23.79, "black", sub="SOURCE", scale=False,
         extra={"type": "rotary_switch", "style": "selector_pointer", "positions": 4, "angle_deg": -30,
                "scale_legends": ["A (green USB icon)", "PH/CD", "AUX", "B (orange USB icon)"],
                "note": "black knurled selector with a white pointer line (drawn at PH/CD as in the maker render)"})
    knob(dx + "level", s, "Deck %d level (gain)" % n, "top 5", 70.62 if n == 1 else 214.38, 55.95, "white", sub="LEVEL")
    knob(dx + "lp_hp", s, "Deck %d LP/HP filter" % n, "top 9", 70.59 if n == 1 else 214.38, 88.13 if n == 1 else 88.16, "blue", sub="LP / HP", side=["LOW", "HI"])
    for b, yy, ref in (("high", 23.79 if n == 1 else 23.6, "top 6"), ("mid", 56.08, "top 7"), ("low", 88.27 if n == 1 else 88.11, "top 8")):
        knob(dx + "eq_" + b, s, "Deck %d EQ %s" % (n, b), ref, Xeq if b != "high" else (100.98 if n == 1 else 184.29), yy, "white", sub=b.upper(), side=["OFF", "+6"],
             ring=(17.7, "white ring round the knob base read off " + ORTHO + " (17.5-18.5 mm with the render's perspective); the drawing shows only the 15.1 mm knob"), h=15.5)
    add(id=dx + "meter", section=s, type="led_meter", name="Deck %d level meter" % n, x=Xm, y=41.35, w=2.2, d=37.2,
        leds={"count": 8, "pitch": 5.02, "y0": 23.8, "dia": 2.0, "colors": ["#ff3b30", "#ffd23a", "#ffd23a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a"], "lit": 5},
        light="#3ee86a", conf=conf(pos="photo", size="photo", h="est", tp=0.6, ts=0.5), src=ORTHO,
        note="not on the p.5 drawing; 8 LEDs (1 red, 2 yellow, 5 green) from the maker top render")

# ---------------- MIX: main, booth, meters ----------------
knob("mix.main", "mix", "Main level", "top 30", 142.5, 23.95, "grey", sub="MAIN")
knob("mix.booth", "mix", "Booth level", "top 31", 142.47, 56.16, "grey", sub="BOOTH")
add(id="mix.meter", section="mix", type="led_meter", name="Main L/R level meter", x=142.5, y=41.35, w=29.4, d=37.2,
    leds={"count": 8, "pitch": 5.02, "y0": 23.8, "dia": 2.0, "columns": [128.9, 156.1], "colors": ["#ff3b30", "#ffd23a", "#ffd23a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a", "#3ee86a"], "lit": 4},
    light="#3ee86a", conf=conf(pos="photo", size="photo", h="est", tp=0.6, ts=0.5), src=ORTHO, note="two columns either side of the Main / Booth knobs; not on the drawing")

# ---------------- display ----------------
add(id="display", section="fx", type="display", name="1.6 in OLED display", manual_ref="top 16", x=142.5, y=91.25, w=49.84, d=33.58, h=0.8,
    style="oled", screen={"x": 142.6, "y": 89.4, "w": 36.5, "d": 18.3}, accent="#f2f4f8", bezel_mm=1.5,
    housing={"rect": [117.58, 74.46, 167.42, 108.04], "color": "#131514", "finish": "glossy black window"},
    conf=conf(pos="drw", size="drw", h="est", tp=0.3, ts=0.3), src=P5,
    note="housing from the drawing; active area 36.5 x 18.3 mm read off " + ORTHO + " (published: 1.6 in OLED diagonal = 40.6 mm; 36.5 x 18.3 gives 40.8 mm)")

# ---------------- FX plate ----------------
for nm, x in (("echo", 84.04), ("reverb", 103.58), ("brake", 123.06), ("flanger", 162.1), ("phaser", 181.6), ("delay", 201.12)):
    key("fx.%s" % nm, "fx", "FX select: %s" % nm.title(), "top 18", x, 123.4, KEY_BLUE, label=nm.upper())
key("fx.mode", "fx", "FX mode: Flex FX (lit blue) / Software FX (lit amber)", "top 19", 142.6, 125.94, KEY_BLUE, label="FLEX FX", sub="SOFTWARE FX",
    w=11.6, d=11.6, hole=(12.5, 12.5), h=2.4)
add(id="fx.time", section="fx", type="encoder", name="FX parameter knob (TIME), push", manual_ref="top 21", x=129.04, y=149.18, dia=13.5, h=15.0,
    style="encoder", sublabel="TIME", sublabel_gap_mm=2.4, conf=conf(h="est", th=2.0), src=P5, h_note="estimated on " + ANGLE + " against the depth knobs")
add(id="fx.beat", section="fx", type="joystick", name="FX joystick (BEAT)", manual_ref="top 20", x=156.1, y=149.18, dia=10.6, h=11.0,
    sublabel="BEAT", sublabel_gap_mm=3.7, shape_note="round black base 10.6 mm (drawn), thin black lever with a rounded top; drawn by model/extra.js", conf=conf(h="est", th=2.5), src=P5, h_note="estimated on " + ANGLE)
for n, X in ((1, 125.39), (2, 159.61)):
    knob("deck%d.fx_depth" % n, "fx", "FX depth (deck %d)" % n, "top 22", X, 176.48, "blue", sub="DEPTH",
         ring=(17.7, "white ring drawn on p.5 (17.7 mm)"), h=16.0)
for n, X in ((1, 86.42), (2, 198.53)):
    add(id="deck%d.lock_fx" % n, section="fx", type="paddle_lever", name="Lock FX effects toggle (deck %d): latch away, off, momentary toward you" % n,
        manual_ref="top 17", x=X, y=163.2, w=22.4, d=8.85, h=11.0, style="paddle_alu_led", light="#59f86c",
        cap={"color": "#d9dcdf", "finish": "satin silver top with a clear green-lit lens bar", "lens": {"w": 15.3, "d": 1.5}},
        housing={"w": 33.8, "d": 33.8, "inner_ring": 31.65, "well": [25.2, 25.2], "color": "#0d0e10",
                 "led_bar": {"x": X - 0.05, "y": 153.55, "w": 4.07, "d": 0.92}, "led_dot": {"x": X - 0.03, "y": 172.94, "w": 2.1, "d": 1.5}},
        conf=conf(h="est", th=3.0), src=P5,
        note="paddle in a 25.2 mm square well inside a 33.8 mm black housing; removable and can be turned 180 deg (guide p.6); height estimated on " + ANGLE + " and " + B02)

# ---------------- pads, pad-mode keys, tap, shift ----------------
PM_X = [26.73, 49.75, 72.79, 95.81, 118.88]
PM_L = ["HOT CUE", "SAVED LOOP", "ROLL", "SAMPLER", "TRANSPORT"]
PM_C = ["#f2f4f4", "#4cf07a", "#2fe8e0", "#d98bff", "#e6c832"]
PAD_X = [31.36, 58.98, 86.62, 114.25]
PAD_C = [["#c77dff", "#2ff0e0", "#f4f4f4", "#8a9cff"], ["#8a9cff", "#ff6b74", "#c77dff", "#2ff0e0"]]
for n, off in ((1, 0.0), (2, 139.48)):
    for i in range(5):
        x = PM_X[i] + off if n == 1 else [166.19, 189.27, 212.33, 235.4, 258.44][i]
        key("deck%d.pad_mode_%d" % (n, i + 1), "pads_%d" % n, "Pad mode: %s (deck %d)" % (PM_L[i].title(), n), "top 13", round(x, 2), 208.17, PM_C[i],
            label=PM_L[i], w=12.1, d=11.6, hole=(13.0, 12.5), h=2.2)
    for r, yy in enumerate((229.92, 256.1)):
        for i in range(4):
            x = PAD_X[i] if n == 1 else [170.88, 198.56, 226.19, 253.81][i]
            add(id="deck%d.pad_%d" % (n, r * 4 + i + 1), section="pads_%d" % n, type="performance_pad", name="Performance pad %d (deck %d)" % (r * 4 + i + 1, n),
                manual_ref="top 14", x=x, y=yy, w=21.2, d=21.2, h=2.5, style="pad_rgb",
                hole={"w": 22.2, "d": 22.2}, corner_r=1.2, velocity=True, light=PAD_C[r][i], photo_color=PAD_C[r][i],
                conf=conf(pos="drw", size="photo", h="est", ts=0.6, th=0.8), src=P5,
                note="drawn outline 22.2 mm (the opening); the pad reads 21.2-21.5 mm on " + ORTHO + "; bonedo gives 2 cm square (3p)")
key("centre.tap", "centre", "Tap (Shift: main menu)", "top 23", 142.6, 229.96, KEY_WHITE, label="TAP", w=11.6, d=11.6, hole=(12.5, 12.5))
key("centre.shift", "centre", "Shift", "top 11", 142.6, 256.08, KEY_WHITE, label="SHIFT \u2191", w=11.6, d=11.6, hole=(12.5, 12.5))

# ---------------- lower plate: sampler, cue, instant doubles, faders ----------------
knob("sampler.level", "sampler", "Sampler level", "top 24", 28.89, 287.01, "black", sub="SAMPLER LEVEL", dia=13.5,
     ring=(15.7, "white ring = the 15.7 mm circle on p.5"))
knob("cue.mix", "cue", "Cue mix (cue / main)", "top 27", 259.12, 311.15, "black", sub="CUE MIX", side=["CUE", "MAIN"], dia=13.5,
     ring=(15.7, "white ring = the 15.7 mm circle on p.5"))
knob("cue.level", "cue", "Cue (headphone) level", "top 26", 259.12, 338.35, "black", sub="CUE LEVEL", dia=13.5,
     ring=(15.7, "white ring = the 15.7 mm circle on p.5"))
add(id="cue.slider", section="cue", type="fader", name="Cue slider: deck 1 / both / deck 2 (3 positions)", manual_ref="top 25",
    x=263.41, y=286.99, orientation="horizontal", travel_mm=T(20.0, "est", P5, "slot 27.7 mm long; three positions"),
    slot={"y": 286.99, "x0": 239.46, "x1": 267.19, "w": 3.43}, cap={"w": 5.96, "d": 11.05, "h": 8.0, "color": "#202023", "finish": "black plastic, white line", "line_color": "#f2f2f2"},
    w=5.96, d=11.05, h=8.0, conf=conf(h="est", th=2.0), src=P5, note="cap drawn at the deck 2 end, as in the maker render; DECK 1 / DECK 2 printed above the ends")
for n, X in ((1, 125.0), (2, 160.14)):
    key("deck%d.instant_doubles" % n, "centre", "Instant doubles (deck %d)" % n, "top 12", X, 285.42, KEY_GREEN, w=11.6, d=6.4, hole=(12.45, 7.3))

FAD_CAP = {"w": 22.15, "d": 11.91, "h": 12.9, "color": "#26262a", "finish": "satin black plastic, white line on top", "line_color": "#f2f2f2"}
for n, X in ((1, 92.235), (2, 192.79)):
    add(id="deck%d.channel_fader" % n, section="faders", type="channel_fader", name="Deck %d channel fader (MAG FOUR)" % n, manual_ref="top 28",
        x=X, y=298.0, w=22.15, d=11.91, h=12.9, orientation="vertical", travel_mm=T(45, "est", P5, "slot 52.36 mm long; printed scale 39.4 mm (11 ticks, 3.938 pitch); the maker gives no travel"),
        slot={"x": X, "y0": 289.77, "y1": 342.13, "w": 3.59}, cap=dict(FAD_CAP),
        scale={"ticks_n": 11, "pitch_mm": 3.938, "x0": round(X - 12.05, 2), "x1": round(X + 12.05, 2), "y0": 296.26, "y1": 335.64, "drawn_as": "prints fader_ticks_*"},
        conf=conf(h="est", th=1.0), src=P5, h_note=HNOTE,
        note="cap drawn mid-travel on p.5 (22.15 x 11.91 mm); placed near the top (y 298) as in the maker render")
add(id="crossfader", section="faders", type="crossfader", name="Crossfader (MAG FOUR, tension knob on the front)", manual_ref="top 29",
    x=162.0, y=384.29, w=11.91, d=22.26, h=12.9, orientation="horizontal", travel_mm=T(45, "est", P5, "slot 52.3 mm long"),
    slot={"y": 384.29, "x0": 116.35, "x1": 168.65, "w": 3.44}, cap=dict(FAD_CAP, w=11.91, d=22.26),
    scale={"tick_x": [122.84, 126.81, 130.73, 134.64, 150.41, 154.33, 158.19, 162.21], "y0": 372.17, "y1": 396.41, "note": "tick bars above and below the slot"},
    conf=conf(h="est", th=1.0), src=P5, h_note=HNOTE, note="cap drawn centred on p.5; placed at the right end as in the maker render")

# ---------------- prints ----------------
prints = []


def pr(**p):
    p.setdefault("src", P5); prints.append(p); return p


BOX = "#404348"
for idn, rect in (("scroll_box_1", [16.0, 2.5, 56.2, 44.5]), ("scroll_box_2", [228.8, 2.5, 269.0, 44.5]),
                  ("loop_box_1", [16.0, 113.5, 56.2, 162.5]), ("loop_box_2", [228.8, 113.5, 269.0, 162.5]),
                  ("mix_box", [115.5, 2.0, 169.5, 70.0])):
    pr(id=idn, kind="printed_fill", rect=rect, r=2.0, color=BOX, src=ORTHO, conf={"pos": "photo", "tol_mm": {"pos": 1.0}},
       note="lighter printed group panel (lighter than the plate in the maker render and in " + B04 + ")")
for idn, rect in (("param_box_1", [1.3, 166.3, 56.4, 195.6]), ("param_box_2", [228.6, 166.3, 283.7, 195.6])):
    pr(id=idn, kind="printed_fill", rect=rect, r=1.5, color="#3a3c40", src=ORTHO, conf={"pos": "photo", "tol_mm": {"pos": 1.0}},
       note="lighter printed panel around the Parameter keys on the lower plate (clear in the maker render, faint in the real photos)")
for n, R, tab in ((1, [57.72, 2.15, 113.72, 107.98], [57.72, 2.15, 113.72, 7.03]), (2, [171.33, 2.15, 227.28, 107.98], [171.33, 2.15, 227.28, 7.03])):
    pr(id="deck%d_frame" % n, kind="printed_frame", rect=R, r=1.2, color="#5fb4e6", line_mm=0.6, note="blue printed frame (filled black frame on the drawing)")
    pr(id="deck%d_tab" % n, kind="printed_box", rect=tab, r=0.8, color="#5fb4e6", text="DECK %d" % n, text_color="#ffffff", text_size=2.5)
pr(id="fx_plate", kind="raised_inset", rect=[57.67, 113.18, 227.28, 196.49], r=1.2, color="#25262a", height_mm=T(1.2, "est", ANGLE, "separate plate standing proud of the top plate"),
   screw_positions=[[66.2, 120.8], [218.8, 120.8], [66.2, 188.7], [218.8, 188.7]],
   note="separate darker steel FX plate (outer line on p.5); inner lip line at [58.9, 114.42, 226.15, 195.26]; four black screws")
pr(id="fx_plate_lip", kind="printed_frame", rect=[58.9, 114.42, 226.15, 195.26], r=1.0, color="#17181a", line_mm=0.35)
# group headings and loose legends
for t, x, y, sz in (("SCROLL / LOAD", 36.1, 5.0, 2.0), ("SCROLL / LOAD", 248.9, 5.0, 2.0), ("MIX", 142.5, 4.5, 2.4), ("MIC", 18.6, 53.4, 2.4),
                    ("SESSION", 265.0, 53.0, 2.4), ("LOCK FX", 86.42, 142.6, 2.1), ("LOCK FX", 198.53, 142.6, 2.1),
                    ("ON", 86.42, 183.2, 2.0), ("ON", 198.53, 183.2, 2.0), ("\u25c4  PARAMETER  \u25ba", 36.17, 178.2, 2.0), ("\u25c4  PARAMETER  \u25ba", 248.94, 178.2, 2.0),
                    ("INSTANT", 142.6, 283.6, 1.9), ("DOUBLES", 142.6, 287.2, 1.9), ("DECK 1", 243.3, 276.4, 1.9), ("DECK 2", 263.1, 276.4, 1.9)):
    pr(id="t_%s_%d_%d" % (t.split()[0].replace("\u25c4", "param").replace("/", "").lower(), int(x), int(y)), kind="printed_text",
       rect=[round(x - len(t) * sz * 0.36, 2), round(y - sz / 2, 2), round(x + len(t) * sz * 0.36, 2), round(y + sz / 2, 2)], text=t, text_size=sz,
       src=ORTHO, conf={"pos": "photo", "tol_mm": {"pos": 1.0}})
# source selector legends
for n, X in ((1, 70.59), (2, 214.37)):
    for t, dx, dy, col in (("A", -10.6, 15.6, "#7dc242"), ("PH/CD", -3.8, 11.2, WHITE_L), ("AUX", 4.0, 11.1, WHITE_L), ("B", 9.4, 15.6, "#f08a4b")):
        pr(id="deck%d_src_%s" % (n, t.replace("/", "")), kind="printed_text", rect=[round(X + dx - 3.5, 2), round(dy - 1.2, 2), round(X + dx + 3.5, 2), round(dy + 1.2, 2)],
           text=t, text_size=1.8, color=col, src=ORTHO, conf={"pos": "photo", "tol_mm": {"pos": 1.0}},
           note="USB icons above A and B are not drawn (simplified)" if t in ("A", "B") else None)
# BEAT joystick rays (8)
for i in range(8):
    a = math.radians(-90 + 45 * i); r = 8.3
    cx, cy = 156.1 + r * math.cos(a), 149.18 + r * math.sin(a)
    pr(id="beat_ray_%d" % i, kind="printed_line", rect=[round(cx - 1.1, 2), round(cy - 0.2, 2), round(cx + 1.1, 2), round(cy + 0.2, 2)], rot_deg=round(45 * i - 90, 1),
       color=DIM, src=ORTHO, conf={"pos": "photo", "tol_mm": {"pos": 0.6}})
# fader scale bars, crossfader and cue-slider ticks (drawing)
FT = [296.26, 300.23, 304.15, 308.07, 312.04, 315.95, 319.87, 323.84, 327.75, 331.67, 335.64]
for n, dx in ((1, 0.0), (2, 100.55)):
    pr(id="fader_ticks_%d_l" % n, kind="printed_lines", x=[round(80.19 + dx, 2), round(90.44 + dx, 2)], y_list=FT, color="#b9bcc0", line_mm=0.3)
    pr(id="fader_ticks_%d_r" % n, kind="printed_lines", x=[round(94.03 + dx, 2), round(104.28 + dx, 2)], y_list=FT, color="#b9bcc0", line_mm=0.3)
XT = [122.84, 126.81, 130.73, 134.64, 150.41, 154.33, 158.19, 162.21]
pr(id="xf_ticks_rear", kind="printed_lines", x=XT, y=[372.17, 382.57], color="#b9bcc0", line_mm=0.3)
pr(id="xf_ticks_front", kind="printed_lines", x=XT, y=[386.01, 396.41], color="#b9bcc0", line_mm=0.3)
pr(id="cue_slider_ticks_rear", kind="printed_lines", x=[243.27, 253.35], y=[280.92, 285.16], color="#b9bcc0", line_mm=0.3)
pr(id="cue_slider_ticks_front", kind="printed_lines", x=[243.27, 253.35], y=[288.7, 292.99], color="#b9bcc0", line_mm=0.3)
# knob numerals 0 2 4 6 8 10 on the plain scales
NUM = {"mic1.level", "deck1.level", "deck2.level", "mix.main", "mix.booth", "session.in_level", "session.out_level",
       "deck1.fx_depth", "deck2.fx_depth", "sampler.level", "cue.level"}
for c in controls:
    if c["id"] in NUM:
        r = (c["ring_dia"] / 2 + 2.4) if c.get("ring_dia") else c["dia"] / 2 + 3.4
        for i, num in ((0, "0"), (2, "2"), (4, "4"), (6, "6"), (8, "8"), (10, "10")):
            a = math.radians(135 + 27 * i); ax = c["x"] + r * math.cos(a); ay = c["y"] + r * math.sin(a)
            pr(id=c["id"] + ".num" + num, kind="printed_text", rect=[round(ax - 1.8, 2), round(ay - 0.9, 2), round(ax + 1.8, 2), round(ay + 0.9, 2)],
               text=num, text_size=1.6, color=DIM, src=ORTHO, conf={"pos": "est", "tol_mm": {"pos": 0.8}})
prints = [{k: v for k, v in p.items() if v is not None} for p in prints]
# brand marks: never drawn
for idn, rect, note in (("maker_logo", [15.45, 378.82, 46.4, 389.82], "maker logo, bottom left"),
                        ("model_name", [48.5, 380.0, 95.0, 388.0], "model name lettering next to the maker logo"),
                        ("partner_logo", [236.51, 379.52, 269.6, 387.46], "software partner logo, bottom right"),
                        ("fader_logo", [124.5, 347.5, 160.5, 357.0], "fader brand logo and its 'tension adjustable' tagline")):
    pr(id=idn, kind="brand_mark", rect=rect, note=note + ". Never reproduce.")

screws = [[16.9, 7.3], [268.1, 7.3], [119.4, 6.2], [165.6, 6.2],
          [6.0, 157.5], [51.1, 157.5], [233.9, 157.5], [279.0, 157.5], [6.0, 172.0], [51.1, 172.0], [233.9, 172.0], [279.0, 172.0],
          [142.5, 208.0], [6.3, 289.0], [278.7, 289.0], [17.3, 406.1], [267.7, 406.1]]

top_panel = {
    "size_mm": [W, D],
    "print_source": P5 + " (vector legends, outlines) and " + ORTHO + " (colours, group boxes, meters)",
    "height_source": T("no side view with known scale; heights estimated from the sibling rane-seventy-two-mkii (same knob, fader and chassis family) and checked by eye on " + ANGLE + " and " + B02, "est", SIB),
    "light_source": T("lit colours of keys and pads sampled on the maker orthographic top render; unpowered keys and pads are light grey-white (" + B04 + ")", "photo", ORTHO),
    "controls": controls,
    "panels_and_prints": prints,
    "screw_positions": {"v": screws, "c": "photo", "src": ORTHO, "note": "black Phillips screws, +-1 mm (17 here plus 4 on the FX plate = 21)"},
    "wells": [],
}

# ---------------- front panel (guide p.9; x scaled by the 285 mm plate, z corrected for the 1.1 % taller drawing) ----------------
FC = lambda **k: dict(k, surface="front", conf=conf(pos="drw", size="drw", h="est", tp=0.5, ts=0.5, th=2.0), src=P9)
front_controls = [
    FC(id="front.mic2_on", type="switch", x=39.05, z=47.0, manual_ref="front 2", name="Mic 2 on / off", style="mini_bat_toggle", w=5.4, hgt=6.6, protrude=9, label="MIC ON", positions=2, position=0),
    FC(id="front.mic2_level", type="knob", x=71.51, z=51.5, manual_ref="front 3", name="Mic 2 level", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="LEVEL"),
    FC(id="front.mic2_tone", type="knob", x=71.51, z=27.67, manual_ref="front 4", name="Mic 2 tone", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, sublabel="TONE", side_labels=["LOW", "HI"]),
    FC(id="front.mic1_echo", type="knob", x=39.05, z=27.67, manual_ref="front 5", name="Mic 1 echo amount", dia=15.2, protrude=14, style="cap", cap_color=C_BLUE, sublabel="MIC 1 ECHO"),
    FC(id="front.tension", type="knob", x=142.45, z=75.66, manual_ref="front 8", name="Crossfader tension", dia=9.1, protrude=9, style="metal_smooth_no_pointer", label="TENSION", side_labels=["\u2013", "+"]),
    FC(id="front.contour_deck1", type="knob", x=107.0, z=51.45, manual_ref="front 7", name="Deck 1 fader contour", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="DECK 1", side_labels=["SLOW", "FAST"]),
    FC(id="front.contour_xf", type="knob", x=142.53, z=51.45, manual_ref="front 6", name="Crossfader contour", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="CROSSFADER", side_labels=["SLOW", "FAST"]),
    FC(id="front.contour_deck2", type="knob", x=178.0, z=51.45, manual_ref="front 7", name="Deck 2 fader contour", dia=15.2, protrude=14, style="grey_cap", cap_color=C_GREY, label="DECK 2", side_labels=["SLOW", "FAST"]),
    FC(id="front.reverse_deck1", type="switch", x=106.97, z=21.25, manual_ref="front 9", name="Deck 1 fader reverse", shape="slide", style="slide_2pos", w=6.08, hgt=3.33, protrude=2, label="REVERSE", side_labels=["OFF", "ON"]),
    FC(id="front.reverse_xf", type="switch", x=142.5, z=21.25, manual_ref="front 9", name="Crossfader reverse", shape="slide", style="slide_2pos", w=6.08, hgt=3.33, protrude=2, label="REVERSE", side_labels=["OFF", "ON"]),
    FC(id="front.reverse_deck2", type="switch", x=178.03, z=21.25, manual_ref="front 9", name="Deck 2 fader reverse", shape="slide", style="slide_2pos", w=6.08, hgt=3.33, protrude=2, label="REVERSE", side_labels=["OFF", "ON"]),
    FC(id="front.split_cue", type="switch", x=206.18, z=44.81, manual_ref="front 10", name="Split cue", shape="slide", style="slide_2pos", w=6.08, hgt=3.2, protrude=2, label="SPLIT CUE"),
    FC(id="front.phones_3_5", type="socket", x=231.81, z=43.78, manual_ref="front 1", name="Headphones 3.5 mm TRS", dia=6.6, style="jack_3_5", protrude=1.0),
    FC(id="front.phones_6_35", type="socket", x=251.0, z=47.9, manual_ref="front 1", name="Headphones 6.35 mm TRS", dia=15.2, style="jack_6_35_nut"),
]
front_prints = [
    {"id": "front.mic2_frame", "kind": "printed_frame", "rect_xz": [21.9, 10.7, 86.3, 68.4], "r": 1.5, "title": "MIC 2", "color": WHITE_L, "src": P9},
    {"id": "front.mic1_echo_frame", "kind": "printed_frame", "rect_xz": [21.9, 10.7, 55.3, 41.2], "r": 1.5, "color": WHITE_L, "src": P9},
    *[{"id": "front.t_%d" % i, "kind": "printed_text", "x": x, "z": z, "text": t, "size": sz, "src": P9} for i, (t, x, z, sz) in enumerate([
        ("CONTOUR CONTROLS", 142.5, 34.0, 1.8), ("HEADPHONES", 241.4, 33.6, 1.8), ("\u2013", 135.0, 75.7, 2.0), ("+", 150.0, 75.7, 2.0),
        ("0", 33.6, 18.6, 1.4), ("10", 44.6, 18.6, 1.4), ("2", 29.3, 29.8, 1.4), ("8", 48.9, 29.8, 1.4), ("4", 34.7, 37.3, 1.4), ("6", 43.5, 37.3, 1.4),
        ("0", 66.0, 42.4, 1.4), ("10", 77.1, 42.4, 1.4), ("2", 61.7, 53.6, 1.4), ("8", 81.4, 53.6, 1.4), ("4", 67.1, 61.1, 1.4), ("6", 75.9, 61.1, 1.4)])],
    {"id": "front.contour_bracket", "kind": "printed_line", "rect_xz": [97.0, 36.0, 188.0, 36.3], "color": WHITE_L, "src": P9},
    {"id": "front.headphones_bracket", "kind": "printed_line", "rect_xz": [222.6, 35.8, 262.0, 36.1], "color": WHITE_L, "src": P9},
    {"id": "front.logo", "kind": "brand_mark", "rect_xz": [228.35, 64.38, 259.65, 75.48], "note": "maker logo. Never reproduce.", "src": P9},
]
front_panel = {"face_mm": {"x0": 1.5, "x1": 283.5, "z0": 7.7, "z1": 84.8, "note": "flat face between the bumper handles; the 2.76 mm double top plate edge runs above it", "c": "est"},
               "controls": front_controls, "prints": front_prints,
               "screw_positions": {"v": [[30.2, 45.6], [192.8, 22.6], [218.4, 45.8]], "c": "photo", "src": FRONTR, "note": "black Phillips screws on the front face (x, z), +-1.5 mm; not on the p.9 drawing"},
               "handles": {"count": 2, "x": [11.0, 274.0], "bar_w_mm": 6.08, "z0": 14.1, "z1": 81.0,
                           "projection_mm": T(17.0, "photo", ORTHO, "centre line of the round bar; its outer edge stands 19.8 mm in front of the top's front edge on the top render"),
                           "src": P9, "conf": conf(pos="drw", size="drw", h="photo", tp=0.4, ts=0.5)},
               "note": "no footswitch jack on this face (drawing p.9, maker front render, bonedo front photo), although the spec list names one; see body.published.conflicts"}

# ---------------- rear panel (guide p.8; z corrected for the 2 % squashed drawing) ----------------
def RC(xrv, **k):
    return dict(k, surface="rear", x=round(W - xrv, 2), x_rear_view=xrv, conf=conf(pos="drw", size="drw", h="est", tp=0.5, ts=0.5), src=P8)


rear_controls = [
    RC(31.36, id="rear.power_switch", type="button", z=42.1, manual_ref="rear 2", name="Power switch (rocker, in the power-entry module)", style="rocker_unlit", w=24.4, d=5.0, hgt=11.2, protrude=2.5),
    RC(31.36, id="rear.ac_in", type="socket", z=21.5, manual_ref="rear 1", name="AC inlet IEC C14 (100-240 V, 50/60 Hz, 30 W)", w=25.8, hgt=17.7, flange_w=31.4, style="iec_c14_module",
       note="power-entry module 31.4 x 38.4 mm (x 15.67-47.05, z 12.2-50.6) holding the rocker above the inlet"),
    RC(69.87, id="rear.main_out_r", type="socket", z=28.3, manual_ref="rear 3", name="Main out right XLR male", dia=22.4, style="xlr_male", label="RIGHT"),
    RC(97.8, id="rear.main_out_l", type="socket", z=28.3, manual_ref="rear 3", name="Main out left XLR male", dia=22.4, style="xlr_male", label="LEFT"),
    RC(122.9, id="rear.booth_l", type="socket", z=41.5, manual_ref="rear 4", name="Booth out L 6.35 mm TRS", dia=17.3, style="jack_6_35_nut"),
    RC(122.9, id="rear.booth_r", type="socket", z=22.3, manual_ref="rear 4", name="Booth out R 6.35 mm TRS", dia=17.3, style="jack_6_35_nut"),
    *[RC(xr, id="rear.%s_%s" % (nm, lr), type="socket", z=z, manual_ref=ref, name="%s %s RCA" % (title, lr.upper()), dia=11.7, style="rca_white" if lr == "l" else "rca_red")
      for nm, title, xr, ref in (("session_out", "Session out", 142.43, "rear 6"), ("session_in", "Session in", 156.62, "rear 5"),
                                 ("deck2_aux", "Deck 2 aux in", 176.4, "rear 10"), ("deck2_phcd", "Deck 2 PH/CD in", 190.57, "rear 7"),
                                 ("deck1_aux", "Deck 1 aux in", 210.35, "rear 10"), ("deck1_phcd", "Deck 1 PH/CD in", 224.53, "rear 7"))
      for lr, z in (("l", 36.5), ("r", 22.3))],
    RC(190.54, id="rear.deck2_phcd_sel", type="switch", z=50.4, manual_ref="rear 8", name="Deck 2 PH/CD selector", shape="slide", style="slide_2pos", w=6.1, hgt=3.2, protrude=2, side_labels=["PH", "CD"]),
    RC(224.54, id="rear.deck1_phcd_sel", type="switch", z=50.41, manual_ref="rear 8", name="Deck 1 PH/CD selector", shape="slide", style="slide_2pos", w=6.1, hgt=3.2, protrude=2, side_labels=["PH", "CD"]),
    RC(165.6, id="rear.ground_deck2", type="socket", z=64.0, manual_ref="rear 9", name="Phono ground (deck 2) thumb screw", dia=12.8, style="ground_thumbscrew", protrude=12),
    RC(197.7, id="rear.ground_deck1", type="socket", z=64.0, manual_ref="rear 9", name="Phono ground (deck 1) thumb screw", dia=12.8, style="ground_thumbscrew", protrude=12),
    RC(249.13, id="rear.mic1_in", type="socket", z=59.2, manual_ref="rear 11", name="Mic 1 combo XLR / 6.35 mm", dia=24.3, style="xlr_combo", label="MIC 1"),
    RC(249.13, id="rear.mic2_in", type="socket", z=27.3, manual_ref="rear 11", name="Mic 2 combo XLR / 6.35 mm", dia=24.3, style="xlr_combo", label="MIC 2"),
    RC(268.66, id="rear.mic1_line_mic", type="switch", z=65.24, manual_ref="rear 12", name="Mic 1 line / mic selector", shape="slide", style="slide_2pos_vertical", w=3.29, hgt=6.05, protrude=2, label="LINE", sublabel="MIC"),
    RC(268.66, id="rear.mic2_line_mic", type="switch", z=33.41, manual_ref="rear 12", name="Mic 2 line / mic selector", shape="slide", style="slide_2pos_vertical", w=3.29, hgt=6.05, protrude=2, label="LINE", sublabel="MIC"),
    RC(110.5, id="rear.ctrl_usb_deck2", type="socket", z=63.5, manual_ref="rear 13", name="Controller USB-A (deck 2)", style="usb_a_vertical", w=7.1, hgt=14.5, opening={"w": 5.1, "hgt": 12.5}, label="DECK 2"),
    RC(135.34, id="rear.ctrl_usb_deck1", type="socket", z=63.5, manual_ref="rear 13", name="Controller USB-A (deck 1)", style="usb_a_vertical", w=7.1, hgt=14.5, opening={"w": 5.1, "hgt": 12.5}, label="DECK 1"),
    RC(67.18, id="rear.usb_b_b", type="socket", z=62.0, manual_ref="rear 14", name="Computer USB-B port 'USB B'", style="usb_b_orange", w=13.86, hgt=12.36, opening={"w": 12.2, "hgt": 11.0}, label="USB B"),
    RC(87.52, id="rear.usb_b_a", type="socket", z=62.0, manual_ref="rear 14", name="Computer USB-B port 'USB A'", style="usb_b_orange", w=13.86, hgt=12.36, opening={"w": 12.2, "hgt": 11.0}, label="USB A"),
]
rear_prints = [
    {"id": "rear.logo", "kind": "brand_mark", "rect_xz_rear_view": [15.73, 68.59, 47.13, 79.79], "note": "maker logo. Never reproduce.", "src": P8},
    {"id": "rear.model_name", "kind": "brand_mark", "rect_xz_rear_view": [14.4, 61.7, 48.4, 65.5], "note": "model name lettering. Never reproduce.", "src": P8},
    {"id": "rear.section_lines", "kind": "printed_lines", "x_rear_view": [111.95, 134.12, 167.77, 200.12], "z": [13.0, 54.0], "note": "vertical dividers between I/O groups below the horizontal line", "src": P8},
    {"id": "rear.section_lines_upper", "kind": "printed_lines", "x_rear_view": [97.84, 150.11], "z": [55.0, 76.6], "src": P8},
    {"id": "rear.section_line_mic", "kind": "printed_lines", "x_rear_view": [234.47], "z": [13.0, 76.6], "src": P8},
    {"id": "rear.divider_h", "kind": "printed_line", "rect_xz_rear_view": [58.2, 54.25, 234.5, 54.75], "color": WHITE_L, "src": P8},
    *[{"id": "rear.t_%d" % i, "kind": "printed_text", "x": round(W - xr, 2), "x_rear_view": xr, "z": z, "text": t, "size": sz, "src": P8, "conf": {"pos": "est", "tol_mm": {"pos": 1.5}}} for i, (t, xr, z, sz) in enumerate([
        ("TWELVE / CONTROLLER", 123.0, 80.6, 1.7), ("PHONO GROUNDS", 181.6, 77.2, 1.7), ("MAIN OUT", 83.9, 51.7, 1.7), ("BOOTH", 122.9, 51.7, 1.7),
        ("SESSION I/O", 149.5, 51.7, 1.7), ("OUT", 142.43, 45.2, 1.6), ("IN", 156.62, 45.2, 1.6), ("DECK-2", 176.0, 51.7, 1.7), ("AUX", 176.4, 45.2, 1.6), ("PH/CD", 190.57, 45.2, 1.6),
        ("DECK-1", 210.0, 51.7, 1.7), ("AUX", 210.35, 45.2, 1.6), ("PH/CD", 224.53, 45.2, 1.6), ("PH", 184.4, 50.4, 1.4), ("CD", 196.6, 50.4, 1.4), ("PH", 218.4, 50.4, 1.4), ("CD", 230.6, 50.4, 1.4),
        ("L", 117.0, 41.5, 1.5), ("R", 117.0, 22.3, 1.5), ("L", 149.5, 36.5, 1.4), ("R", 149.5, 22.3, 1.4), ("L", 183.5, 36.5, 1.4), ("R", 183.5, 22.3, 1.4), ("L", 217.4, 36.5, 1.4), ("R", 217.4, 22.3, 1.4)])],
]
rear_panel = {"face_mm": {"x0": 1.5, "x1": 283.5, "z0": 7.2, "z1": 85.2, "c": "est"}, "controls": rear_controls, "prints": rear_prints,
              "note": "same rear layout as the sibling rane-seventy-two-mkii; ground thumb screws stand about 15 mm proud of the rear top edge on " + ORTHO}


# ---------------- end faces (bonedo side photo, perspective; +-6 mm) ----------------
def end_panel(side):
    return {"size_mm": [D, 83.6], "controls": [], "prints": [
        {"id": side + ".grooves_rear", "kind": "printed_lines", "y": [24.4, 142.7], "z_list": [64.3, 44.8, 26.5], "note": "three pressed horizontal grooves", "src": B03},
        {"id": side + ".grooves_front", "kind": "printed_lines", "y": [288.8, 403.6], "z_list": [64.3, 44.8, 26.5], "src": B03},
        {"id": side + ".logo", "kind": "brand_mark", "rect_yz": [161.8, 25.6, 276.6, 67.9], "note": "large white maker logo relief in an outlined box (bonedo: 'weisses Brand-Relief' on both sides). Never reproduce.", "src": B03}],
        "screw_positions": {"v": [[408.0, 81.0]], "c": "photo", "src": B03, "note": "one black screw near the front top corner (y, z), +-3 mm"},
        "note": "plain black steel side, no controls; y from the rear edge, z up from the desk. Measured on the real left-side photo (horizontal 2.874 px/mm, vertical 2.25 px/mm, mild perspective, +-6 mm); the right side is assumed to mirror it (bonedo: logo on both sides).",
        "conf": {"pos": "photo", "tol_mm": {"pos": 6.0}}}


dossier = {
    "schema_version": "1.1",
    "id": "rane-seventy",
    "generated": datetime.date(2026, 12, 18).isoformat(),
    "identity": {
        "brand": "RANE", "model": "SEVENTY", "maker": "RANE (inMusic Brands, Inc.)", "category": "mixer",
        "decks": 2, "mixer_channels": 2,
        "year_released": T(2020, "3p", MR, "announced at NAMM, January 2020 (MusicRadar 18 Jan 2020, Crossfader 15 Jan 2020); 'available from Q2 2020' (Digital DJ Tips, DJ TechTools)"),
        "status": "current on rane.com (product page saved 2026)",
        "item_no": None,
        "naming": "Show as \"In the style of a 2-channel battle mixer\"; never with the maker's name or marks, never as affiliated.",
        "sibling": "rane-seventy-two-mkii (same chassis, rear I/O, faders and family; touchscreen instead of the OLED + Lock FX section)",
        "variants": [
            {"model": "SEVENTY A-Trak Signature Edition", "dossier": "rane-seventy-a-trak",
             "differences": ["own dossier; only links recorded here (silver finish and Fader FX per raw/NOT-FOUND.md)"],
             "src": [BONEDO + " (links to its test and news, lines 577 and 594)"]}],
    },
    "coordinate_system": {"units": "mm",
                          "top": "origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ",
                          "front_panel": "x as on top, z up from the desk", "rear_panel": "x in the unit frame (mirrored when seen from behind); x_rear_view from the viewer's left when looking at the back; z up from the desk",
                          "left_panel": "y from the rear edge, z up from the desk", "right_panel": "y from the rear edge, z up from the desk",
                          "heights": "h is height above the top face; the top face is 89.3 mm above the desk"},
    "confidence_tags": {"pub": "stated by the maker", "3p": "stated by a third party (saved page text in raw/pages/)",
                        "drw": "measured on the maker's to-scale vector drawing in the user guide v1.3 (p.5 top, p.8 rear, p.9 front), scaled so the plate is the published 285 mm wide",
                        "photo": "measured on a maker render or a real photo scaled by a published or drawn size", "est": "estimate", "mem": "model memory, not checked"},
}

dossier["body"] = {
    "published": {
        "width_mm": T(285, "pub", P98, "11.2 in"), "depth_mm": T(445, "pub", P98, "17.5 in; includes the front handles and the rear connectors; the top face is 414.2 mm"),
        "height_mm": T(105, "pub", P98, "4.13 in; includes the knobs: top face 89.3 + tallest knob about 16.8 = 106.1 mm"),
        "weight_kg": T(5.6, "pub", P98, "12.3 lb"),
        "third_party": [T("285 x 445 x 105 mm, 5.6 kg, identical to the Seventy-Two; brushed-steel double-panel chassis; two steel handles", "3p", BONEDO)],
        "conflicts": [
            "Depth: 445 mm published (maker, bonedo) vs 414.2 mm top face on the p.5 drawing; 414.2 + 19.8 mm handles (outer edge, top render) + about 15 mm rear ground screws = 449 mm, so 445 is the overall depth within 1 %.",
            "Height: 105 mm published vs 89.3 mm to the top face (p.8 89.2, p.9 89.3) + about 16.8 mm knobs = 106.1 mm.",
            "Footswitch: the maker's spec list (guide p.98 and rane.com) names '(1) 1/4 in TRS input (Footswitch)', but no footswitch jack appears on the p.9 front drawing, the p.8 rear drawing, the maker front and rear renders or the bonedo photos; the list appears to be carried over from the Seventy-Two. Not modelled.",
            "Pads: 22.2 mm opening on the drawing, 21.2-21.5 mm pad on the maker render, '2 cm im Quadrat' (bonedo, 3p).",
            "USB: the maker lists '2x USB Type-B ports' while the rear legends read 'USB B' and 'USB A'; both are Type-B sockets (computer A and computer B)."]},
    "measured": {
        "top_face_width_mm": T(285.0, "pub", P5, "the drawing is scaled so the outline equals the published width (0.894033 mm/pt)"),
        "top_face_depth_mm": T(414.22, "drw", P5),
        "top_face_above_desk_mm": T(TOPZ, "drw", P9, "p.9 front 89.3 mm, p.8 rear 89.2 mm, after correcting each drawing's vertical scale with its round connectors"),
        "top_plate_mm": T(2.76, "drw", P8, "two stacked steel plates (p.8 lines at 86.758 and 89.277 pt)"),
        "feet_height_mm": T(5.66, "drw", P8, "p.9 gives 5.63"),
        "tallest_part_above_top_mm": T(16.8, "est", SIB, "column knobs; EQ knobs 15.5, encoders 14.2, fader caps 12.9 (sibling side-render values)"),
        "handle_projection_mm": T(17.0, "photo", ORTHO, "bar centre line; outer edge 19.8 mm"),
        "rear_projection_mm": T(15.0, "photo", ORTHO, "phono ground thumb screws beyond the rear top edge (render perspective +-2 mm)"),
        "scale_checks": [
            "Maker orthographic top render (" + ORTHO + "): body 864.3 px wide at 3.0326 px/mm gives 413.8 mm deep (drawing 414.22, -0.1 %).",
            "Maker flat top render (" + FLAT + "): 626 px wide at 2.1965 px/mm gives 415.2 mm deep (+0.2 %).",
            "Drawing scale per axis: p.5 knob circles are round (15.07 x 15.07 mm), so one scale serves x and y; p.8 circles are 2 % short vertically and p.9 1.1 % tall, so their z values use K/0.98 and K/1.011.",
            "Rear (p.8) and front (p.9) drawings scaled by the same 285 mm plate give the top face at 89.2 / 89.3 mm and the feet at x 38.4 / 246.6 on both.",
            "OLED active area 36.5 x 18.3 mm (render) = 40.8 mm diagonal; published 1.6 in = 40.6 mm.",
            "Deck meters on the render: x 87.2 / 197.8, symmetric about x 142.5 within 0.0 mm; the drawing's knobs are symmetric about 142.5 within 0.1 mm."]},
    "silhouette_top": {"shape": "rounded rectangle", "corner_radius_mm": T(1.3, "drw", P5), "outline_mm": [[0, 0], [W, 0], [W, D], [0, D]],
                       "extras": "two U-shaped bumper handles stand about 20 mm out of the front face near each end; rear ground screws and jacks up to about 15 mm proud of the rear face"},
    "modules": [
        {"id": "upper_plate", "rect": [0, 0, W, 164.09], "note": "upper steel plate: scroll/load, mic, decks, mix, display, session, loop boxes"},
        {"id": "lower_plate", "rect": [0, 165.27, W, D], "note": "lower steel plate: parameter keys, pads, faders (same tone as the upper plate in the real photos; darker in the maker render)"},
        {"id": "fx_plate", "rect": [57.67, 113.18, 227.28, 196.49], "r": 1.2, "color": "#25262a", "note": "separate FX plate straddling the seam, four screws"}],
    "seams": [
        {"y": 164.09, "x0": 1.23, "x1": 56.49, "c": "drw", "width_mm": 0.5}, {"y": 165.27, "x0": 1.23, "x1": 56.49, "c": "drw", "width_mm": 0.4},
        {"y": 164.09, "x0": 228.51, "x1": 283.77, "c": "drw", "width_mm": 0.5}, {"y": 165.27, "x0": 228.51, "x1": 283.77, "c": "drw", "width_mm": 0.4},
        {"note": "the upper and lower plates meet under the FX plate; the double steel top plate (2.76 mm) lies on a steel tray", "c": "drw"}],
    "end_caps": None,
    "front_fascia": {"print": "white legends; maker logo top right (brand_mark)", "handles": "two U-shaped steel bumper handles", "controls": "see front_panel"},
    "feet": {"count": 4, "shape": "rectangular rubber feet", "size_mm": T([20.3, 20.3], "drw", P8, "width 20.3 mm on both face drawings; depth not seen (no underside image), assumed square"),
             "height_mm": T(5.66, "drw", P8), "centres_mm": [{"x": 38.4, "y": 30.0}, {"x": 246.6, "y": 30.0}, {"x": 38.4, "y": 384.0}, {"x": 246.6, "y": 384.0}],
             "conf": {"pos": "est", "tol_mm": {"pos": 10.0}}, "src": P8, "note": "x from the front and rear drawings (drw); y is an estimate: no underside view exists"},
    "underside": {"v": None, "c": "est", "src": "raw/NOT-FOUND.md", "note": "no underside photo or drawing found"},
    "side_insets": [],
    "top_plate_finish": "matte charcoal powder-coated steel with white legends; lighter printed group boxes; blue deck frames; darker FX plate",
    "engine": {"body_color": "#1c1d20", "face_color": "#1e1f22", "top_color": "#2a2c30", "legend_color": WHITE_L, "legend_dim_color": DIM,
               "top_plate_mm": 2.76, "top_plate_color": "#2a2c30", "top_roughness": 0.74, "body_roughness": 0.62,
               "note": "bumper handles, Lock FX housings and paddles, OLED window, black screws, side grooves and the FX plate edge are drawn by model/extra.js"},
}
dossier["materials"] = [
    {"part": "chassis, side panels, top plates", "material": T("steel", "pub", RANE24, "\"Solid Steel\", \"Built like a tank\"; rane.com now: \"rugged metal chassis\""), "finish": "matte charcoal powder coat (bonedo: brushed steel, double panel)",
     "color_hex": T("#2a2c30", "photo", B04, "real photo reads #1f-#27 under room light; the maker render #5b-#72 under studio light")},
    {"part": "group boxes", "material": T("print", "photo", ORTHO), "finish": "lighter grey print", "color_hex": T(BOX, "photo", B04, "real photo #38-#47")},
    {"part": "FX plate", "material": T("steel", "est", None), "finish": "matte black", "color_hex": T("#25262a", "photo", ORTHO)},
    {"part": "side panels and faces", "material": T("steel", "pub", RANE24), "finish": "matte black", "color_hex": T("#1c1d20", "photo", B03)},
    {"part": "knobs", "material": T("rubber-coated plastic, knurled black body with white, grey or blue caps", "3p", BONEDO, "\"gummierten, sehr griffigen ... Knobs ... neuen weissen Kuppe\""),
     "finish": "black body; white, grey or blue cap", "color_hex": T({"white": C_WHITE, "grey": C_GREY, "blue": C_BLUE, "body": "#1b1b1d"}, "photo", ORTHO)},
    {"part": "EQ / depth / lower knob rings", "material": T("white ring", "photo", ORTHO), "finish": "white", "color_hex": T("#f0f0f0", "photo", ORTHO)},
    {"part": "keys", "material": T("translucent plastic, back-lit", "photo", ORTHO), "finish": "light grey unlit; red, green, blue, orange, white lit",
     "color_hex": T({"white": KEY_WHITE, "orange": KEY_ORANGE, "green": KEY_GREEN, "blue": KEY_BLUE, "red": KEY_RED}, "photo", ORTHO)},
    {"part": "pads", "material": T("rubber pads, velocity-sensitive, RGB back-lit", "3p", BONEDO, "\"gummierten Pad-Oberflaeche\""), "finish": "light grey unlit", "color_hex": T("#d8e1ea", "photo", B04)},
    {"part": "Lock FX paddles", "material": T("metal top with a lit lens bar (material not stated)", "est", None), "finish": "satin silver with a green-lit lens bar", "color_hex": T("#d9dcdf", "photo", ORTHO)},
    {"part": "OLED window", "material": T("glossy black window", "photo", ORTHO), "finish": "gloss", "color_hex": T("#131514", "photo", ORTHO)},
    {"part": "fader caps", "material": T("plastic", "est", None), "finish": "satin black with a white line", "color_hex": T("#26262a", "photo", ORTHO)},
    {"part": "bumper handles", "material": T("steel", "3p", BONEDO, "\"zwei praktischen Stahlgriffe\""), "finish": "matte black", "color_hex": T("#151618", "photo", FRONTR)},
]
dossier["specs"] = {
    "release": dossier["identity"]["year_released"],
    "price_launch": [T("US$1,499", "3p", DDT), T("US$1,499", "3p", DJTT), T("US$1,499 street", "3p", XF), T("US$1,500", "3p", MR), T("EUR 1,699 (dealer, 2020)", "3p", BONEDO)],
    "software": [T("Serato DJ Pro (DVS included)", "pub", RANE)],
    "channels": 2,
    "display": T("1.6 in OLED (diagonal)", "pub", P98),
    "pads": T("16 velocity-sensitive multi-colour back-lit pads (8 per deck, 10 modes each)", "pub", P98),
    "faders": T("3 MAG FOUR tension-adjustable faders (2 channel, 1 crossfader); external crossfader tension knob; reverse and contour per fader", "pub", P98),
    "fader_travel_mm": T(45, "est", P5, "slots 52.3 mm long; no published travel"),
    "fx": T("six internal Flex FX (Echo, Reverb, Brake, Flanger, Phaser, Delay) or Serato software FX; two Lock FX paddles; FX parameter knob, joystick and tap", "pub", P6),
    "audio": {
        "converters": T("AKM, 24-bit, 48 kHz; DSP 32-bit floating point", "pub", P97),
        "dynamic_range_db": T({"ADC": 114, "DAC": 114, "CD_in_to_analog_out": 111, "CD_in_to_USB_out": 114, "USB_in_to_analog_out": 114}, "pub", P97),
        "mic_inputs": T("2 combo XLR / 6.35 mm, mic/line switch; gain 30 dB mic, 4.75 dB line; max 0.126 Vrms mic, 2.3 Vrms line; trim off to +20 dB", "pub", P97),
        "aux_inputs": T("4 Vrms max, 114 dB DR", "pub", P97),
        "phono": T("RIAA +0.1/-0.2 dB, 30 dB gain, 126 mV max", "pub", P97),
        "session_in": T("4 Vrms max", "pub", P97),
        "main_out": T("XLR, 20 Hz-20 kHz +-0.2 dB, 8 Vrms max, THD+N 0.002 %", "pub", P97),
        "booth_out": T("6.35 mm TRS, 8 Vrms max, THD+N 0.002 %", "pub", P97),
        "session_out": T("RCA, 4 Vrms max, THD+N 0.002 %", "pub", P97),
        "headphones": T("6.35 mm and 3.5 mm TRS, 4 V no load, 96 mW into 50 ohm, THD+N 0.003 %", "pub", P97)},
    "power": T("IEC inlet, 100-240 V 50/60 Hz, 30 W", "pub", P98),
    "box_contents": T(["Seventy", "power cable", "2 NoiseMap control vinyl", "2 control CDs", "Pitch 'n Time download card", "2 USB cables", "stickers", "user guide", "safety & warranty manual"], "pub", P3),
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
    {"panel": "rear", "type": "USB-A", "count": 2, "role": "Twelve / controller ports deck 1/2"},
    {"panel": "rear", "type": "USB-B", "count": 2, "role": "Computer ports 'USB A' and 'USB B'"},
    {"panel": "rear", "type": "IEC C14 + rocker", "count": 1, "role": "Power in and switch"},
    {"panel": "front", "type": "6.35 mm TRS", "count": 1, "role": "Headphones"},
    {"panel": "front", "type": "3.5 mm TRS", "count": 1, "role": "Headphones"},
    {"panel": "front", "type": "6.35 mm TRS", "count": 0, "role": "Footswitch: listed in the spec, not present on the drawings or photos (see conflicts)"}]
dossier["top_panel"] = top_panel
dossier["left_panel"] = end_panel("left")
dossier["right_panel"] = end_panel("right")
dossier["front_panel"] = front_panel
dossier["rear_panel"] = rear_panel
dossier["internals"] = {
    "known": [],
    "not_known": ["internal layout, boards and part numbers (no service manual, parts list or teardown found; see raw/NOT-FOUND.md)",
                  "underside: feet positions, screws, label", "fader travel (not published)", "exact knob, fader-cap and paddle heights (no side view with known scale)"],
    "note": "bonedo: same chassis, connectors and sound engine as the Seventy-Two"}
dossier["models_3d"] = {"exact": None, "nearest": [],
                        "searched": "see raw/NOT-FOUND.md", "technique_refs": ["engine parts in /home/user/engine-dev/engine/src/parts.js", "rane-seventy-two-mkii/model/extra.js (handles, dark screws, paddle housings, end grooves)"]}

# reference files and links from raw/sources.json
src = json.load(open("raw/sources.json"))
dossier["reference_files"] = [{k: s.get(k) for k in ("file", "url", "page_url", "kind", "view", "source_type", "owner", "pixels", "notes")} for s in src if s.get("file")]
links = [{"url": s.get("url") or s.get("page_url"), "owner": s.get("owner"), "notes": s.get("notes")} for s in src if not s.get("file")]
dossier["reference_links"] = links
dossier["gaps"] = [
    "No underside image: feet depth and y positions are estimates.",
    "No side view with a known scale: knob, encoder, fader-cap, joystick and paddle heights are estimates (sibling values, checked by eye on the 3/4 renders).",
    "Fader travel is not published (45 mm estimated; slots 52.3 mm).",
    "Meters, group boxes, screws and the OLED active area are not on the p.5 drawing; placed from the maker top render (+-0.6 to 1 mm).",
    "Knob numerals, USB icons on the source selectors and small arrows are simplified.",
    "End grooves and logo box measured on one real side photo with mild perspective (+-6 mm); the right end is assumed to mirror the left.",
    "Pad colours depend on the pad mode; those here are the maker render's.",
    "The spec's footswitch input is not modelled (not seen on any drawing or photo)."]

json.dump(dossier, open("dossier.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter
print("controls", len(controls), dict(Counter(c["type"] for c in controls)), "prints", len(prints), "front", len(front_controls), "rear", len(rear_controls))
