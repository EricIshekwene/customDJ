"""Measure the compact LC deck from manual 1.4 vector paths."""

from pathlib import Path
import json, subprocess, sys
import pymupdf

base = Path(__file__).resolve().parents[1]
raw = Path.home() / "code/gear-builder-assets/dossiers" / base.name / "raw"
guide = "manuals/LC6000-PRIME-User-Guide-v1.4.pdf"
spec = "raw/" + guide + "#page=54"
top = "raw/" + guide + "#page=6"
rear = "raw/" + guide + "#page=8"
side = "raw/photos-official/serato-side-xl.jpg"
back = "raw/photos-official/serato-reverse-xl.jpg"
photo = "raw/photos-official/serato-top-down-flat-xl.jpg"
doc = pymupdf.open(raw / guide)
paths = doc[5].get_drawings()
# The outside edges in the top view are vertical paths 363 and its reflection.
cx = (paths[4004]["rect"].x0 + paths[4004]["rect"].x1) / 2
Y0 = paths[4004]["rect"].y0
width = 319.5
scale = width / (2 * (paths[363]["rect"].x0 - cx))


def xy(i):
    r = paths[i]["rect"]
    return [
        round(v, 2)
        for v in [
            width / 2 + ((r.x0 + r.x1) / 2 - cx) * scale,
            ((r.y0 + r.y1) / 2 - Y0) * scale,
            r.width * scale,
            r.height * scale,
        ]
    ]


depth = xy(450)[1]


