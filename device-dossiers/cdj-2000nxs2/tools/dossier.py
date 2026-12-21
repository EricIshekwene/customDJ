"""DRI1290A pages 13 and 16. Coordinates below are mm from the rear of
the elevated display. Translate by the plate setback before export.
"""

from pathlib import Path
from math import cos, radians
import json, subprocess, sys

base = Path(__file__).resolve().parents[1]
main = "raw/manuals/alphatheta_CDJ_2000NXS2_DRI1290A_manual.pdf"
top = main + "#page=13"
back = main + "#page=16"
spec = "raw/pages/wb_spec.txt"
photo = "raw/photos-official/pioneer_cdj-2000nxs2-main.jpg"
back_photo = "raw/photos-official/pioneer_cdj-2000nxs2-back.png"
angle = 11.03
tilt = cos(radians(angle))
R = 17.68
D = 396.72
H = 87.22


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
    id="cdj-2000nxs2",
    generated="2026-12-20",
    identity=dict(
        brand="Pioneer DJ",
        model="CDJ-2000NXS2",
        maker="Pioneer DJ Corporation",
        category="professional DJ multi player (club media player)",
        decks=1,
        year_released=m(2016, "pub", "raw/pages/pdj_news1.txt"),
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
            width_mm=m(320), depth_mm=m(414.4), height_mm=m(113.2), weight_kg=m(5.7)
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
            shape="front_cutout",
            corner_radius_mm=m(3, "drw", top),
            points=[
                [0, 0],
                [320, 0],
                [320, D],
                [250, D],
                [244, D - 9],
                [76, D - 9],
                [70, D],
                [0, D],
            ],
        ),
        feet=dict(
            height_mm=m(31.4, "drw", back),
            diameter_mm=m(64.1, "drw", back),
            centres_mm=[dict(x=x, y=y) for x in [36, 284] for y in [39, 353]],
            conf=conf("est"),
            src=back,
        ),
        engine=dict(body_color="#1e1f21", top_color="#252527"),
    ),
    materials=dict(
        plate=m("Satin side bars, black brushed centre strip", "photo", photo),
        knobs=m("Fluted polymer with metal insert", "photo", photo),
    ),
    specs=dict(audio=m("24 bit / 96 kHz"), jog_mm=m(206), display_inches=m(7)),
    top_panel=dict(size_mm=[320, D], controls=deck, panels_and_prints=marks),
    front_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    io=m("Analogue and digital output, USB A/B, SD card, optical drive, LINK"),
    models_3d=dict(imported=None),
    reference_files=[main, photo, back_photo, spec],
    gaps=[
        "Panel inclination, dial profiles, well depths and switch travel estimated.",
        "No internal electronics or optical drive mechanism.",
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


# Drawings 108–114. The 7-inch viewing area is smaller than the glass.
control(
    "hood.display",
    "display",
    "Touch display",
    160,
    81.8,
    0.61,
    "lcd_touch_tilted",
    w=160.8,
    d=round(95.54 / tilt, 3),
    tilt_deg=angle,
    screen=dict(
        x=160, y=y0(80.65), w=152.6, d=83.9, plan_y0=y0(39.53), plan_y1=y0(121.77)
    ),
    plan=dict(x0=79.6, x1=240.4, y0=y0(34.03), y1=y0(129.57)),
    housing=dict(w=230, d=137),
)
for key, x, s in [
    ("browse", 106.23, "BROWSE"),
    ("tag_list", 142.27, "TAG LIST"),
    ("info", 178.29, "INFO"),
    ("menu", 213.61, "MENU"),
]:
    rect("hood." + key, s, x, 21.94, 29, 7.55, s, "#cfee66", "soft_key")
for key, y in [
    ("source", 22.67),
    ("link", 37.62),
    ("usb", 51.94),
    ("sd", 66.62),
    ("disc", 81.1),
]:
    rect(
        "hood." + key,
        key.title(),
        62.32,
        y,
        13.92,
        6.6,
        key.upper(),
        "#4aaff9" if key == "link" else "#c9f153",
        "soft_key",
    )
for n, y in [("time_mode", 101.21), ("quantize", 118.72)]:
    button(
        "hood." + n,
        n.title(),
        62.33,
        y,
        7.25,
        h=0.72,
        light="#ec1822" if n == "quantize" else None,
    )
for n, s, x, y in [
    ("back", "Back", 250.8, 42.65),
    ("tag_track", "Tag track", 265.4, 42.65),
    ("track_filter", "Track filter", 250.8, 89.2),
    ("shortcut", "Shortcut", 265.4, 89.2),
]:
    rect("wing." + n, s, x, y, 12.72, 15.75, style="wing")
control(
    "wing.rotary_selector",
    "encoder",
    "Browse selector",
    257.8,
    65.93,
    10.22,
    "knurled",
    dia=18.4,
    ring_dia=34.2,
    shape="round",
)
control(
    "media.usb_port",
    "socket",
    "USB storage",
    15.45,
    33.54,
    1.19,
    "usb_a",
    w=19.27,
    d=17.1,
)
control("media.sd_slot", "socket", "SD card", 23, 70.75, 0.98, "sd", w=35, d=18.9)
button("media.usb_stop", "USB stop", 33.95, 47.11, 7.1)
text("USB", 34, 35.4, 8, 2.75)
text("STOP", 34, 39.2, 10, 2.7)
text("5V  2.1A", 15.5, 46, 16, 2.65)
text("SD", 26, 87.3, 9)
text("HOT CUE", 23, 101.4, 21, 3.5)
for i, y in enumerate([109.96, 135.31, 159.75, 184.8]):
    label = "ABCD"[i]
    rect(
        "hotcue." + label.lower(),
        "Hot cue " + label,
        23,
        y,
        22.5,
        12.6,
        color=["#eb3233", "#7dfafa", "#edda44", "#4c9be1"][i],
        style="cue_frame",
        h=2.82,
    )
    text(label, 8.75, y, 3.5)
    text("EFGH"[i], 37.2, y, 3.5)
text("CALL / DELETE", 23, 200.8, 26, 2.9)
for k, x in [("back", 10), ("fwd", 36)]:
    button("hotcue.bank_" + k, "Cue bank " + k, x, 209.76, 7.4, light="#48a9ff")
rect("hotcue.call_delete", "Call or delete", 23, 209.76, 7.5, 9, style="dark", h=2.3)
text("BANK", 23, 218.7, 11)
text("DIRECTION", 23, 226.6, 21)
control(
    "transport.direction",
    "paddle_lever",
    "Direction",
    17.54,
    239.62,
    12.3,
    "direction_lever",
    w=14.7,
    d=7.35,
)
for s, y in [("SLIP", 231.8), ("REV", 235.3), ("FWD", 239.8)]:
    text(s, 36, y, 9, 2.7)
led("transport.reverse", "Reverse indicator", 36, 246.87, 10.9, 4.8, "#ea3830")
for kind, y, codes in [
    ("track_search", 276.89, ["prev", "next"]),
    ("search", 303.71, ["rew", "ffw"]),
]:
    text(kind.upper().replace("_", " "), 23, y - 11.6, 29, 3.4)
    for n, x, code in zip(["back", "fwd"], [13.06, 33.34], codes):
        button(
            "transport." + kind + "_" + n,
            kind.title() + " " + n,
            x,
            y,
            12.96,
            cap_icon=code,
            icon_color="#ffb03b",
        )
for key, y, col in [("cue", 342.05, "#ff8d32"), ("play", 388.06, "#41df21")]:
    button(
        "transport." + key,
        key.title(),
        23,
        y,
        36.9,
        "transport_metal_cap",
        1.83,
        light=col,
    )
text("PLAY / PAUSE", 23, 366.3, 27, 3.2)
for n, s, x in [("in", "IN / CUE", 58.36), ("out", "OUT", 84.21)]:
    button(
        "loop." + n,
        "Loop " + n,
        x,
        155.55,
        13.22,
        "lit_dome",
        1.55,
        light="#ffa32a",
        bezel_dia=17.95,
    )
    text(s, x, 144.3, 19, 3.5)
    text(n.upper() + " ADJUST", x, 167, 21, 2.85)
button("loop.reloop", "Reloop", 115.13, 155.55, 8.13, light="#ff8031", bezel_dia=16.79)
text("RELOOP / EXIT", 115.1, 144.3, 27, 3.35)
text("LOOP", 100, 150.55, 12, 3.1)
button(
    "loop.beat4", "Four beat loop", 59, 180.2, 10.3, "dark_dome", bezel_ring_dia=11.2
)
text("4 / 8 BEAT", 59, 173.2, 21, 3.25)
text("LOOP CUTTER", 59, 188.8, 20, 2.85)
button("media.slip", "Slip", 59, 200.1, 8.48, light="#ed2524")
text("SLIP", 59, 193.7, 11, 3.1)
for n, x, code in [("back", 207.35, "arrow_left"), ("fwd", 225.42, "arrow_right")]:
    button(
        "right.cue_loop_call_" + n,
        "Cue or loop " + n,
        x,
        155.41,
        7.4,
        cap_icon=code,
        icon_color="#ffae38",
    )
text("CUE / LOOP", 216.38, 144.7, 23, 3.25)
text("CALL", 216.4, 150.4, 11)
text("1/2X    LOOP    2X", 216.4, 163.6, 27, 2.8)
for n, x in [("delete", 247.38), ("memory", 265.64)]:
    button(
        "right." + n,
        n.title(),
        x,
        155.4,
        7.8,
        h=1.19 if n == "delete" else 1.82,
        bezel_dia=12.6 if n == "delete" else 9.3,
    )
    text(n.upper(), x, 144.7, 16.7, 3.18)
button("right.eject", "Disc eject", 297.07, 54.3, 14.1, "eject", 2.1, bezel_dia=21.5)
text("DISC EJECT", 297.07, 39.8, 22)
text("STANDBY", 297.6, 29.6, 21, 2.6)
led("right.standby", "Standby lamp", 297.6, 33.3, 1.46, 1.46, "#db3535")
for k, label, y in [
    ("vinyl_speed", "TOUCH / BRAKE", 120.21),
    ("release", "RELEASE / START", 148.09),
]:
    control("right." + k, "knob", label, 297, y, 15, "speed", dia=13.26)
    text(label, 297, y - 11.1, 28, 3.07)
text("VINYL", 297, 99.9, 15, 3.2)
text("SPEED ADJUST", 297, 103.8, 26, 3.2)
control(
    "right.jog_adjust",
    "knob",
    "Jog adjust",
    251.46,
    183.79,
    8.08,
    "knob chrome_top pointer",
    dia=14.44,
)
text("JOG ADJUST", 251.46, 169.7, 26, 3.4)
text("LIGHT", 241.2, 191.8, 8, 2.47)
text("HEAVY", 262, 191.8, 9, 2.47)
for s, y, col in [("VINYL", 171.66, "#526aff"), ("CDJ", 179.26, "#acdb48")]:
    led("right." + s.lower() + "_indicator", s, 286.34, y, 13, 4.8, col)
rect(
    "right.jog_mode",
    "Jog mode",
    305.11,
    175.46,
    14.22,
    11.71,
    "JOG\nMODE",
    style="text",
)
for n, x in [("beat_sync", 286.82), ("master", 307.09)]:
    button(
        "right." + n,
        n.title(),
        x,
        207,
        12.45,
        "sync",
        2.2,
        cap_text="SYNC" if n == "beat_sync" else "MASTER",
    )
text("BEAT SYNC", 297, 190.8, 24, 3.7)
text("INST. DOUBLES", 297, 195.5, 26)
button("right.tempo_range", "Tempo range", 296.95, 231.33, 6.9)
text("TEMPO", 297, 219.7, 16, 3.3)
text("±6 / ±10 / ±16 / WIDE", 297, 223.6, 29, 2.7)
button("right.master_tempo", "Master tempo", 297.01, 255.59, 7.71, light="#dc2929")
text("MASTER", 297, 243.5, 19, 3.2)
text("TEMPO", 297, 247.3, 16, 3.2)
button("right.tempo_reset", "Tempo reset", 264.97, 329.55, 6.04, h=0.75, bezel_dia=12)
text("TEMPO", 265, 338.2, 13, 2.6)
text("RESET", 265, 341.1, 12, 2.6)
led(
    "right.tempo_reset_indicator",
    "Tempo reset indicator",
    278.75,
    329.36,
    4.1,
    1.61,
    "#c6e012",
)
control(
    "right.tempo",
    "pitch_fader",
    "Tempo",
    297,
    329.36,
    10.42,
    "pitch",
    w=18,
    d=20,
    slot=dict(x=297, w=2.3, y0=y0(276.1), y1=y0(382.62)),
    cap=dict(w=18, d=20, h=10.42, finish="black"),
    orientation="vertical",
    travel_mm=100,
    travel_conf=m(100, "drw", top),
)
text("TEMPO", 297, 387.4, 17, 3.4)
control(
    "jog.wheel",
    "jog_wheel",
    "Jog wheel with position indicator",
    160,
    270.36,
    17.8,
    "cdj",
    dia=206,
    recess_dia=216.5,
    top_dia=171.3,
    display_dia=40.2,
    display_window=dict(
        dark_disc_dia=79.37,
        pixel_z_mm=m(8.94, "est", "raw/photos-official/pioneer_cdj-2000nxs2-angle.png"),
    ),
    centre_print=dict(legends=[]),
    scallop=dict(count=24, first_deg=0, len_mm=16.3, wid_mm=12.64, r_mm=95.1),
    bumps=dict(
        count=72,
        first_deg=7.5,
        rings=[dict(r=90, da=-1.6), dict(r=94.9, da=0), dict(r=99.52, da=1.55)],
    ),
)
text("REV", 80, 360, 11, 3)
text("FWD", 240, 360, 11, 3)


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


rear("power", "Power", 22.9, 48.56, 16, "rocker", 4.1, "switch", 12.02)
for n, x, col in [
    ("out_r", 68.5, "red"),
    ("out_l", 82.75, "white"),
    ("digital", 102.89, "orange"),
]:
    rear(n, n.upper(), x, 47.9, 9.94, "rca_" + col, 4.2)
rear("link", "Link", 149.5, 46.1, 16.76, "rj45", 1, hgt=12.67)
rear("usb", "USB", 286.2, 52, 11.2, "usb_b", 0.9, hgt=10.1)
rear("ac", "AC IN", 99.14, 16.44, 30.36, "iec_c14", 1.5, hgt=22.36)
A["rear_panel"]["controls"][-1].update(flange_w=48.1, screw_pitch=39.5)
rear("lock", "Lock", 222.4, 13.8, 7, "kensington", 0.45, hgt=3.1)
for n, x, z, w, h, shape in [
    ("disc_slot", 160, 52.3, 121.9, 5.06, "socket"),
    ("eject_pin", 133, 59.9, 2.21, 2.21, "socket"),
    ("disc_light", 160, 65.9, 80.3, 1.43, "indicator"),
]:
    A["front_panel"]["controls"].append(
        dict(
            id="front." + n,
            name=n.replace("_", " ").title(),
            surface="front",
            section="front",
            type=shape,
            x=x,
            z=z,
            face_y=D - 10.15,
            style=n,
            src=back,
            conf=conf(),
            protrude=0.62,
            w=w,
            hgt=h,
        )
    )
# Where the perspective view exposes the height of a cap or the plan key
# centre differs from the manual, keep both the source and the uncertainty.
for q in deck:
    if q["id"] in (
        "hood.browse",
        "hood.info",
        "hood.tag_list",
        "hood.menu",
        "right.eject",
    ):
        q.update(conf=conf("photo"), src=photo)
    if (
        q["id"]
        in (
            "wing.rotary_selector",
            "loop.in",
            "loop.out",
            "right.jog_adjust",
            "right.vinyl_speed",
            "right.release",
            "right.tempo_reset",
            "right.delete",
        )
        or q["style"] == "cue_frame"
    ):
        q["h_check"] = "raw/photos-official/pioneer_cdj-2000nxs2-angle.png"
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
