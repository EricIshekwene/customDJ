"""Calibrate the component plan against the vector graphics on p3."""

from pathlib import Path
import json, subprocess, sys, pymupdf

base = Path(__file__).resolve().parents[1]
raw = Path.home() / "code/gear-builder-assets/dossiers" / base.name
guide = "raw/manuals/DJ2GO2Touch-UserGuide-v1.0-wayback20200121.pdf"
spec = guide + "#page=23"
top = guide + "#page=3"
side = "raw/photos-retailer/longmcquade-3.webp"
photo = "raw/photos-official/numark-numark-dj2go2-touch-top-down-web.jpg"
doc = pymupdf.open(raw / guide)
P = doc[2].get_drawings()


def mm(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf(t="drw"):
    return dict(pos=t, size=t, h="est", tol_mm=dict(pos=0.68, size=0.91, h=1.46))


deck = []
ports = []
A = dict(
    schema_version="1.1",
    id=base.name,
    generated="2026-12-20",
    identity=dict(
        brand="Numark",
        model="DJ2GO2 Touch",
        maker="Numark",
        category="DJ controller",
        decks=2,
        year_released=mm(
            2020, "photo", "raw/pages/numark-product-page-wayback-20200121.txt"
        ),
        naming="Pocket deck without logos",
    ),
    coordinate_system=dict(
        units="mm", top="Rear left, y toward DJ", sides="y from rear edge, z from desk"
    ),
    confidence_tags=dict(pub="maker", drw="drawing", photo="photo", est="estimate"),
    body=dict(
        published=dict(
            width_mm=mm(314, "drw", top),
            height_mm=mm(16),
            depth_mm=mm(86, "drw", top),
            weight_kg=mm(0.34),
            verbatim=mm("8.6 x 31.4 x 1.6 cm"),
        ),
        measured=dict(
            top_face_width_mm=mm(314, "drw", top),
            top_face_depth_mm=mm(86, "drw", top),
            top_face_above_desk_mm=mm(22.12, "photo", side),
            top_tilt_deg=mm(0, "est", side),
        ),
        silhouette_top=dict(
            shape="rounded_rect", corner_radius_mm=mm(2.14, "photo", photo)
        ),
        feet=dict(
            height_mm=mm(2.86, "photo", side),
            diameter_mm=mm(9.04, "photo", side),
            centres_mm=[dict(x=x, y=y) for x in (26.42, 287.58) for y in (13.2, 72.8)],
        ),
        engine=dict(body_color="#1c1d1f", top_color="#1b1b1d"),
    ),
    materials=dict(plate=mm("black brushed metal", "photo", photo)),
    specs=dict(audio=mm("44.1 kHz, 16 bit")),
    top_panel=dict(size_mm=[314, 86], controls=deck, panels_and_prints=[]),
    left_panel=dict(controls=ports, prints=[]),
    right_panel=dict(controls=[], prints=[]),
    rear_panel=dict(controls=[], prints=[]),
    front_panel=dict(controls=[], prints=[]),
    internals={},
    models_3d=dict(imported=None),
    io=mm("Mini USB, 3.5 mm master and phones", src=top),
    reference_files=[guide, side, photo],
    reference_links=["https://www.numark.com/product/dj2go2-touch"],
    gaps=["Vertical dimensions estimated from side photo."],
)


def xy(i):
    r = P[i]["rect"]
    return [
        round(((r.x0 + r.x1) / 2 - 42.2) * 314 / 311.14, 2),
        round((r.y0 + r.y1) / 2 - 75.51, 2),
    ]


def add(i, k, t, h, style, **kw):
    x, y = xy(i)
    deck.append(
        dict(
            id=k,
            name=k.split(".")[1].replace("_", " ").capitalize(),
            type=t,
            x=x,
            y=y,
            h=h,
            style=style,
            section=k.split(".")[0],
            surface="top",
            src=top,
            path=i,
            conf=conf(),
            **kw,
        )
    )


for i, k in [
    (2577, "mixer.master_level"),
    (2711, "mixer.ch1_level"),
    (2713, "mixer.ch2_level"),
    (2578, "mixer.cue_level"),
    (2645, "media.browse"),
]:
    add(
        i,
        k,
        "encoder" if i == 2645 else "knob",
        9.67 if i != 2645 else 8.81,
        "level",
        dia=19.43 if i == 2645 else 11.76,
    )
for j, k in enumerate(["deck_left.", "deck_right."]):
    add(
        [2644, 2715][j],
        k + "load",
        "button",
        2.1,
        "round",
        shape="round",
        dia=8.17,
        cap_text=str(j + 1),
        light="#ffffff",
    )
    add(
        [7, 8][j],
        "mixer.cue_ch" + str(j + 1),
        "button",
        2.06,
        "round",
        shape="round",
        dia=10.23,
        cap_icon="headphones",
        light="#fc4547",
    )
    add([3333, 3868][j], k + "jog", "jog_wheel", 5.68, "capacitive", dia=45.86)
    for a, i in enumerate([[3879, 3877, 3878], [3882, 3880, 3881]][j]):
        add(
            i,
            k + ["sync", "cue", "play"][a],
            "button",
            2.03,
            "rim",
            w=17.55,
            d=8.84,
            light="#93ff71" if a == 2 else "#ff5856",
            **(
                dict(cap_icon="play_pause")
                if a == 2
                else dict(cap_text=("SYNC", "CUE")[a])
            ),
        )
    for a in range(4):
        add(
            (33, 2)[j] + a,
            k + "pad_" + str(a + 1),
            "performance_pad",
            2.21,
            "rim",
            w=15.85,
            d=11.13,
            cap_text=str(a + 1),
            light="#fa5555" if a < 2 else "#c2c4c9",
        )
for i, k in [
    (3909, "deck_left.tempo"),
    (4012, "deck_right.tempo"),
    (4122, "mixer.crossfader"),
]:
    x, y = xy(i)
    hor = i == 4122
    add(
        i,
        k,
        "crossfader" if hor else "pitch_fader",
        11.53,
        "tapered",
        shape="slot",
        orientation="horizontal" if hor else "vertical",
        travel_mm=45 if hor else 30,
        slot=dict(y=y, x0=x - 25.15, x1=x + 25.15, w=2.41)
        if hor
        else dict(x=x, y0=y - 18.08, y1=y + 18.08, w=2.28),
        cap=dict(
            w=10.2 if hor else 16.55, d=18.29 if hor else 16.44, h=11.53, finish="black"
        ),
    )
add(
    6,
    "mixer.pad_mode",
    "button",
    1.99,
    "rim",
    w=17.79,
    d=7.22,
    cap_text="PAD MODE",
    light="#fd5156",
)
for face, k, y, label in [
    ("left", "master", 7.67, "Master out"),
    ("right", "headphones", 61.13, "Headphones"),
    ("right", "usb", 9.36, "Mini USB"),
]:
    usb = k == "usb"
    A[face + "_panel"]["controls"].append(
        dict(
            id=face + "." + k,
            surface=face,
            section=face,
            type="socket",
            style="usb_mini" if usb else "mini_3_5",
            name=label,
            label=label,
            x=0 if face == "left" else 314,
            y=y,
            z=12.29,
            protrude=0.37,
            src=side,
            conf=conf("photo"),
            **(dict(w=7.86, hgt=4.08, d=4.08) if usb else dict(dia=5.43)),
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
print(len(deck), "top", "plus 3 side ports")
