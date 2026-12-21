"""DRI1396B pages 13 and 15. Coordinates below are mm from the rear of
the elevated display. Translate by the plate setback before export.
"""

from pathlib import Path
from math import cos, radians
import json, subprocess, sys

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/XDJ-1000MK2_DRI1396B_operating-instructions_en.pdf"
top = main + "#page=13"
back = main + "#page=15"
spec = "raw/pages/pioneerdj_specifications_wayback_20161129.txt"
photo = "raw/photos-official/pioneerdj_media_xdj-1000mk2-main_wayback2019.jpg"
back_photo = "raw/photos-official/pioneerdj_media_xdj-1000mk2-rear_wayback2019.jpg"
angle = 11.34
tilt = cos(radians(angle))
R = 21.4
D = 361.10
H = 87.48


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
    id="xdj-1000mk2",
    generated="2026-12-20",
    identity=dict(
        brand="Pioneer DJ",
        model="XDJ-1000MK2",
        maker="Pioneer DJ Corporation",
        category="professional DJ multi player (club media player)",
        decks=1,
        year_released=m(2016, "pub", "raw/pages/newsmk2_pioneerdj.com.txt"),
        naming="Club media player without branding",
    ),
    coordinate_system=dict(
        units="mm",
        top="rear left of plate toward listener. Negative Y on elevated screen",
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
            width_mm=m(305), depth_mm=m(382.5), height_mm=m(110), weight_kg=m(3.7)
        ),
        measured=dict(
            top_width_mm=m(305),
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
                [305, 0],
                [305, D - 10.5],
                [294.5, D],
                [251.6, D],
                [250.1, D - 1.4],
                [54.7, D - 1.4],
                [53.3, D],
                [10.5, D],
                [0, D - 10.5],
            ],
        ),
        feet=dict(
            height_mm=m(25.52, "drw", back),
            diameter_mm=m(59.6, "drw", back),
            centres_mm=[dict(x=x, y=y) for x in [36.37, 268.53] for y in [38, 324]],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#1e1f21", top_color="#252527"),
    ),
    materials=dict(
        plate=m("Graphite flat plate, textured jog inset", "photo", photo),
        knobs=m("Fluted polymer with metal insert", "photo", photo),
    ),
    specs=dict(
        audio=m("24 bit / 48 kHz", "pub", "raw/pages/newsmk2_pioneerdj.com.txt"),
        jog_mm=m(206),
        display_inches=m(7),
    ),
    top_panel=dict(size_mm=[305, D], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    io=m("Analogue and digital output, USB A/B, LINK"),
    models_3d=dict(imported=None),
    reference_files=[main, photo, back_photo, spec],
    gaps=[
        "Panel inclination, dial profiles, well depths and switch travel estimated.",
        "No internal electronics or USB host logic.",
    ],
)


def y0(y):
    return round(y - R, 3)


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


# DRI1396B p13 paths 7, 22–23, 29–33 and 2589–2593.
control(
    "hood.display",
    "display",
    "Touch display",
    152.47,
    67.02,
    0.95,
    "lcd_touch_tilted",
    w=164,
    d=round(97.58 / tilt, 3),
    tilt_deg=angle,
    screen=dict(
        x=152.46,
        y=y0(69.05),
        w=152.62,
        d=round(82.29 / tilt, 3),
        plan_y0=y0(27.905),
        plan_y1=y0(110.195),
    ),
    plan=dict(x0=70.47, x1=234.47, y0=y0(18.23), y1=y0(115.81)),
    housing=dict(w=264.85, d=118.66),
)
control(
    "hood.usb_port",
    "socket",
    "USB storage",
    49.52,
    39.1,
    1.1,
    "usb_cover",
    w=20.1,
    d=19.34,
)
button("hood.usb_stop", "USB stop", 49.49, 73.8, 9.22, h=0.98, bezel_dia=12.47)
button("hood.time_mode", "Time mode", 49.48, 92.78, 8.31, h=1.08)
button("hood.quantize", "Quantize", 49.56, 108.63, 8.19, h=1.1, light="#ec1822")
led("hood.standby", "Standby", 264.58, 18.11, 1.64, 1.64, "#dc2929")
for key, name, x, y in [
    ("back", "Back", 248.47, 44.61),
    ("tag_track", "Tag track", 262.97, 44.61),
    ("track_filter", "Track filter", 248.47, 93.14),
    ("shortcut", "Shortcut", 262.97, 93.14),
]:
    rect("wing." + key, name, x, y, 13.54, 16.89, style="wing")
    deck[-1].update(src=photo, conf=conf("photo"))
control(
    "wing.rotary_selector",
    "encoder",
    "Browse selector",
    255.88,
    68.88,
    10.81,
    "knurled",
    dia=18.06,
    ring_dia=34.4,
    shape="round",
)
# Three left loop actuators, directional switch, search pairs and spun keys.
for k, x, label in [
    ("in", 23.03, "IN / 4 BEAT"),
    ("out", 48.52, "OUT"),
    ("reloop", 79.02, "RELOOP / EXIT"),
]:
    button(
        "loop." + k,
        label,
        x,
        142.66,
        13.7 if k != "reloop" else 8.13,
        "lit_dome" if k != "reloop" else "chrome_cap",
        1.52,
        light="#ffac28",
        bezel_dia=17.59,
    )
    text(label, x, 130.46, 23, 3.18)
    if k != "reloop":
        text(k.upper() + " ADJUST", x, 154.7, 19, 2.71)
