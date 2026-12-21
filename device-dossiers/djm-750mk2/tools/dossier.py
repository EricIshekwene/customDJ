"""DJM-750MK2. Lengths are mm, except drawing path IDs (PyMuPDF get_drawings).
DRI1470C p5 path 1774 defines the faceplate and p4 path 6 the rear datum.
The printed artwork comes from the maker top and rear images. No imported textures.
"""

from pathlib import Path
import json, subprocess, sys

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/DJM_750MK2_DRI1470C_operating-instructions_en.pdf"
spec = "raw/pages/pioneerdj_specifications_wayback_20210120.txt"
top = main + "#page=5"
back = main + "#page=4"
photo = "raw/photos-official/pioneerdj_wayback2021_djm-750mk2-top-nnn.jpg"
back_photo = "raw/photos-official/news-2017/421DE0BF-AAAA-4C7C-962B-F1843C9BEF22.png"


def m(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf(c="drw"):
    return dict(
        pos=c,
        size=c,
        h="est",
        tol_mm=dict(
            pos=0.35 if c == "drw" else 1, size=0.55 if c == "drw" else 1, h=2.0
        ),
    )


marks = []
deck = []
A = dict(
    schema_version="1.1",
    id="djm-750mk2",
    generated="2026-12-20",
    identity=dict(
        brand="Pioneer DJ",
        model="DJM-750MK2",
        maker="Pioneer DJ Corporation",
        category="mixer",
        decks=4,
        mixer_channels=4,
        year_released=m(2017, "pub", "raw/pages/pioneerdj_news_2017-08-01.txt"),
        naming="Four-channel club mixer without trademarks.",
    ),
    coordinate_system=dict(
        units="mm",
        top="From rear left to the right and toward the DJ",
        rear="mirrored on x",
        heights="h above top, z from table",
    ),
    confidence_tags=dict(
        pub="maker",
        drw="scaled vector paths",
        photo="scaled photograph",
        est="approximate",
        **{"3p": "dealer"},
    ),
    body=dict(
        published=dict(
            width_mm=m(320), depth_mm=m(387.9), height_mm=m(107.9), weight_kg=m(6.6)
        ),
        measured=dict(
            top_face_above_desk_mm=m(87.5, "drw", back),
            top_width_mm=m(320),
            top_depth_mm=m(367.7, "drw", top),
            top_tilt_deg=m(0, "est", back),
        ),
        silhouette_top=dict(
            shape="rounded_rect", corner_radius_mm=m(1.55, "photo", photo)
        ),
        feet=dict(
            height_mm=m(2.85, "photo", back_photo),
            diameter_mm=m(19.2, "photo", back_photo),
            centres_mm=[dict(x=x, y=y) for x in (36.5, 283.5) for y in (23, 344)],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#1b1c20", plate_color="#141417"),
    ),
    materials=dict(
        plate=m("dark satin metal", "photo", photo),
        knobs=m(
            "fluted polymer with white EQ skirts, gray trim and silver filter caps",
            "photo",
            photo,
        ),
    ),
    specs=dict(
        audio=m("48 kHz / 32 bit", src=spec),
        features=m(
            "Three-band EQ, isolator, Beat FX frequency selection and Magvel crossfader",
            src=main,
        ),
    ),
    top_panel=dict(size_mm=[320, 367.7], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    io=m(
        "4 LINE / 4 PHONO, XLR / TRS mic, SEND and RETURN, USB A/B, RCA and XLR master, TRS booth, dual phones",
        src=main,
    ),
    models_3d=dict(imported=None),
    reference_files=[main, spec, photo, back_photo],
    gaps=[
        "Foot depth, switch heights, panel folds, cap taper and lateral fasteners estimated.",
        "Fader and selector detents inferred. No electronics or electrical compatibility certification.",
    ],
)


def control(k, t, name, x, y, h, style, **kw):
    deck.append(
        dict(
            id=k,
            section=k.split(".")[0],
            surface="top",
            type=t,
            name=name,
            x=x,
            y=y,
            h=h,
            style=style,
            src=top,
            conf=conf(),
            **kw,
        )
    )


def text(s, x, y, w=20, h=3):
    marks.append(
        dict(
            kind="printed_text",
            text=s,
            rect=[
                round(x - w / 2, 2),
                round(y - h / 2, 2),
                round(x + w / 2, 2),
                round(y + h / 2, 2),
            ],
            text_size=h,
        )
    )


def block(rect, color="#b1b3bb"):
    marks.append(dict(kind="printed_fill", rect=rect, color=color))


def knob(k, name, x, y, label="", style="black", diam=16.5, t="knob", h=16.7, **kw):
    # Rear silhouette and oblique cap heights, measured at the top indicator.
    h = {"grey_cap_ring": 18.0, "black": 19.3, "silver": 18.1}.get(style, h)
    if style == "white_cap_ring" or k == "mixer.fx_depth":
        h = 20.4
    control(k, t, name, x, y, h, style, dia=diam, shape="round", **kw)
    if label:
        text(
            label,
            x,
            y - (14.9 if label == "COLOR" else 13.95 if label == "TRIM" else 13.3),
            23,
            3.3,
        )


def slide(k, name, x, y, w, n, ht=7.7):
    control(
        k,
        "switch",
        name,
        x,
        y,
        3,
        "slide_%dpos" % n,
        w=w,
        d=ht,
        positions=n,
        shape="slide",
    )


def key(k, name, x, y, w, d, style="rect", tag=None, light=None):
    control(
        k,
        "button",
        name,
        x,
        y,
        2.05,
        style,
        w=w,
        d=d,
        cap_text=tag,
        shape="rounded_rect",
        light=light,
    )


def dialkey(k, name, x, y, dia, ring):
    control(
        k,
        "button",
        name,
        x,
        y,
        1.85,
        "blue_lit",
        dia=dia,
        light="#498bfc",
        shape="round",
        bezel_ring_dia=ring,
    )


def fader(k, x, y, hor=False):
    w, d = (9.14, 21.39) if hor else (20.79, 8.91)
    sl = (
        dict(w=3.08, x0=111.8, x1=164.6, y=y)
        if hor
        else dict(w=3.08, x=x, y0=237.5, y1=288.1)
    )
    control(
        k,
        "crossfader" if hor else "channel_fader",
        "Crossfader" if hor else "Channel " + k[-1] + " fader",
        x,
        y,
        10.2,
        "crossfader_mag" if hor else "channel_45",
        w=w,
        d=d,
        orientation="horizontal" if hor else "vertical",
        cap=dict(w=w, d=d, h=10.2, finish="black", color="#17171d"),
        slot=sl,
        travel_mm=45 if hor else 44,
        travel_conf=m(45 if hor else 44, "drw", top),
        scale=dict(ticks=11),
    )


def meter(k, x):
    control(
        "mixer." + k,
        "led_meter",
        k.replace("_", " ").title(),
        x,
        109.65,
        0.28,
        "led_22",
        w=3.9,
        d=89.7,
        leds=dict(
            count=22,
            w=1.4,
            d=2.93,
            pitch=3.85,
            columns=[x],
            colors=["#f62825"] * 4 + ["#ffc037"] * 8 + ["#b9ec35"] * 10,
        ),
    )


def bar(x, y, a, b):
    block([x, y, a, b], "#c5c5c8")


stipple = [[6.6, 170.8, 48.6, 235.7], [52.4, 170.8, 223.6, 206.6]]
A["top_panel"].update(
    stipple=stipple,
    screws=[
        [8, 8.6],
        [103, 8.6],
        [217.6, 8.6],
        [312, 8.6],
        [8, 105],
        [312, 95],
        [8, 266],
        [312, 295],
        [312, 223.7],
        [264, 208],
        [264, 329],
        [56.7, 229],
        [138.2, 229],
        [219.9, 229],
        [138.2, 312.8],
        [8, 358.2],
        [312, 358.2],
        [56.7, 358.2],
        [219.9, 358.2],
    ],
)
for x, y, bottom, w in [
    (50.6, 13, 350, 1),
    (95.25, 22, 234, 0.56),
    (138.15, 22, 224, 0.56),
    (181.05, 22, 234, 0.56),
    (225.85, 13, 350, 1),
    (257.6, 13, 350, 1),
]:
    bar(x - w / 2, y, x + w / 2, bottom)
for x in (95.25, 181.05):
    bar(x - 0.28, 290, x + 0.28, 322)
for y0, y1 in [(234, 238), (291, 308), (318, 322)]:
    bar(137.9, y0, 138.5, y1)
for x, y, w, s in [
    (27.7, 33.7, 42, "MIC"),
    (27.7, 240.4, 42, "HEADPHONES"),
    (242.7, 16.2, 28, "MASTER"),
    (287.3, 16.2, 55, "SEND / RETURN"),
    (287.3, 102.7, 55, "BEAT FX"),
]:
    stipple.append([x - w / 2, y - 2.7, x + w / 2, y + 2.7])
    text(s, x, y, w - 2, 3.7)
for n, x in enumerate((73.7, 116.6, 159.7, 202.6), 1):
    k = "mixer.ch" + str(n) + "_"
    knob(
        k + "source",
        "Channel %d input" % n,
        x,
        33.95,
        "",
        "selector_pointer",
        17.3,
        "rotary_switch",
        20.35,
    )
    text("LINE  PHONO", x, 20.5, 20, 2.65)
    text(["3/C", "1/A", "2/B", "4/D"][n - 1], x - 12, 26, 7, 2.6)
    text("RETURN", x + 14, 23.1, 11, 2.55)
    text("AUX", x + 14, 26.1, 9, 2.55)
    knob(k + "level", "Trim %d" % n, x, 60.18, "TRIM", "grey_cap_ring", 16.33)
    for f, y, word in [
        ("high", 89.82, "HI"),
        ("mid", 120.56, "MID"),
        ("low", 150.86, "LOW"),
    ]:
        knob(k + f, "Channel %d " % n + f, x, y, word, "white_cap_ring", 16.17)
    for y, word in [
        (70.8, "−∞             +9"),
        (100.9, "−26/∞          +6"),
        (131.4, "−26/∞          +6"),
        (161.7, "−26/∞          +6"),
        (202, "LOW            HI"),
    ]:
        text(word, x, y, 24, 2.8)
    knob(k + "fx", "Channel %d color" % n, x, 189.2, "COLOR", "silver", 18.06)
    marks.append(
        dict(
            kind="printed_arc",
            centre=[x, 189.2],
            r=11.8,
            from_deg=122,
            to_deg=418,
            line_mm=0.74,
            color="#dddde0",
        )
    )
    key(
        "mixer.cue_ch" + str(n),
        "Channel %d cue" % n,
        x,
        215.24,
        20.73,
        9.64,
        tag="CUE",
        light="#ff992f",
    )
    text(str(n), x, 228.1, 11, 10.8)
    fader("mixer.fader_ch" + str(n), x, 262.8)
    slide("mixer.xf_assign_ch" + str(n), "Assign %d" % n, x, 312.8, 15, 3, 10.7)
    text("A   THRU   B", x, 303.2, 18, 2.8)
    for i in range(11):
        y = 240.8 + 4.4 * i
        if n in (1, 4):
            text(str(10 - i), x + (21.5 if n == 1 else -21.5), y, 5, 2.7)
        for x0, x1 in [(x - 14, x - 2.3), (x + 2.3, x + 14)]:
            bar(x0, y - 0.16, x1, y + 0.16)
    text("EQ/", x + 16.2, 118.2, 6.4, 2.8)
    text("ISO", x + 16.2, 122.1, 6.4, 2.8)
    bar(x + 16.1, 89.8, x + 16.4, 115.2)
    bar(x + 16.1, 124.6, x + 16.4, 150.8)
    for y in (89.8, 150.8):
        bar(x + 13, y - 0.15, x + 16.3, y + 0.15)
    mx = (55.4, 98.34, 141.46, 184.31)[n - 1]
    meter("ch%d_meter" % n, mx)
for x in (60.5, 242.7):
    for i, s in enumerate(
        ["15", "12", "9", "6", "3", "0", "−3", "−6", "−9", "−15", "−24", "dB"]
    ):
        text(s, x, 70.9 + i * 7.7, 5, 2.6)
meter("main_meter_l", 235.21)
meter("main_meter_r", 250.13)
text("L", 235.21, 157, 4, 2.8)
text("R", 250.13, 157, 4, 2.8)
knob("mixer.main_level", "Master level", 242.7, 33.8, "LEVEL")
text("−∞             0", 242.7, 44.9, 24, 2.9)
text("CLIP", 242.7, 52.83, 10, 2.6)
key(
    "mixer.master_cue",
    "Master cue",
    242.7,
    215.24,
    20.73,
    9.64,
    tag="CUE",
    light="#ff992f",
)
text("MASTER", 242.7, 206.1, 23, 3)
bar(227.7, 225, 255, 225.3)
bar(227.7, 256.4, 255, 256.7)
knob("mixer.booth", "Booth monitor", 242.7, 242.12, "BOOTH MONITOR")
text("−∞             0", 242.7, 253.1, 24, 2.9)
for k, y, s, n, tag in [
    ("eq_curve", 272.8, "EQ CURVE", 2, "ISOLATOR     EQ"),
    ("ch_curve", 292.8, "CH FADER", 3, "◢       ◢       ◢"),
    ("xf_curve", 312.8, "CROSS FADER", 3, "Λ     X     V"),
]:
    slide("mixer." + k, s, 242.7, y, 15, n, 10.7)
    text(s, 242.7, y - 12.2, 27, 2.8)
    text(tag, 242.7, y - 8.7, 26, 2.8)
fader("mixer.crossfader", 138.2, 350.37, True)
for i in range(11):
    x = 116.2 + 4.4 * i
    for y0, y1 in [(338, 348), (352.7, 362.6)]:
        bar(x - 0.18, y0, x + 0.18, y1)
text("◀ A", 98, 350, 11, 5)
text("B ▶", 178, 350, 11, 5)
text("CROSS FADER ASSIGN", 138.2, 326, 40, 3.4)
bar(66.5, 325.9, 115.6, 326.2)
bar(161, 325.9, 209.8, 326.2)
knob("mic.level", "Microphone level", 27.7, 60.18, "LEVEL", "grey_cap_ring", 16.33)
knob("mic.high", "Microphone high", 27.7, 89.82, "HI")
knob("mic.low", "Microphone low", 27.7, 120.25, "LOW")
text("EQ", 43.8, 105, 7, 3.1)
slide("mic.talk", "Microphone input", 27.72, 150.9, 16.96, 3)
text("OFF   ON   TALKOVER", 30.9, 141.6, 34, 2.7)
control(
    "mic.indicator",
    "indicator",
    "Talkover indicator",
    39.4,
    136.6,
    0.28,
    "red",
    dia=2.6,
    light="#e91c2a",
)
text("SOUND COLOR FX", 27.7, 189, 34, 3.35)
for k, x, y, s in [
    ("chfx_sel_6", 19.2, 180.6, "DUB\nECHO"),
    ("sweep", 36.23, 180.6, "SWEEP"),
    ("chfx_sel_3", 19.2, 197.17, "NOISE"),
    ("chfx_sel_1", 36.23, 197.17, "FILTER"),
]:
    key("mixer." + k, s.replace("\n", " "), x, y, 12.2, 9.3, "framed", s, "#e4e4ff")
knob("mixer.fx_parameter", "Color FX parameter", 27.6, 222.19, "PARAMETER")
slide("mixer.split_cue", "Mono split / stereo", 27.7, 251.5, 14, 2)
text("MONO SPLIT       STEREO", 27.7, 245.7, 41, 2.7)
knob("mixer.cue_mix", "Headphone mix", 27.6, 275.53, "MIXING")
knob("mixer.cue_level", "Headphone level", 27.69, 304, "LEVEL")
for y, s in [
    (70.8, "−∞              0"),
    (100.8, "−12            +12"),
    (131.3, "−12            +12"),
    (233, "MIN              MAX"),
    (286.3, "CUE          MASTER"),
    (315.2, "−∞             0"),
]:
    text(s, 27.7, y, 28, 2.8)
text("PHONES", 27.7, 323.4, 23, 3.2)
for n, y, dia in [("3_5", 335, 9.8), ("6_35", 353, 10.8)]:
    control(
        "phones.out_" + n,
        "socket",
        "Phones " + n.replace("_", ".") + " mm",
        27.7,
        y,
        1.1,
        "jack_" + n,
        dia=dia,
        shape="round",
    )
slide("send.bus", "Send source", 271.99, 29.78, 14, 2)
text("1/4 JACK   USB", 272, 23.4, 24, 2.75)
slide("send.type", "Return type", 271.99, 49.7, 14, 2)
text("RETURN TYPE", 272, 39.7, 23, 2.8)
text("AUX      INSERT", 272, 43.5, 22, 2.7)
control(
    "send.usb",
    "socket",
    "Mobile USB with dust cover",
    301.5,
    39.69,
    1.2,
    "usb_a_covered",
    w=22.08,
    d=27.67,
)
knob("send.level", "Send level", 272.01, 79.62, "LEVEL")
dialkey("send.on", "Send / return on", 301.61, 79.7, 15.8, 21)
text("ON/OFF", 301.61, 66.1, 17, 3.2)
text("MIN          MAX", 272, 90.8, 24, 2.8)
block([262.9, 106.9, 311.7, 171.8], "#09090b")
control(
    "fx.screen",
    "display",
    "Beat FX readout",
    287.31,
    119.16,
    0.55,
    "lcd",
    w=39.64,
    d=14.72,
    technology="mono LCD",
)
key("mixer.beat_left", "Shorter beat", 272.78, 137.7, 13.56, 7.55, "dark", "◀")
key("mixer.beat_right", "Longer beat", 301.8, 137.7, 13.56, 7.55, "dark", "▶")
text("BEAT", 287.3, 137.7, 10, 2.9)
control(
    "fx.tap",
    "button",
    "Tap tempo",
    287.3,
    159.8,
    2.1,
    "round_dark",
    dia=12,
    shape="round",
    cap_text="TAP",
    bezel_ring_dia=16,
)
control(
    "fx.auto",
    "button",
    "Auto BPM",
    269.9,
    162.9,
    1.5,
    "round_dark",
    dia=6.2,
    shape="round",
)
control(
    "fx.wake", "button", "Wake", 304.7, 162.9, 1.5, "round_dark", dia=6.2, shape="round"
)
for x, y, s in [
    (269.9, 152.1, "AUTO"),
    (269.9, 155.6, "/ TAP"),
    (304.7, 152.1, "UTILITY"),
    (304.7, 155.6, "WAKE UP"),
]:
    text(s, x, y, 12, 2.5)
text("FX FREQUENCY", 287.3, 180.4, 38, 3.4)
for x, s in [(269.81, "LOW"), (287.23, "MID"), (304.8, "HI")]:
    key("fx.freq_" + s.lower(), s + " band", x, 189.42, 14, 9, "framed", s, "#4587ff")
for k, name, y in [
    ("fx_rotary", "Effect select", 219.69),
    ("fx_route", "Effect routing", 248.4),
]:
    knob(
        "mixer." + k, name, 287.3, y, "", "selector_pointer", 16.42, "rotary_switch", 16
    )
for x, y, s in [
    (272.6, 226, "DELAY"),
    (272.1, 222, "ECHO"),
    (268.5, 217.8, "PING PONG"),
    (273, 213.6, "SPIRAL"),
    (274.5, 209.6, "REVERB"),
    (281.1, 205.5, "TRANS"),
    (295, 205.5, "FLANGER"),
    (298.7, 209.6, "PITCH"),
    (301.9, 213.6, "ROLL"),
    (305.5, 217.8, "VINYL BRAKE"),
    (302.9, 222, "HELIX"),
    (274.7, 240, "1"),
    (284.5, 236.5, "2"),
    (290.3, 236.5, "3"),
    (297.3, 240, "4"),
    (273.7, 245.2, "MIC"),
    (304.7, 245.2, "MASTER"),
    (270.5, 252.3, "CROSS"),
    (270.5, 255.7, "FADER"),
    (276.4, 251, "A"),
    (276.4, 256.3, "B"),
]:
    text(s, x, y, 17 if len(s) > 7 else 12, 2.7)
knob("mixer.fx_beat", "Time", 287.3, 278.3, "TIME", "encoder_small", 16, "encoder", 13)
knob("mixer.fx_depth", "Level / depth", 287.38, 312.93, "LEVEL / DEPTH")
text("MIN             MAX", 287.3, 324.2, 26, 2.9)
dialkey("mixer.fx_on", "Beat FX on", 287.3, 345, 17.05, 23)
text("ON/OFF", 287.3, 329.4, 22, 3.3)


def rear(k, label, x, z, dia, style, depth=1, typ="socket", hgt=None):
    A["rear_panel"]["controls"].append(
        dict(
            id="rear." + k,
            name=label,
            label=label,
            surface="rear",
            section="rear",
            type=typ,
            x=round(320 - x, 2),
            x_rear_view=x,
            z=z,
            style=style,
            src=back,
            conf=conf(),
            protrude=depth,
            **(dict(dia=dia) if not hgt else dict(w=dia, hgt=hgt)),
        )
    )


for n, x in [(4, 110.76), (3, 153.68), (2, 196.72), (1, 239.71)]:
    for side, z, style in [("l", 66.49, "rca_white"), ("r", 52.49, "rca_red")]:
        for role, delta in [("phono", 0), ("line", 13.99)]:
            rear(
                "ch%d_%s_%s" % (n, role, side),
                "CH%d %s %s" % (n, role.upper(), side.upper()),
                round(x + delta, 2),
                z,
                11.25,
                style,
                5.4,
            )
for side, x in [("r", 69.08), ("l", 88.19)]:
    rear("send_" + side, "SEND " + side.upper(), x, 19.56, 16.99, "jack_6_35_hex", 2.93)
    rear(
        "return_" + side,
        "RETURN " + side.upper(),
        x,
        52.51,
        16.99,
        "jack_6_35_hex",
        2.93,
    )
for side, x, j, k in [("r", 114.94, 168.1, 203.03), ("l", 141.36, 182, 222.17)]:
    rear("master1_" + side, "MASTER 1 " + side.upper(), x, 25.72, 21.76, "xlr_male")
    rear(
        "master2_" + side,
        "MASTER 2 " + side.upper(),
        j,
        19.6,
        11.46,
        "rca_white" if side == "l" else "rca_red",
        5.4,
    )
    rear(
        "booth_" + side, "BOOTH " + side.upper(), k, 19.61, 16.99, "jack_6_35_hex", 2.93
    )
rear("mic", "MIC", 288.49, 61.03, 21.4, "combo_xlr_trs")
rear("usb", "USB", 267.16, 19.2, 11.8, "usb_b", 5.4, hgt=10.2)
rear("lock", "LOCK", 307.67, 34, 3.1, "kensington", 0.5, hgt=7.1)
rear("ground", "SIGNAL GND", 71.2, 76.6, 12, "ground", 14, "terminal")
rear("power", "POWER", 30.39, 47.84, 24.37, "rocker", 3.4, "switch", 21.96)
rear("ac", "AC IN", 30.15, 19.2, 29.7, "iec_c14", 1, "socket", 21.2)
A["front_panel"]["screws"] = [[10.9, 14.4], [309.1, 14.4], [160, 14.4]]
for side in ["left", "right"]:
    A[side + "_panel"] = dict(
        controls=[], screws=[[x, z] for x in (14.2, 183.85, 353.5) for z in (14.4, 72)]
    )
A["rear_panel"]["screws"] = [
    [10.1, 73.2],
    [49.5, 47.4],
    [92.6, 78.7],
    [118, 59.5],
    [160.8, 59.5],
    [203.6, 59.5],
    [246.7, 59.5],
    [175, 27.5],
    [101.5, 7.3],
    [238, 9],
    [270.1, 78.7],
    [310, 73.2],
    [310, 19.4],
]
ink = A["rear_panel"]["wall_ink"] = dict(frames=[], bars=[], text=[])
for x0, x1, z0, z1, title in [
    (60, 97.5, 43, 69.3, "RETURN"),
    (60, 97.5, 9.2, 38.3, "SEND"),
    (99.2, 157.5, 9.2, 44, "MASTER 1"),
    (157.5, 193.4, 9.2, 44, "MASTER 2"),
    (193.4, 232.4, 9.2, 44, "BOOTH"),
    (275.2, 302.5, 45.5, 81.5, "MIC"),
    (257.1, 278, 9.2, 40.2, "USB"),
] + [(99.2 + 43 * i, 142.2 + 43 * i, 45.6, 81.5, "CH" + str(4 - i)) for i in range(4)]:
    ink["frames"].append([x0, z0, x1, z1])
    ink["bars"].append([x0, z1 - 4.9, x1, z1])
    ink["text"].append([round((x0 + x1) / 2, 2), z1 - 2.45, title, 3.4, x1 - x0 - 1])
ink["text"] += [
    [30.39, 62.5, "POWER", 3, 18],
    [52.8, 11, "AC IN", 2.7, 12],
    [85.1, 78.4, "SIGNAL", 2.7, 13],
    [85.1, 75.2, "GND", 2.7, 12],
    [307.7, 41, "LOCK", 2.6, 9],
    [124.5, 36.5, "R", 2.6, 6],
    [131.5, 36.5, "L", 2.6, 6],
    [288.5, 74.3, "BALANCED", 2.7, 16],
    [212.6, 36, "BALANCED", 2.7, 18],
]
for x in [110.76, 153.68, 196.72, 239.71]:
    ink["text"] += [
        [x, 74.6, "PHONO", 2.5, 12],
        [x + 14, 74.6, "LINE", 2.5, 12],
        [x + 7, 69.2, "L", 2.5, 3],
        [x + 7, 48.4, "R", 2.5, 3],
    ]
for x, y in [(69.1, 62.6), (69.1, 30.4), (168.1, 30.4), (203, 30.4)]:
    ink["text"] += [
        [x, y, "R", 2.5, 4],
        [
            x + (14 if x == 168.1 else 19.1),
            y,
            "L (MONO)" if x == 69.1 else "L",
            2.5,
            13,
        ],
    ]
(base / "dossier.json").write_text(json.dumps(A, indent=1, ensure_ascii=False) + "\n")
for script, out in [
    ("build_components.py", "components.json"),
    ("tools/layout_csv.py", "layout-top.csv"),
]:
    subprocess.run(
        [sys.executable, "-I", str(base.parent / script), "dossier.json", out],
        cwd=base,
        check=True,
    )
print(len(deck), "top", len(A["rear_panel"]["controls"]), "rear")
