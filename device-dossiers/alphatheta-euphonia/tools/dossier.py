"""Euphonia survey in mm. DRI1891A page indices are 1-based."""

from pathlib import Path
import json, subprocess, sys, math

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/euphonia_DRI1891A_manual_EN.pdf"
spec = "raw/manuals/euphonia_DRH1777A_addendum_precautions.pdf#page=1"
top = main + "#page=7"
back = main + "#page=8"
front = "raw/photos-official/alphatheta_euphonia_CGI_Front_full.webp"
photo = "raw/photos-official/alphatheta_euphonia_CGI_Top_full.webp"


def m(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf(c="drw"):
    return dict(
        pos=c,
        size=c,
        h="est",
        tol_mm=dict(
            pos=0.3 if c == "drw" else 1.25, size=0.4 if c == "drw" else 1.25, h=2.0
        ),
    )


marks = []
deck = []
A = dict(
    schema_version="1.1",
    id="alphatheta-euphonia",
    generated="2026-12-20",
    identity=dict(
        brand="AlphaTheta",
        model="euphonia",
        maker="AlphaTheta Corporation",
        category="mixer",
        decks=4,
        mixer_channels=4,
        year_released=m(2024, "pub", "raw/pages/info_meet_alphatheta.txt"),
        naming="In the style of a four-channel rotary mixer. Omit trademarks.",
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
            width_mm=m(429.2), depth_mm=m(331), height_mm=m(119.9), weight_kg=m(9.5)
        ),
        measured=dict(
            top_face_above_desk_mm=m(87.5, "drw", back),
            top_face_width_mm=m(429.2),
            top_face_depth_mm=m(320.5, "drw", top),
            top_tilt_deg=m(0, "est", back),
        ),
        silhouette_top=dict(
            shape="rounded_rect", corner_radius_mm=m(2.8, "photo", photo)
        ),
        feet=dict(
            height_mm=m(2.8, "drw", back),
            diameter_mm=m(20, "drw", back),
            centres_mm=[dict(x=x, y=y) for x in (39, 390.2) for y in (32, 288.5)],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#202023", top_color="#1a1a1d"),
    ),
    materials=dict(
        plate=m("dark satin metal", "photo", photo),
        knobs=m("scalloped resin with turned copper caps", "photo", photo),
    ),
    specs=dict(
        audio=m("96 kHz", src="raw/pages/alphatheta_maker_product_page_en.txt"),
        features=m(
            "Channel rotary faders, 3-band master isolator, send effects and mix meter",
            src=main,
        ),
    ),
    top_panel=dict(size_mm=[429.2, 320.5], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    internals=dict(),
    io=m(
        "4 LINE, 4 PHONO, 4 digital inputs, combo microphone, master XLR, record RCA, 2 booth TRS and 8 insert and send jacks, USB C, headphones, IEC",
        src=main,
    ),
    models_3d=dict(imported=None),
    reference_files=[main, spec, photo, front],
    reference_links=[
        "https://alphatheta.com/en/information/meet-the-euphonia-professional-rotary-mixer/"
    ],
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
            base_z=12.47 if y < 118 else 0,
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


def dial(k, title, x, y, dia=14.37, h=17.6, style="ribbed", typ="knob", **opts):
    control(
        k,
        typ,
        title,
        x,
        y,
        h,
        style,
        dia=dia,
        skirt_dia=dia,
        shape="round",
        scale=dict(ticks=0),
        **opts,
    )


def key(k, title, x, y, dia=9.41, label=None, style="dark_key", light=None):
    control(
        k,
        "button",
        title,
        x,
        y,
        1.8,
        style,
        shape="round",
        dia=dia,
        cap_text=label,
        light=light,
    )


def seg(x, y, x2, y2, width=0.48):
    block([x - width / 2, y - width / 2, x2 + width / 2, y2 + width / 2])


def arc(x, y, r, a=125, b=415, t=0.63):
    marks.append(
        dict(
            kind="printed_arc",
            centre=[x, y],
            r=r,
            from_deg=a,
            to_deg=b,
            line_mm=t,
            color="#e5e3e0",
        )
    )


def lines(s, x, y, w=20, h=3):
    for j, item in enumerate(s.split("|")):
        text(item, x, y + j * (h + 0.2), w, h)


def led(k, x, y):
    control(
        k, "indicator", k + " indicator", x, y, 0.39, "amber", dia=2.5, light="#ff9f10"
    )


for x in (63.6, 139.25, 289.9, 365.25):
    seg(x, 150, x, 296)
# Raised isolator and master bridge.
for j, (word, x) in enumerate([("LOW", 47.37), ("MID", 122.47), ("HI", 197.58)]):
    p = "iso." + word.lower()
    led(p + "_led", x, 18.6)
    key(p + "_send", word + " send", x, 42.57, 23.43, "SEND", "send_dark")
    deck[-1]["bezel_ring_dia"] = 26.84
    text(word, x, 64.4, 21, 5.8)
    dial(p, word + " isolator", x, 95.65, 33.85, 19.93, "bronze")
    text("−∞", x - 14.2, 112.65, 7, 3.6)
    for u in (-1, 1):
        seg(x + u * 9.8, 110.9, x + u * 9.8, 112.6)
    seg(x, 76, x, 78.1)
dial(
    "send.selector", "Send effect", 251.75, 27.55, 18.1, 17.55, "blade", "rotary_switch"
)
deck[-1]["conf"]["tol_mm"]["pos"] = 0.4
for s, x, y in [
    ("HPF", 235.8, 30.23),
    ("DELAY", 235.7, 25.1),
    ("TAPE ECHO", 236.1, 19.84),
    ("ECHO VERB", 242.7, 15.41),
    ("REVERB", 258.8, 15.41),
    ("SHIMMER", 266.3, 20.04),
    ("EXT", 267.1, 25.12),
]:
    text(s, x, y, 14.3, 2.85)
key("send.tap", "Tap tempo", 284.2, 27.55, 11.02, "TAP", "round_dark")
deck[-1]["bezel_ring_dia"] = 13.42
text("BPM", 284.2, 16.4, 10, 3.5)
text("— AUTO", 284.2, 37.6, 14, 2.7)
for k, title, x in [
    ("fx_beat", "Beat division", 316.74),
    ("fx_parameter", "Parameter", 354.3),
    ("fx_depth", "Return level", 391.85),
]:
    dial("mixer." + k, title, x, 27.55, 14.37, 17.55, "machined")
    if k != "fx_beat":
        text(title.upper(), x, 40.9, 24, 3.6)
for deg, s in [(-132, "1/16"), (-72, "1/8"), (0, "1/4"), (72, "1/2"), (132, "1/1")]:
    a = math.radians(deg)
    text(s, 316.74 + math.sin(a) * 12.35, 27.55 - math.cos(a) * 11.65, 7.8, 3.2)
arc(316.74, 27.55, 8.8, 126, 414, 0.42)
text("SEND FX", 240.5, 42.55, 24, 4.36)
seg(231.4, 46.4, 405.8, 46.4, 0.45)
control(
    "iso.boost",
    "switch",
    "Boost level",
    237.56,
    97.67,
    3.2,
    "boost",
    w=12.32,
    d=19.83,
    positions=3,
)
lines("BOOST|LEVEL", 237.6, 82, 14, 2.8)
for y, s in [(93.7, "+12"), (97.7, "+6"), (101.7, "0")]:
    text(s, 227, y, 6, 2.8)
control(
    "mixer.fx_meter",
    "display",
    "Mix level meter",
    300.72,
    83.63,
    0.56,
    "meter_lcd",
    w=103.14,
    d=59.68,
    screen=dict(w=99, d=56.6),
    technology="colour LCD",
)
for n, x in [("View", 364.81), ("Brightness", 381.83), ("Master insert", 398.86)]:
    key(
        "screen." + n.lower().replace(" ", "_"),
        n,
        x,
        62.6,
        7.01,
        style="red_key" if x == 398.86 else "dark_key",
    )
    deck[-1]["bezel_ring_dia"] = 9.41
    if n == "Master insert":
        lines("MASTER|INSERT", x, 51.9, 14, 2.75)
    else:
        text(n.upper(), x, 54.9, 16.6, 2.74)
text("— UTILITY", 364.81, 70.4, 15, 2.8)
text("WAKE UP", 398.86, 70.4, 14, 2.65)
dial("mixer.main_level", "Master level", 381.83, 97.64, 29.84, 19.93, "bronze")
text("MASTER LEVEL", 381.83, 77, 38, 4.55)
text("−∞", 369.2, 113.7, 7, 3)
text("+5dB", 394.1, 113.7, 9, 3)
# Input strips on 75.3 mm spacing.
for i, xx in enumerate([101.64, 176.95, 252.25, 327.56], 1):
    k = "mixer.ch%d_" % i
    x = round(xx - 18.82, 2)
    xe = round(xx + 18.83, 2)
    dial(
        k + "source",
        "Channel %d source" % i,
        xx,
        150.73,
        15.12,
        16.57,
        "blade",
        "rotary_switch",
    )
    for s, dx, y in [
        ("PC", -10.5, 144),
        ("DIGITAL", -4.4, 140.4),
        ("LINE", 5.4, 140.4),
        ("PHONO", 12.7, 144),
    ]:
        text(s, xx + dx, y, 10, 2.7)
    dial(k + "level", "Channel %d trim" % i, x, 176.76)
    dial("send.ch%d" % i, "Channel %d send" % i, x, 207.27, 14.56, 17.5, "send_dial")
    arc(x, 207.27, 8.81, 120, 420, 1.14)
    text("TRIM", x, 163.5, 15, 3.7)
    text("−∞          +9", x, 186.8, 20, 2.95)
    text("SEND", x, 193.9, 16, 3.7)
    text("CUE", x, 228, 14, 3.6)
    key(
        "mixer.cue_ch%d" % i,
        "Channel %d cue" % i,
        x,
        237.85,
        13.42,
        style="cue_lens",
        light="#ffa827",
    )
    for term, tag, y in [
        ("high", "HI", 176.76),
        ("mid", "MID", 207.27),
        ("low", "LOW", 237.82),
    ]:
        dial(k + term, "Channel %d " % i + tag, xe, y, 14.37, 17.65, "machined")
        text(tag, xe, y - 13.3, 14, 3.7)
        text("−26          +6", xe, y + 10.1, 20, 2.92)
    control(
        k + "meter",
        "led_meter",
        "Channel %d peak" % i,
        xx,
        207.27,
        0.31,
        "pearl_meter",
        w=4.35,
        d=76.5,
        leds=dict(count=15, dia=1.8, pitch=5.006, columns=[xx]),
    )
    for j in range(15):
        text(
            str(12 - 3 * j).replace("-", "−"), xx + 4.9, 172.23 + j * 5.006, 4.75, 2.44
        )
    text("dB", xx + 5, 247.96, 5, 2.5)
    text(str(i), xx, 259.85, 9, 9.2)
    dial(
        "mixer.fader_ch%d" % i,
        "Channel %d rotary fader" % i,
        xx,
        290.88,
        29.84,
        19.95,
        "bronze",
    )
    for j in range(11):
        a = math.radians((j - 5) * 30)
        text(str(j), xx + math.sin(a) * 18.55, 290.88 - math.cos(a) * 18.55, 5, 3.5)
# Microphone, booth and headphone controls.
led("mic.on", 40.36, 138.71)
control(
    "mic.mode",
    "switch",
    "Microphone mode",
    40.36,
    150.72,
    2.52,
    "mode",
    w=14.82,
    d=8.01,
    positions=3,
)
text("OFF", 32.75, 144, 7, 2.85)
text("ON", 40.36, 144, 6, 2.85)
lines("TALK|OVER", 48.6, 140.9, 8, 2.73)
for k, y, tag, s in [
    ("level", 176.76, "MIC LEVEL", "−∞           0"),
    ("high", 207.27, "HI", "−12          +12"),
    ("low", 237.82, "LOW", "−12          +12"),
]:
    dial("mic." + k, tag, 40.36, y)
    text(tag, 40.36, y - 13.35, 23, 3.72)
    text(s, 40.36, y + 10.4, 23, 3.15)
for k, x in [("low", 378.84), ("hi", 398.86)]:
    dial("booth." + k, "Booth " + k, x, 150.73, 12.58, 9.35)
    text(k.upper(), x + (-6 if k == "low" else 2.9), 140.4, 9, 3)
    text("−12          +6", x, 159.72, 18, 2.72)
text("BOOTH EQ", 388.8, 140.4, 16, 3)
for k, y, tag, s in [
    ("booth_level", 176.76, "BOOTH LEVEL", "−∞          0"),
    ("cue_mix", 224.83, "MIX", "CUE        MASTER"),
    ("cue_level", 255.4, "LEVEL", "−∞          0"),
]:
    dial("mixer." + k, tag, 388.84, y)
    text(tag, 388.84, y - 12.7, 26, 3.47)
    text(s, 388.84, y + 10.1, 24, 2.87)
text("HEADPHONES", 388.84, 193.8, 26, 3.62)
control(
    "mixer.split_cue",
    "switch",
    "Split cue",
    388.84,
    200.8,
    2.52,
    "mode",
    w=12.82,
    d=8.01,
    positions=2,
)
lines("MONO|SPLIT", 377.25, 199.15, 8.5, 2.75)
text("STEREO", 401.3, 200.8, 10.7, 2.75)
for k, x, dia in [("3_5", 379.83, 9.81), ("6_35", 397.86, 10.81)]:
    control(
        "phones." + k,
        "socket",
        "Phones " + k.replace("_", ".") + " mm",
        x,
        290.92,
        1.19,
        "jack_" + k,
        dia=dia,
    )
A["top_panel"]["screws"] = [
    [23, 141.4],
    [68.3, 141.4],
    [151, 141.4],
    [277.8, 141.4],
    [360.3, 141.4],
    [405.9, 141.4],
    [23, 223.5],
    [214.6, 223.5],
    [405.9, 223.5],
    [23, 306.6],
    [139.3, 306.6],
    [289.9, 306.6],
    [405.9, 306.6],
]
A["top_panel"]["bridge_screws"] = [
    [23.1, 16.55],
    [159.7, 16.55],
    [226.5, 16.55],
    [339.5, 16.55],
    [405.9, 16.55],
    [85.1, 110.7],
    [160, 110.7],
    [405.9, 110.7],
]
A["front_panel"]["wall_ink"] = dict(text=[])


def rear(k, label, x, z, w, style, depth=1, typ="socket", hgt=None):
    A["rear_panel"]["controls"].append(
        dict(
            id="rear." + k,
            name=label,
            label=label,
            surface="rear",
            section="rear",
            type=typ,
            x=round(429.2 - x, 2),
            x_rear_view=x,
            z=z,
            style=style,
            src=back,
            conf=conf(),
            protrude=depth,
            **(dict(dia=w) if not hgt else dict(w=w, hgt=hgt)),
        )
    )


rear("power", "Power", 43.76, 47.3, 24.03, "rocker", 4, "switch", 22.03)
rear("ac", "AC IN", 43.76, 19.36, 30.04, "iec_c14_blue", 3, hgt=22.03)
rear("mic", "MIC", 344.28, 60.92, 24.56, "combo", 3.7)
rear("usb", "USB", 383.84, 14.53, 11.12, "usb_c", 0.8, hgt=5.11)
rear("lock", "Lock", 404.1, 46.8, 3.14, "kensington", 0.5, hgt=7.1)
for i, x in enumerate([129.98, 388.85], 1):
    rear("ground" + str(i), "SIGNAL GND", x, 74.44, 12.02, "ground", 10.5, "terminal")
for i, xx in enumerate([179.94, 219.1, 258.16, 297.21]):
    for k, x in [("phono", xx), ("line", round(xx + 14.02, 2))]:
        for side, z, color in [("l", 66.36, "white"), ("r", 52.36, "red")]:
            rear(
                "ch%d_%s_%s" % (4 - i, k, side),
                f"CH{4 - i} {k} {side}".upper(),
                x,
                z,
                11.31,
                "rca_gold_" + color,
                6.7,
            )
for i, x in enumerate([312.73, 326.76, 342.78, 356.8]):
    rear(
        "digital_ch" + str(4 - i),
        "Digital in CH" + str(4 - i),
        x,
        19.46,
        11.31,
        "rca_gold_orange",
        6.7,
    )
for side, z, color in [("l", 33.47, "white"), ("r", 19.47, "red")]:
    rear(
        "rec_" + side,
        "REC OUT " + side.upper(),
        179.94,
        z,
        11.31,
        "rca_gold_" + color,
        6.7,
    )
for side, xx, bx in [("r", 210.6, 267.18), ("l", 236.63, 286.2)]:
    rear("master_" + side, "MASTER " + side.upper(), xx, 25.47, 22, "xlr_male")
    rear("booth_" + side, "BOOTH " + side.upper(), bx, 19.46, 17.02, "jack_6_35_hex", 5)
for n, xx in [("insert", 101.47), ("external", 139.52)]:
    for r, z in [("return", 52.41), ("send", 19.46)]:
        for side, x in [("r", xx), ("l", round(xx + 19.03, 2))]:
            rear(
                n + "_" + r + "_" + side,
                f"{n} {r} {side}".upper(),
                x,
                z,
                17.02,
                "jack_6_35_hex",
                5,
            )
A["rear_panel"]["screws"] = (
    [[x, 86] for x in (24.1, 116, 220, 343.8, 405.3)]
    + [[x, 59.3] for x in (186.95, 226.1, 265.17, 304.21)]
    + [[x, 26.45] for x in (319.8, 335, 349.82, 363.83)]
    + [[186.95, 26.4], [383.8, 21.3], [79, 8.9], [300.9, 8.9], [405, 21.25]]
)
ink = A["rear_panel"]["wall_ink"] = dict(frames=[], bars=[], text=[])


def wt(x, z, title, h=3.1, w=20):
    ink["text"].append([x, z, title, h, w])


for x in [129.98, 388.85]:
    wt(x, 82.69, "SIGNAL GND", 2.35, 19)
for x, b in [(110.98, "MASTER"), (149.03, "SEND FX")]:
    wt(x, 78.3, b, 4.2)
    wt(x, 74, "INSERT" if x < 120 else "EXTERNAL", 3.7)
    wt(x, 67.5, "RETURN")
    wt(x, 34.3, "SEND")
    for z in [63.3, 30.3]:
        wt(x - 9.52, z, "R", 2.8, 4)
        wt(x + 9.52, z, "L (MONO)", 2.8, 16)
    for z in [40.3, 7.4]:
        wt(x, z, "UNBALANCED", 2.9, 26)
for x, z, t in [
    (25, 32.5, "AC IN"),
    (182.5, 41.95, "REC OUT"),
    (223.6, 41.95, "MASTER"),
    (276.7, 36.85, "BOOTH"),
    (335, 36.85, "DIGITAL IN"),
    (383.84, 36.85, "USB"),
    (344.28, 80.9, "MIC"),
]:
    wt(x, z, t, 4.15, 31)
for x, z in [(25, 46.7), (384, 30)]:
    wt(x, z, "I / O" if x == 25 else "PC", 3.45)
for x, z in [(344, 75.7), (278, 7.7)]:
    wt(x, z, "BALANCED", 2.83, 23)
wt(210.6, 37.7, "R")
wt(236.6, 37.7, "L")
wt(267, 30.3, "R")
wt(286, 30.3, "L (MONO)")
wt(404, 59.9, "LOCK", 2.8, 9)
wt(223, 7.65, "1 GND     2 HOT     3 COLD", 2.6, 39)
for i, x in enumerate([179.94, 219.1, 258.16, 297.21]):
    wt(x + 7, 80.85, "CH" + str(4 - i), 4.7)
    wt(x, 75.6, "PHONO", 2.74, 12)
    wt(x + 14, 75.6, "LINE", 2.74, 12)
    wt(x + 7, 70.7, "L", 2.45)
    wt(x + 7, 47, "R", 2.45)
    wt([312.73, 326.76, 342.78, 356.8][i], 30.5, "CH" + str(4 - i), 3.83, 11.7)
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
