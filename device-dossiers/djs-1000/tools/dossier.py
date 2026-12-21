"""DRI1489A pp 6 and 8. Millimetre datums on flat plate, z above desk."""

import json, subprocess, sys
from pathlib import Path
from math import atan, degrees, cos, radians

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/DJS-1000_DRI1489A_manual_EN.pdf"
top = main + "#page=6"
back = main + "#page=8"
spec = "raw/pages/pioneerdj_en-gb_specifications_wayback20210924.txt"
launch = "raw/pages/pioneerdj_news_2017-10-18_launch.txt"
photo = "raw/photos-official/pioneerdj_news2017_03_2CEC9144.png"
back_photo = "raw/photos-official/pioneerdj_news2017_05_168EEDF0.png"
R, D, H = 15.10, 399.0, 87.49
angle = round(degrees(atan((110.1 - H - 0.56) / (98.72 + 8.08))), 6)
tilt = cos(radians(angle))


def m(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf(c="drw"):
    return dict(
        pos=c,
        size=c,
        h="est",
        tol_mm=dict(pos=0.45 if c == "drw" else 1, size=0.67, h=1.6),
    )


deck = []
marks = []
A = dict(
    schema_version="1.1",
    id="djs-1000",
    generated="2026-12-20",
    identity=dict(
        brand="Pioneer DJ",
        model="DJS-1000",
        maker="Pioneer DJ Corporation",
        category="DJ sample player and step sequencer",
        decks=1,
        year_released=m(2017, "pub", launch),
        naming="Sampler without branding",
    ),
    coordinate_system=dict(
        units="mm",
        top="rear left of flat plate toward listener. Negative Y on elevated screen",
        rear="mirrored x",
        heights="h above plate, z above desk",
    ),
    confidence_tags=dict(
        pub="manufacturer dimension",
        drw="scaled manual drawing",
        photo="scaled photo",
        est="estimate",
        **{"3p": "dealer"},
    ),
    body=dict(
        published=dict(
            width_mm=m(320), depth_mm=m(421.6), height_mm=m(110.1), weight_kg=m(5.4)
        ),
        measured=dict(
            top_width_mm=m(320),
            top_depth_mm=m(D, "drw", top),
            top_face_above_desk_mm=m(H, "drw", back),
            top_tilt_deg=m(0, "drw", back),
            hood_behind_top_mm=m(R, "drw", top),
            hood_angle_deg=m(angle, "est", back),
        ),
        silhouette_top=dict(
            shape="chamfered",
            corner_radius_mm=m(1.57, "drw", top),
            points=[
                [0, 0],
                [320, 0],
                [320, 150],
                [314.4, 157],
                [314.4, 304],
                [320, 311],
                [320, 393],
                [254, 393],
                [243, 389.4],
                [77, 389.4],
                [66, 393],
                [0, 393],
                [0, 311],
                [5.6, 304],
                [5.6, 157],
                [0, 150],
            ],
        ),
        feet=dict(
            height_mm=m(26.8, "drw", back),
            diameter_mm=m(66.75, "drw", back),
            centres_mm=[dict(x=x, y=y) for x in [36.55, 283.45] for y in [40, 356]],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#1e1f21", top_color="#252527"),
    ),
    materials=dict(
        plate=m("Graphite flat plate, metallic pad surround", "photo", photo),
        knobs=m("Fluted polymer with metal insert", "photo", photo),
    ),
    specs=dict(
        tracks=m(16, "pub", launch),
        display_inches=m(7, "pub", launch),
    ),
    top_panel=dict(size_mm=[320, D], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    io=m("Stereo input, through and out, phones pair, MIDI pair, USB A/B, LINK"),
    models_3d=dict(imported=None),
    reference_files=[main, photo, back_photo, spec],
    gaps=[
        "Panel inclination, dial profiles, well depths and switch travel estimated.",
        "No internal electronics or USB host logic.",
    ],
)


def y0(y):
    return round(y, 3)


def control(k, t, name, x, y, h, style, **kw):
    deck.append(
        dict(
            id=k,
            section=k.split(".")[0],
            surface="top",
            type=t,
            name=name,
            x=x,
            y=y0(y),
            h=h,
            style=style,
            src=top,
            conf=conf(),
            **kw,
        )
    )


def text(s, x, y, w=23, h=3):
    marks.append(
        dict(
            kind="printed_text",
            text=s,
            rect=[
                round(x - w / 2, 3),
                y0(y - h / 2),
                round(x + w / 2, 3),
                y0(y + h / 2),
            ],
            text_size=h,
        )
    )


def rect(k, name, x, y, w, d, tag=None, color=None, style="tactile", h=1.6):
    control(
        k,
        "button",
        name,
        x,
        y,
        h,
        style,
        w=w,
        d=d,
        cap_text=tag,
        shape="rounded_rect",
        light=color,
    )


def button(k, name, x, y, diam, style="chrome_cap", h=1.9, **kw):
    control(k, "button", name, x, y, h, style, dia=diam, shape="round", **kw)


def led(k, name, x, y, w, d, color):
    control(k, "indicator", name, x, y, 0.26, "strip", w=w, d=d, light=color)


# Page 6. The active window is on the inclined screen, with the central
# parameter block and two USB keys on the lower, flat instrument panel.
control(
    "hood.display",
    "display",
    "Sample grid",
    160.13,
    49.9,
    0.98,
    "lcd_touch_tilted",
    w=163.4,
    d=round(95.8 / tilt, 3),
    tilt_deg=angle,
    screen=dict(
        x=160.13,
        y=49.64,
        w=153.40,
        d=round(83.03 / tilt, 3),
        plan_y0=8.125,
        plan_y1=91.155,
    ),
    plan=dict(x0=78.43, x1=241.83, y0=2, y1=97.8),
    housing=dict(w=240.8, d=113.82),
)
for name, y, col in [
    ("Project", 16.38, "#cdeb18"),
    ("Sampling", 42.83, "#e9e9eb"),
    ("FX", 60.32, "#19bdff"),
]:
    rect(
        "hood." + name.lower(),
        name,
        59.78,
        y,
        23.33,
        9.49,
        name.upper(),
        col,
        "lit_frame",
    )
rect("hood.back", "Back", 252.98, 16.36, 13.19, 8.19, style="matte")
button("hood.home", "Home", 271.46, 16.36, 8.19, "dot", light="#f33b34", cap_icon="dot")
control(
    "wing.rotary_selector",
    "encoder",
    "Browse selector",
    260.47,
    49.33,
    10.55,
    "selector",
    dia=19.91,
    ring_dia=37.82,
    shape="round",
)
control(
    "media.usb_port",
    "socket",
    "USB storage",
    17.69,
    26.7,
    1.1,
    "usb_cover",
    w=20.1,
    d=19.34,
)
button("media.usb_stop", "USB stop", 17.75, 59.61, 8.72, "dome", 1.4, bezel_dia=11.86)
control("input.level", "knob", "Input level", 300.42, 29.14, 10.18, "fluted", dia=12.99)
for i, x in enumerate([93.69, 120.26, 146.84, 173.43, 200, 226.57]):
    control(
        "params." + str(i + 1),
        "encoder",
        ["Volume", "Pitch", "Velocity", "Time stretch", "Loop", "Trigger mode"][i],
        x,
        116.51,
        17.15,
        "parameter",
        dia=12.61,
        ring_dia=18.58,
    )
for name, x, col in [("Sync", 272.77, "#e4e5e7"), ("Master", 290.56, "#ffae25")]:
    button(
        "tempo." + name.lower(),
        name,
        x,
        116.5,
        13.49,
        "tag",
        1.84,
        cap_text=name.upper(),
        light=col,
    )
control("fx.depth", "knob", "Level / depth", 21.65, 127.92, 20.57, "fluted", dia=14.82)
button("fx.on", "Effect on", 55.57, 128.08, 17.54, "diffuser", 1.38, light="#0baafa")
for name, x in zip(
    ["Mute", "Hot slice", "Slice", "Scale"], [103.94, 141.35, 178.76, 216.17]
):
    rect(
        "mode." + name.replace(" ", "_").lower(),
        name,
        x,
        138.98,
        30.72,
        8.8,
        name.upper(),
        "#e2e1df",
        "lit_frame",
    )
button("tempo.range", "Tempo range", 281.57, 140.86, 8.45, "dome", 1.14)
rect("strip.mode", "Mode", 31.44, 159.96, 21.08, 9.5, "MODE", style="matte")
control(
    "strip.touch",
    "touch_strip",
    "Touch strip",
    36.83,
    218.93,
    0.4,
    "resistive",
    w=11.99,
    d=77.83,
)
for i in range(8):
    led(
        "strip.segment_" + str(i + 1),
        "Touch position " + str(i + 1),
        48.8,
        187.43 + i * 9,
        1.56,
        7.34,
        "#29b8fd",
    )
button(
    "strip.hold",
    "Hold",
    67.24,
    218.89,
    8.72,
    "dot",
    0.66,
    bezel_dia=11.55,
    cap_icon="dot",
    light="#f7f7f7",
)
pad = [
    "#ff4741",
    "#f5915d",
    "#f47e20",
    "#ffac38",
    "#ffc544",
    "#d4e82f",
    "#86e726",
    "#5ada4e",
    "#66e4aa",
    "#5bc4e4",
    "#4199fa",
    "#6683eb",
    "#ab89ff",
    "#e76ef4",
    "#fc69c5",
    "#fc487f",
]
step = [
    "#9d97f8",
    "#59e69e",
    "#f2c33c",
    "#ef6266",
    "#ae92ed",
    "#4cd1e0",
    "#ffe562",
    "#ff5040",
    "#c379d2",
    "#64a7ea",
    "#85d863",
    "#f47057",
    "#fc7aac",
    "#7c97ef",
    "#4fd898",
    "#ea7d47",
]
for group, colors, cols, x, dx, y, dy, w, d, h in [
    ("pads", pad, 4, 103.93, 37.467, 285.11, -37.47, 30.52, 30.52, 2.16),
    ("steps", step, 8, 89.84, 20.083, 333.82, 37.97, 13.34, 23.94, 2.04),
]:
    for i, color in enumerate(colors):
        control(
            group + "." + str(i + 1),
            "performance_pad",
            ("Pad " if group == "pads" else "Step ") + str(i + 1),
            round(x + i % cols * dx, 2),
            round(y + i // cols * dy, 2),
            h,
            "pad" if group == "pads" else "step",
            w=w,
            d=d,
            shape="rounded_rect",
            light=color,
        )
        if group == "pads":
            text(str(i + 1), 90.48 + i % cols * dx, 268.37 + i // cols * dy, 5.24, 2.89)
        else:
            text(str(i + 1), 89.84 + i % cols * dx, 318.55 + i // cols * dy, 6.12, 3.11)
button("tempo.reset", "Tempo reset", 253.04, 218.84, 8.81, "dome", 1.17, bezel_dia=11.3)
led("tempo.zero", "Tempo lock", 263.77, 218.84, 4.04, 1.68, "#b8ef24")
control(
    "tempo.fader",
    "pitch_fader",
    "Tempo",
    281.63,
    218.87,
    9.42,
    "pitch",
    w=17.91,
    d=19.90,
    slot=dict(x=281.63, w=2.12, y0=165.61, y1=272.13),
    cap=dict(w=17.91, d=19.9, h=9.42, finish="black"),
    orientation="vertical",
    travel_mm=100,
    travel_conf=m(100, "drw", top),
)
rect("transport.shift", "Shift", 38.63, 276.87, 21.08, 9.49, "SHIFT", "#dddddf", "tag")
button(
    "transport.rec",
    "Record",
    38.63,
    300.86,
    13.57,
    "record",
    1.52,
    cap_icon="dot",
    light="#ff3333",
)
for name, x, mark in [("minus", 270.27, "−"), ("plus", 292.99, "+")]:
    rect(
        "tempo.nudge_" + name,
        "Nudge " + name,
        x,
        300.85,
        17.83,
        9.49,
        mark,
        "#f9ab3f",
        "matte",
        2.52,
    )
for k, y, col in [("stop", 333.82, "#f8f8f8"), ("play", 371.79, "#35f732")]:
    button(
        "transport." + k,
        k.title(),
        38.63,
        y,
        33.08,
        "transport_metal_cap",
        1.83,
        light=col,
        cap_icon=k,
    )
for name, x in [("Scene", 264.24), ("Pattern", 299.02)]:
    rect(
        "bank." + name.lower(),
        name,
        x,
        333.81,
        21.08,
        9.50,
        name.upper(),
        "#e5e5e5",
        "lit_frame",
        2.55,
    )
for i, x in enumerate([258.25, 273.84, 289.43, 305.01]):
    rect(
        "bars." + str(i + 1),
        "Bar " + str(i + 1),
        x,
        375.29,
        10.86,
        16.8,
        None,
        "#2493ff",
        "lit_frame",
        2.58,
    )
    led(
        "bars.light_" + str(i + 1),
        "Bar light " + str(i + 1),
        x,
        360.39,
        10.97,
        2.38,
        "#beed0c",
    )
    text(str(i + 1), x, 356.51, 6, 3.15)
for word, x, y, w, h in [
    ("5V   1A", 17.7, 39.2, 14, 2.74),
    ("USB STOP", 17.7, 51.35, 22, 3.13),
    ("INPUT LEVEL", 300.42, 19.64, 28, 3.19),
    ("MIN", 293.44, 38.36, 7, 2.6),
    ("MAX", 307.91, 38.36, 7, 2.6),
    ("FX", 36, 108.74, 8, 3.03),
    ("LEVEL / DEPTH", 21.65, 115.18, 26, 3.04),
    ("ON / OFF", 55.55, 115.18, 18, 3.04),
    ("MIN", 14, 139, 7, 2.66),
    ("MAX", 30.15, 139, 8, 2.66),
    ("BEAT SYNC", 281.63, 105.2, 25, 3.24),
    ("TEMPO", 281.63, 129.73, 17, 3.07),
    ("±6 / ±10 / ±16 / WIDE", 281.63, 133.49, 28, 2.62),
    ("TEMPO", 253, 205.91, 15, 2.96),
    ("RESET", 253, 209.46, 14, 2.96),
    ("SET", 254.1, 227.5, 7, 3.02),
    ("TEMPO", 281.63, 276.21, 17, 3.24),
    ("NUDGE", 281.63, 292.27, 14, 3.16),
    ("HOLD", 67.24, 210.16, 14, 3.15),
    ("REC / UNDO", 38.63, 290.55, 22, 3.05),
    ("STOP / GATE", 38.63, 315, 24, 3.1),
    ("PLAY / PAUSE", 38.63, 353.1, 24, 3.18),
    ("SCENE JUMP", 264.24, 341.69, 24, 3.14),
    ("CLEAR SEQ.", 299.02, 325.52, 18, 2.87),
    ("LENGTH", 299.02, 341.69, 15, 2.98),
]:
    text(word, x, y, w, h)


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


rear("power", "Power", 31, 49.19, 16.06, "rocker", 3.1, "switch", 11.72)
for x, n in zip(
    [53.89, 73.20, 95.07, 114.37], ["Input R", "Input L", "Thru R", "Thru L"]
):
    rear(n.lower().replace(" ", "_"), n, x, 50.15, 11.6, "jack_6_35_gold", 0.93)
for x, c, n in [(133.74, "red", "r"), (147.23, "white", "l")]:
    rear("output_" + n, "Output " + n.upper(), x, 50.2, 11.28, "rca_gold_" + c, 3.68)
rear("link", "Link", 186.3, 50.29, 17.65, "rj45", 0.94, hgt=14.57)
rear("midi_out", "MIDI out", 217.3, 53.67, 15.04, "din")
rear("midi_in", "MIDI in", 248.9, 53.67, 15.04, "din")
rear("usb", "USB", 283.96, 49.36, 13.16, "usb_b", 0.84, hgt=12.13)
rear("ac", "AC IN", 113.44, 19.78, 31.12, "iec", 1.2, hgt=22.92)
A["rear_panel"]["controls"][-1].update(flange_w=49.63, screw_pitch=39.92)
rear("lock", "Lock", 222.6, 19.54, 7.12, "kensington", 0.36, hgt=3.17)
for n, x, w, s, h in [
    ("phones", 23.4, 11.2, "jack_6_35_gold", 0.97),
    ("mini", 41.4, 7.5, "jack_3_5_black", 0.78),
    ("level", 73.39, 16, "fluted", 7.5),
]:
    A["front_panel"]["controls"].append(
        dict(
            id="front." + n,
            name=n.title(),
            surface="front",
            section="front",
            type="knob" if n == "level" else "socket",
            x=x,
            z=55.43,
            dia=w,
            style=s,
            protrude=h,
            src=back,
            conf=conf(),
        )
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