def mm(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf(t="drw"):
    return dict(pos=t, size=t, h="est", tol_mm=dict(pos=0.7, size=0.8, h=1.7))


deck = []
ports = []
A = dict(
    schema_version="1.1",
    id=base.name,
    generated="2026-12-20",
    identity=dict(
        brand="Denon DJ",
        model="LC6000 PRIME",
        maker="Denon DJ",
        category="single player expansion controller",
        decks=1,
        year_released=mm(2021, "photo", "raw/pages/review-djmag-announce.txt"),
        naming="Expansion deck without logos",
    ),
    coordinate_system=dict(
        units="mm",
        top="Rear left of slope. Y toward DJ.",
        rear="X reflected through deck center. Z above desk.",
    ),
    confidence_tags=dict(
        pub="maker specification",
        drw="manual vector plan",
        photo="press photograph",
        est="estimate",
    ),
    body=dict(
        published=dict(
            width_mm=mm(width, "drw", top),
            height_mm=mm(119.5),
            depth_mm=mm(359.5, "drw", top),
            weight_kg=mm(2.83),
            verbatim=mm("359.5 x 319.5 x 119.5 mm (W x D x H)"),
        ),
        measured=dict(
            top_face_width_mm=mm(width, "drw", top),
            top_face_depth_mm=mm(depth, "drw", top),
            top_face_above_desk_mm=mm(90.42, "photo", side),
            top_tilt_deg=mm(0, "est", side),
            rear_plate_mm=dict(recess=mm(21.78, "est", side)),
            screen_hood_mm=dict(tilt_deg=19.05, y0=0, y1=63.58, src=side),
        ),
        silhouette_top=dict(
            shape="rounded_rect", corner_radius_mm=mm(2.4, "photo", photo)
        ),
        feet=dict(
            height_mm=mm(28.3, "photo", side),
            diameter_mm=mm(68.16, "photo", back),
            centres_mm=[
                dict(x=x, y=y) for x in (42.65, 276.85) for y in (46, depth - 42.4)
            ],
            src=side,
            conf=conf("photo"),
        ),
        engine=dict(body_color="#1c1d1f", top_color="#1c1c20"),
    ),
    materials=dict(
        plate=mm("brushed metal", "photo", photo),
        jog=mm("capacitive alloy platter", src=spec),
    ),
    specs=dict(display=mm(89), jog=mm(216)),
    top_panel=dict(size_mm=[width, depth], controls=deck, panels_and_prints=[]),
    rear_panel=dict(controls=ports, prints=[]),
    front_panel=dict(controls=[], prints=[]),
    internals={},
    models_3d=dict(imported=None),
    io=mm("USB-B, 12 V DC"),
    reference_files=["raw/" + guide, spec, side, back, photo],
    reference_links=[
        "https://cdn.inmusicbrands.com/engine/LC6000%20PRIME%20-%20User%20Guide%20-%20v1.4.pdf"
    ],
    gaps=[
        "Maker width/depth appear transposed relative to guide plan and published platter. Physical height by side image differs from nominal. Rear fasteners and inner supports estimated."
    ],
)


def add(i, k, title, t, h, style, **values):
    a, b, c, d = xy(i)
    info = dict(
        id=k,
        name=title,
        type=t,
        x=a,
        y=b,
        h=h,
        style=style,
        section=k.split(".")[0],
        surface="top",
        src=top,
        conf=conf(),
        path=i,
    )
    if not any(j in values for j in ("dia", "w")):
        info.update(w=c, d=d)
    deck.append(dict(info, **values))


def pair(i, j, k, label, color="#ffffff", **extra):
    add(
        i,
        "deck." + k,
        k.replace("_", " ").capitalize(),
        "button",
        1.58,
        "rect_sc",
        y=round((xy(i)[1] + xy(j)[1]) / 2, 2),
        path2=j,
        w=xy(i)[2] + 2.5,
        d=round(abs(xy(i)[1] - xy(j)[1]), 2),
        cap_text=label,
        light=color,
        **extra,
    )


add(3995, "screen_panel.needle", "Needle drop", "touch_strip", 0.53, "needle_strip")
for i, k in [(3869, "back"), (3872, "fwd")]:
    add(
        i,
        "screen_panel." + k,
        k.capitalize(),
        "button",
        1.84,
        "rect_sc",
        w=10.97,
        d=16.42,
        y=20.77,
        light="#ffffff",
    )
add(
    4214,
    "screen_panel.browse",
    "Select / zoom",
    "encoder",
    17.34,
    "encoder",
    dia=14.61,
    ring_dia=27.42,
)
add(
    1669,
    "deck.jog",
    "Capacitive platter",
    "jog_wheel",
    15.39,
    "capacitive",
    dia=216,
    well_dia=xy(1669)[2],
    grip_count=24,
    screen=dict(dia=56, nominal_mm=89, mask_dia=xy(453)[2]),
)
add(
    2626,
    "deck.auto_loop",
    "Auto loop",
    "encoder",
    16.49,
    "encoder",
    dia=17.91,
    ring_dia=27.35,
)
add(2705, "deck.jog_feel", "Wheel adjust", "knob", 18.54, "torque", dia=12.31)
pair(1751, 1753, "loop_in", "IN")
pair(1754, 1756, "loop_out", "OUT")
pair(3380, 3376, "censor", "CENSOR", "#19ee91")
pair(1991, 1993, "vinyl", "VINYL", "#699fff")
pair(1717, 1719, "sync", "SYNC", "#12ff98")
pair(1720, 1722, "master", "MASTER")
pair(2997, 3001, "key_lock", "", "#1bff9b", cap_icon="note")
pair(1661, 1663, "pitch_bend_down", "", cap_icon="minus")
pair(1664, 1666, "pitch_bend_up", "", cap_icon="plus")
for i, k, icon in [
    (3016, "track_skip_back", "prev"),
    (3015, "track_skip_fwd", "next"),
    (2901, "beat_jump_back", "prev"),
    (2900, "beat_jump_fwd", "next"),
    (2102, "slip", ""),
]:
    add(
        i,
        "deck." + k,
        k.replace("_", " ").capitalize(),
        "button",
        1.69,
        "round_sc",
        dia=xy(i)[2],
        shape="round",
        light="#ffffff",
        **(dict(cap_icon=icon) if icon else dict(cap_text="SLIP")),
    )
for i, k, s in [(1871, "cue", "CUE"), (1814, "play_pause", "")]:
    add(
        i,
        "deck." + k,
        k.replace("_", " ").capitalize(),
        "button",
        1.65,
        "rect_sc",
        light="#fefeff" if s else "#27f897",
        **(dict(cap_text=s) if s else dict(cap_icon="play_pause")),
    )
for i, k, s, color in [
    (2013, "shift", "SHIFT", "#ffffff"),
    (2022, "hot_cue", "HOT CUE", "#efce29"),
    (2027, "loop_mode", "LOOP", "#356ee5"),
    (2032, "roll", "ROLL", "#3defed"),
    (2037, "slicer", "SLICER", "#fa475f"),
    (2007, "param_left", "", "#ffffff"),
    (2012, "param_right", "", "#ffffff"),
]:
    add(
        i,
        "deck." + k,
        k.replace("_", " ").capitalize(),
        "button",
        1.49,
        "rect_sc",
        light=color,
        **(dict(cap_text=s) if s else dict(cap_icon=k)),
    )
for j, color in enumerate(
    [
        "#ed3341",
        "#ff8729",
        "#2854de",
        "#ffd633",
        "#50e560",
        "#fc53da",
        "#2adfce",
        "#b630f8",
    ]
):
    add(
        308 + j,
        "deck.pad_" + str(j + 1),
        "Pad " + str(j + 1),
        "performance_pad",
        1.76,
        "rgb_bar",
        w=xy(2782)[2],
        d=xy(2782)[3],
        y=xy(2782)[1],
        light=color,
    )
x, y, _, _ = xy(1646)
add(
    1646,
    "deck.tempo",
    "Pitch",
    "pitch_fader",
    8.72,
    "pitch_100",
    x=xy(326)[0],
    shape="slot",
    orientation="vertical",
    travel_mm=100,
    slot=dict(x=xy(326)[0], y0=y - 54.6, y1=y + 54.6, w=2.13),
    cap=dict(w=18, d=19.02, h=8.72, finish="black ridged"),
    scale=dict(ticks=31, pitch_mm=3.8),
)
for x, z, k, title, style, w, h, pr in [
    (642, 410, "usb", "USB", "usb_b_orange", 13.05, 12.35, 0.74),
    (728, 409, "dc", "DC", "dc_in", 10.17, 0, 0.63),
    (814, 410, "power", "Power", "round_push", 16.85, 0, 2.64),
    (731, 477, "hook", "Cord hook", "hook", 16.47, 10.55, 8.13),
]:
    x = round((x - 64) * 319.5 / 1032, 2)
    z = round((571 - z) * 319.5 / 1032, 2)
    ports.append(
        dict(
            id="rear." + k,
            name=title,
            label=title,
            style=style,
            surface="rear",
            section="rear",
            type={"hook": "cord_hook", "power": "button"}.get(k, "socket"),
            x=round(width - x, 2),
            x_rear_view=x,
            z=z,
            src=back,
            face_y=21.78,
            protrude=pr,
            conf=conf("photo"),
            **(dict(w=w, hgt=h, d=h) if h else dict(dia=w)),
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
print(len(deck), "top", len(ports), "rear")
