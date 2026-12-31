#!/usr/bin/env python3
"""Writes dossier.json for x1850-prime from the measurements below.

Run from the device folder:  python3 -I tools/build_dossier.py
Top-panel positions were measured on the user guide v1.4 p.6 vector drawing (tools/vec_measure.py, scale set by the
published 310.9 mm width); rear positions on the maker rear render (13.294 px/mm); heights on the maker rear render.
"""
import json, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
W, D, TOP = 310.9, 434.2, 90.6
MAN = "raw/manuals/X1850-PRIME_User-Guide_v1.4.pdf"
DRW = MAN + "#page=6"
DRW_REAR = MAN + "#page=9"
TOPR = "raw/photos-retailer/zzounds_X1850_Ortho_Media_812068-07f1055c98a30bf7889e346849c54494.jpg"
REAR = "raw/photos-retailer/zzounds_X1850_Rear_Media_812068-73fc8b6f299172204bf8d099224dbfbd.jpg"
ANGLE = "raw/photos-retailer/zzounds_X1850_Angle_Media_812068-f510dee4c38da78912d05ff07b2bad8c.jpg"
PP = "raw/pages/denondj_x1850-prime_product-page.txt"
SPEC = MAN + "#page=74"

LEG, DIM = "#e9eaec", "#b9babd"
GREEN, CUEBLUE, ONBLUE, RINGW = "#56d24c", "#3d7be0", "#5ec6f4", "#d6d7da"
M_BLUE, M_WHITE, M_GREEN, RED = "#3b62ae", "#f4f4f4", "#63b943", "#e91d26"
KNOB, GREYK = "#18191b", "#8a8c90"

C, P = [], []  # top controls, top prints


def conf(pos="drw", size="drw", h="est", tp=0.3, ts=0.3, th=1.5):
    return {"pos": pos, "size": size, "h": h, "tol_mm": {"pos": tp, "size": ts, "h": th}}


def T(cx, cy, s, size=1.7, section=None, align="center", color=None, w=None, c="drw", src=DRW, **kw):
    """printed text centred on (cx, cy); s may be a list of lines (cy = [first, last] line centres)."""
    lines = s if isinstance(s, list) else [s]
    if isinstance(cy, (list, tuple)):
        dy = (cy[1] - cy[0]) / max(1, len(lines) - 1); y0, y1 = cy[0] - dy / 2, cy[1] + dy / 2
    else:
        y0, y1 = cy - size * 0.75, cy + size * 0.75
    ww = w or max(len(t) for t in lines) * size * 0.72 + 1.0
    x0 = cx if align == "left" else cx - ww if align == "right" else cx - ww / 2
    p = {"kind": "printed_text", "rect": [round(x0, 2), round(y0, 2), round(x0 + ww, 2), round(y1, 2)], "section": section,
         "text": lines if len(lines) > 1 else lines[0], "text_size": size, "c": c, "src": src}
    if align != "center": p["align"] = align
    if color: p["color"] = color
    p.update(kw); P.append(p); return p


def line(x0, y0, x1, y1, section, color=LEG, note=None, c="drw", src=DRW):
    p = {"kind": "printed_line", "rect": [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], "section": section, "color": color, "c": c, "src": src}
    if note: p["note"] = note
    P.append(p); return p


def legends(ctl, half, label_y=None, sub_y=None, minmax=None, mm_y=None, mm_dx=6.0, legend=2.3, mm_x=None):
    """turn measured legend positions into the engine's label/sublabel gaps; min/max go in as printed text"""
    if label_y is not None: ctl["label_gap_mm"] = round(ctl["y"] - half - label_y, 2)
    if sub_y is not None: ctl["sublabel_gap_mm"] = round(sub_y - ctl["y"] - half, 2)
    if label_y is not None or sub_y is not None: ctl["legend_mm"] = legend
    if minmax:
        ctl["min_max"] = list(minmax)
        xs = mm_x or (ctl["x"] - mm_dx, ctl["x"] + mm_dx)
        T(xs[0], mm_y, minmax[0], 1.55, ctl["section"]); T(xs[1], mm_y, minmax[1], 1.55, ctl["section"])


def dial(r, dot, top=None, hollow=None, n=11, sweep=300):
    d = {"dots": n, "sweep_deg": sweep, "r": r, "dot_dia": dot, "c": "drw", "src": DRW,
         "note": "printed dot scale, 30 deg steps from 7 to 5 o'clock (drawn by extra.js; the engine scale is 270 deg)"}
    if top: d["top_dot_dia"] = top
    if hollow is not None: d["hollow_deg"] = hollow; d["note"] += "; hollow ring at 1 o'clock marks 0 dB"
    return d


DIAL_A = lambda top=None, hollow=None: dial(9.28, 0.93, top, hollow)
DIAL_B = lambda top=None, hollow=None: dial(10.73, 1.07, top, hollow)
DIAL_C = lambda: dial(11.13, 1.11, 1.69)


def knob(id, name, ref, x, y, section, dia=13.0, skirt=15.09, h=17.9, style="knob_pointer", label=None, label_y=None, sub=None, sub_y=None,
         minmax=None, mm_y=None, mm_dx=6.0, dial_=None, typ="knob", hc="photo", legend=2.3, mm_x=None, **kw):
    c = {"id": id, "section": section, "surface": "top", "type": typ, "name": name, "manual_ref": ref, "x": x, "y": y, "dia": dia, "skirt_dia": skirt,
         "h": h, "shape": "round", "style": style}
    if label: c["label"] = label
    if sub: c["sublabel"] = sub
    c.update(kw)
    legends(c, skirt / 2, label_y if label else None, sub_y if sub else None, minmax, mm_y, mm_dx, legend, mm_x)
    if dial_: c["dial"] = dial_
    c["conf"] = conf("drw", "drw", hc, th=1.0 if hc == "photo" else 1.5); c["src"] = DRW
    if hc == "photo": c["h_src"] = REAR
    C.append(c); return c


def rbutton(id, name, ref, x, y, section, dia, hole, style, light=None, cap_text=None, sub=None, sub_y=None, label=None, label_y=None, h=3.0, legend=2.0, **kw):
    c = {"id": id, "section": section, "surface": "top", "type": "button", "name": name, "manual_ref": ref, "x": x, "y": y, "dia": dia, "hole_dia": hole,
         "h": h, "shape": "round", "style": style}
    if light: c["light"] = light
    if cap_text: c["cap_text"] = cap_text
    if label: c["label"] = label
    if sub: c["sublabel"] = sub
    c.update(kw); legends(c, dia / 2, label_y if label else None, sub_y if sub else None, legend=legend)
    c["conf"] = conf(); c["src"] = DRW; C.append(c); return c


def xbutton(id, name, ref, x, y, section, w, d, hole, style, light, cap_text, h=3.0, **kw):
    c = {"id": id, "section": section, "surface": "top", "type": "button", "name": name, "manual_ref": ref, "x": x, "y": y, "w": w, "d": d,
         "hole": {"w": hole[0], "d": hole[1]}, "h": h, "shape": "rounded_rect", "style": style, "light": light, "cap_text": cap_text, "corner_r": 0.8}
    c.update(kw); c["conf"] = conf(); c["src"] = DRW; C.append(c); return c


def slide(id, name, ref, x, y, section, frame_w, frame_d, lever, side=None, sub=None, sub_y=None, positions=None, **kw):
    c = {"id": id, "section": section, "surface": "top", "type": "switch", "name": name, "manual_ref": ref, "x": x, "y": y,
         "w": round(frame_w - 1, 2), "d": round(frame_d - 1, 2), "frame": {"w": frame_w, "d": frame_d}, "h": 3.5, "shape": "slide", "style": "slide horizontal",
         "lever": {"pos": lever, "w": 1.3, "d": 5.2, "travel_mm": 4.4, "color": "#f2f2f2", "note": "white lever moving left-right (drawn by extra.js)"}}
    if positions: c["positions"] = positions
    if side: c["side_labels"] = side
    if sub: c["sublabel"] = sub
    c.update(kw); legends(c, c["d"] / 2, None, sub_y if sub else None, legend=1.8)
    c["conf"] = conf(); c["src"] = DRW; C.append(c); return c


def meter(id, name, ref, x, yc, frame_d, n, colors, lit, section, labels, label_x):
    y0 = 78.87 if n == 17 else 100.6
    c = {"id": id, "section": section, "surface": "top", "type": "led_meter", "name": name, "manual_ref": ref, "x": x, "y": yc, "orientation": "vertical",
         "leds": {"count": n, "pitch": 7.245, "y0": y0, "shape": "rect", "w": 2.42, "d": 5.43, "lit": lit, "colors": colors},
         "frame": {"w": 6.45, "d": frame_d}, "conf": conf(), "src": DRW,
         "note": "maker render shows every LED lit; the model lights the lower part only (a powered, playing look)"}
    C.append(c)
    P.append({"kind": "printed_fill", "rect": [round(x - 3.225, 2), round(yc - frame_d / 2, 2), round(x + 3.225, 2), round(yc + frame_d / 2, 2)], "section": section,
              "color": "#0b0b0c", "r": 0.5, "note": "black meter window", "c": "drw", "src": DRW})
    yl = [y0 + i * 7.245 for i in range(n)]
    T(label_x, [yl[0], yl[-1]], labels, 1.35, section, w=6.0)
    T(label_x, yl[-1] + 4.7, "dB", 1.35, section)
    return c


