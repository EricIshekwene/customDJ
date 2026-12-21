"""Derive the XDJ-700 controls in mm from DRI1271B, pp12 and 13."""

from pathlib import Path
import json, subprocess, sys
import pymupdf

base = Path(__file__).resolve().parents[1]
raw = Path.home() / "code/gear-builder-assets/dossiers" / base.name
main = "raw/manuals/XDJ-700_DRI1271B_manual.pdf"
spec = "raw/manuals/XDJ-700_DRH1384D_quickstart-manual.pdf#page=11"
top = main + "#page=12"
back = main + "#page=13"
side = "raw/photos-official/pioneerdj_xdj-700_7.png"
photo = "raw/photos-official/pioneerdj_xdj-700_1.png"
maker = "raw/pages/pioneerspecs.txt"
doc = pymupdf.open(raw / main)
upper = doc[11].get_drawings()
rear = doc[12].get_drawings()


def mm(v, c="pub", src=spec):
    return dict(v=v, c=c, src=src)


def conf():
    return dict(
        pos="drw", size="drw", h="est", tol_mm=dict(pos=0.48, size=0.64, h=1.16)
    )


def measure(i, wall=False, subset=None):
    page = rear if wall else upper
    shape = page[i]
    w = page[9 if wall else 7]["rect"]
    if subset:
        p = [s[j] for s in shape["items"][slice(*subset)] for j in (1, -1)]
        r = pymupdf.Rect(
            min(a.x for a in p),
            min(a.y for a in p),
            max(a.x for a in p),
            max(a.y for a in p),
        )
    else:
        r = shape["rect"]
    x = (r.x0 + r.x1) * 0.5 - w.x0
    v = (r.y0 + r.y1) * 0.5
    y = rear[49]["rect"].y1 - v if wall else v - upper[6]["rect"].y0
    return [round(t * 238 / w.width, 2) for t in (x, y, r.width, r.height)]


depth = round(
    (upper[7]["rect"].y1 - upper[6]["rect"].y0) * 238 / upper[7]["rect"].width, 2
)
deck = []
ports = []
A = dict(
    schema_version="1.1",
    id=base.name,
    generated="2026-12-20",
    identity=dict(
        brand="Pioneer DJ",
        model="XDJ-700",
        maker="Pioneer DJ",
        category="compact DJ media player",
        decks=1,
        year_released=mm(2015, src="raw/pages/pioneernews.txt"),
        naming="Compact player without logos",
    ),
    coordinate_system=dict(
        units="mm",
        top="Rear left of upper overhang. Y toward DJ.",
        rear="X reflected across player centre, z above desk with stand.",
        heights="Height above local surface",
    ),
    confidence_tags=dict(
        pub="maker specification",
        drw="calibrated manual drawing",
        photo="maker photo",
        est="estimate",
    ),
    body=dict(
        published=dict(
            width_mm=mm(238),
            height_mm=mm(106.3),
            depth_mm=mm(307.8),
            weight_kg=mm(2),
            without_stand_height_mm=mm(78.8),
            without_stand_weight_kg=mm(1.7),
        ),
        measured=dict(
            top_face_width_mm=mm(238),
            top_face_depth_mm=mm(depth, "drw", top),
            top_face_above_desk_mm=mm(87.42, "photo", side),
            top_tilt_deg=mm(0, "est", side),
            rear_plate_mm=dict(recess=mm(3.32, "est", back)),
            screen_hood_mm=dict(tilt_deg=9.04, y0=4.92, y1=114.46, src=side),
            stand=dict(legs=4, center_pitch_mm=[174.2, 242.82], src=back),
        ),
        silhouette_top=dict(shape="rounded_rect", corner_radius_mm=mm(3.9, "drw", top)),
        feet=dict(
            height_mm=mm(27.5),
            diameter_mm=mm(59.8, "drw", back),
            centres_mm=[dict(x=x, y=y) for x in (31.9, 206.1) for y in (30.54, 273.36)],
            src=side,
            conf=conf(),
        ),
        engine=dict(body_color="#19191b", top_color="#1c1c20"),
    ),
    materials=dict(
        screen=mm("gloss black hood", "photo", photo),
        jog=mm("satin black scallops, brushed hub", "photo", photo),
    ),
    specs=dict(
        display=mm("7 inch colour touchscreen", src=maker),
        stand=mm("Removable X stand", src=main + "#page=7"),
    ),
    top_panel=dict(size_mm=[238, depth], controls=deck, panels_and_prints=[]),
    rear_panel=dict(controls=ports, prints=[]),
    front_panel=dict(controls=[], prints=[]),
    internals={},
    models_3d=dict(imported=None),
    io=mm("DC, stereo line out, LINK, USB B, USB A, lock", src=back),
    reference_files=[main, spec, side, photo, maker],
    reference_links=[
        "https://www.pioneerdj.com/en/product/dj-players-turntables/xdj-700/"
    ],
    gaps=[
        "Hidden fasteners, stand clips and material finish are estimated. No electronics."
    ],
)


def add(i, name, t, title, h, style, subset=None, **extra):
    x, y, w, d = measure(i, False, subset)
    info = dict(
        id=name,
        name=title,
        type=t,
        x=x,
        y=y,
        h=h,
        style=style,
        section=name.split(".")[0],
        surface="top",
        src=top,
        conf=conf(),
        path=i,
    )
    if subset:
        info["path_slice"] = subset
    if not any(a in extra for a in ["w", "dia"]):
        info.update(w=w, d=d)
    deck.append(dict(info, **extra))


