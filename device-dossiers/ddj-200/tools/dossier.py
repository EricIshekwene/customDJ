"""Independent measurements of DRI1596C paths 236 and 221."""

import json, subprocess, sys
from pathlib import Path

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/DDJ-200_DRI1596C_manual_EN.pdf"
top = main + "#page=7"
back = main + "#page=12"
spec = "raw/pages/wayback_20210117_pioneerdj_ddj-200_specifications.txt"
launch = "raw/pages/pioneerdj_en_news_2019_ddj-200-smart-dj-controller.txt"
photo = "raw/photos-official/pioneerdj_ddj200_004_3776x2171.png"
back_photo = "raw/photos-official/pioneerdj_ddj200_024_3776x552.png"
H = 29.1
D = 208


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
    id="ddj-200",
    generated="2026-12-20",
    identity=dict(
        brand="Pioneer DJ",
        model="DDJ-200",
        maker="Pioneer DJ Corporation",
        category="DJ controller",
        decks=2,
        year_released=m(2019, "pub", launch),
        naming="Controller without branding",
    ),
    coordinate_system=dict(
        units="mm",
        top="rear left of flat plate toward listener.",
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
            width_mm=m(378), depth_mm=m(D), height_mm=m(48.2), weight_kg=m(1.2)
        ),
        measured=dict(
            top_width_mm=m(378),
            top_depth_mm=m(D),
            top_face_above_desk_mm=m(H, "est", back),
            top_tilt_deg=m(0, "drw", back),
        ),
        silhouette_top=dict(shape="rounded_rect", corner_radius_mm=m(3.2, "drw", top)),
        feet=dict(
            height_mm=m(2.1, "est", back),
            diameter_mm=m(15, "est", back),
            centres_mm=[dict(x=x, y=y) for x in [30, 348] for y in [23, 185]],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#171718", top_color="#202021"),
    ),
    materials=dict(
        plate=m("Charcoal polymer", "photo", photo),
        knobs=m("Black with white pointer", "photo", photo),
    ),
    top_panel=dict(size_mm=[378, D], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    io=m("USB B, Bluetooth MIDI"),
    models_3d=dict(imported=None),
    reference_files=[main, photo, back_photo, spec],
    gaps=["Rim pockets, feet, switch heights and cap profiles estimated."],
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


def fader(k, kind, name, x, y, w, d, slot, travel, h=16.1):
    horiz = kind == "crossfader"
    control(
        k,
        kind,
        name,
        x,
        y,
        h,
        kind + " flat",
        slot=dict(
            w=3.03,
            **(
                dict(y=y, x0=x - slot / 2, x1=x + slot / 2)
                if horiz
                else dict(x=x, y0=y - slot / 2, y1=y + slot / 2)
            ),
        ),
        travel_mm=m(travel, "est", top),
        cap=dict(w=w, d=d, h=h, color="#151516", finish="black"),
        shape="slot",
        orientation="horizontal" if horiz else "vertical",
    )


def key(k, name, x, y, w, d, label, light="#ffac2b"):
    control(
        k,
        "button",
        name,
        x,
        y,
        1.5,
        "framed",
        shape="rounded_rect",
        corner_r=0.53,
        w=w,
        d=d,
        cap_text=label,
        light=light,
    )


red = "#fe292d"
for i, side in enumerate(["left", "right"]):
    deckid = "deck_" + side + "."
    o = i * 235.94
    mix = 163.01 + 51.98 * i
    ch = str(i + 1)
    control(
        deckid + "jog",
        "jog_wheel",
        "Jog wheel",
        71.03 + o,
        65.90,
        12.02,
        "scalloped",
        dia=105.3,
        top_dia=88.58,
        hub_dia=43.4,
        recess_dia=112.79,
        top_color="#09090a",
        rim_color="#28282a",
        hub_color="#09090a",
        scallop=dict(count=18, w_mm=12.45, d_mm=4.70, r_mm=49.8, phase_deg=-93),
        centre_print=dict(
            ticks=dict(count=108, r0=14.75, r1=18.6, tick_w_mm=0.37),
            ring=dict(r_in=20.41, r_out=20.89),
        ),
    )
    key(deckid + "shift", "Shift", 18.28 + o, 129.45, 14.29, 6.69, "SHIFT", "#ccccce")
    control(
        deckid + "beat_sync",
        "button",
        "Beat sync",
        100.73 + o,
        129.48,
        1.5,
        "round_ring_lit",
        dia=11.52,
        hole_dia=14.4,
        shape="round",
        light=red,
        cap_face=dict(
            icon="ring_dot",
            ring_dia=9.21,
            dot_dia=3.14,
            bg="#181819",
            icon_color=red,
            dia=9.21,
        ),
    )
    for n, y, col in [("cue", 158.07, "#ffab28"), ("play", 184.97, "#8deb29")]:
        control(
            deckid + n,
            "button",
            n.title(),
            18.35 + o,
            y,
            1.55,
            "transport cap_lit",
            dia=18.18,
            hole_dia=21.89,
            shape="round",
            light=col,
            cap_face=dict(
                dia=16.44,
                ring=dict(outer_dia=18.18, inner_dia=16.44, color=col),
                icon_color=col,
                icon="cue_return" if n == "cue" else "play_pause",
                text_mm=3.63,
                icon_mm=6.35,
            ),
            **(dict(cap_text="CUE") if n == "cue" else dict(cap_icon="play_pause")),
        )
    for j in range(8):
        control(
            deckid + "pad" + str(j + 1),
            "performance_pad",
            "Performance pad " + str(j + 1),
            round(o + [41.35, 61.21, 81.07, 100.94][j % 4], 2),
            [159.92, 184.96][j // 4],
            1.52,
            "pad_rgb lit_edge",
            shape="rounded_rect",
            w=14.73,
            d=14.77,
            corner_r=0.81,
            hole=dict(w=16.38, d=16.2),
            top=dict(w=13, d=13, color="#181819"),
            light=red,
        )
    fader(
        deckid + "tempo",
        "pitch_fader",
        "Tempo",
        126.55 + o,
        153.87,
        16.98,
        18.97,
        66.7,
        60,
        12.6,
    )
    for name, y in [("HI", 17.02), ("MID", 42.49), ("LOW", 68.01), ("CFX", 93.49)]:
        control(
            "mixer." + ("eq_" if name != "CFX" else "") + name.lower() + "_" + ch,
            "knob",
            name + " " + ch,
            mix,
            y,
            19.1,
            "knob_pointer",
            dia=14,
            skirt_dia=15,
            top_dia=10.6,
            shape="round",
        )
        text(name, mix, y - 12.39, 11, 3.13)
        for dx, word in zip(
            [-7.7, 7.7], ["LOW", "HI"] if name == "CFX" else ["−26", "+6"]
        ):
            text(word, mix + dx, y + (10.8 if name == "CFX" else 9.26), 6.3, 2.53)
    key(
        "mixer.cue_" + ch, "Headphone cue " + ch, 181.52 + 14.98 * i, 81.26, 7.01, 7, ch
    )
    fader(
        "mixer.channel_fader_" + ch,
        "channel_fader",
        "Channel fader " + ch,
        mix,
        141.26,
        20.79,
        8.98,
        46.01,
        39,
    )
    for s, x, y, w, h in [
        (ch, 132.55 if not i else 246.4, 8.37, 7, 8.52),
        ("EQ", mix + (-13.54 if not i else 13.54), 42.49, 5.3, 3),
        ("BEAT SYNC", 71.03 + o, 129.48, 20, 3.11),
        ("TEMPO RANGE", 100.73 + o, 139.8, 16.3, 2.31),
        ("PERFORMANCE PADS", 71.03 + o, 145, 37.3, 3.22),
        ("TEMPO", 126.55 + o, 190.75, 14, 3.26),
        ("−", 113.28 + o, 123.87, 3, 4),
        ("0", 113.28 + o, 153.87, 3, 3),
        ("+", 113.28 + o, 183.87, 3, 4),
        ("−", 21.5 + o, 106.21, 3.4, 4),
        ("+", 120.62 + o, 106.21, 3.4, 4),
    ]:
        text(s, x, y, w, h)
    for j in range(11):
        text(str(j), mix + (-15.38 if not i else 15.38), 160.76 - j * 3.9, 4.2, 2.56)
control(
    "mixer.bt_midi",
    "indicator",
    "MIDI status",
    189,
    17.02,
    0.31,
    "led",
    w=4.97,
    d=1.64,
    light="#aae522",
)
key("mixer.master_cue", "Master cue", 189, 59.11, 13.7, 6.02, "MASTER")
control(
    "mixer.transition_fx",
    "button",
    "Transition FX",
    189,
    158.26,
    1.5,
    "round_ring_lit",
    dia=11.66,
    shape="round",
    light=red,
    cap_text="ON",
    cap_face=dict(dia=9.45, text="ON", text_mm=3.21),
)
fader(
    "mixer.crossfader", "crossfader", "Crossfader", 189, 188.74, 8.98, 20.79, 48.64, 38
)
for s, y, w, h in [
    ("MIDI", 13.81, 8, 2.54),
    ("HEADPHONES", 52.55, 24, 3.27),
    ("CUE", 70.59, 9.04, 3.31),
    ("TRANSITION FX", 144.48, 22, 2.85),
    ("PHRASE SYNC", 148.46, 16.5, 2.29),
]:
    text(s, 189, y, w, h)


def rear(k, label, x, z, dia, style, depth=1, typ="socket", hgt=None):
    A["rear_panel"]["controls"].append(
        dict(
            id="rear." + k,
            name=label,
            label=label,
            surface="rear",
            section="rear",
            type=typ,
            x=round(378 - x, 2),
            x_rear_view=x,
            z=z,
            style=style,
            src=back,
            conf=conf(),
            protrude=depth,
            **(dict(dia=dia) if not hgt else dict(w=dia, hgt=hgt)),
        )
    )


rear("usb", "USB", 260.02, 17.98, 12.44, "usb_b", 0.3, hgt=11.55)
rear("lock", "Lock", 277.9, 17.99, 3, "kensington", 0.15, hgt=7)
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