# ---------------------------------------------------------------- mic section (left column, upper)
S = "mic"
T(23.4, 21.8, "MICROPHONE", 2.1, S)
C.append({"id": "mic.mic1_input", "section": S, "surface": "top", "type": "socket", "name": "Mic 1 input (XLR / 1/4 in combo)", "manual_ref": "25",
          "x": 23.65, "y": 44.14, "dia": 24.75, "opening_dia": 15.8, "style": "combo", "protrude": 0.6, "sublabel": "MIC 1",
          "sublabel_gap_mm": round(58.4 - 44.14 - 12.375, 2), "legend_mm": 2.0, "conf": conf(h="est"), "src": DRW})
knob("mic.mic1_level", "Mic 1 level", "26", 15.40, 79.07, S, label="MIC 1", label_y=67.2, sub="LEVEL", sub_y=91.9, minmax=("-\u221e", "+20"), mm_y=88.0, dial_=DIAL_A(hollow=[30]))
C.append({"id": "mic.mic1_peak", "section": S, "surface": "top", "type": "led_meter", "name": "Mic 1 level light", "manual_ref": "26", "x": 23.94, "y": 70.39, "dia": 3.0,
          "leds": {"count": 1, "dia": 3.0, "pitch": 0, "y0": 70.39, "colors": [RED], "lit": 1}, "style": "single_led",
          "note": "green / orange / red by level (guide); red as in the maker render", "conf": conf(), "src": DRW})
knob("mic.mic2_level", "Mic 2 level", "26", 15.39, 114.29, S, label="MIC 2", label_y=102.1, sub="LEVEL", sub_y=127.2, minmax=("-\u221e", "+20"), mm_y=122.9, dial_=DIAL_A(hollow=[30]))
C.append({"id": "mic.mic2_peak", "section": S, "surface": "top", "type": "led_meter", "name": "Mic 2 level light", "manual_ref": "26", "x": 23.94, "y": 105.61, "dia": 3.0,
          "leds": {"count": 1, "dia": 3.0, "pitch": 0, "y0": 105.61, "colors": [RED], "lit": 1}, "style": "single_led", "conf": conf(), "src": DRW})
rbutton("mic.mic1_on", "Mic 1 on / off", "27", 34.71, 78.95, S, 9.6, 11.07, "round_legend", GREEN, "ON", sub="MIC 1", sub_y=85.9)
rbutton("mic.mic2_on", "Mic 2 on / off", "27", 34.71, 96.55, S, 9.6, 11.07, "round_legend", GREEN, "ON", sub="MIC 2", sub_y=103.5)
rbutton("mic.talk_over", "Talk over", "28", 34.71, 114.16, S, 9.6, 11.07, "transport ring_lit", GREEN, note="dark cap, green lit ring")
T(34.71, [122.9, 124.8], ["TALK", "OVER"], 1.6, S)
knob("mic.eq_high", "Mic EQ high (both mics)", "29", 23.65, 149.50, S, sub="HIGH", sub_y=162.0, minmax=("-15", "+15"), mm_y=158.8, mm_dx=5.6, dial_=DIAL_A(top=1.46))
knob("mic.eq_low", "Mic EQ low (both mics)", "29", 23.65, 184.73, S, sub="LOW", sub_y=197.3, minmax=("-15", "+15"), mm_y=194.0, mm_dx=5.6, dial_=DIAL_A(top=1.46))
line(12.5, 200.6, 34.7, 200.9, S, note="rule under the mic section")
P.append({"kind": "screw_heads", "section": "body", "style": "black hex socket", "dia": 3.6,
          "points": [[8.8, 9.5], [179.2, 9.5], [303.3, 9.5], [8.8, 27.3], [88.8, 23.4], [159.0, 23.4], [303.3, 27.4], [71.1, 131.9], [106.3, 131.9], [141.5, 131.9],
                     [176.6, 131.9], [8.8, 200.0], [159.0, 220.0], [303.8, 220.0], [8.8, 405.9], [39.5, 405.9], [221.9, 405.9], [303.8, 405.9], [8.8, 425.6],
                     [155.6, 425.6], [303.8, 425.6]],
          "note": "21 black hex-socket screw heads (template match on the maker top render; extra.js draws them)", "c": "photo", "src": TOPR})
P.append({"kind": "screw_heads", "section": "crossfader", "style": "black cross-head", "dia": 3.8, "points": [[52.33, 405.55], [195.21, 405.53]],
          "note": "the two screws that hold the removable crossfader plate", "c": "drw", "src": DRW})

# ---------------------------------------------------------------- left column, lower: filter, sweep FX keys, headphones
S = "sweep_fx"
xbutton("sweep.filter_on", "Filter on / off (all channels)", "9", 23.64, 209.05, S, 17.2, 7.7, (18.61, 9.06), "legend", GREEN, "FILTER")
P.append({"kind": "printed_frame", "rect": [4.39, 220.2, 42.93, 263.2], "section": S, "r": 0.8, "color": LEG, "line_mm": 0.3, "title": "SWEEP FX", "bg": "#2c2d30",
          "text_size": 2.0, "c": "drw", "src": DRW})
for (id_, nm, x, y, lines, ly) in [("dub_echo", "Dub Echo", 13.58, 229.98, ["DUB", "ECHO"], [237.3, 240.0]), ("noise", "Noise", 33.70, 229.98, ["NOISE"], 237.3),
                                     ("wash_out", "Wash Out", 13.58, 249.80, ["WASH", "OUT"], [256.9, 259.7]), ("gate", "Gate", 33.71, 249.80, ["GATE"], 256.9)]:
    rbutton("sweep." + id_, "Sweep FX select: " + nm, "11", x, y, S, 9.6, 11.07, "transport ring_lit", GREEN, note="dark cap, green lit ring; one at a time")
    T(x, ly, lines if len(lines) > 1 else lines[0], 1.75, S)
line(42.93, 249.65, 54.2, 249.95, S, note="joins the sweep FX keys to the channel sweep FX knobs")
S = "headphones"
T(23.64, 268.1, "HEADPHONES", 1.75, S)
slide("hp.split_cue", "Split cue", "32", 23.64, 275.46, S, 9.56, 8.05, "left", side=["OFF", "ON"], sub="SPLIT CUE", sub_y=282.3, positions=["OFF", "ON"])
knob("hp.cue_mix", "Cue mix", "33", 23.65, 305.47, S, sub="CUE MIX", sub_y=318.2, minmax=("CUE", "MASTER"), mm_y=315.0, mm_x=(17.6, 31.6), dial_=DIAL_A(top=1.46))
knob("hp.level", "Headphone level", "31", 23.65, 340.68, S, sub="LEVEL", sub_y=353.4, minmax=("-\u221e", "+10"), mm_y=350.0, mm_x=(15.0, 29.5), dial_=DIAL_A())
P.append({"kind": "printed_icon", "rect": [21.6, 370.6, 26.1, 375.1], "section": S, "icon": "headphones", "color": LEG, "c": "drw", "src": DRW})
C.append({"id": "hp.out_6_35", "section": S, "surface": "top", "type": "socket", "name": "Headphones out 1/4 in (6.35 mm)", "manual_ref": "30", "x": 23.98, "y": 385.41,
          "dia": 11.1, "hole_dia": 9.56, "style": "jack_6_35", "protrude": 1.2, "note": "chrome ring 11.1 mm (render) round the 9.56 mm panel hole (drawing)",
          "conf": conf(size="photo", ts=0.5), "src": DRW})
C.append({"id": "hp.out_3_5", "section": S, "surface": "top", "type": "socket", "name": "Headphones out 1/8 in (3.5 mm)", "manual_ref": "30", "x": 23.72, "y": 405.57,
          "dia": 6.54, "style": "jack_3_5", "protrude": 0.6, "conf": conf(), "src": DRW})

# ---------------------------------------------------------------- channel strips
CHX = [70.93, 106.15, 141.37, 176.58]
METER_X = [56.35, 91.57, 126.78, 162.0]
CH_LABELS = ["PK", "+10", "+6", "+3", "0", "-1", "-2", "-4", "-6", "-8", "-10", "-12", "-16", "-20", "-25", "-30", "-40"]
FADER_Y = [313.65, 328.75, 344.2, 324.2]
LIT = [12, 13, 11, 12]
P.append({"kind": "printed_lines", "rect": [54.2, 235.12, 193.35, 235.12], "x": [], "y_list": [235.12], "section": "mixer", "color": LEG, "line_mm": 0.3,
          "note": "top rule of the channel sweep FX frame", "c": "drw", "src": DRW})
