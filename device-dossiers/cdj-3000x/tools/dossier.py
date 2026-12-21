"""CDJ-3000X control centers from the 2400 px top press image.
The maker's dimensioned plan sets the scale and 66.6 mm overhang.
"""

from pathlib import Path
import json, math, subprocess, sys

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/CDJ-3000X_DRI1956C_EN_manual.pdf"
spec = main + "#page=116"
photo = "raw/photos-other/cdm_CDJ-3000X_prm_top_250729.jpg"
front = "raw/photos-official/alphatheta_support_modal_spec_04.webp"
rear = "raw/photos-official/alphatheta_support_modal_spec_05.webp"
dim = "raw/photos-official/alphatheta_3dv_3d_01_en.webp"
side = "raw/photos-official/alphatheta_3dv_3d_03_en.webp"


def m(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf():
    return dict(
        pos="photo", size="photo", h="est", tol_mm=dict(pos=0.8, size=0.9, h=1.25)
    )


deck = []
marks = []
ports = []
A = dict(
    schema_version="1.1",
    id="cdj-3000x",
    generated="2026-12-20",
    identity=dict(
        brand="AlphaTheta",
        model="CDJ-3000X",
        maker="AlphaTheta Corporation",
        category="professional DJ multi player (club media player)",
        decks=1,
        year_released=m(2025, src="raw/pages/alphatheta_information_launch-news.txt"),
        naming="In the style of a club media player. Omit maker marks.",
    ),
    coordinate_system=dict(
        units="mm",
        top="Rear left of base slab. Positive Y points toward the DJ. The display extends behind zero.",
        rear="Mirrored on x",
        heights="h above the local face. z above desk.",
    ),
    confidence_tags=dict(
        pub="published specification",
        drw="vector drawing",
        photo="rectified press image",
        est="estimate",
        **{"3p": "review"},
    ),
    body=dict(
        published=dict(
            width_mm=m(344.6), depth_mm=m(490.4), height_mm=m(130.1), weight_kg=m(6)
        ),
        measured=dict(
            top_face_width_mm=m(344.6),
            top_face_depth_mm=m(423.8, src=dim),
            top_face_above_desk_mm=m(87.5, "photo", front),
            hood_behind_top_mm=m(66.6, src=dim),
            top_tilt_deg=m(0, "est", side),
            lower_box_mm=dict(
                x0=72.5, x1=272.1, z0=3.2, z1=40, y0=4.6, y1=402, c="photo", src=rear
            ),
            rear_plate_mm=dict(
                recess=m(4.6, "est", rear), x_rear_view=[42.7, 301.9], z0=3.2, z1=87.5
            ),
            screen_hood_mm=dict(
                plan=dict(x0=42.65, x1=301.95, y_rear=-66.6, y_front=124.5),
                glass_z=dict(tilt_deg=12.6, rear_edge=130.1, front_edge=89.48),
                c="photo",
                src=front,
            ),
        ),
        silhouette_top=dict(
            shape="rounded_rect", corner_radius_mm=m(3.2, "photo", photo)
        ),
        feet=dict(
            height_mm=m(40, "photo", front),
            diameter_mm=m(67.9, src=side),
            centres_mm=[dict(x=x, y=y) for x in (36.8, 307.8) for y in (37.55, 384.55)],
            stack_mm=[
                dict(z0=0.05, z1=2.6, dia=58.5),
                dict(z0=2.6, z1=30.55, dia=67.9),
                dict(z0=30.55, z1=40.15, dia0=57, dia1=60),
            ],
            src=side,
            conf=conf(),
        ),
        engine=dict(body_color="#1c1c1f", top_color="#1c1c1f"),
    ),
    materials=dict(
        screen=m("gloss black tilted glass", "photo", photo),
        dial=m("fluted polymer and brushed metal", "photo", photo),
    ),
    specs=dict(
        display=m(
            "10.1-inch colour touchscreen",
            src="raw/pages/alphatheta_html-manual_en_Specifications.txt",
        ),
        features=m("NFC, Wi-Fi, two USB media inputs, eight hot cues", src=main),
    ),
    top_panel=dict(size_mm=[344.6, 423.8], controls=deck, panels_and_prints=marks),
    rear_panel=dict(controls=ports, prints=[]),
    front_panel=dict(controls=[], prints=[]),
    internals={},
    models_3d=dict(imported=None),
    io=m(
        "USB A and C media, USB C computer, Ethernet, stereo analog RCA, digital RCA, IEC, NFC",
        src=main,
    ),
    reference_files=[main, photo, front, rear, dim, side],
    reference_links=["https://alphatheta.com/en/product/player/cdj-3000x/"],
    gaps=[
        "No electronic assembly or internal wiring.",
        "Concealed mounts, tilt, well depths, materials and cap height approximated.",
    ],
)


# 1034 x 1471 crop resampled from the press photograph at nominal 3px/mm.
def pos(u, v):
    return round((u + 0.5) * 344.6 / 1034, 2), round((v + 0.5) * 490.4 / 1471 - 66.6, 2)


def ctrl(k, t, title, u, v, h, style, **kw):
    x, y = pos(u, v)
    section = k.split(".")[0]
    deck.append(
        dict(
            id=k,
            type=t,
            name=title,
            section=section,
            surface="top",
            x=x,
            y=y,
            h=h,
            style=style,
            conf=conf(),
            src=photo,
            **kw,
        )
    )


def text(s, u, v, w=24, h=3.35):
    x, y = pos(u, v)
    for i, line in enumerate(s.split("|")):
        yy = y + (h + 0.15) * i
        marks.append(
            dict(
                kind="printed_text",
                text=line,
                rect=[
                    round(x - w / 2, 2),
                    round(yy - h / 2, 2),
                    round(x + w / 2, 2),
                    round(yy + h / 2, 2),
                ],
                text_size=h,
            )
        )


def line(a, b, c, d):
    x, y = pos(a, b)
    u, v = pos(c, d)
    marks.append(
        dict(
            kind="printed_fill",
            rect=[x - 0.16, y - 0.16, u + 0.16, v + 0.16],
            color="#c8c8cc",
        )
    )


def key(k, title, x, y, w, d, label=None, light=None, h=1.7, style="text", **kw):
    ctrl(
        k,
        "button",
        title,
        x,
        y,
        h,
        style,
        w=w,
        d=d,
        shape="rounded_rect",
        corner_r=0.95,
        cap_text=label,
        **(dict(light=light) if light else {}),
        **kw,
    )


def disc(k, title, x, y, dia, h=1.86, style="chrome_cap", **kw):
    ctrl(k, "button", title, x, y, h, style, dia=dia, shape="round", **kw)


white = "#f8f8fb"
blue = "#4478ff"
amber = "#ffc02b"
tilt = 12.6
ctrl(
    "hood.display",
    "display",
    "10.1-inch colour touch display",
    516.5,
    321.5,
    0.93,
    "lcd_touch_tilted",
    w=245,
    d=163.14,
    tilt_deg=tilt,
    raise_mm=1.97,
    screen=dict(x=172.3, y=40.4, w=217.2, d=135.58, plan_y0=-25.76, plan_y1=106.56),
    housing=dict(
        w=259.3, d=191.1, plan_x0=42.65, plan_x1=301.95, plan_y0=-66.6, plan_y1=124.5
    ),
    plan=dict(x0=49.8, x1=294.8, y0=-39.2, y1=120),
    diagonal_in=m(10.1, src="raw/pages/alphatheta_html-manual_en_Specifications.txt"),
)
for j, (k, word) in enumerate(
    [
        ("source", "SOURCE"),
        ("browse", "BROWSE"),
        ("tag_list", "TAG LIST"),
        ("playlist", "PLAYLIST"),
        ("search", "SEARCH"),
        ("menu", "MENU"),
    ]
):
    key(
        "hood." + k,
        word,
        235 + 112.6 * j,
        60.1,
        29.22,
        7.25,
        word,
        white if j in (0, 5) else blue,
        1.4,
    )
for k, x, y, t in [
    ("back", 917, 283, "BACK"),
    ("tag_track", 965, 283, "TAG TRACK\n/ REMOVE"),
    ("track_filter", 917, 472, "TRACK\nFILTER\n− EDIT"),
    ("shortcut", 965, 472, "SHORT\nCUT"),
]:
    key("wing." + k, t.replace("\n", " "), x, y, 14.83, 15.43, t, white, 1.62)
ctrl(
    "wing.rotary_selector",
    "encoder",
    "Rotary selector",
    941.4,
    376.4,
    10.51,
    "encoder_large_ring knurled",
    dia=18.45,
    ring_dia=33.34,
    shape="round",
)
for i, y, kind in [(1, 268, "usb_a"), (2, 408, "usb_c")]:
    ctrl(f"media.usb{i}", "socket", f"USB {i}", 53.5, y, 1.32, kind, w=22.21, d=21.87)
    key(
        f"media.usb{i}_stop",
        "Stop USB " + str(i),
        53.5,
        y + 55.45,
        8.14,
        2.39,
        None,
        None,
        1.32,
        "dark",
    )
    text(f"USB {i}", 53.5, y - 52, 20, 3.57)
    text("5 V — 1 A" if i == 1 else "5 V — 1.5 A", 53.5, y - 40.6, 21, 2.87)
    text("— STOP", 53.5, y + 42.4, 16, 3)
key("media.quantize", "Quantize", 53.5, 514.9, 14.64, 6.6, "QUANTIZE", "#ff5544")
key("media.slip", "Slip", 53.5, 556.2, 14.64, 6.6, "SLIP", "#ff5544")
key(
    "hotcue.call_delete",
    "Hot cue call delete",
    53.5,
    617,
    21.8,
    11.82,
    None,
    None,
    1.6,
    "call_key",
)
text("• CALL / DELETE", 53.5, 588.6, 24, 2.85)
text("HOT CUE", 516.5, 587.7, 20, 3.64)
for a, b in [(171, 485), (548, 861)]:
    line(a, 587.7, b, 587.7)
line(102, 617, 156, 617)
for i, color in enumerate(
    (
        "#fc5355",
        "#2dc6fb",
        "#bcff43",
        "#ffb6ca",
        "#14e54c",
        "#ffbb31",
        "#2c54ff",
        "#f2fe52",
    )
):
    u = 203 + 89.58 * i
    v = 617.1
    x, y = pos(u, v)
    name = chr(ord("A") + i)
    key(
        "hotcue." + name.lower(),
        "Hot cue " + name,
        u,
        v,
        21.3,
        12.52,
        None,
        color,
        2.22,
        "hot_cue",
        cap_color="#222225",
        letter=dict(text=name, x=x - 7.02, y=y - 2.33, h=2.58),
        bar=dict(x0=x - 8.09, x1=x + 8.09, y0=y + 3.13, y1=y + 3.95),
    )
for keyname, title, u, digit in [("in", "IN/CUE", 53.6, 4), ("out", "OUT", 130.6, 8)]:
    disc("loop." + keyname, title, u, 691, 15.42, 2.33, "amber_ring", light=amber)
    text(title, u, 655.5, 21, 3.76)
    text(keyname.upper() + " ADJUST", u, 728.9, 17.5, 2.65)
    disc(
        "loop.beat" + str(digit),
        str(digit) + " beat loop",
        u,
        770.8,
        11.72,
        2.12,
        "round_text",
        cap_text=str(digit),
        light=amber,
    )
    text("1/2X" if digit == 4 else "2X", u, 799, 9, 2.75)
disc(
    "loop.reloop", "Reloop", 221.8, 691.2, 11.62, 2.35, light="#ffb21e", bezel_dia=16.64
)
text("RELOOP/EXIT", 221.8, 655.8, 28, 3.62)
text("LOOP", 325, 691.3, 18)
text("BEAT LOOP", 216, 770.7, 25)
for u, v, x in [
    (85, 691, 100),
    (161, 691, 192),
    (251, 691, 306),
    (77, 771, 107),
    (154, 771, 185),
    (673, 691, 691),
    (728, 691, 747),
    (799, 691, 811),
]:
    line(u, v, x, v)
text("BEAT|JUMP", 92, 837, 9.42, 3.18)
for k, u, sign in [("back", 53.6, "left"), ("fwd", 130.55, "right")]:
    key(
        "beatjump." + k,
        "Beat jump " + k,
        u,
        841.7,
        14.43,
        11.75,
        None,
        None,
        2.08,
        "icon",
        cap_icon="arrow_" + sign,
        cap_color="#212124",
    )
ctrl(
    "transport.direction",
    "paddle_lever",
    "Slip reverse and reverse",
    58.3,
    943.5,
    13.6,
    "direction_lever",
    w=12.9,
    d=4.45,
    positions=["SLIP REV", "FWD", "REV"],
    position=1,
)
text("SLIP REV", 113.5, 925.6, 15.52, 3.45)
text("FWD", 113.5, 944, 15, 3.55)
text("REV", 113.5, 962, 13, 3.55)
for k, v, title, icons in [
    ("track_search", 1055.7, "TRACK SEARCH", ("prev", "next")),
    ("search", 1136, "SEARCH", ("rew", "ffw")),
]:
    text(title, 85, v - 37.1, 32, 3.54)
    for suffix, u, icon in zip(("back", "fwd"), (55.1, 114.8), icons):
        disc(
            "transport." + k + "_" + suffix,
            title + " " + suffix,
            u,
            v,
            13.55,
            2.18,
            cap_icon=icon,
            icon_color=white,
        )
for k, v, light, ink in [
    ("cue", 1250.7, amber, dict(cap_text="CUE")),
    ("play", 1388.2, "#27fa5e", dict(cap_icon="play_pause")),
]:
    disc(
        "transport." + k,
        "Cue" if k == "cue" else "Play and pause",
        85,
        v,
        36.1,
        2.02,
        "transport_metal_cap",
        light=light,
        **ink,
    )
for k, u, v, word in [
    ("vinyl_speed", 953, 617, "VINYL SPEED|ADJUST"),
    ("jog_feel", 790.3, 779, "JOG FEEL"),
]:
    ctrl(
        "right." + k,
        "knob",
        word.replace("|", " "),
        u,
        v,
        10.48 if k == "vinyl_speed" else 9.34,
        "knob chrome_top pointer",
        dia=11.94,
        shape="round",
        scale=dict(ticks=0),
    )
    text(word, u, v - (51 if k == "vinyl_speed" else 35.3), 27, 3.52)
text("LIGHT", 769.6, 809, 11, 2.36)
text("HEAVY", 812.4, 809, 11, 2.36)
text("CUE/LOOP|CALL", 682.4, 655.2, 22, 3.53)
for k, u, sign in [("back", 655, "left"), ("fwd", 709.7, "right")]:
    disc(
        "right.cue_loop_call_" + k,
        "Cue loop call " + k,
        u,
        691,
        8.77,
        1.82,
        cap_icon="arrow_" + sign,
        icon_color=white,
    )
for k, u, dia in [("delete", 774, 10.56), ("memory", 828.8, 8.85)]:
    disc("right." + k, k.capitalize(), u, 691, dia, 2.17, "dark_dome")
    text(k.upper(), u, 656, 18, 3.49)
ctrl(
    "right.vinyl_cdj_indicator",
    "led_meter",
    "Vinyl and CDJ lamps",
    929,
    691,
    0.32,
    "indicator_words",
    leds=dict(count=2),
    w=16.2,
    d=11.52,
    words=[
        dict(text="VINYL", y=160.55, color=blue),
        dict(text="CDJ", y=166.55, color=amber),
    ],
)
for k, word, u, v, w, d, col in [
    ("jog_mode", "JOG\nMODE", 983, 691.1, 14.35, 11.3, white),
    ("beat_sync", "BEAT\nSYNC", 923.1, 779, 14.35, 11.3, white),
    ("master", "MASTER", 983, 779, 14.35, 11.3, amber),
    ("key_sync", "KEY SYNC", 953, 828, 20.1, 7.3, blue),
]:
    key("right." + k, word.replace("\n", " "), u, v, w, d, word, col, 2.12)
text("— INST. DOUBLES", 953, 741, 34, 3)
disc("right.tempo_range", "Tempo range", 953, 927.8, 8.95)
text("TEMPO", 953, 894.6, 21, 3.5)
text("±6 / ±10 / ±16 / WIDE", 953, 905.6, 30, 2.78)
disc("right.master_tempo", "Master tempo", 953, 1000, 8.95, light="#ff251d")
text("MASTER|TEMPO", 953, 966, 18, 3.34)
disc("right.tempo_reset", "Tempo reset", 860.4, 1228.45, 9.2, 1.68, "dark_dome")
text("TEMPO|RESET", 860, 1187.3, 18, 3)
ctrl(
    "right.tempo_reset_indicator",
    "led_meter",
    "Zero light",
    895.6,
    1228.4,
    0.22,
    "indicator_bar",
    leds=dict(count=1),
    w=5,
    d=1.6,
    light=white,
)
x, y = pos(953, 1228.45)
ctrl(
    "right.tempo",
    "pitch_fader",
    "Tempo",
    953,
    1228.45,
    10.1,
    "pitch_100",
    shape="slot",
    orientation="vertical",
    travel_mm=100,
    slot=dict(x=x, y0=y - 53.2, y1=y + 53.2, w=2.04),
    cap=dict(w=17.47, d=19.84, h=10.1, finish="black ribbed pitch grip"),
    well=dict(rect=[x - 12.18, y - 64.2, x + 12.18, y + 64.2]),
    scale=dict(ticks=51, pitch_mm=2),
)
for v, s in [(1078, "−"), (1228, "0"), (1378, "+")]:
    text(s, 909.6, v, 4, 3.53)
ctrl(
    "jog.wheel",
    "jog_wheel",
    "Jog wheel with in-jog display",
    516.6,
    1042,
    17.77,
    "jog_scalloped_display",
    dia=205.2,
    top_dia=172.1,
    recess_dia=220.8,
    display_dia=49.87,
    scallop=dict(count=24, len_mm=17.1, wid_mm=12.53, r_mm=94.26, first_deg=0),
    bumps=dict(
        first_deg=7.52,
        rings=[dict(r=89.1, da=-1.44), dict(r=94.26, da=0), dict(r=99.27, da=1.56)],
    ),
    display_window=dict(dark_disc_dia=68.9),
    centre_print=dict(
        legends=[
            dict(text=word, deg=angle, color=clr)
            for word, angle, clr in [
                ("MODE", -90, white),
                ("SLIP", -132, "#fa4244"),
                ("VINYL", -46, blue),
                ("SYNC", 134, white),
                ("BEAT SYNC", 90, white),
                ("MASTER", 43, amber),
            ]
        ]
    ),
)
A["rear_panel"]["prints"] = [
    dict(
        kind="screws",
        points_x_rear_view_z=[
            [x, 73.1] for x in (60.34, 105, 149.71, 194.2, 239.28, 283.74)
        ]
        + [[x, 48.14] for x in (68.8, 139.7, 157.8, 227.53, 269.7)]
        + [[x, 57.2] for x in (92.3, 128.42)],
        dia=6.34,
    )
]


def port(k, title, x, z, w, style, d=None, h=0.65, t="socket"):
    ports.append(
        dict(
            id="rear." + k,
            section="rear",
            type=t,
            surface="rear",
            name=title,
            label=title,
            x=round(344.6 - x, 2),
            x_rear_view=x,
            z=z,
            conf=conf(),
            style=style,
            in_bay=True,
            protrude=h,
            src=rear,
            **(dict(w=w, hgt=d, d=d) if d else dict(dia=w)),
        )
    )


port("power", "Power", 28.8, 49.03, 16.14, "rubber", 11.6, 2.43, "button")
port("audio_out_r", "Audio out R", 85.25, 50.1, 12.96, "rca_gold_red", h=6.54)
port("audio_out_l", "Audio out L", 99.43, 50.1, 12.96, "rca_gold_white", h=6.54)
port("digital_out", "Digital out", 121.21, 50.1, 12.96, "rca_gold_orange", h=6.54)
port("link", "Link", 177.97, 50.17, 17.92, "rj45", 15.46)
port("usb_c", "Computer", 252.2, 39.1, 11.29, "usb_c", 5.3)
port("ac_in", "AC IN", 103.68, 19.9, 29.94, "iec_c14_blue", 21.75, 2.15)
port("kensington", "Lock slot", 223.87, 19.61, 7.08, "kensington", 3.74)
A["front_panel"]["controls"] = [
    dict(
        id="front.nfc",
        section="front",
        type="indicator",
        name="NFC touch area",
        surface="front",
        x=172.3,
        z=62.07,
        w=18.6,
        hgt=18.6,
        style="contactless",
        src=front,
        conf=conf(),
        protrude=0.16,
    )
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
print(len(deck), "top", len(ports), "rear")
