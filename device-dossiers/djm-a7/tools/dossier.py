"""A7 survey. Dimensions in mm from the DRI2067A vector plates."""

from pathlib import Path
import json, subprocess, sys

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/DJM-A7_DRI2067A_manual_EN.pdf"
spec = "raw/manuals/DJM-A7_DRH1890B_precautions_EN_FR_DE_IT_NL_ES_PT_RU_PL.pdf#page=1"
top = main + "#page=10"
back = main + "#page=12"
front = "raw/photos-official/alphatheta_specifications_djm-a7-03.webp"
photo = "raw/photos-official/pioneerdjstore_djm_a7_1.png"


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
    id="djm-a7",
    generated="2026-12-20",
    identity=dict(
        brand="AlphaTheta",
        model="DJM-A7",
        maker="AlphaTheta Corporation",
        category="mixer",
        decks=4,
        mixer_channels=4,
        year_released=m(2026, "pub", "raw/pages/alphatheta_info_page.txt"),
        naming="In the style of a four-channel club mixer. Omit trademarks.",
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
            width_mm=m(331), depth_mm=m(387.8), height_mm=m(107.9), weight_kg=m(6.7)
        ),
        measured=dict(
            top_face_above_desk_mm=m(87.5, "drw", back),
            top_face_width_mm=m(331),
            top_face_depth_mm=m(373.9, "drw", top),
            top_tilt_deg=m(0, "est", back),
        ),
        silhouette_top=dict(
            shape="rounded_rect", corner_radius_mm=m(2.8, "photo", photo)
        ),
        feet=dict(
            height_mm=m(2.13, "drw", back),
            diameter_mm=m(20, "drw", back),
            centres_mm=[dict(x=x, y=y) for x in (37, 294) for y in (32, 341)],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#202023", plate_color="#242427"),
    ),
    materials=dict(
        plate=m("dark satin metal", "photo", photo),
        knobs=m("fluted polymer with grey trim and silver filter caps", "photo", photo),
    ),
    specs=dict(
        audio=m("48 kHz", src="raw/pages/alphatheta_htmlmanual_en_Specifications.txt"),
        features=m(
            "Three-band EQ, isolator, 6 Beat FX, 4 Sound Color FX and contactless crossfader",
            src=main,
        ),
    ),
    top_panel=dict(size_mm=[331, 373.9], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    internals=dict(),
    io=m(
        "4 LINE, 4 PHONO, 1 combo microphone, master XLR, record RCA, booth TRS, 3 USB C, Ethernet, headphones, IEC",
        src=main,
    ),
    models_3d=dict(imported=None),
    reference_files=[main, spec, photo, front],
    reference_links=[
        "https://alphatheta.com/en/information/djm-a7-4-channel-mixer-introduction/"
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
    if style == "a7_eq" or k == "mixer.fx_depth":
        h = 20.4
    control(
        k,
        t,
        name,
        x,
        y,
        h,
        style,
        dia=diam,
        skirt_dia=diam,
        scale=dict(
            dots=0 if t == "rotary_switch" or style == "silver" else 11,
            gap_mm=1.13,
            dot_mm=0.76,
        ),
        shape="round",
        **kw,
    )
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
    w, d = (11.8, 20.8) if hor else (20.8, 9)
    sl = dict(w=3, x0=110.6, x1=165.8, y=y) if hor else dict(w=3, x=x, y0=239, y1=290.2)
    control(
        k,
        "crossfader" if hor else "channel_fader",
        "Crossfader" if hor else "Channel " + k[-1] + " fader",
        x,
        y,
        15.9,
        "crossfader_mag" if hor else "channel_45",
        w=w,
        d=d,
        orientation="horizontal" if hor else "vertical",
        cap=dict(w=w, d=d, h=15.9, finish="black", color="#17171d"),
        slot=sl,
        travel_mm=44,
        travel_conf=m(44, "drw", top),
        scale=dict(ticks=11),
    )


def meter(k, x):
    control(
        "mixer." + k,
        "led_meter",
        k.replace("_", " ").title(),
        x,
        95.75,
        0.28,
        "led_11",
        w=1.64,
        d=84.9,
        leds=dict(
            count=11,
            w=1.3,
            d=6.3,
            pitch=7.7,
            columns=[x],
            colors=["#fa3458"] + ["#ffdc41"] * 4 + ["#aeec49"] * 6,
        ),
    )


def line(x0, y0, x1, y1, t=0.48):
    block([x0 - t / 2, y0 - t / 2, x1 + t / 2, y1 + t / 2])


def framed(k, label, x, y, light="#245bff", w=14.8, d=10.1):
    key(k, label.replace("\n", " "), x, y, w, d, "framed", label, light)


def limits(x, y, s):
    text(s, x, y + 11.35, 25, 2.8)


# Vector outline path 5 includes rear terminal and rolled front edge.
block([226.55, 0, 258.85, 368.5], "#0b0b0e")
block([0, 368.5, 331, 373.9], "#151519")
line(52, 15, 52, 360, 1.1)
for y in [170.1, 205.4]:
    line(52, y, 223, y)
for y in [147.1, 236.4]:
    line(8, y, 52, y)
for x in [95.2, 138.2, 181.2]:
    for y, z in [
        (17.5, 166.8),
        (173, 202),
        (209, 238),
        (291, 308 if x == 138.2 else 319),
    ]:
        line(x, y, x, z)
for i in range(4):
    x = 73.7 + i * 43
    n = str(i + 1)
    k = "mixer.ch" + n + "_"
    knob(
        k + "source",
        "Channel " + n + " input",
        x,
        33.8,
        "",
        "selector_pointer",
        14.7,
        "rotary_switch",
        15.9,
    )
    text("LINE    PHONO", x + 2, 23.3, 22, 2.8)
    for y, s in [(27.7, "PC A"), (31.7, "PC B"), (35.9, "MIC")]:
        text(s, x - 12, y, 8.4, 2.6)
    text(n, x - 12.5, 46, 6, 8.8)
    knob(
        k + "level",
        "Channel " + n + " trim",
        x,
        60.4,
        "TRIM",
        "grey_cap_ring",
        14.74,
        h=16.3,
    )
    limits(x, 58.2, "−∞                 +9")
    for y, s, lab in [
        (89.9, "high", "HI"),
        (120.4, "mid", "MID"),
        (150.9, "low", "LOW"),
    ]:
        knob(k + s, "Channel " + n + " " + s, x, y, lab, "a7_eq", 16.02)
        limits(x, y, "−26/−∞           +6")
    text("EQ/", x - 10, 74.25, 6.2, 2.9)
    text("ISO", x - 10, 77.7, 6.2, 2.9)
    meter("ch" + n + "_meter", x - 18.95)
    for row, label in enumerate(
        ["12", "9", "6", "3", "0", "−3", "−6", "−9", "−12", "−15", "−24", "dB"]
    ):
        text(label, x - 15.35, 57.25 + row * 7.7, 4, 2.5)
    knob(
        k + "fx", "Channel " + n + " color", x, 188.9, "COLOR", "silver", 18.68, h=16.3
    )
    marks.append(
        dict(
            kind="printed_arc",
            centre=[x, 188.9],
            r=12.05,
            from_deg=122,
            to_deg=418,
            line_mm=1.04,
            color="#cacacf",
        )
    )
    text("LOW                  HI", x, 201.6, 27, 2.85)
    framed("mixer.cue_ch" + n, "CUE", x, 216.6, "#ff9a08", 20.6, 9.6)
    fader("mixer.fader_ch" + n, x, 264.6)
    for j in range(11):
        yy = 242.6 + 4.4 * j
        for a, b in [(x - 12.4, x - 6.2), (x + 6.2, x + 12.4)]:
            line(a, yy, b, yy, 0.32)
        if i < 3:
            text(str(10 - j), x + 21.5, yy, 5, 3.15)
    slide(
        "mixer.xf_assign_ch" + n,
        "Channel " + n + " crossfader assign",
        x,
        314.1,
        15,
        3,
        10.7,
    )
    text("A   THRU   B", x, 304, 19, 3)
    line(x - 7.5, 307, x + 7.5, 307, 0.35)
line(66, 326, 117, 326)
line(159, 326, 210, 326)
text("CROSSFADER ASSIGN", 138.2, 326, 39, 3.3)
fader("mixer.crossfader", 138.2, 348.5, True)
for x in (116.2, 138.2, 160.2):
    line(x, 336.4, x, 346.5)
    line(x, 350.5, x, 360.6)
text("A", 95, 348.5, 8, 5)
text("B", 181, 348.5, 8, 5)
# Headphones and color selectors.
control(
    "computer.usb",
    "socket",
    "Computer USB A and B under shared cover",
    27.55,
    52.15,
    1.37,
    "usb_c_covered_dual",
    w=25.4,
    d=41.2,
)
line(25.3, 22.7, 29.8, 22.7, 0.35)
line(25.3, 22.7, 25.3, 25.1, 0.35)
line(29.8, 22.7, 29.8, 25.1, 0.35)
line(25.3, 25.1, 29.8, 25.1, 0.35)
line(24.8, 25.8, 30.3, 25.8, 0.44)
text("A", 45.5, 43.5, 4, 3)
text("B", 45.5, 60.5, 4, 3)
key("link.cue", "Link cue", 27.7, 89.9, 12.4, 4.4, "dark", "LINK")
line(27.7, 96, 27.7, 102)
knob(
    "link.level",
    "Link cue level",
    27.7,
    120.36,
    "LINK CUE LEVEL",
    "black",
    18.28,
    h=20.4,
)
limits(27.7, 120.36, "−∞                  0")
text("SOUND COLOR FX", 27.7, 155.5, 38, 4)
for k, label, x, y in [
    ("chfx_sel_5", "SPACE", 17.2, 168.9),
    ("chfx_sel_6", "DUB\nECHO", 38.2, 168.9),
    ("split_filter", "SPLIT\nFILTER", 17.2, 189.4),
    ("chfx_sel_1", "FILTER", 38.2, 189.4),
]:
    framed("mixer." + k, label, x, y, "#eeeeff")
knob("scfx.parameter", "Color parameter", 27.7, 216.6, "PARAMETER")
limits(27.7, 216.6, "MIN                MAX")
text("HEADPHONES", 27.7, 244.6, 32, 3.9)
knob("mixer.cue_mix", "Cue mix", 27.7, 264, "MIX")
knob("mixer.cue_level", "Cue level", 27.7, 292.5, "LEVEL", "black", 18.28, h=20.4)
limits(27.7, 264, "CUE          MASTER")
limits(27.7, 292.5, "−∞                0")
text("PHONES", 27.7, 313, 18, 3.3)
for k, y, dia in [("3_5", 323.5, 9.5), ("6_35", 341.54, 11.2)]:
    control(
        "phones." + k,
        "socket",
        "Phones " + k.replace("_", ".") + " mm",
        27.7,
        y,
        1.25,
        "jack_" + k,
        dia=dia,
    )
# Master strip.
x = 242.7
text("MASTER", x, 15.4, 23, 4.4)
knob("mixer.main_level", "Master level", x, 33.8, "LEVEL", "black", 18.28, h=20.4)
limits(x, 33.8, "−∞            +5dB")
meter("main_meter_l", 235.2)
meter("main_meter_r", 250.2)
for j, s in enumerate(
    ["9", "6", "3", "0", "−3", "−6", "−9", "−12", "−15", "−18", "−24", "dB"]
):
    text(s, x, 57.25 + j * 7.7, 6, 3)
text("L", 235.2, 141.95, 4, 2.8)
text("R", 250.2, 141.95, 4, 2.8)
text("MASTER", x, 149.6, 20, 3.5)
text("TEXTURE", x, 153.4, 20, 3.5)
for k, y, l, s in [
    ("air", 168.72, "AIR", "SMOKY             BRIGHT"),
    ("low", 191.7, "LOW-END", "SMOOTH            PUNCHY"),
]:
    knob("texture." + k, "Master texture " + l, x, y, "", "texture", 11, h=12.2)
    text(l, x, y - 9.9, 20, 3.3)
    text(s, x, y + 8.3, 27, 2.5)
line(230, 205.4, 255, 205.4)
text("— MONO SPLIT", x, 209, 22, 2.7)
framed("mixer.master_cue", "CUE", x, 216.6, "#ff9a08", 20.6, 9.6)
knob(
    "mixer.booth_level", "Booth level", x, 242.6, "BOOTH LEVEL", "black", 18.28, h=20.4
)
limits(x, 242.6, "−∞                 0")
for k, y, title, opts, n in [
    ("eq_curve", 273.1, "EQ CURVE", "ISO    EQ", 2),
    ("ch_curve", 293.6, "CH FADER", "I     /     SOFT", 3),
    ("xf_curve", 314.1, "CROSSFADER", "Π     /\\     X", 3),
]:
    slide("mixer." + k, title, x, y, 15, n, 10.7)
    text(title, x, y - 11.5, 24, 3)
    text(opts, x, y - 7.9, 23, 2.8)
# Beat FX section.
x = 293.3
text("MULTI I/O", x, 16, 27, 4.5)
control(
    "send.usb",
    "socket",
    "Mobile USB C under cover",
    x,
    38.71,
    1.37,
    "usb_c_covered",
    w=22,
    d=26.95,
)
text("5 V   3 A", x, 56, 22, 2.5)
text("BEAT FX", x, 66.5, 27, 4.8)
text("FX SELECT", x, 90, 24, 3.3)
for k, tag, xx, yy in [
    ("fx.delay", "DELAY", 272.4, 79.65),
    ("mixer.main_fx_14", "SPIRAL", x, 79.65),
    ("mixer.main_fx_15", "TRANS", 314.2, 79.65),
    ("mixer.main_fx_1", "ECHO", 272.4, 100.15),
    ("mixer.main_fx_4", "REVERB", x, 100.15),
    ("mixer.main_fx_19", "ROLL", 314.2, 100.15),
]:
    framed(k, tag, xx, yy)
control(
    "mixer.fx_display",
    "display",
    "Beat FX readout",
    x,
    133.8,
    0.55,
    "lcd",
    w=47.7,
    d=23.7,
    technology="LCD",
)
text("BEAT", x, 156.69, 11, 3.3)
for k, xx, tag in [("left", 276.71, "◀"), ("right", 309.76, "▶")]:
    key("mixer.beat_" + k, "Beat " + k, xx, 156.69, 14.8, 10.1, "dark", tag)
control(
    "fx.tap",
    "button",
    "Tap tempo",
    x,
    177.1,
    2.1,
    "round_dark",
    dia=11.56,
    shape="round",
    cap_text="TAP",
    bezel_ring_dia=13.5,
)
text("— AUTO", x, 167.4, 13, 2.7)
text("QUANTIZE", 309.75, 167.4, 16, 2.7)
text("— UTILITY", 309.75, 171.4, 16, 2.5)
control(
    "mixer.quantize",
    "button",
    "Quantize",
    309.75,
    179.7,
    1.96,
    "round_dark",
    dia=7,
    light="#ee1f24",
    shape="round",
    bezel_ring_dia=9.5,
)
text("FX FREQUENCY", x, 193.9, 33, 3.4)
for k, xx in zip(["LOW", "MID", "HI"], [272.4, x, 314.2]):
    framed("fx.freq_" + k.lower(), k, xx, 203.3)
for i, xx in enumerate([269.3, 285.3, 301.3, 317.3], 1):
    framed("mixer.fx_assign_ch" + str(i), str(i), xx, 227.9, w=11.5, d=7.5)
text("CH SELECT", x, 236.5, 25, 3.2)
framed("fx.master", "MASTER", x, 246.26)
knob("mixer.fx_beat", "Time", x, 275.5, "TIME", "encoder_small", 16, "encoder", 13.3)
knob("mixer.fx_depth", "Level / depth", x, 309.98, "LEVEL / DEPTH", diam=16.02)
limits(x, 309.98, "MIN              MAX")
dialkey("mixer.fx_on", "Beat FX on", x, 345, 17.04, 25.06)
text("ON/OFF", x, 329, 18, 3.5)
A["top_panel"]["screws"] = [
    [9, 9],
    [102.5, 9],
    [218.2, 9],
    [322, 9],
    [322, 58.4],
    [9, 133.5],
    [138.2, 163.7],
    [58.2, 229],
    [218.2, 229],
    [9, 249.8],
    [322, 263.5],
    [138.2, 314.1],
    [9, 357.5],
    [58.2, 357.5],
    [218.2, 357.5],
    [322, 357.5],
]


def rear(k, label, x, z, w, style, depth=1, typ="socket", hgt=None):
    A["rear_panel"]["controls"].append(
        dict(
            id="rear." + k,
            name=label,
            label=label,
            surface="rear",
            section="rear",
            type=typ,
            x=round(331 - x, 2),
            x_rear_view=x,
            z=z,
            style=style,
            src=back,
            conf=conf(),
            protrude=depth,
            **(dict(dia=w) if not hgt else dict(w=w, hgt=hgt)),
        )
    )


for i in range(4):
    for k, xx in [("phono", 123), ("line", 137)]:
        for side, z, color in [("l", 66.5, "white"), ("r", 52.52, "red")]:
            rear(
                "ch%d_%s_%s" % (4 - i, k, side),
                f"CH{4 - i} {k} {side}".upper(),
                xx + 40 * i,
                z,
                11.29,
                "rca_" + color,
                4.9,
            )
for side, z, color in [("l", 33.5, "white"), ("r", 19.52, "red")]:
    rear(
        "rec_" + side,
        "REC / MASTER 2 " + side.upper(),
        123,
        z,
        11.29,
        "rca_" + color,
        4.9,
    )
for side, xx, bx in [("r", 152, 205), ("l", 178, 224)]:
    rear("master1_" + side, "MASTER 1 " + side.upper(), xx, 25.6, 22, "xlr_male")
    rear(
        "booth_" + side, "BOOTH " + side.upper(), bx, 19.5, 15.8, "jack_6_35_hex", 4.45
    )
rear("mic", "MIC", 290.7, 61, 23.4, "combo", 3.7)
rear("link", "LINK", 294.78, 19.27, 16.5, "rj45", 2.6, hgt=13.7)
rear("lock", "LOCK", 320.7, 33.8, 3.1, "kensington", 0.45, hgt=7.1)
rear("ground", "SIGNAL GND", 79.8, 73.6, 12, "ground", 12.9, "terminal")
rear("power", "POWER", 30.3, 47.4, 23.2, "rocker", 4, "switch", 22.3)
rear("ac", "AC IN", 30.14, 19.34, 30.13, "iec_c14", 2.9, hgt=22.23)
rear("attenuator", "MIC ATT.", 314.8, 52.58, 10.5, "mic_trim", 0.88, "knob")
A["front_panel"]["controls"].append(
    dict(
        id="front.pair",
        name="Wireless headphone pairing",
        label="PAIRING",
        surface="front",
        section="front",
        type="button",
        x=41.7,
        z=53.6,
        style="pair",
        src=front,
        conf=conf("photo"),
        w=16.2,
        d=7.98,
        hgt=7.98,
        protrude=1.06,
    )
)
A["front_panel"]["wall_ink"] = dict(
    frames=[[28.5, 43.7, 121.2, 63.4], [102, 44.8, 119.7, 62.3]],
    text=[
        [41.7, 59.8, "PAIRING", 2.4, 16],
        [80, 53.6, "WIRELESS", 3.2, 32],
        [111, 53.6, "PHONES", 2.4, 15],
    ],
    bars=[[56.2, 52.9, 61.2, 54.5]],
)
for face in ["left_panel", "right_panel"]:
    A[face] = dict(
        controls=[],
        screws=[[y, z] for z in [17.6, 69.4] for y in [18, 187, 356]],
        src=photo,
        conf=conf("est"),
    )
A["front_panel"]["screws"] = [[x, z] for x in (18.5, 312.5) for z in (18.5, 71.6)]
A["rear_panel"]["screws"] = [
    [9.5, 69],
    [321.5, 69],
    [45.6, 73.6],
    [107.5, 73.6],
    [150.1, 73.6],
    [190.1, 73.6],
    [230.1, 73.6],
    [270.1, 73.6],
    [280.8, 72.4],
    [300.6, 49.9],
    [294.8, 33.5],
    [320.8, 18.3],
    [60.5, 9.1],
    [105.6, 9.1],
    [243, 9.1],
    [265.5, 17.3],
] + [[130.1 + i * 40, 59.5] for i in range(4)]
ink = A["rear_panel"]["wall_ink"] = dict(frames=[], bars=[], text=[])
for xx in range(4):
    x0 = 112 + 40 * xx
    x1 = 150 + 40 * xx
    ink["frames"].append([x0, 45.6, x1, 78])
    ink["bars"].append([x0, 78, x1, 83])
    ink["text"] += [
        [x0 + 19, 80.5, "CH" + str(4 - xx), 4, 16],
        [x0 + 11, 74.7, "PHONO", 2.65, 13],
        [x0 + 25, 74.7, "LINE", 2.65, 12],
        [x0 + 18, 69.6, "L", 2, 2],
        [x0 + 18, 49.8, "R", 2, 2],
    ]
for x0, z0, x1, z1, title in [
    (112, 8, 134.6, 44.6, "REC OUT"),
    (136, 8, 192, 44.6, "MASTER 1"),
    (193, 8, 236.6, 44.6, "BOOTH"),
    (275, 45.6, 324, 77, "MIC"),
    (283, 8, 306.7, 44.6, "LINK"),
]:
    ink["frames"].append([x0, z0, x1, z1 - 4.9])
    ink["bars"].append([x0, z1 - 4.9, x1, z1])
    ink["text"].append([(x0 + x1) / 2, z1 - 2.45, title, 3.4, x1 - x0 - 2])
ink["bars"].append([112, 8, 134.6, 12.6])
ink["text"] += [
    [123, 10.3, "MASTER 2", 3, 20],
    [131, 33.5, "L", 2.5, 3],
    [131, 19.52, "R", 2.5, 3],
    [153, 38, "R", 2.4, 3],
    [178, 38, "L", 2.4, 3],
    [214, 36.5, "BALANCED", 3.2, 25],
    [205, 31.6, "R", 2.6, 4],
    [224, 31.6, "L (MONO)", 2.6, 14],
    [314.8, 60.9, "ATT.", 3.1, 14],
    [310, 69.4, "BALANCED", 2.8, 17],
    [14, 33, "AC IN", 3.2, 12],
    [91.2, 77.6, "SIGNAL", 2.5, 11],
    [91.2, 74.5, "GND", 2.5, 9],
    [320.7, 26.6, "LOCK", 2.4, 8],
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