line(54.05, 235.12, 54.35, 263.2, "mixer"); line(193.2, 235.12, 193.5, 263.2, "mixer")
segs = [54.2] + sum([[x - 10.0, x + 10.0] for x in CHX], []) + [193.35]
for i in range(0, len(segs), 2): line(segs[i], 263.05, segs[i + 1], 263.35, "mixer", note="bottom rule, broken by the SWEEP FX legends" if i == 0 else None)
P.append({"kind": "printed_fill", "rect": [54.2, 284.28, 193.35, 297.36], "section": "mixer", "color": "#0a0b0d", "r": 0.6, "note": "black band behind the BPM FX lights", "c": "drw", "src": DRW})
for i, x in enumerate(CHX):
    n = i + 1; S = "ch%d" % n
    slide(S + ".usb_select", "Channel %d USB 1 / 2 source" % n, "2", x, 23.40, S, 9.56, 8.05, "left", side=["USB 1", "USB 2"], positions=["USB 1", "USB 2"], legend_mm=1.5)
    c = knob(S + ".input_select", "Channel %d input select" % n, "1", x, 43.73, S, dia=12.6, skirt=18.51, h=14.3, typ="rotary_switch", style="knob_pointer",
             positions=["DIGITAL", "LINE", "PHONO", "USB", "DVS"], position="PHONO", angle_deg=0,
             position_angles_deg=[-60, -30, 0, 30, 60], note="pointer as in the maker render (PHONO)")
    c["dial"] = {"kind": "position_dots", "r": 10.55, "dot_dia": 1.0, "angles_deg": [-60, -30, 0, 30, 60], "c": "drw", "src": DRW}
    T(x - 11.4, 37.0, "DIGITAL", 1.3, S); T(x - 6.0, 33.3, "LINE", 1.3, S); T(x + 0.5, 31.3, "PHONO", 1.3, S); T(x + 11.5, 37.0, "DVS", 1.3, S)
    P.append({"kind": "printed_symbol", "rect": [round(x + 6.6, 2), 32.1, round(x + 9.0, 2), 34.5], "section": S, "symbol": "usb", "color": LEG,
              "note": "USB trident symbol (drawn by extra.js)", "c": "drw", "src": DRW})
    T(x, [57.1, 60.6], ["INPUT", "SELECT"], 2.1, S)
    knob(S + ".level", "Channel %d level (trim)" % n, "3", x, 79.07, S, h=17.4, style="knob_pointer grey_body", body_color=GREYK, sub="LEVEL", sub_y=92.6,
         minmax=("MIN", "MAX"), mm_y=89.2, mm_dx=7.5, dial_=DIAL_A(), legend=2.3)
    for (b, y, ly, mmy, mx) in [("high", 114.29, 126.4, 123.4, "+10"), ("mid", 149.50, 161.9, 158.7, "+10"), ("low", 184.72, 197.6, 194.0, "+6")]:
        knob(S + ".eq_" + b, "Channel %d EQ %s" % (n, b), "4", x, y, S, style="knob_pointer ring", sub=b.upper(), sub_y=ly, minmax=("-\u221e", mx), mm_y=mmy,
             mm_dx=5.9, dial_=DIAL_A(top=1.46), ring_color="#c9cacd", note="black knob on a light grey base ring")
    meter(S + ".meter", "Channel %d level meter" % n, "5", METER_X[i], 136.84, 129.01, 17, [M_BLUE] * 2 + [M_WHITE] * 3 + [M_GREEN] * 12, LIT[i], S,
          CH_LABELS, round(METER_X[i] - 6.1, 2))
    knob(S + ".filter", "Channel %d filter" % n, "8", x, 219.99, S, dia=15.5, skirt=17.4, style="knob_pointer grey_body", body_color=GREYK, label="FILTER",
         label_y=206.9, minmax=("LPF", "HPF"), mm_y=230.6, mm_dx=7.5,
         dial_={"kind": "crescent", "r_in": 9.6, "w_max": 2.2, "from_deg": 35, "to_deg": 138, "color": "#f2f2f2", "c": "drw", "src": DRW,
                "note": "white crescents left and right, thin near 12 o'clock and widening to LPF / HPF (drawn by extra.js)"})
    knob(S + ".sweep_fx", "Channel %d sweep FX amount" % n, "10", x, 249.80, S, dia=14.6, skirt=18.4, style="knob_pointer ring", ring_color="#c9cacd",
         dial_=DIAL_B(top=1.69))
    T(x, 263.2, "SWEEP FX", 1.9, S)
    xbutton(S + ".cue", "Channel %d cue" % n, "7", x, 273.95, S, 17.4, 7.9, (18.61, 9.06), "framed", CUEBLUE, "CUE",
            frame_inner={"w": 15.27, "d": 5.72}, note="blue lit frame and legend (maker render)")
    C.append({"id": S + ".bpm_fx_light", "section": S, "surface": "top", "type": "led_meter", "name": "Channel %d BPM FX indicator" % n, "manual_ref": "12",
              "x": x, "y": 293.06, "leds": {"count": 1, "pitch": 0, "y0": 293.06, "shape": "rect", "w": 18.11, "d": 3.42, "colors": ["#e4e4e6"], "lit": 1},
              "style": "light_bar", "note": "light grey bar in the maker render; lights when the channel gets the BPM FX", "conf": conf(), "src": DRW})
    T(x, 287.6, "BPM FX", 1.5, S)
    T(x, 302.0, str(n), 2.9, S)
    C.append({"id": S + ".fader", "section": S, "surface": "top", "type": "channel_fader", "name": "Channel %d fader" % n, "manual_ref": "6", "x": x, "y": FADER_Y[i],
              "orientation": "vertical", "slot": {"x": x, "y0": 308.8, "y1": 363.76, "w": 3.02}, "travel_mm": 45.3,
              "travel_conf": {"c": "drw", "src": DRW, "note": "printed scale spans 45.3 mm; retailers say 60 mm throw (not supported, see conflicts)"},
              "cap": {"w": 18.72, "d": 9.05, "h": 11.8, "color": "#1b1b1d", "finish": "black plastic, white centre line"},
              "cap_position_note": "caps as in the maker top render (staggered); the drawing hides the slot under the caps",
              "scale": {"x0": round(x - 11.47, 2), "x1": round(x + 11.49, 2), "y0": 313.42, "y1": 358.72, "ticks": 11, "color": LEG},
              "conf": conf(h="photo", th=1.0), "src": DRW, "h_src": REAR})
    ticks = [round(313.42 + k * 4.53, 2) for k in range(11)]
    for (a, b) in [(x - 11.47, x - 1.43), (x + 1.49, x + 11.49)]:
        P.append({"kind": "printed_lines", "rect": [round(a, 2), 313.42, round(b, 2), 358.72], "y_list": ticks[:-1], "section": S, "color": LEG, "line_mm": 0.42,
                  "note": "long scale lines either side of the slot", "c": "drw", "src": DRW})
        P.append({"kind": "printed_lines", "rect": [round(a, 2), 313.42, round(b, 2), 358.72], "y_list": [358.72], "section": S, "color": LEG, "line_mm": 0.8,
                  "c": "drw", "src": DRW})
    slide(S + ".xf_assign", "Channel %d crossfader assign (A / Thru / B)" % n, "13", x, 380.43, S, 11.57, 8.05, "centre", positions=["A", "THRU", "B"])
    T(x, 372.1, "THRU", 1.4, S); T(x, 374.6, "A \u2022 \u2022 \u2022 B", 1.4, S)

# ---------------------------------------------------------------- crossfader
S = "crossfader"
P.append({"kind": "removable_plate", "rect": [46.06, 392.24, 201.5, 418.9], "section": S, "color": "#27282b", "r": 0.4,
          "note": "removable crossfader plate (outer line 391.69); the Flex Fader can be swapped", "c": "drw", "src": DRW})
C.append({"id": "xf.crossfader", "section": S, "surface": "top", "type": "crossfader", "name": "Crossfader", "manual_ref": "14", "x": 124.3, "y": 405.55,
          "orientation": "horizontal", "slot": {"y": 405.55, "x0": 95.61, "x1": 151.95, "w": 3.02}, "travel_mm": 44.7,
          "travel_conf": {"c": "drw", "src": DRW, "note": "printed scale spans 44.7 mm"},
          "cap": {"w": 9.06, "d": 18.72, "h": 10.6, "color": "#1b1b1d", "finish": "black plastic fin, white line", "shape": "fin"},
          "cap_position_note": "cap at x 124.3 as in the maker render (drawing centre 123.80)",
          "scale": {"x0": 101.46, "x1": 146.14, "y0": 394.48, "y1": 416.81, "ticks": 11, "color": LEG}, "conf": conf(h="photo", th=1.0), "src": DRW, "h_src": REAR})
xt = [round(101.46 + k * 4.468, 2) for k in range(11)]
for (y0, y1) in [(394.48, 404.04), (407.06, 416.81)]:
    P.append({"kind": "printed_lines", "rect": [101.46, y0, 146.14, y1], "x": [v for k, v in enumerate(xt) if k not in (0, 5, 10)], "section": S, "color": LEG,
              "line_mm": 0.45, "note": "crossfader scale lines", "c": "drw", "src": DRW})
    P.append({"kind": "printed_lines", "rect": [101.46, y0, 146.14, y1], "x": [xt[0], xt[5], xt[10]], "section": S, "color": LEG, "line_mm": 0.81,
              "c": "drw", "src": DRW})
