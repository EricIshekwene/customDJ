"""Reconstruct Xone:23C in mm. AP9433_5 p22 is a scaled raster technical
drawing. The print and fastener landmarks come from the maker Front image.
"""

import json
import subprocess
import sys
from math import cos, radians, sin
from pathlib import Path

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/maker_live_AP9433_5_X23C_UG_2023-06.pdf"
top = back = spec = main + "#page=22"
photo = "raw/photos-official/maker_Xone_23C_Front-2800.jpg"
back_photo = "raw/photos-official/maker_Xone_23C_Back-2800-1.jpg"


def m(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf(c="drw"):
    return dict(
        pos=c,
        size=c,
        h="est",
        tol_mm=dict(pos=0.6 if c == "drw" else 1, size=0.85, h=1.5),
    )


deck = []
marks = []
A = dict(
    schema_version="1.1",
    id="allen-heath-xone-23c",
    generated="2026-12-20",
    identity=dict(
        brand="Allen & Heath",
        model="Xone:23C",
        maker="Allen & Heath",
        category="mixer",
        decks=0,
        mixer_channels=2,
        year_released=m(2014, "3p", "raw/pages/djtechtools_2014_xone23c.txt"),
        naming="Two-channel filter mixer without branding",
    ),
    coordinate_system=dict(
        units="mm",
        top="rear left to right and towards listener",
        rear="mirrored x",
        heights="h above plate, z above desk",
    ),
    confidence_tags=dict(
        pub="manufacturer dimension",
        drw="scaled dimensioned drawing",
        photo="scaled photo",
        est="estimate",
        **{"3p": "dealer or trade press"},
    ),
    body=dict(
        published=dict(
            width_mm=m(240),
            depth_mm=m(314.2, "drw"),
            height_mm=m(106.13, "drw"),
            weight_kg=m(2.7),
        ),
        measured=dict(
            top_width_mm=m(240),
            top_depth_mm=m(300),
            top_face_above_desk_mm=m(88.2, "drw"),
            top_tilt_deg=m(0, "drw"),
            pan_width_mm=m(190),
            pan_height_mm=m(82),
            rear_projection_mm=m(9.6),
            front_projection_mm=m(4.6),
        ),
        silhouette_top=dict(
            shape="waisted",
            corner_radius_mm=m(10, "drw"),
            points=[
                [0, 0],
                [240, 0],
                [240, 80],
                [220, 100],
                [220, 200],
                [240, 220],
                [240, 300],
                [0, 300],
                [0, 220],
                [20, 200],
                [20, 100],
                [0, 80],
            ],
            mounts=[[x, y] for x in (8, 232) for y in (70, 230)],
        ),
        feet=dict(
            height_mm=m(4.2),
            diameter_mm=m(20, "drw"),
            centres_mm=[dict(x=x, y=y) for x in [55, 185] for y in [30, 270]],
            conf=conf("est"),
            src=spec,
        ),
        engine=dict(body_color="#1c1c21", top_color="#14141a"),
    ),
    materials=dict(
        plate=m("Black powder coat", "photo", photo),
        knobs=m("Tapered rubber and narrow white position mark", "photo", back_photo),
    ),
    specs=dict(
        features=m(
            "Two plus two inputs, resonant filter, external loop and USB interface",
            src=main,
        )
    ),
    top_panel=dict(size_mm=[240, 300], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    io=m(
        "Two line and two phono pairs, RCA external loop, RCA monitor and record, balanced main XLR, USB B, link, XLR mic and dual phones",
        src=main,
    ),
    models_3d=dict(imported=None),
    reference_files=[main, photo, back_photo],
    gaps=[
        "Fastener geometry, knob cross-sections, surface finishes and wall folds estimated.",
        "The full dimensions are sums of the three labelled lengths along each axis.",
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


def knob(k, label, x, y, style="tall", h=17.93):
    control(
        k,
        "knob",
        label,
        x,
        y,
        h,
        style,
        dia=12.4 if style == "tall" else 16,
        shape="round",
    )


def key(k, label, x, y, s, light):
    control(
        k,
        "button",
        label,
        x,
        y,
        1.18,
        "opal",
        w=16,
        d=9,
        cap_text=s,
        light=light,
        corner_r=0.82,
        shape="rounded_rect",
    )


def fader(k, x, y, hor=False):
    w, d = (9.6, 20.2) if hor else (20.2, 9.6)
    sl = dict(w=3.35, x0=91, x1=149, y=y) if hor else dict(w=2.9, x=x, y0=188, y1=236)
    travel = 52 if hor else 44
    control(
        k,
        "crossfader" if hor else "channel_fader",
        "Crossfader" if hor else "Channel " + k[-1] + " fader",
        x,
        y,
        14.2,
        "orange_spine",
        w=w,
        d=d,
        orientation="horizontal" if hor else "vertical",
        cap=dict(w=w, d=d, h=14.2, finish="black", color="#17171d"),
        slot=sl,
        travel_mm=travel,
        travel_conf=m(travel, "photo", photo),
    )


# Raster origin (634.5,810.5) in the cropped 4× drawing. 2.408 px/mm.
# Horizontal image coordinates correspond to y along the long panel.
for i, x in enumerate([50, 70, 170, 190], 1):
    knob(
        [
            "mixer.ch1_level",
            "mixer.line2_level",
            "mixer.ch2_level",
            "mixer.line4_level",
        ][i - 1],
        f"Input {i}",
        x,
        30.5,
    )
    text(f"INPUT {i}", x, 18.15, 18, 3.45)
    text("∞", x - 7.15, 37.9, 3, 2.5)
    text("+10", x + 7.45, 37.9, 4.75, 2.5)
text("∞", 85.9, 67.7, 3, 2.5)
text("MAX", 100.6, 67.7, 5, 2.5)


for y in [30.5, 60.5, 120.5]:
    for i in range(11):
        a = radians(-146 + 29.2 * i)
        text(
            str(i if i != 10 or y < 120 else 11),
            147 + 8.55 * sin(a),
            y - 8.55 * cos(a),
            3.1,
            2.35,
        )
for n, x in [(1, 60), (2, 180)]:
    for band, y, s in [("high", 60.5, "HF"), ("mid", 90.5, "MF"), ("low", 120.5, "LF")]:
        knob(f"mixer.ch{n}_{band}", f"Channel {n} {band}", x, y, "eq", 14.5)
        text(s, x + 7, y - 11.7, 6, 3.5)
        text("∞", x - 7.88, y + 10.18, 4, 2.6)
        text("+8", x + 7.88, y + 10.18, 4, 2.5)
    key(f"mixer.ch{n}_filter", f"Channel {n} filter", x, 143, "FILTER", "#9497ff")
    key(f"mixer.cue_ch{n}", f"Channel {n} cue", x, 165.5, "CUE", "#ffa7b4")
    fader(f"mixer.fader_ch{n}", x, 212)
control(
    "mic.socket",
    "socket",
    "Balanced microphone",
    93,
    30.5,
    2.6,
    "xlr_female",
    dia=22.4,
    shape="round",
)
text("MIC", 105, 19.35, 7, 3.4)
for b, y, s in [
    ("level", 60.5, "MIC LEVEL"),
    ("high", 90.5, "HF"),
    ("low", 120.5, "LF"),
]:
    knob("mic." + b, "Microphone " + b, 93, y)
    if b == "level":
        text(s, 93, 50.2, 21, 3.4)
    else:
        text(s, 100, y - 10.4, 6, 3.5)
        for u in [-1, 1]:
            text(f"{10 * u:+}", 93 + u * 6.7, y + 9.2, 5, 2.5)
for keyname, label, y in [
    ("main_level", "MASTER", 30.5),
    ("booth", "MONITOR", 60.5),
    ("cue_mix", "CUE / MIX", 90.5),
    ("cue_level", "PHONES", 120.5),
]:
    knob("mixer." + keyname, label, 147, y)
    if y == 90.5:
        text("CUE", 140.7, 99.7, 7.3, 3.4)
        text("MIX", 152.8, 99.7, 7, 3.4)
    else:
        text(label, 147, y + 11.6, 22, 3.45)
for side, x in [("l", 113.5), ("r", 126.5)]:
    control(
        "mixer.main_meter_" + side,
        "led_meter",
        "Mix " + side.upper(),
        x,
        69.9,
        0.28,
        "led_9",
        w=2.8,
        d=65.6,
        leds=dict(
            count=9,
            w=2.48,
            d=4.91,
            pitch=7.5,
            columns=[x],
            colors=["#f42936"] * 2 + ["#ffb329"] * 2 + ["#83ef29"] * 5,
        ),
    )
    text(side.upper(), x, 33.6, 4, 3.4)
text("MIX", 120, 31, 10, 3.6)
text("CUE", 120, 105, 10, 3.6)
for i, num in enumerate([10, 6, 3, 0, -3, -6, -10, -15, -20]):
    text(f"{num:+}" if num else "0", 120, 39.9 + i * 7.5, 8, 3.1)
for part, label, y, col in [
    ("external", "EXT-ON", 120.5, "#ff9aab"),
    ("hpf", "HPF", 143, "#dbdfeb"),
    ("lpf", "LPF", 165.5, "#ffca99"),
]:
    key("fx." + part, label, 120, y, label, col)
knob("fx.resonance", "Resonance", 120, 195.5, "filter", 14.5)
text("RESONANCE", 120, 182.5, 23, 3.4)
text("MILD", 110.8, 207.6, 7, 3.1)
text("WILD", 129.2, 207.6, 8, 3.1)
knob("fx.frequency", "Filter frequency", 120, 225.5, "filter", 14.5)
text("FREQ", 111, 212, 8.5, 3.4)
text("20Hz", 113, 236.2, 7, 3.1)
text("20kHz", 129, 240, 9, 3.1)
control(
    "mixer.xf_curve",
    "switch",
    "Crossfader curve",
    147,
    195.5,
    2.9,
    "slide_2pos",
    w=10,
    d=4.6,
    shape="slide",
    positions=2,
)
text("XFADE", 141.5, 190.3, 8.8, 3)
text("CURVE", 152.8, 190.3, 8.8, 3)
fader("mixer.crossfader", 120, 281.4, True)
text("PHONES", 195, 287, 9.6, 2.5)
A["top_panel"]["fasteners"] = [
    [x, y, r]
    for xs, y, r in [
        ([55, 185], 5, 2.65),
        ([30, 210], 37.5, 2.65),
        ([60, 180], 184, 1.8),
        ([60, 180], 240, 1.8),
        ([30, 210], 262.5, 2.65),
        ([69, 171], 281.4, 2.65),
        ([55, 185], 295, 2.65),
    ]
    for x in xs
]


def rear(k, label, x, z, dia, style, depth=1, typ="socket", hgt=None):
    A["rear_panel"]["controls"].append(
        dict(
            id="rear." + k,
            name=label,
            label=label,
            surface="rear",
            section="rear",
            type=typ,
            x=round(240 - x, 2),
            x_rear_view=x,
            z=z,
            style=style,
            src=back,
            conf=conf(),
            protrude=depth,
            **(dict(dia=dia) if not hgt else dict(w=dia, hgt=hgt)),
        )
    )


ink = A["rear_panel"]["wall_ink"] = dict(text=[])
for x, name, t1, t2 in [
    (60, "INPUT 3", "PHONO", "LINE"),
    (119, "FX", "SND", "RTN"),
    (180, "INPUT 1", "PHONO", "LINE"),
]:
    for z, t in [(71, t1), (57, t2)]:
        for suffix, u in [("l", x - 7), ("r", x + 7)]:
            rear(
                (("ch" + ("2" if x == 60 else "1") + "_") if x != 119 else "")
                + t.lower()
                + "_"
                + suffix,
                t + " " + suffix.upper(),
                u,
                z,
                11.3,
                "rca_gold",
                6.5,
            )
        ink["text"].append([x, 79.4 if z == 71 else 49, "L  " + t + "  R", 3.05, 18.2])
    ink["text"] += [
        [x - 16, 66, name, 2.32, 9.7],
        [
            x - 16,
            62,
            {"INPUT 3": "INPUT 4", "INPUT 1": "INPUT 2", "FX": "LOOP"}[name],
            2.32,
            9.7,
        ],
    ]
for ch, z in [("l", 35), ("r", 21)]:
    for n, x in [("monitor", 174), ("record", 188)]:
        rear(n + "_" + ch, n.title() + " " + ch.upper(), x, z, 11.3, "rca_gold", 6.5)
    rear(
        "master_" + ch,
        "Master " + ch.upper(),
        126 if ch == "l" else 151,
        27,
        22.6,
        "xlr_male",
        1.8,
    )
rear("power", "Power", 86.5, 57, 14.8, "rocker", 4.9, "switch", 20.6)
rear("usb", "USB", 46, 20.5, 11.9, "usb_b", 1.5, hgt=11.7)
rear("link", "Link", 68, 20.5, 16.9, "rj45", 1.2, hgt=12.8)
rear("dc", "DC 12V", 90, 21, 9.2, "dc_barrel", 0.9)
rear("hook", "Cord hook", 106, 20.5, 8.4, "cord_hook", 6.5, "cord_hook", 19)
rear("ground", "Signal ground", 206, 36, 15.5, "ground", 9.6, "terminal")
ink["text"] += [
    [86.5, 70, "OFF", 3, 10],
    [86.5, 43.8, "ON", 3, 10],
    [46, 34.1, "USB", 3, 11],
    [68, 30.7, "LINK", 3, 14],
    [90, 30.7, "DC 12V", 2.95, 15],
    [90, 27.8, "1.25 A", 2.8, 11],
    [138.5, 41.8, "MASTER", 2.99, 18],
    [135.4, 37.5, "L", 3, 3],
    [160.5, 37.5, "R", 3, 3],
]
for x, txt in [(174, "MONITOR"), (188, "RECORD")]:
    ink["text"] += [
        [x, 13.3, txt, 2.62, 13],
        [x, 43.7, "L", 2.6, 4],
        [x, 10, "R", 2.6, 4],
    ]
A["front_panel"].update(
    controls=[
        dict(
            id="front.phones_" + key,
            name="Headphones " + key.replace("_", "."),
            surface="front",
            section="front",
            style=style,
            type="socket",
            x=x,
            z=z,
            dia=dia,
            protrude=depth,
            src=spec,
            conf=conf(),
        )
        for x, z, dia, key, style, depth in [
            (178, 14.4, 6.2, "3_5", "jack_3_5", 1.2),
            (195, 18.8, 14.6, "6_35", "jack_6_35_hex", 4.6),
        ]
    ],
    wall_ink=dict(text=[[185, 7.8, "PHONES", 2.6, 13]]),
)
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