text("LOOP", 63.57, 136.65, 11)
rect(
    "transport.direction",
    "Reverse",
    23.03,
    189.13,
    14.75,
    8.75,
    "REV",
    "#ef3236",
    "lightbox",
    1.33,
)
text("DIRECTION", 23.03, 177.26, 23, 3.25)
for kind, y, codes in [
    ("track_search", 235.61, ["prev", "next"]),
    ("search", 261.09, ["rew", "ffw"]),
]:
    text(kind.upper().replace("_", " "), 23.03, y - 11.65, 29, 3.37)
    for n, x, code in zip(["back", "fwd"], [14.54, 31.53], codes):
        button(
            "transport." + kind + "_" + n,
            kind.replace("_", " ").title() + " " + n,
            x,
            y,
            12.5,
            cap_icon=code,
            icon_color="#e2e3e6",
        )
for k, y, col in [("cue", 300.07, "#ffae38"), ("play", 344.05, "#76fc39")]:
    button(
        "transport." + k,
        k.title(),
        23.03,
        y,
        33.08,
        "transport_metal_cap",
        1.83,
        light=col,
    )
text("PLAY / PAUSE", 23.03, 325.86, 27, 3.23)
control(
    "right.vinyl_speed",
    "knob",
    "Touch / Release",
    282.24,
    142.77,
    14.9,
    "speed",
    dia=13.98,
)
text("VINYL SPEED ADJUST", 247.53, 142.77, 39, 3.3)
text("TOUCH / RELEASE", 282.24, 130.8, 29, 3.06)
rect(
    "right.jog_mode",
    "Jog mode",
    282.25,
    169.7,
    13.73,
    7.88,
    "VINYL",
    "#5d90fa",
    "lightbox",
    0.79,
)
text("JOG MODE", 255.1, 169.7, 22, 3.29)
button(
    "right.tempo_range", "Tempo range", 282.39, 197.63, 8.45, h=1.48, bezel_dia=10.29
)
text("TEMPO", 282.39, 185, 18, 3.38)
text("±6 / ±10 / ±16 / WIDE", 282.39, 189.5, 30, 2.84)
button(
    "right.master_tempo",
    "Master tempo",
    282.39,
    217.62,
    8.45,
    h=1.48,
    bezel_dia=10.29,
    light="#ef2024",
)
text("MASTER TEMPO", 282.39, 209.64, 30, 3.1)
control(
    "right.tempo",
    "pitch_fader",
    "Tempo",
    282.44,
    296.63,
    10.42,
    "pitch",
    w=16.87,
    d=18.87,
    slot=dict(x=282.44, w=2.3, y0=y0(243.37), y1=y0(349.89)),
    cap=dict(w=16.87, d=18.87, h=10.42, finish="black"),
    orientation="vertical",
    travel_mm=100,
    travel_conf=m(100, "drw", top),
)
text("TEMPO", 282.44, 354.65, 17, 3.42)
control(
    "jog.wheel",
    "jog_wheel",
    "Jog wheel with position indicator",
    152.46,
    247.6,
    17.8,
    "cdj",
    dia=206,
    recess_dia=215.88,
    top_dia=170.98,
    display_dia=50.6,
    display_window=dict(
        dark_disc_dia=81.08,
        pixel_z_mm=m(
            6.09,
            "est",
            "raw/photos-official/pioneerdj_media_xdj-1000mk2-angle_wayback2019.jpg",
        ),
    ),
    centre_print=dict(legends=[]),
    scallop=dict(count=24, first_deg=7.5, len_mm=16.2, wid_mm=12.8, r_mm=95.2),
    bumps=dict(
        count=72,
        first_deg=0,
        rings=[dict(r=90, da=-1.6), dict(r=95, da=0), dict(r=99.52, da=1.56)],
    ),
)
text("REV", 69.1, 340.16, 10.8)
text("FWD", 235.82, 340.16, 10.8)


def rear(k, label, x, z, dia, style, depth=1, typ="socket", hgt=None):
    A["rear_panel"]["controls"].append(
        dict(
            id="rear." + k,
            name=label,
            label=label,
            surface="rear",
            section="rear",
            type=typ,
            x=round(305 - x, 2),
            x_rear_view=x,
            z=z,
            style=style,
            src=back,
            conf=conf(),
            protrude=depth,
            **(dict(dia=dia) if not hgt else dict(w=dia, hgt=hgt)),
        )
    )


rear("power", "Power", 39.67, 49.85, 16, "rocker", 3.34, "switch", 12)
for n, x, col in [
    ("out_r", 88.53, "red"),
    ("out_l", 102.13, "white"),
    ("digital", 120.35, "orange"),
]:
    rear(n, n.replace("_", " ").title(), x, 49.17, 10, "rca_" + col, 3.9)
rear("link", "Link", 142.95, 49.84, 15.71, "rj45", 0.97, hgt=13.35)
rear("usb", "USB", 194.96, 47.86, 12.36, "usb_b", 0.84, hgt=11.32)
rear("ac", "AC IN", 90.94, 25.35, 20.36, "iec c8", 1.21, hgt=12.54)
rear("lock", "Lock", 231.7, 25.87, 3.26, "kensington", 0.38, hgt=7.15)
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