for (id_, x, lab, lx) in [("a", 71.6, "A", 67.4), ("b", 176.1, "B", 180.6)]:
    C.append({"id": "xf.indicator_" + id_, "section": S, "surface": "top", "type": "led_meter", "name": "Crossfader side %s FX indicator" % lab, "manual_ref": "15",
              "x": x, "y": 405.9, "leds": {"count": 1, "pitch": 0, "y0": 405.9, "shape": "rect", "w": 2.2, "d": 2.2, "colors": ["#e4e4e6"], "lit": 1},
              "style": "single_led", "conf": conf(), "src": DRW})
    T(lx, 405.9, lab, 1.9, S)
P.append({"kind": "brand_mark", "rect": [50.5, 414.6, 71.0, 418.0], "section": S, "note": "crossfader trade name printed on the plate; not drawn", "c": "drw", "src": DRW})

# ---------------------------------------------------------------- master column
S = "master"
slide("master.stereo_mono", "Stereo / mono", "23", 221.85, 23.40, S, 9.56, 8.05, "left", side=["STEREO", "MONO"], positions=["STEREO", "MONO"], legend_mm=1.6)
knob("master.level", "Master level", "22", 221.86, 43.61, S, h=18.2, label="MASTER", label_y=31.7, minmax=("-\u221e", "+10"), mm_y=54.0, mm_dx=6.2,
     dial_=DIAL_A(hollow=[30]), legend=2.5)
knob("master.pan", "Master pan", "24", 221.86, 78.82, S, h=18.2, label="PAN", label_y=66.6, minmax=("L", "R"), mm_y=89.3, mm_dx=6.2, dial_=DIAL_A(top=1.46), legend=2.5)
ML = ["PK", "+10", "+6", "0", "-1", "-2", "-4", "-6", "-8", "-10", "-15", "-20", "-30", "-40"]
meter("master.meter_l", "Master level meter L", "21", 215.21, 147.7, 107.28, 14, [M_BLUE] * 2 + [M_WHITE] * 3 + [M_GREEN] * 9, 10, S, ML, 208.9)
meter("master.meter_r", "Master level meter R", "21", 228.49, 147.7, 107.28, 14, [M_BLUE] * 2 + [M_WHITE] * 3 + [M_GREEN] * 9, 10, S, [""] * 14, 234.5)
P.pop(); P.pop()  # the R meter shares the L labels
knob("master.booth", "Booth level", "20", 221.94, 219.81, S, dia=14.6, skirt=20.17, h=18.2, sub="BOOTH", sub_y=235.2, minmax=("-\u221e", "+10"), mm_y=231.9, mm_dx=6.9,
     dial_=DIAL_B(hollow=[30]), legend=2.5, note="black knob on a wide black skirt")
slide("master.ch_fader_start", "Channel fader start", "19", 221.85, 249.80, S, 9.56, 8.05, "left", side=["OFF", "ON"], positions=["OFF", "ON"], legend_mm=2.0)
T(221.85, [257.0, 260.0], ["CHANNEL FADER", "START"], 1.75, S)
slide("master.x_fader_start", "Crossfader start", "18", 221.85, 275.46, S, 9.56, 8.05, "left", side=["OFF", "ON"], positions=["OFF", "ON"], legend_mm=2.0)
T(221.85, [282.5, 285.5], ["X FADER", "START"], 1.75, S)
knob("master.ch_fader_contour", "Channel fader contour", "17", 221.85, 305.34, S, dia=12.6, skirt=18.51, h=18.2, dial_=DIAL_C(), style="knob_pointer stepped")
T(221.85, [320.5, 323.5], ["CH FADER", "CONTOUR"], 1.75, S)
knob("master.x_fader_contour", "Crossfader contour", "16", 221.85, 340.56, S, dia=12.6, skirt=18.51, h=18.2, dial_=DIAL_C(), style="knob_pointer stepped")
T(221.85, [356.8, 359.7], ["X FADER", "CONTOUR"], 1.75, S)
P.append({"kind": "printed_symbol", "rect": [210.6, 315.7, 215.6, 318.7], "section": S, "symbol": "curve_slow", "color": LEG, "note": "slow-curve symbol (extra.js)", "c": "drw", "src": DRW})
P.append({"kind": "printed_symbol", "rect": [228.1, 315.7, 233.1, 318.7], "section": S, "symbol": "curve_fast", "color": LEG, "note": "fast-curve symbol (extra.js)", "c": "drw", "src": DRW})
P.append({"kind": "printed_symbol", "rect": [210.6, 352.0, 215.6, 355.0], "section": S, "symbol": "curve_cross", "color": LEG, "note": "smooth cross symbol (extra.js)", "c": "drw", "src": DRW})
P.append({"kind": "printed_symbol", "rect": [228.1, 352.0, 233.1, 355.0], "section": S, "symbol": "curve_cut", "color": LEG, "note": "sharp cut symbol (extra.js)", "c": "drw", "src": DRW})

# ---------------------------------------------------------------- FX section (glossy black panel, right)
S = "fx"
for (n, x) in [(1, 261.08), (2, 291.28)]:
    C.append({"id": "fx.usb_%d" % n, "section": S, "surface": "top", "type": "socket", "name": "USB %d (USB-B, computer)" % n, "manual_ref": "49", "x": x, "y": 46.4,
              "style": "usb_b", "protrude": 0.6,
              "cover": {"w": 15.0, "d": 20.0, "h": 2.4, "color": "#19191b", "tab": {"w": 7.0, "d": 3.5}, "note": "hinged rubber cover with a pull tab at the rear (maker render); drawn by extra.js"},
              "conf": conf(), "src": DRW})
T(260.9, 60.8, "USB 1", 2.2, S); T(291.1, 60.8, "USB 2", 2.2, S)
rbutton("fx.quantize", "Quantize / Utility (hold)", "46", 256.06, 78.95, S, 9.6, 11.07, "transport ring_lit", RINGW, note="dark cap, white ring")
T(256.06, [89.2, 92.3], ["QUANTIZE", "\u2013 UTILITY"], 1.65, S)
rbutton("fx.midi_start_stop", "MIDI start / stop", "47", 276.19, 78.95, S, 9.6, 11.07, "transport ring_lit", RINGW)
T(276.19, [89.2, 92.3], ["MIDI START/", "STOP"], 1.65, S)
rbutton("fx.engine_connect", "Engine Connect", "48", 296.31, 78.95, S, 9.6, 11.07, "transport ring_lit", RINGW, note="the symbol under it is a software logo (brand_mark)")
P.append({"kind": "brand_mark", "rect": [292.0, 86.5, 300.5, 94.0], "section": S, "note": "software logo under the Engine Connect key; not drawn", "c": "drw", "src": DRW})
C.append({"id": "fx.displays", "section": S, "surface": "top", "type": "display", "name": "FX / utility displays (2 x 1.6 in)", "manual_ref": "34", "x": 276.19, "y": 132.31,
          "w": 57.35, "d": 71.44, "h": 0.6, "style": "oled", "bezel_mm": 2.0,
          "oleds": [{"x": 276.19, "y": 113.3, "w": 35.27, "d": 17.63}, {"x": 276.19, "y": 146.61, "w": 35.27, "d": 17.63}],
          "size_in": {"v": 1.6, "c": "pub", "src": PP}, "active_mm": {"v": [35, 17], "c": "pub", "src": PP, "note": "drawing: 35.27 x 17.63 (+0.8 %, +3.7 %)"},
          "tech": [{"v": "OLED", "c": "pub", "src": MAN, "note": "Utility menu: 'Display Brightness ... OLED display'"},
                   {"v": "monochromatic LED-backlit displays", "c": "pub", "src": PP, "note": "spec table wording; recorded side by side"}],
          "note": "a dark grey window with two small white-on-black screens", "conf": conf(h="est"), "src": DRW})
line(244.4, 173.25, 263.4, 173.55, S); line(289.0, 173.25, 308.0, 173.55, S)
T(276.19, 173.4, "FX SELECT", 2.1, S)
rbutton("fx.back", "Back", "40", 256.06, 184.60, S, 9.6, 11.07, "transport ring_lit", RINGW, sub="BACK", sub_y=195.6, legend=1.7)
C.append({"id": "fx.select_enter", "section": S, "surface": "top", "type": "encoder", "name": "FX select / enter (push encoder)", "manual_ref": "39", "x": 276.19, "y": 184.60,
          "dia": 13.68, "skirt_dia": 15.09, "h": 16.7, "shape": "round", "style": "encoder", "sublabel": "ENTER", "sublabel_gap_mm": round(195.6 - 184.6 - 7.545, 2),
          "legend_mm": 1.9, "conf": conf(h="photo", th=1.0), "src": DRW, "h_src": REAR})