x, y, w, d = measure(9)
add(
    9,
    "hood.display",
    "display",
    "7 inch touch display",
    0.95,
    "lcd_touch_tilted",
    w=w,
    d=82.56,
    tilt_deg=9.04,
    screen=dict(x=x, y=y, w=150.12, d=80.57, plan_y0=y - 39.78, plan_y1=y + 39.78),
)
add(59, "hood.usb", "socket", "USB media door", 0.87, "sliding_cover", (12, 20))
add(
    420,
    "hood.usb_led",
    "indicator",
    "USB status",
    0.36,
    "indicator_bar",
    light="#fcfcff",
)
add(
    63,
    "hood.sleep",
    "indicator",
    "Sleep indicator",
    0.36,
    "lamp",
    (55, 59),
    dia=1.42,
    shape="round",
    light="#ddddde",
)
add(
    48,
    "hood.rotary",
    "encoder",
    "Browse and load",
    9.075,
    "encoder_large_ring knurled",
    dia=19.48,
    ring_dia=30.2,
)
for i, k, title, diam, h in [
    (50, "hood.usb_stop", "USB stop", 1, 1.29),
    (64, "hood.back", "Back", 1, 1.61),
    (75, "hood.tag", "Tag track or remove", 1, 1.68),
    (26, "loop.in", "IN / 4 beat", 14.06, 2.12),
    (30, "loop.out", "OUT", 14.06, 2.12),
    (34, "loop.reloop", "Reloop or exit", 10.49, 1.79),
    (36, "right.vinyl_mode", "Vinyl mode", 10.49, 1.79),
    (38, "right.tempo_range", "Tempo range", 8.68, 1.65),
    (44, "right.master_tempo", "Master tempo", 8.68, 1.65),
]:
    w = measure(i)[2]
    color = {
        "loop.reloop": "#ffb52e",
        "loop.in": "#ffd928",
        "loop.out": "#ffd928",
        "right.vinyl_mode": "#269fea",
        "right.master_tempo": "#fa4021",
    }.get(k)
    add(
        i,
        k,
        "button",
        title,
        h,
        "dome",
        shape="round",
        dia=diam if diam > 1 else w,
        bezel_dia=w,
        **(dict(light=color) if color else {}),
    )
for i, k, ico in [
    (52, "search_back", "rew"),
    (54, "search_fwd", "ffw"),
    (56, "track_search_back", "prev"),
    (58, "track_search_fwd", "next"),
]:
    add(
        i,
        "transport." + k,
        "button",
        k.replace("_", " ").capitalize(),
        1.86,
        "search",
        shape="round",
        dia=measure(i)[2],
        cap_icon=ico,
        icon_color="#ffffff",
    )
for i, k, ink, legend in [
    (71, "play", "#ddff23", dict(cap_icon="play_pause")),
    (73, "cue", "#ffd02d", dict(cap_text="CUE")),
]:
    add(
        i,
        "transport." + k,
        "button",
        k.capitalize(),
        1.67,
        "transport_metal_cap",
        shape="round",
        dia=25.34,
        bezel_dia=measure(i)[2],
        light=ink,
        **legend,
    )
x, y, w, d = measure(62)
add(
    62,
    "right.tempo",
    "pitch_fader",
    "Tempo",
    8.87,
    "pitch_100",
    shape="slot",
    orientation="vertical",
    travel_mm=100,
    slot=dict(x=x, y0=y - 53.27, y1=y + 53.27, w=2.01),
    cap=dict(w=w, d=d, h=8.87, finish="black curved pitch grip"),
    scale=dict(ticks=51, pitch_mm=2),
    well=dict(rect=[206.68, 166.30, 228.39, 291.08]),
)
add(
    43,
    "jog.wheel",
    "jog_wheel",
    "Scalloped jog wheel",
    13.84,
    "jog_scalloped",
    dia=measure(43)[2],
    top_dia=measure(42)[2],
    recess_dia=measure(41)[2],
    scallop=dict(count=20, len_mm=15.67, wid_mm=11.53, r_mm=62.93),
    bumps=dict(count=3, r_mm=[59.45, 63.44, 67.45]),
)
for i, k, label, style, width, height, prot in [
    (24, "dc", "DC in", "dc_in", 10.7, 0, 0.84),
    (26, "power", "Power", "rubber", 15.61, 11.42, 1.92),
    (28, "audio_r", "Audio out R", "rca_red", 11.3, 0, 7.1),
    (30, "audio_l", "Audio out L", "rca_white", 11.3, 0, 7.1),
    (32, "usb", "Computer", "usb_b", 13.26, 12.18, 0.64),
    (47, "link", "Link", "rj45", 15.47, 12.75, 0.62),
    (22, "lock", "Lock slot", "kensington", 3.35, 7.22, 0.1),
]:
    x, z, _, _ = measure(i, True)
    power = k == "power"
    ports.append(
        dict(
            id="rear." + k,
            section="rear",
            type="button" if power else "socket",
            surface="rear",
            name=label,
            label=label,
            x=round(238 - x, 2),
            x_rear_view=x,
            z=z,
            conf=conf(),
            path=i,
            style=style,
            face_y=0.1 if power else 3.32,
            protrude=prot,
            src=back,
            **(dict(w=width, hgt=height, d=height) if height else dict(dia=width)),
        )
    )
    if k == "link":
        ports[-1]["conf"]["size"] = "photo"
        ports[-1]["shield_px"] = dict(
            bbox=[654, 133, 745, 208],
            width=1400,
            src="raw/photos-official/pioneerdj_xdj-700_3.png",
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
