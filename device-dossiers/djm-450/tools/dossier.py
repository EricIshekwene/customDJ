"""DJM-450 survey in millimetres. DRI1406B manual numbers denote page and path indices (PyMuPDF get_drawings)."""

from pathlib import Path
import json, subprocess, sys

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/DJM-450_DRI1406B_manual_EN.pdf"
spec = "raw/manuals/DJM-450_DRH1395C_quickstart_EN.pdf#page=13"
top = main + "#page=5"
back = main + "#page=4"
front = "raw/photos-other/bonedo_djm450_004_Pioneer_DJM-450.jpg"
photo = "raw/photos-official/pioneerdj_djm450_top_lossless.png"


def m(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf(c="drw"):
    return dict(
        pos=c,
        size=c,
        h="est",
        tol_mm=dict(pos=0.3 if c == "drw" else 1.25, size=0.4 if c == "drw" else 1.25, h=2.0),
    )


marks = []
deck = []
A = dict(
    schema_version="1.1",
    id="djm-450",
    generated="2026-12-20",
    identity=dict(
        brand="Pioneer DJ",
        model="DJM-450",
        maker="Pioneer DJ Corporation",
        category="mixer",
        decks=2,
        mixer_channels=2,
        year_released=m(2016, "pub", "raw/pages/pioneerdj_news_2016_djm450_launch.txt"),
        naming="In the style of a two-channel club mixer. Omit trademarks.",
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
        published=dict(width_mm=m(230), depth_mm=m(319.5), height_mm=m(107.9), weight_kg=m(3.2)),
        measured=dict(
            top_face_above_desk_mm=m(87.5, "drw", back),
            top_face_width_mm=m(230),
            top_face_depth_mm=m(305, "drw", top),
            top_tilt_deg=m(0, "est", back),
        ),
        silhouette_top=dict(shape="rounded_rect", corner_radius_mm=m(2.8, "photo", photo)),
        feet=dict(
            height_mm=m(2.13, "drw", back),
            diameter_mm=m(9.4, "drw", back),
            centres_mm=[dict(x=x, y=y) for x in (32.5, 197.5) for y in (23, 282)],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#1b1c21", plate_color="#141518"),
    ),
    materials=dict(
        plate=m("dark satin metal", "photo", photo),
        knobs=m("fluted polymer with grey inserts and silver filter caps", "photo", photo),
    ),
    specs=dict(
        audio=m("48 kHz / 24 bit", src=spec),
        features=m(
            "Three-band EQ, isolator, 8 Beat FX, 4 Sound Color FX and contactless crossfader",
            src=main,
        ),
    ),
    top_panel=dict(size_mm=[230, 305], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    internals=dict(fader_board=m("DWX3942", "3p", "raw/pages/avlgear_dwx3942_djm450_fadb.txt")),
    io=m(
        "2 LINE / 2 PHONO / 1 AUX stereo RCA, balanced TRS mic, XLR and RCA masters, dual phones, USB A/B, 12 V DC",
        src=main,
    ),
    models_3d=dict(imported=None),
    reference_files=[main, spec, photo, front],
    reference_links=["https://www.pioneerdj.com/en/product/dj-mixers/djm-450/"],
    gaps=[
        "Switch relief, foot depth, case folds and grille materials are approximate.",
        "No internal electronic routing or hidden fasteners.",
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
    control(k, "switch", name, x, y, 3, "slide_%dpos" % n, w=w, d=ht, positions=n, shape="slide")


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
    w, d = (9.07, 20.82) if hor else (20.82, 9.07)
    sl = dict(w=3, x0=88.5, x1=141.5, y=y) if hor else dict(w=3, x=x, y0=195.5, y1=248.5)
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
        travel_mm=45,
        travel_conf=m(45, "drw", top),
        scale=dict(ticks=11),
    )


def meter(k, x):
    control(
        "mixer." + k,
        "led_meter",
        k.replace("_", " ").title(),
        x,
        91.65,
        0.28,
        "led_11",
        w=1.64,
        d=70,
        leds=dict(
            count=11,
            w=1.3,
            d=4.3,
            pitch=6.5,
            columns=[x],
            colors=["#fa3458"] + ["#ffdc41"] * 4 + ["#aeec49"] * 6,
        ),
    )


for rect in [
    [58, 7, 58.8, 284],
    [171.2, 7, 172, 284],
    [98, 18, 98.55, 43.5],
    [131.45, 18, 132, 43.5],
    [98, 169, 98.55, 258],
    [131.45, 169, 132, 258],
]:
    block(rect)
for rect in [[97.8, 45, 132.2, 131.2], [177.5, 65.9, 222.5, 131.1]]:
    block(rect, "#0a0b0f")
for x, y, s in [
    (30, 9.5, "AUX"),
    (30, 67, "MIC"),
    (30, 199, "HEADPHONES"),
    (115, 14, "MASTER"),
    (200, 9.5, "SEND / RETURN"),
    (200, 63.4, "BEAT FX"),
]:
    text(s, x, y, 29, 3.3)
text("SOUND COLOR FX", 115, 150, 32, 3.5)
for n, x in [(1, 80), (2, 150)]:
    k = "mixer.ch" + str(n) + "_"
    slide(k + "source", "Channel %d input" % n, x, 12.1, 17, 3)
    text("USB    LINE    PHONO", x, 4, 24, 2.7)
    knob(k + "level", "Trim %d" % n, x, 31.1, "TRIM", "grey_cap_ring", 17.9)
    for f, y, word in [("high", 58.6, "HI"), ("mid", 87.1, "MID"), ("low", 115.6, "LOW")]:
        knob(k + f, "Channel %d " % n + f, x, y, word, "white_cap_ring")
    for y, word in [
        (42.1, "−∞             +9"),
        (69.1, "−26/∞          +6"),
        (97.6, "−26/∞          +6"),
        (126.1, "−26/∞          +6"),
        (162, "LOW            HI"),
    ]:
        text(word, x, y, 24, 2.8)
    knob(k + "fx", "Channel %d color" % n, x, 149.45, "COLOR", "silver", 17.7, h=16.7)
    marks.append(
        dict(
            kind="printed_arc",
            centre=[x, 149.45],
            r=12.05,
            from_deg=122,
            to_deg=418,
            line_mm=0.74,
            color="#dddde0",
        )
    )
    key(
        "mixer.cue_ch" + str(n), "Channel %d cue" % n, x, 174, 20.6, 9.6, tag="CUE", light="#ff992f"
    )
    text(str(n), x, 188, 11, 9.5)
    fader("mixer.fader_ch" + str(n), x, 222)
    for i in range(11):
        text(str(10 - i), x + (-18 if n == 1 else 18), 199.5 + i * 4.5, 5, 3)
    text("EQ/ISO", x + (-14 if n == 1 else 14), 87, 6, 2.8)
knob("mixer.main_level", "Master level", 115, 31.1, "LEVEL")
meter("ch1_meter", 103)
meter("ch2_meter", 127)
meter("main_meter_l", 114.1)
meter("main_meter_r", 115.9)
for x, title in [(103, "CH1"), (115, "MASTER"), (127, "CH2")]:
    text(title, x, 48.7, 10, 2.65)
text("CLIP", 115, 52.7, 9, 2.4)
for x in (109, 121):
    for i, s in enumerate(["12", "9", "6", "3", "0", "−3", "−6", "−9", "−12", "−15", "−24", "dB"]):
        text(s, x, 59.15 + i * 6.5, 5, 2.6)
key("mixer.master_cue", "Master cue", 115, 174, 20.6, 9.6, tag="CUE", light="#ff992f")
text("MASTER", 115, 188, 24, 4.2)
text("−∞            0", 115, 42.1, 20, 2.8)
for k, y, s, n, tag in [
    ("eq_curve", 209, "EQ CURVE", 2, "ISOLATOR     EQ"),
    ("xf_curve", 229, "CROSS F. CURVE", 3, "THRU     X     V"),
    ("xf_reverse", 249, "CROSS F. REVERSE", 2, "OFF        ON"),
]:
    slide("mixer." + k, s, 115, y, 14.63, n, 10)
    text(s, 115, y - 12, 28, 3)
    text(tag, 115, y - 8.5, 28, 2.9)
fader("mixer.crossfader", 115, 285.4, True)
text("< A", 75, 285, 9, 5)
text("B >", 155, 285, 9, 5)
slide("aux.source", "Auxiliary input", 30, 27.5, 17, 3)
text("USB     LINE    RETURN", 30, 19, 26, 2.8)
knob("aux.trim", "Auxiliary level", 30, 49, "LEVEL", "grey_cap_ring", 17.9)
knob("mic.level", "Microphone level", 30, 87.1, "LEVEL", "grey_cap_ring", 17.9)
knob("mic.tone", "Microphone tone", 30, 115.6, "TONE")
for k, x, y, s in [
    ("chfx_sel_6", 21.5, 141.1, "DUB\nECHO"),
    ("sweep", 38.5, 141.1, "SWEEP"),
    ("chfx_sel_3", 21.5, 157.7, "NOISE"),
    ("chfx_sel_1", 38.5, 157.7, "FILTER"),
]:
    key("mixer." + k, s.replace("\n", " "), x, y, 12.3, 9.3, "framed", s, "#e4e4ff")
knob("scfx.parameter", "Color FX parameter", 30, 182, "PARAMETER")
slide("mixer.split_cue", "Mono split / stereo", 30, 209.32, 14, 2)
text("MONO SPLIT       STEREO", 30, 203, 41, 2.7)
knob("mixer.cue_mix", "Headphone mix", 30, 230.3, "MIXING")
knob("mixer.cue_level", "Headphone level", 30, 258.8, "LEVEL")
for y, s in [
    (60, "−∞              0"),
    (98, "−∞              0"),
    (126.5, "LOW              HI"),
    (192.5, "MIN              MAX"),
    (240.7, "CUE          MASTER"),
    (269, "−∞             0"),
]:
    text(s, 30, y, 31, 2.8)
text("PHONES", 16, 301.7, 23, 3)
slide("send.type", "Return type", 186, 27.5, 14, 2)
text("RETURN TYPE", 186, 16.5, 21, 2.8)
text("AUX      INSERT", 186, 19.7, 21, 2.8)
control(
    "send.usb",
    "socket",
    "Mobile USB with dust cover",
    214,
    24.35,
    1.2,
    "usb_a_covered",
    w=21.5,
    d=16.7,
)
text("USB   5V   1A", 214, 14, 22, 2.6)
knob("send.level", "Send level", 186, 49, "LEVEL")
dialkey("send.on", "Send / return on", 214, 49, 13.8, 19)
text("ON/OFF", 214, 36, 17, 3.3)
control(
    "fx.screen",
    "display",
    "Beat FX readout",
    200,
    77.1,
    0.55,
    "lcd",
    w=40,
    d=17,
    technology="mono LCD",
)
key("mixer.beat_left", "Shorter beat", 187.5, 96.9, 13, 7.1, "dark", "◀")
key("mixer.beat_right", "Longer beat", 212.5, 96.9, 13, 7.1, "dark", "▶")
text("BEAT", 200, 96.9, 9, 3.1)
control(
    "fx.tap",
    "button",
    "Tap tempo",
    200,
    121,
    2.1,
    "round_dark",
    dia=12,
    shape="round",
    cap_text="TAP",
    bezel_ring_dia=16,
)
text("AUTO", 200, 110, 12, 2.8)
text("WAKE UP", 214, 118.7, 10, 2.4)
control("fx.wake", "indicator", "Wake indicator", 214, 122.5, 0.25, "red", dia=1.6, light="#fe1644")
for k, name, y in [("fx_rotary", "Effect select", 155.42), ("fx_route", "Effect routing", 184.14)]:
    knob("mixer." + k, name, 200.09, y, "", "selector_pointer", 16.42, "rotary_switch", 16)
for x, y, s in [
    (184.8, 159, "DELAY"),
    (184.8, 153, "ECHO"),
    (186, 147.5, "SPIRAL"),
    (194, 142, "REVERB"),
    (205, 142, "TRANS"),
    (214, 147.5, "FLANGER"),
    (215, 153, "PITCH"),
    (215, 159, "ROLL"),
    (185, 185, "A"),
    (185, 190, "B"),
    (187, 176.6, "MIC"),
    (194, 172, "AUX"),
    (204, 172, "1"),
    (211, 176.6, "2"),
    (216, 182, "MASTER"),
]:
    text(s, x, y, 12, 2.8)
knob("mixer.fx_beat", "Time", 200, 214.1, "TIME", "encoder_small", 16, "encoder", 13)
knob("mixer.fx_depth", "Level / depth", 200, 248.4, "LEVEL / DEPTH")
text("MIN             MAX", 200, 259, 27, 3)
text("MIN            MAX", 186, 59, 22, 2.8)
dialkey("mixer.fx_on", "Beat FX on", 200, 280.8, 16.8, 22.06)
text("ON/OFF", 200, 268, 22, 3.4)


# Rear datum is outer plate path 10, case path 8. Bottom of foot path 6 at y 86.33.
def rear(k, label, x, y, dia, style, depth=1, typ="socket", hgt=None):
    x = round(115 + (x - 115) * 230 / 233.04, 2)
    A["rear_panel"]["controls"].append(
        dict(
            id="rear." + k,
            name=label,
            label=label,
            surface="rear",
            section="rear",
            type=typ,
            x=round(230 - x, 2),
            x_rear_view=x,
            z=round((86.33 - y) * 230 / 233.04, 2),
            style=style,
            src=back,
            conf=conf(),
            protrude=depth,
            **(dict(dia=dia) if not hgt else dict(w=dia, hgt=hgt)),
        )
    )


for k, x, n in [
    ("master2", 40.23, "MASTER 2"),
    ("ch2_phono", 115.56, "PHONO"),
    ("ch2_line", 129.74, "LINE"),
    ("ch1_phono", 145.85, "PHONO"),
    ("ch1_line", 160.04, "LINE"),
    ("aux", 176.05, "AUX"),
]:
    for side, y, style in [("l", 45.49, "rca_white"), ("r", 59.68, "rca_red")]:
        rear(k + "_" + side, n + " " + side.upper(), x, y, 11.5, style, 4.8)
for x, s in [(66.54, "r"), (92.93, "l")]:
    rear("master1_" + s, "MASTER 1 " + s.upper(), x, 53.71, 22, "xlr_male")
rear("mic", "MIC", 197.38, 59.68, 17, "jack_6_35")
rear("usb", "USB", 217.18, 60.5, 11.8, "usb_b", 5.4, hgt=10.2)
rear("lock", "LOCK", 215.31, 27.36, 3.1, "kensington", 0.5, hgt=7.1)
rear("ground", "SIGNAL GND", 137.8, 20.57, 12, "ground", 13.6, "terminal")
rear("power", "POWER", 11.45, 60.69, 10, "round_dark", 1.1, "button")
rear("dc", "12V", 24.52, 59.68, 8.1, "dc_barrel")
rear("hook", "Cable hook", 50.99, 18.03, 14.8, "hook", 10.9, "cord_hook", 23.5)
for x, n, sz, dia in [(28.4, "6_35", "6.35", 13.5), (51, "3_5", "3.5", 10.2)]:
    A["front_panel"]["controls"].append(
        dict(
            id="front.phones_" + n,
            name="Phones " + sz + " mm",
            label="PHONES",
            surface="front",
            section="front",
            type="socket",
            x=x,
            z=53,
            style="jack_" + n,
            src=front,
            conf=conf("photo"),
            dia=dia,
            protrude=0.95 if n == "6_35" else 0.3,
        )
    )
# Installed wall ink. Rear coordinates in viewer space, z positive up from desk.
A["top_panel"].update(
    screws=[
        [7.7, 8.6],
        [222, 8.6],
        [7.7, 120],
        [65, 188.6],
        [165, 188.6],
        [65, 262.3],
        [165, 262.3],
        [7.7, 291],
        [222, 291],
    ],
    stipple=[
        [4, 133, 56, 195.2],
        [61, 133, 169, 165.5],
        [12, 7.4, 56, 11.6],
        [174, 7.4, 218, 11.6],
        [4, 64.9, 56, 69.1],
        [4, 196.9, 56, 201.1],
        [98, 11.9, 132, 16.1],
        [174, 61.3, 226, 65.5],
    ],
)
for x, sign in [(64, 1), (166, -1)]:
    block([x - 0.15, 58.6, x + 0.15, 84])
    block([x - 0.15, 90, x + 0.15, 115.6])
    for y in [58.6, 115.6]:
        block([min(x, x + sign * 3), y - 0.15, max(x, x + sign * 3), y + 0.15])
for i in range(11):
    for x in (80, 150):
        y = 199.5 + 4.5 * i
        for x0, x1 in [(x - 14, x - 3), (x + 3, x + 14)]:
            block([x0, y - 0.16, x1, y + 0.16])
    x = 92.5 + 4.5 * i
    for y0, y1 in [(273.4, 282.4), (288.4, 297.4)]:
        block([x - 0.16, y0, x + 0.16, y1])
A["front_panel"]["wall_ink"] = dict(text=[[40, 59, "PHONES", 2.85, 15]])
ink = A["rear_panel"]["wall_ink"] = dict(frames=[], bars=[], text=[])
for x0, x1, title in [
    (33.5, 53.4, "MASTER 2"),
    (53.4, 108, "MASTER 1"),
    (108, 138, "CH2"),
    (138, 168, "CH1"),
    (168, 186.5, "AUX"),
    (186.5, 207, "MIC"),
    (210, 223, "USB"),
]:
    z0, z1 = (14, 46) if title == "USB" else (14, 55.7)
    ink["frames"].append([x0, z0, x1, z1])
    ink["bars"].append([x0, z1 - 4.9, x1, z1])
    ink["text"].append([round((x0 + x1) / 2, 2), z1 - 2.45, title, 3.4, x1 - x0 - 1])
ink["text"] += [
    [13, 35, "POWER", 2.9, 11],
    [25.7, 35, "DC IN", 2.9, 10],
    [25.7, 17, "12V", 2.7, 9],
    [151.5, 64.5, "SIGNAL", 2.7, 13],
    [151.5, 61.5, "GND", 2.7, 12],
    [215, 67, "LOCK", 2.6, 9],
    [76, 46.1, "R", 2.6, 7],
    [88, 46.1, "L", 2.6, 7],
    [196.5, 37, "BALANCED", 2.7, 16],
    [177, 47.9, "LINE", 2.5, 13],
]
for x in [115.55, 145.45]:
    ink["text"] += [[x, 47.9, "PHONO", 2.5, 12], [x + 14, 47.9, "LINE", 2.5, 12]]
for x in (49, 122.7, 152.6, 184):
    ink["text"] += [[x, 42, "L", 2.15, 2], [x, 21, "R", 2.15, 2]]
A["front_panel"]["screws"] = [
    [10, 75.1],
    [57.4, 75.1],
    [173.6, 75.1],
    [220, 75.1],
    [10, 10],
    [220, 10],
]
A["rear_panel"]["screws"] = [
    [8, 63.4],
    [25.3, 63.4],
    [12.1, 54.2],
    [16, 43.2],
    [103, 60],
    [186.8, 63.5],
    [219, 71.1],
    [48.8, 31.4],
    [122.6, 31.4],
    [152.7, 31.4],
    [89.6, 8.4],
    [174.2, 8.4],
]
for face in ["left_panel", "right_panel"]:
    A[face] = dict(
        controls=[],
        screws=[[19, 69], [19, 14], [152.5, 69], [152.5, 14], [286, 69], [286, 14]],
        src=front,
        conf=conf("est"),
    )
(base / "dossier.json").write_text(json.dumps(A, indent=1, ensure_ascii=False) + "\n")
for script, out in [
    ("build_components.py", "components.json"),
    ("tools/layout_csv.py", "layout-top.csv"),
]:
    subprocess.run(
        [sys.executable, "-I", str(base.parent / script), "dossier.json", out], cwd=base, check=True
    )
print(len(deck), "top", len(A["rear_panel"]["controls"]), "rear")