rbutton("fx.fx_cue", "FX cue", "41", 296.31, 184.60, S, 9.6, 11.07, "transport ring_lit", CUEBLUE, sub="FX CUE", sub_y=195.6, legend=1.7)
c = knob("fx.channel_assign", "FX channel assign (1 / 2 / 3 / 4 / X-fader A / X-fader B / Mic / Master)", "38", 276.19, 219.81, S, dia=12.4, skirt=18.11, h=16.7,
         typ="rotary_switch", positions=["1", "2", "3", "4", "X-FADER A", "X-FADER B", "MIC", "MASTER"], position="4", angle_deg=-15,
         position_angles_deg=[-105, -75, -45, -15, 15, 45, 75, 105], note="pointer at 4 as in the maker render")
c["dial"] = {"kind": "position_dots", "r": 10.7, "dot_dia": 0.85, "angles_deg": [-105, -75, -45, -15, 15, 45, 75, 105], "c": "drw", "src": DRW}
for (s, x, y) in [("1", 263.9, 222.7), ("2", 263.9, 217.3), ("3", 266.8, 212.4), ("4", 272.1, 207.8),
                 ("X-FADER A", 283.6, 207.2), ("X-FADER B", 292.1, 212.2), ("MIC", 290.1, 217.3), ("MASTER", 293.1, 222.7)]:
    T(x, y, s, 1.45, S)
T(276.4, [232.0, 235.3], ["FX CHANNEL", "ASSIGN"], 2.0, S)
C.append({"id": "fx.time_parameter", "section": S, "surface": "top", "type": "encoder", "name": "FX time / parameter (push encoder)", "manual_ref": "42", "x": 261.09,
          "y": 249.80, "dia": 13.68, "skirt_dia": 15.09, "h": 16.7, "shape": "round", "style": "encoder", "conf": conf(h="photo", th=1.0), "src": DRW, "h_src": REAR})
T(261.4, [260.6, 264.5], ["FX TIME/", "PARAMETER"], 1.85, S)
rbutton("fx.tap", "Tap / -Auto (hold)", "44", 261.10, 286.32, S, 11.5, 13.08, "round_legend", GREEN, "TAP", sub="-AUTO", sub_y=296.1, legend=1.9)
knob("fx.frequency", "FX frequency", "45", 261.10, 322.85, S, dia=14.6, skirt=17.4, h=16.7, sub="FX FREQUENCY", sub_y=339.5, minmax=("LOW", "HIGH"), mm_y=335.8,
     mm_x=(252.7, 269.4), dial_=DIAL_B(top=1.69), legend=1.85)
xbutton("fx.instant", "Instant (touch strip mode)", "37", 261.09, 369.62, S, 17.3, 5.6, (18.62, 6.54), "legend", GREEN, "INSTANT")
P.append({"kind": "printed_fill", "rect": [278.95, 240.4, 303.62, 374.5], "section": S, "color": "#050506", "r": 0.8,
          "note": "bevelled well round the touch strip", "c": "drw", "src": DRW})
C.append({"id": "fx.touch_strip", "section": S, "surface": "top", "type": "touch_strip", "name": "FX time-division touch strip", "manual_ref": "43", "x": 291.28,
          "y": 307.08, "w": 20.08, "d": 128.75, "h": 0.6, "leds": {"count": 0}, "light": "#f2f2f4",
          "pills": {"x": [284.5, 297.4], "y": [259.9, 276.0, 292.0, 308.1, 324.0, 340.3, 356.4], "w": 4.0, "d": 1.6, "wide_row": 3, "wide_w": 5.6, "color": "#4a4b50",
                    "note": "two columns of LED windows between the labels; the 3/4 row is wider (maker render)"},
          "labels": {"x": 284.4, "y": [250.9, 267.7, 284.3, 299.4, 315.8, 331.7, 347.8, 364.3], "text": ["4", "2", "1", "3/4", "1/2", "1/4", "1/8", "1/16"],
                     "lit": "3/4", "note": "printed on the strip; fractions stacked"},
          "style": "glass", "conf": conf(h="est"), "src": DRW})
T(291.1, 378.4, "TIME DIVISION", 2.0, S)
rbutton("fx.bpm_fx_on", "BPM FX on / off", "35", 261.10, 402.24, S, 22.1, 26.56, "cap_lit", ONBLUE, h=3.5, note="large round key lit blue over its whole face")
T(261.2, 383.1, "BPM FX", 2.6, S); T(261.2, 386.5, "ON/OFF", 1.7, S)
knob("fx.amount", "FX amount", "36", 291.28, 402.24, S, dia=14.6, skirt=17.4, h=16.7, sub="FX AMOUNT", sub_y=416.5, minmax=("MIN", "MAX"), mm_y=413.5, mm_x=(282.4, 301.1),
     dial_=DIAL_B(), legend=1.85)

# ---------------------------------------------------------------- frame lines, brand marks
for (x0, x1, nm) in [(0, 2.01, "left"), (308.89, 310.9, "right")]:
    P.append({"kind": "printed_fill", "rect": [x0, 0, x1, D], "section": "body", "color": "#141416", "note": nm + " side rail (raised about 1.7 mm, extra.js)", "c": "drw", "src": DRW})
P.append({"kind": "printed_fill", "rect": [2.01, 0, 308.89, 3.52], "section": "body", "color": "#1a1b1d", "note": "rear lip", "c": "drw", "src": DRW})
P.append({"kind": "printed_fill", "rect": [2.01, 430.67, 308.89, D], "section": "body", "color": "#1a1b1d", "note": "front lip", "c": "drw", "src": DRW})
P.append({"kind": "brand_mark", "rect": [83.5, 4.5, 164.5, 14.5], "section": "body", "note": "maker logo on the rear strip; not drawn", "c": "drw", "src": DRW})
P.append({"kind": "brand_mark", "rect": [253.0, 19.5, 299.5, 31.5], "section": "fx", "note": "model logo at the top of the FX panel; not drawn", "c": "drw", "src": DRW})

for c in C: c.setdefault("surface", "top")
for p in P:
    if p.get("section") is None: p.pop("section", None)

# ---------------------------------------------------------------- rear panel (x_rear_view from the viewer's left, z above the desk)
R = []


def rear(id, name, ref, u, z, typ, style, **kw):
    c = {"id": "rear." + id, "name": name, "type": typ, "manual_ref": ref, "x": round(W - u, 2), "x_rear_view": u, "z": z, "style": style, "surface": "rear"}
    c.update(kw); c["conf"] = {"pos": "photo", "size": "photo", "h": "est", "tol_mm": {"pos": 0.6, "size": 0.8, "h": 0.5}}; c["src"] = REAR; R.append(c); return c


rear("power_in", "AC power in (locking IEC)", "1", 48.9, 74.6, "socket", "iec locking", w=26.0, hgt=17.0, flange_w=30.0, protrude=1.0,
     note="locking IEC inlet with a yellow release tab on the cable (guide)")
rear("power", "Power on / off", "2", 26.5, 58.5, "button", "metal_bezel", dia=13.8, protrude=2.5, cap_icon="power", bezel_dia=18.4)
for (k, u) in [("4", 205.0), ("3", 225.4), ("2", 245.8), ("1", 266.2), ("pc", 286.6)]:
    rear("link_" + k, "Link port %s (RJ45)" % k.upper(), "3", u, 25.0, "socket", "rj45", w=16.0, hgt=14.0, protrude=0.8)
for (s, u) in [("r", 30.1), ("l", 58.0)]:
    rear("master_xlr_" + s, "Master out %s (balanced XLR)" % s.upper(), "4", u, 29.85, "socket", "xlr_male", dia=22.0, protrude=1.6)
rear("master_rca_l", "Master out L (unbalanced RCA)", "5", 81.7, 37.6, "socket", "rca_white", dia=10.6, protrude=2.0)
rear("master_rca_r", "Master out R (unbalanced RCA)", "5", 81.4, 23.7, "socket", "rca_red", dia=10.6, protrude=2.0)
rear("record_l", "Record out L (RCA)", "6", 96.9, 37.6, "socket", "rca_white", dia=10.6, protrude=2.0)
rear("record_r", "Record out R (RCA)", "6", 96.8, 23.5, "socket", "rca_red", dia=10.6, protrude=2.0)
rear("booth_r", "Booth out R (1/4 in TRS)", "7", 115.2, 23.6, "socket", "jack_6_35", dia=11.6, protrude=1.2)
rear("booth_l", "Booth out L (1/4 in TRS)", "7", 133.3, 23.6, "socket", "jack_6_35", dia=11.6, protrude=1.2)
rear("send_r", "Send out R (1/4 in TRS)", "8", 71.9, 58.4, "socket", "jack_6_35", dia=11.6, protrude=1.2)
rear("send_l", "Send out L (1/4 in TRS)", "8", 89.8, 58.4, "socket", "jack_6_35", dia=11.6, protrude=1.2)
rear("receive_r", "Receive in R (1/4 in TRS)", "9", 108.2, 58.6, "socket", "jack_6_35", dia=11.6, protrude=1.2)
rear("receive_l", "Receive in L (1/4 in TRS)", "9", 126.0, 58.4, "socket", "jack_6_35", dia=11.6, protrude=1.2)
for (ch, uph, uli) in [(4, 143.9, 159.1), (3, 174.3, 189.4), (2, 204.5, 219.5), (1, 234.6, 249.8)]:
    for (kind, u) in [("phono", uph), ("line", uli)]:
        rear("%s%d_l" % (kind, ch), "Channel %d %s in L (RCA)" % (ch, kind), "10", u, 72.7, "socket", "rca_white", dia=10.6, protrude=2.0)
        rear("%s%d_r" % (kind, ch), "Channel %d %s in R (RCA)" % (ch, kind), "10", u, 58.5, "socket", "rca_red", dia=10.6, protrude=2.0)
rear("ground", "Grounding terminal", "11", 126.1, 72.7, "terminal", "ground", dia=7.1, protrude=10.9,
     note="the post stands about 10.9 mm proud (top render); body depth 434.2 + 10.9 = 445.1 against the published 445 mm",
     conf_note="protrusion from the maker top render")
rear("mic2", "Mic 2 in (1/4 in TRS)", "12", 264.4, 58.6, "socket", "jack_6_35", dia=11.6, protrude=1.2)
rear("midi_out", "MIDI out (5-pin DIN)", "13", 285.2, 61.9, "socket", "din", dia=14.1, protrude=0.8)
for (k, u, z) in [("2", 168.4, 37.8), ("1", 183.4, 37.8), ("4", 168.4, 23.7), ("3", 183.6, 23.7)]:
    rear("digital_in_" + k, "Digital in %s (coaxial RCA)" % k, "14", u, z, "socket", "rca_black", dia=10.6, protrude=2.0)
rear("digital_link_in", "Digital link in (coaxial RCA)", "15", 150.7, 37.7, "socket", "rca_black", dia=10.6, protrude=2.0)
rear("digital_out", "Digital out (coaxial RCA)", "16", 150.6, 23.7, "socket", "rca_black", dia=10.6, protrude=2.0)
for c in R:
    if c["id"] == "rear.ground": c["conf"]["h"] = "photo"; c.pop("conf_note")
    if c["style"].startswith("rca"): c["print_label"] = False

RP = []


def rt(u, z, s, size=1.7, color=None, **kw):
    p = {"kind": "printed_text", "x": round(W - u, 2), "x_rear_view": u, "z": z, "text": s, "size": size, "c": "photo", "src": REAR}
    if color: p["color"] = color
    p.update(kw); RP.append(p)


for (u0, u1, ch) in [(136.6, 165.9, 4), (166.7, 196.1, 3), (196.9, 226.3, 2), (227.0, 256.4, 1)]:
    RP.append({"kind": "printed_frame", "rect_xz_rear_view": [u0, 51.8, u1, 85.8], "color": "#e6e6e8", "r": 0.3, "c": "photo", "src": REAR})
    RP.append({"kind": "printed_box", "rect_xz_rear_view": [u0, 81.4, u1, 85.8], "color": "#e6e6e8", "c": "photo", "src": REAR, "note": "white header band"})
    m = (u0 + u1) / 2
    rt(m - 8.4, 83.6, "PHONO", 1.55, "#111113"); rt(m + 0.2, 83.6, str(ch), 2.7, "#111113"); rt(m + 8.6, 83.6, "LINE", 1.55, "#111113")
    rt(m, 77.6, "L", 1.9); rt(m, 55.1, "R", 1.9)
RP.append({"kind": "printed_box", "rect_xz_rear_view": [194.8, 15.5, 296.8, 34.5], "color": "#e6e6e8", "c": "photo", "src": REAR, "note": "white frame round the link ports"})
RP.append({"kind": "printed_box", "rect_xz_rear_view": [196.3, 17.0, 295.3, 33.0], "color": "#161618", "c": "photo", "src": REAR})
RP.append({"kind": "printed_line", "rect_xz_rear_view": [205.1, 41.9, 236.0, 42.2], "color": "#e6e6e8", "c": "photo", "src": REAR})
RP.append({"kind": "printed_line", "rect_xz_rear_view": [254.4, 41.9, 285.3, 42.2], "color": "#e6e6e8", "c": "photo", "src": REAR})
RP.append({"kind": "printed_line", "rect_xz_rear_view": [205.0, 39.8, 205.3, 42.2], "color": "#e6e6e8", "c": "photo", "src": REAR})
RP.append({"kind": "printed_line", "rect_xz_rear_view": [285.1, 39.8, 285.4, 42.2], "color": "#e6e6e8", "c": "photo", "src": REAR})
rt(245.2, 42.1, "LINK", 2.0)
for (s, u) in [("4", 204.4), ("3", 225.1), ("2", 245.7), ("1", 266.3), ("PC", 286.3)]: rt(u, 36.7, s, 1.9)
for (s, u, z, sz) in [("LOCKING", 15.0, 85.2, 1.75), ("CONNECTOR", 15.0, 82.0, 1.75), ("AC IN:", 48.9, 60.6, 1.45), ("100V-240V~", 48.9, 58.4, 1.45),
                      ("50/60Hz 65W", 48.9, 56.1, 1.45), ("POWER", 26.3, 47.2, 1.9), ("SEND", 80.8, 66.8, 1.9), ("RECEIVE", 116.9, 66.8, 1.9),
                      ("R", 71.9, 50.5, 1.9), ("L", 89.8, 50.5, 1.9), ("R", 108.0, 50.5, 1.9), ("L", 126.1, 50.5, 1.9), ("R", 18.5, 20.5, 2.3), ("L", 47.8, 20.5, 2.3),
                      ("BALANCED", 43.6, 14.7, 1.3), ("MASTER", 61.7, 12.6, 2.3), ("L", 72.7, 39.3, 1.9), ("R", 72.7, 24.2, 1.9), ("UNBALANCED", 81.2, 14.7, 1.3),
                      ("RECORD", 96.3, 14.7, 1.3), ("BOOTH", 123.8, 12.2, 2.0), ("R", 115.1, 32.8, 1.9), ("L", 132.4, 32.8, 1.9), ("DIGITAL", 149.7, 49.3, 1.75),
                      ("LINK IN", 149.7, 46.8, 1.75), ("DIGITAL", 149.7, 14.7, 1.75), ("OUT", 149.7, 12.2, 1.75), ("2", 168.2, 47.5, 1.9), ("1", 183.2, 47.5, 1.9),
                      ("4", 168.2, 15.9, 1.9), ("3", 183.2, 15.9, 1.9), ("DIGITAL IN", 175.4, 11.9, 1.75), ("MIC 2", 263.0, 67.7, 1.9), ("MIDI OUT", 284.8, 73.7, 1.9)]:
    rt(u, z, s, sz)
RP.append({"kind": "brand_mark", "rect_xz_rear_view": [76.0, 80.6, 133.9, 86.7], "note": "maker logo on the rear face; not drawn", "c": "photo", "src": REAR})
RP.append({"kind": "printed_symbol", "rect_xz_rear_view": [114.3, 72.4, 118.9, 77.0], "symbol": "ground", "note": "earth symbol beside the terminal", "c": "photo", "src": REAR})

# ---------------------------------------------------------------- assemble
sources = json.load(open(os.path.join(ROOT, "raw/sources.json")))
ref_files = [{k: s.get(k) for k in ("file", "url", "page_url", "kind", "view", "source_type", "owner", "pixels", "notes")} for s in sources if s.get("file")]
ref_links = [{k: s.get(k) for k in ("url", "page_url", "kind", "owner", "notes")} for s in sources if not s.get("file")]

io = []
for c in C:
    if c["type"] == "socket":
        io.append({"panel": "top", "id": c["id"], "type": c["style"].split()[0], "role": c["name"], "count": 1})
for c in R:
    if c["type"] in ("socket", "terminal"):
        io.append({"panel": "rear", "id": c["id"], "type": c["style"].split()[0], "role": c["name"], "count": 1})

d = {
    "schema_version": "1.1",
    "id": "x1850-prime",
    "generated": datetime.date.today().isoformat(),
    "identity": {
        "brand": "Denon DJ", "model": "X1850 PRIME", "maker": "Denon DJ (inMusic Brands, Cumberland, Rhode Island, USA)", "category": "mixer", "decks": 0,
        "mixer_channels": 4,
        "year_released": {"v": 2020, "c": "pub", "src": "raw/pages/press_djmag_denon-announce-x1850.txt", "note": "announced Thursday 9 January 2020 (DJ Mag), shown at NAMM 2020 (MusicRadar)"},
        "item_no": None,
        "naming": "Show as \"in the style of a 4-channel club mixer\"; never as the maker's or as affiliated.",
        "variants": {"v": "none found", "c": "3p", "src": "raw/NOT-FOUND.md",
                     "note": "no colour, limited or regional editions in any saved page; the user guide revisions v1.1 to v1.4 all show the same panel"},
        "sibling": {"name": "Denon DJ X1800 PRIME", "year": {"v": 2017, "c": "3p", "src": "raw/pages/review_bonedo_x1850-x1800-test.txt", "note": "\"Mit dem X1800 zeigte Denon in 2017 ...\""},
                    "same": [{"v": "same chassis drawing and size (31.1 x 44.5 x 11.0 cm, 7.00 kg)", "c": "pub", "src": "raw/manuals/sibling_X1800-Prime_User-Guide_v1.6.pdf#page=83"},
                             {"v": "same crossfader", "c": "3p", "src": "raw/pages/enginedj-community_25205_cross-fader-comparison-x1800-vs-x1850.txt", "note": "forum answer"}],
                    "differences": [{"v": "X1850 adds a quantize option on the BPM FX", "c": "3p", "src": "raw/pages/press_djtechtools_x1850-aesthetic-refresh.txt"},
                                    {"v": "X1850 has a locking IEC power inlet", "c": "3p", "src": "raw/pages/press_djtechtools_x1850-aesthetic-refresh.txt"},
                                    {"v": "X1850 has a new, darker black finish", "c": "3p", "src": "raw/pages/press_djtechtools_x1850-aesthetic-refresh.txt"}],
                    "manual": "raw/manuals/sibling_X1800-Prime_User-Guide_v1.6.pdf"},
    },
    "coordinate_system": {
        "units": "mm",
        "top": "origin at the rear-left corner of the top face seen from above, DJ at the bottom; x right, y toward the DJ",
        "rear_panel": "x as on top; x_rear_view = 310.9 - x is measured from the left of a viewer facing the rear; z up from the desk",
        "heights": "h is height above the top face; the top face is 90.6 mm above the desk",
        "note": "All controls and the headphone and mic-1 jacks are on the top; all other I/O is on the rear. The front, left and right faces carry no controls, only maker logos (not drawn).",
    },
    "confidence_tags": {
        "pub": "stated by the maker", "3p": "stated by a third party",
        "drw": "measured on the maker's to-scale vector drawing (user guide v1.4 p.6), scaled so the body width is the published 310.9 mm",
        "photo": "measured on a maker render or photo scaled by a published size", "est": "estimate", "mem": "model memory, not checked"},
    "body": {
        "published": {
            "width_mm": {"v": 310.9, "c": "pub", "src": PP}, "depth_mm": {"v": 445, "c": "pub", "src": PP, "note": "includes the grounding post (see measured)"},
            "height_mm": {"v": 109.7, "c": "pub", "src": PP, "note": "desk to the top of the tallest knob"},
            "weight_kg": {"v": 7.00, "c": "pub", "src": PP, "note": "without USB and power cable; 15.43 lb"},
            "conflicts": [
                "Size: 310.9 x 445 x 109.7 mm and 309.88 x 444.5 x 109.22 mm (both on the maker page; the second is 12.2 x 17.5 x 4.3 in converted); 31.1 x 44.5 x 11.0 cm (user guide p.74).",
                "Weight: 7.00 kg / 15.43 lb (maker); 22.44 lb / 10.18 kg on the DJTT store page (likely the boxed shipping weight).",
                "Fader travel: 45.3 mm channel and 44.7 mm crossfader scales on the drawing; '60mm throw' on Long & McQuade and Gear4music pages (not supported by the drawing).",
                "Displays: 'OLED' (user guide utility menu, X1800 parts list OTWEO012864 OLED modules) against '(2) monochromatic LED-backlit displays' (maker spec table).",
                "Price: US$1099 (Digital DJ Tips text) against $1199 / GBP 1199 / EUR 1399 (the same page's spec box)."],
        },
        "measured": {
            "top_face_width_mm": {"v": 310.9, "c": "drw", "src": DRW, "note": "the drawing is scaled so the outer width equals the published width (1.557233 mm/pt)"},
            "top_face_depth_mm": {"v": 434.2, "c": "drw", "src": DRW, "note": "278.823 pt on the drawing"},
            "overall_depth_mm": {"v": 445.1, "c": "photo", "src": TOPR, "note": "434.2 body + 10.9 mm grounding post behind the rear face (top render); published 445"},
            "top_face_above_desk_mm": {"v": 90.6, "c": "photo", "src": REAR, "note": "maker rear elevation, 13.294 px/mm from the published width, nearly level camera; tol 1.0 mm"},
            "upper_shell_bottom_mm": {"v": 61.1, "c": "photo", "src": REAR, "note": "full width from z 61.1 to the top"},
            "lower_base": {"chamfer_from_z": 61.1, "chamfer_to_z": 45.3, "inset_sides": 10.15, "inset_front": 10.15, "inset_rear": 0.0, "z_bottom": 3.2,
                           "bottom_round_mm": 3.0, "base_width_mm": 290.6, "c": "photo", "src": REAR,
                           "note": "seen from the rear the sides chamfer in 10.15 mm between z 61.1 and 45.3, then drop straight to the feet; the rear face is flat over the full height. The front set-back is an estimate (no side view exists)."},
            "side_rails": {"x": [[0, 2.01], [308.89, 310.9]], "above_top_mm": 1.7, "c": "photo", "src": REAR,
                           "note": "the end rails stand about 1.6-1.8 mm above the top plate (rear silhouette reaches z 92.4 at the corners)"},
            "tallest_part_above_top_mm": {"v": 18.6, "c": "photo", "src": REAR, "note": "crop from desk to knob tops measures 109.2 mm against the published 109.7"},
            "scale_checks": [
                "Depth: drawing scaled by the published width gives 434.20 mm body depth; the maker top render scaled the same way gives 432.8 mm (-0.3 %); render body ratio 1.3921 against drawing 1.3966.",
                "Overall depth: 434.2 mm body + 10.9 mm grounding post = 445.1 mm against the published 445 mm (+0.02 %).",
                "Height: rear render, scaled by the published width, measures 109.2 mm from desk to knob tops against the published 109.7 mm (-0.5 %).",
                "Displays: 35.27 x 17.63 mm on the drawing against the published 35 x 17 mm (+0.8 %, +3.7 %).",
                "Overlay: the drawing's lines laid over the maker top render (both in mm) sit on every control (work/blend_draw_render.jpg)."],
        },
        "silhouette_top": {"shape": "rectangle", "corner_radius_mm": {"v": 1.0, "c": "est", "src": TOPR}},
        "modules": [
            {"id": "plate", "rect": [2.31, 16.42, 241.51, 418.9], "note": "textured dark grey mixer plate (mic column, channels, master)"},
            {"id": "fx_panel", "rect": [241.51, 16.42, 308.89, 418.9], "color": "#0e0f11", "note": "glossy black FX panel (maker render)"},
            {"id": "rear_strip", "rect": [2.01, 0, 308.89, 16.42], "note": "logo strip with the rear lip (y 0-3.52)"},
            {"id": "front_strip", "rect": [2.01, 418.9, 308.89, D], "note": "front strip with the front lip (y 430.67-434.2)"}],
        "seams": [
            {"y": 16.42, "x0": 2.31, "x1": 308.59, "width_mm": 0.45, "c": "drw", "src": DRW},
            {"y": 418.9, "x0": 2.31, "x1": 308.59, "width_mm": 0.45, "c": "drw", "src": DRW},
            {"x": 241.51, "y0": 16.42, "y1": 418.9, "width_mm": 0.45, "c": "drw", "src": DRW, "note": "edge of the FX panel"},
            {"x": 2.16, "y0": 0, "y1": D, "width_mm": 0.3, "c": "drw", "src": DRW}, {"x": 308.74, "y0": 0, "y1": D, "width_mm": 0.3, "c": "drw", "src": DRW},
            {"y": 3.52, "x0": 2.01, "x1": 308.89, "width_mm": 0.3, "c": "drw", "src": DRW}, {"y": 430.67, "x0": 2.01, "x1": 308.89, "width_mm": 0.3, "c": "drw", "src": DRW}],
        "feet": {"count": 4, "shape": "flat rubber strips", "size_mm": {"v": [41.1, 20.0], "c": "photo", "src": REAR, "note": "41.1 mm wide (rear render); depth is an estimate"},
                 "height_mm": {"v": 3.2, "c": "photo", "src": REAR},
                 "centres_mm": [{"x": 45.45, "y": 24.0}, {"x": 265.75, "y": 24.0}, {"x": 45.45, "y": 400.0}, {"x": 265.75, "y": 400.0}],
                 "note": "x from the rear render (x 24.9-66.0 and 245.2-286.3); y positions are estimates, no underside photo exists"},
        "underside": {"v": None, "c": "est", "src": "raw/NOT-FOUND.md", "note": "no underside photo exists"},
        "face_brand_marks": [{"face": "front", "note": "maker logo on the front face (maker angle render); not drawn", "c": "photo", "src": ANGLE},
                             {"face": "left", "note": "maker logo on the left end face (maker angle render); not drawn", "c": "photo", "src": ANGLE},
                             {"face": "right", "note": "maker logo on the right end face; not drawn", "c": "photo", "src": "raw/photos-retailer/reverb_105416241_04.jpeg"},
                             {"face": "rear", "rect_xz_rear_view": [76.0, 80.6, 133.9, 86.7], "note": "maker logo; not drawn"}],
        "engine": {"body_color": "#141416", "top_color": "#27282b", "face_color": "#151517", "legend_color": LEG, "legend_dim_color": DIM, "top_roughness": 0.78,
                   "body_roughness": 0.6,
                   "profile_yz": [[0.6, 61.7], [0.6, TOP - 0.7], [D - 0.6, TOP - 0.7], [D - 0.6, 61.7]], "edge_round_mm": 1.2,
                   "note": "renderer hints only; the profile is the upper shell (z 61.1 to the top). extra.js adds the chamfered lower base, the raised end rails, the rear-face outline, dials, crescents, screws, slide levers, USB covers and the touch-strip legends"},
    },
    "materials": [
        {"part": "top plate (mixer)", "material": {"v": "metal, textured dark grey paint", "c": "photo", "src": TOPR}, "finish": "fine speckled matte", "color": "#2c2d30"},
        {"part": "FX panel", "material": {"v": "glossy black panel", "c": "photo", "src": TOPR}, "finish": "gloss", "color": "#0e0f11"},
        {"part": "shell and base", "material": {"v": "black painted metal", "c": "photo", "src": REAR}, "finish": "satin black", "color": "#141416"},
        {"part": "knobs", "material": {"v": "black rubber-ribbed plastic; grey caps on LEVEL and FILTER", "c": "photo", "src": TOPR}, "finish": "ribbed, white pointer line", "color": KNOB},
        {"part": "fader caps", "material": {"v": "black plastic with a white line", "c": "photo", "src": TOPR}, "color": "#1b1b1d"},
        {"part": "finish change from the X1800", "material": {"v": "new darker black design", "c": "3p", "src": "raw/pages/press_djtechtools_x1850-aesthetic-refresh.txt"}}],
    "specs": {
        "software": [{"v": "Engine DJ / Engine Connect (BPM, track and profile data from networked players)", "c": "pub", "src": MAN + "#page=9"},
                     {"v": "Serato DJ Pro (DVS expansion; paid upgrade)", "c": "pub", "src": "raw/pages/serato_hardware_denon-dj-x1850-prime.txt"},
                     {"v": "VirtualDJ (manual and mapping)", "c": "3p", "src": "raw/pages/virtualdj_x1850_index.txt"},
                     {"v": "Traktor: usable as a class-compliant audio interface, not certified", "c": "3p", "src": "raw/pages/review_bonedo_x1850-x1800-test.txt",
                      "note": "devices.json says 'scratch certified, from memory'; no maker statement found"}],
        "channels": 4,
        "inputs_per_channel": {"v": "Digital, Line, Phono, USB (1 or 2), DVS", "c": "pub", "src": DRW},
        "fx": {"sweep": {"v": "4 sweep FX (Dub Echo, Noise, Wash Out, Gate) plus a per-channel LPF / HPF filter", "c": "pub", "src": MAN + "#page=7"},
               "bpm": {"v": "16 BPM FX with time-division touch strip, FX quantize", "c": "pub", "src": PP}},
        "audio": {
            "dynamic_range_db": {"v": "> 117 (master, A-weighted)", "c": "pub", "src": PP}, "frequency_range": {"v": "22-22,000 Hz (+1 dB)", "c": "pub", "src": PP},
            "snr_db": {"v": "line > 93, phono > 87 (A-weighted)", "c": "pub", "src": PP}, "thd_n": {"v": "< 0.02 %", "c": "pub", "src": PP},
            "channel_separation": {"v": "< -90 dB @ 1 kHz", "c": "pub", "src": PP},
            "headroom": {"v": "line inputs > 16 dB, mic inputs > 20 dB, outputs > 20 dB", "c": "pub", "src": PP},
            "outputs": {"v": "master balanced +24 dBu max / +4 dBu unity; master unbalanced +20 dBu / 0 dBu; booth +24 dBu / +4 dBu; record and send +10 dBV / -10 dBV; headphones > 150 mW @ 40 ohm", "c": "pub", "src": PP},
            "inputs": {"v": "line +15 dBV max / 0 dBV unity; phono -22 dBV / -40 dBV; mic -40 dBu max / -60 dBu min; return +15 dBV / 0 dBV", "c": "pub", "src": PP},
            "mic": {"v": "CMRR > 80 dB @ 1 kHz; EIN < -124 dBu (Rs = 150 ohm, DIN)", "c": "pub", "src": PP},
            "digital": {"v": "digital out 44.1 / 48 / 96 kHz, 24-bit; digital ins 24-bit / 96 kHz", "c": "pub", "src": PP}},
        "displays": {"v": "2 x 1.6 in (39 mm) diagonal, 35 x 17 mm", "c": "pub", "src": PP},
        "network": {"v": "built-in hub, 5 Ethernet link ports (4 players + PC)", "c": "pub", "src": PP},
        "power": {"v": "locking IEC, 100-240 V~ 50/60 Hz, 65 W, internal supply", "c": "pub", "src": PP},
        "box_contents": {"v": ["X1850 PRIME", "USB cable", "power cable (locking)", "user guide", "safety and warranty manual"], "c": "pub", "src": MAN + "#page=3"},
        "price": [{"v": "US$1099", "c": "3p", "src": "raw/pages/review_digitaldjtips_x1850-prime.txt"},
                  {"v": "$1199 / GBP 1199 / EUR 1399", "c": "3p", "src": "raw/pages/review_digitaldjtips_x1850-prime.txt", "note": "spec box on the same page"}],
        "launch": {"v": "9 January 2020 announcement; NAMM 2020", "c": "3p", "src": "raw/pages/press_djmag_denon-announce-x1850.txt"},
    },
    "io": io,
    "top_panel": {"size_mm": [W, D], "controls": C, "panels_and_prints": P,
                  "print_source": "legends and frames re-set as text and shapes from the drawing positions; brand_mark zones left blank"},
    "left_panel": {"size_mm": [D, TOP], "controls": [], "prints": [], "note": "plain end face (chamfered lower part) with a maker logo on the upper shell, not drawn (see body.face_brand_marks)"},
    "right_panel": {"size_mm": [D, TOP], "controls": [], "prints": [], "note": "plain end face (chamfered lower part) with a maker logo on the upper shell, not drawn"},
    "front_panel": {"size_mm": [W, TOP], "z_range": [3.2, TOP], "controls": [], "prints": [],
                    "note": "no controls or jacks on the front face; only a maker logo (see body.face_brand_marks)"},
    "rear_panel": {"size_mm": [W, TOP], "z_range": [3.2, TOP], "controls": R, "prints": RP,
                   "note": "all 44 rear items from the maker rear render (13.294 px/mm); the guide p.9 vector rear has its callout discs over the jacks"},
    "internals": {
        "known": [
            "Shares the chassis with the X1800 PRIME (same drawing and size); X1800 spare parts: main PCB TWPC16A00701, digital PCB TWPC16A00601, PSU SPSPT-65C, OLED modules OTWEO012864AWPP / BWPP, line fader VRS50304524, pots VRR10301707 / 08, knob caps PT1110664202, crossfader panel MT1130015901 (instrumentalparts X1800 list).",
            "X1850 top PCB part number TWPC17A02502 (Engine DJ community thread 63882).",
            "Crossfader: the same fader as earlier Denon club mixers, user-replaceable 'Flex Fader' on a removable plate with cut-in adjustment (community thread 25205, bonedo).",
            "Internal 65 W supply on a locking IEC inlet (maker).",
            "Built-in network hub for 4 players and a PC (maker).",
            "Fader-replacement photos with the top plate off (community thread 56962)."],
        "not_known": ["X1850 service manual or exploded view", "chip set and DSP", "fader part numbers on the X1850 itself", "underside layout and foot positions"],
        "note": "No FCC filing (no radio); no teardown beyond the fader-replacement thread. See raw/NOT-FOUND.md.",
        "src": ["raw/pages/instrumentalparts_x1800-prime-spare-parts.txt", "raw/pages/enginedj-community_63882_denon-dj-x1850-new-top-pcb.txt",
                "raw/pages/enginedj-community_56962_guide-how-to-replace-repair-volume-line-faders-x1800-and-x18.txt"]},
    "models_3d": {"exact": None, "nearest": [], "searched": ["see raw/NOT-FOUND.md (Sketchfab, GrabCAD, CGTrader 403, TurboSquid 403)"],
                  "technique_refs": "see /mnt/project-files/gear-builder/refs3d/TECHNIQUES.md"},
    "reference_files": ref_files,
    "reference_links": ref_links,
    "gaps": [
        "No straight-on side elevation and no underside photo: the front set-back of the lower base and the foot positions are estimates.",
        "Knob heights come from the rear silhouette only (front rows hidden behind the rear rows are assumed equal per type).",
        "The guide's vector rear (p.9) has callout discs over the jacks; rear positions come from the maker render instead.",
        "No X1850 service manual, schematic or exploded view; parts data is from the X1800 sibling.",
        "Display content on the model is generic (our own drawing), not the unit's UI."],
}
json.dump(d, open(os.path.join(ROOT, "dossier.json"), "w"), indent=1, ensure_ascii=False)
from collections import Counter
print("top controls", len(C), Counter(c["type"] for c in C))
print("rear controls", len(R), "top prints", len(P), "rear prints", len(RP), "files", len(ref_files), "links", len(ref_links))
