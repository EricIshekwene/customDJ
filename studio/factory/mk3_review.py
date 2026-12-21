"""Corrections for mounted hardware, in local millimetres."""

import __main__ as S
from math import radians
from PIL import Image, ImageDraw


def stripe(color, width, length, pointer=False):
    im = Image.new("RGB", (128, 256), "#16171a")
    dr = ImageDraw.Draw(im)
    dr.rectangle(
        (64 - width * 64, 128 * (1 - length), 64 + width * 64, 128 if pointer else 128 * (1 + length)),
        color,
    )
    return im


def divisions(c):
    """Touch-strip scales on the existing window, in measured panel coordinates."""
    from ink import lettering

    s = 18
    W, H = round((c["w"] - 0.32) * s), round((c["d"] - 0.32) * s)
    im = Image.new("RGB", (W, H), "#141519")
    dr = ImageDraw.Draw(im)

    def pos(x, y):
        return (W / 2 + s * (x - c["x"]), H / 2 + s * (y - c["y"]))

    if "pills" in c:
        pills = c["pills"]
        for i, y in enumerate(pills["y"]):
            r = (pills["wide_w"] if i == pills["wide_row"] else pills["w"]) / 2
            h = pills["d"] / 2
            for x in pills["x"]:
                dr.rounded_rectangle((*pos(x - r, y - h), *pos(x + r, y + h)), s * h, pills["color"])
        labels = c["labels"]
        for y, word in zip(labels["y"], labels["text"]):
            x = labels["x"]
            color = "#fcfdff" if word == labels["lit"] else "#95979e"
            if "/" in word:
                a, b = word.split("/")
                lettering(dr, pos(x, y - 1.96), a, color, 3.85 * s, 4.65 * s)
                lettering(dr, pos(x, y + 1.96), b, color, 3.85 * s, 4.65 * s)
                dr.line((*pos(x - 2.12, y), *pos(x + 2.12, y)), color, 4)
            else:
                lettering(dr, pos(x, y), word, color, 4.7 * s, 4.7 * s)
    else:
        for i, word in enumerate(c["segments"]):
            x, y = c["segment_cols"][i % 4], c["segment_rows"][i // 4]
            dr.rectangle(
                (*pos(x - 4.47, y - 4.15), *pos(x + 4.47, y + 4.15)), outline="#91939a", width=4
            )
            lettering(dr, pos(x, y), word, "#eceef0", 3.9 * s, 7.9 * s)
        for side in (1, -1):
            x = W / 2 + side * 21 * s
            dr.polygon(
                [(x, H / 2), (x - side * s * 2, H / 2 - s * 1.4), (x - side * s * 2, H / 2 + s * 1.4)],
                "#edeef0",
            )
        dr.line((W / 2 - 19 * s, H / 2, W / 2 + 19 * s, H / 2), "#edeef0", 11)
    return im


def component(dev, p, c, w, d, h):
    n = c["id"]
    if dev.id in ("xdj-rx3", "xdj-xz") and browse(dev, p, c, w, d, h):
        return True
    if dev.id == "xdj-xz" and n == "mixer.fx_quantize":
        S.cyl(p, 0, 0, 0.01, w / 2, h - 0.03, S.black, 0.38, 60, "Actuator")
        S.cyl(
            p,
            0,
            0,
            h - 0.06,
            c["led_dot"]["dia"] / 2,
            0.065,
            S.gel(c["led_dot"]["color"]),
            0.02,
            48,
            "Status",
        )
        return True
    if dev.id == "xone-96":
        if c.get("ring_light") and not c.get("cap_marks"):
            ring = c["ring_light"]
            light = (
                S.gel(ring["color"])
                if ring["lit"]
                else S.mat("Unlit surround", ring["unlit_color"], 0.31)
            )
            S.tube(
                p,
                0,
                0,
                0.02,
                ring["inner_dia"] / 2,
                ring["outer_dia"] / 2,
                0.74,
                light,
                84,
                "Lit surround",
            )
            S.cyl(p, 0, 0, 0.03, w / 2, h - 0.03, S.poly, 0.66, 80, "Actuator")
            return True
        if c.get("bar") and c.get("shape") == "chicken_head":
            bar = c["bar"]
            S.cyl(p, 0, 0, 0.03, w / 2, h - bar["h"], S.poly, 0.41, 76, "Selector foot")
            mat = S.mat(
                "Selector index", r=0.41, image=lambda: stripe(bar["stripe_color"], 0.26, 0.94, True)
            )
            key = S.box(
                p, 0, 0, h - bar["h"], bar["w"], bar["len"], bar["h"], mat, 1.9, 0.46, "Pointer", True
            )
            key.rotation_euler.z = -radians(c["angle_deg"])
            return True
        if n.endswith("_usb_ln_ph") or n == "rear.line_hiz":
            S.box(p, 0, 0, 0.01, w, d, 0.2, S.recess, 0.51, 0.08, "Frame")
            S.box(
                p,
                0,
                0,
                0.14,
                w - 0.86,
                d - 0.86,
                h - 0.14,
                S.mat("Hi Z actuator", c["cap_color"]),
                0.46,
                0.19,
                "Actuator",
            )
            return True
    if (dev.id == "sc-live-4" and n.endswith(".xf_assign")) or (
        dev.id == "x1850-prime" and c.get("lever")
    ):
        frame = c["frame"]
        lever = c.get("lever", {})
        travel = lever.get("travel_mm", frame["w"] - w - 0.6)
        offset = -travel / 2 if lever.get("pos") == "left" else 0
        p["slideTravelMm"] = travel
        p["slideOffsetMm"] = offset
        S.box(p, 0, 0, 0.01, frame["w"], frame["d"], 0.24, S.recess, 0.54, 0.09, "Pivot")
        width = min(4, frame["w"] - travel - 0.6)
        mat = S.mat("Slide index", r=0.38, image=lambda: stripe("#f2f2f2", 0.34, 0.86))
        S.box(p, offset, 0, 0.21, width, 6.3, h - 0.21, mat, 0.41, 0.16, "Slide", True)
        return True
    if (dev.id, n) in (("x1850-prime", "fx.touch_strip"), ("xdj-xz", "mixer.x_pad")):
        mat = S.mat("Time division glass", r=0.32, m=0.06, image=lambda: divisions(c))
        S.box(p, 0, 0, 0.012, w, d, c.get("h", 0.62) - 0.012, mat, 0.75, 0.16, "Touch strip", True)
        return True
    return False


TRAKTOR = {"traktor-kontrol-s2-mk3", "traktor-kontrol-s3", "traktor-s4-mk3"}


def wall_rows(dev, face, rows):
    # The three rear photos all show light lettering on dark grey strips.
    if dev.id in TRAKTOR:
        return [
            dict(r, text_color="#f2f3f5", text=r["text"].replace("∩", "🎧"))
            if r.get("kind") == "printed_box" and isinstance(r.get("text"), str)
            else dict(r, text=r["text"].replace("∩", "🎧"))
            if isinstance(r.get("text"), str) and "∩" in r["text"]
            else r
            for r in rows
        ]
    if dev.id == "xone-96" and face == "rear":
        return [r for r in rows if r.get("text") not in ("CH 1", "CH 2", "CH 3", "CH 4")]
    return rows


def wall(dev, face, mark, draw, xy, fg):
    if dev.id != "xone-96" or face != "rear":
        return
    # Native rear photo 96-Rear-2800.jpg, indexed to the socket geometry.
    fg = "#edeef0"
    for f, c in dev.ctrls:
        if f != "rear":
            continue
        x, z = c["x_rear_view"], c["z"]
        if c["id"].endswith("_usb_ln_ph"):
            n = c["id"][7]
            mark(x + 6.3, z + 0.85, "USB", 1.92, fg, 5.1)
            mark(x + 6.3, z - 0.97, "CH" + n, 1.76, fg, 5.1)
            mark(x + 12.9, z + 0.85, "LN / PH", 1.73, fg, 7.1)
            draw.rectangle((*xy(x - 3.0, 87.35), *xy(x + 3.0, 84.6)), fill=fg)
            mark(x, 85.95, "LINE", 2, "#151517", 5.8)
            mark(x + 6.8, 85.95, n, 3.25, fg, 3)
            mark(x + 14.0, 85.95, "PHONO", 2, fg, 7.5)
        if c["id"] == "rear.line_hiz":
            mark(x, z + 7.4, "HI Z", 1.83, fg, 6.5)
            mark(x, z - 5.14, "LINE / HI Z", 1.71, fg, 10.1)
            mark(x, z - 6.94, "RTN A / SND 1", 1.65, fg, 11.7)


def panels(d, marks):
    if d.id == "xdj-xz":
        # Keep the three detent captions off the slider. The bracket shares
        # the 9.2 mm radius of the EQ scale and needs its own margin.
        result = []
        for m in marks:
            key = m.get("id", "")
            if key == "mixer.aux_off":
                m = dict(m, rect=[309.5, 165.2, 317.5, 168.0])
            elif key == "mixer.aux_portable":
                m = dict(m, rect=[330.6, 165.2, 346.6, 168.0])
            elif key.startswith("mixer.eq_bracket_"):
                x, y, u, v = m["rect"]
                m = dict(m, rect=[x + 1.8, y, u + 1.8, v])
            result.append(m)
        return result
    if d.id == "sc-live-4":
        return [m for m in marks if m.get("text") != "A — • — B"]
    if d.id == "xone-96":
        # MUTE is outside the 14.48 mm circular switch well.
        return [
            dict(m, rect=[316.2, 192.38, 323.65, 195.14]) if m.get("text") == "MUTE" else m
            for m in marks
        ]
    return marks


def print_control(d, c, text, segment, white, dim):
    x, y = c["x"], c["y"]
    if d.id == "xdj-xz":
        if c["id"] in ("deck_left.delete", "deck_right.delete", "mixer.fx_on_off"):
            text(x, y - c["dia"] / 2 - c["label_gap_mm"], c["label"], c["legend_mm"], 16)
            return True
        if c["id"] in ("mixer.input_ch3", "mixer.input_ch4"):
            text(x, y - 13.8, c["label"], 2.9, 21)
            text(x, y - 7.85, "USB   LINE   PHONO", 2.64, 24)
            return True
    if d.id == "traktor-s4-mk3" and c.get("side_labels"):
        text(x + 5.2, y, c["side_labels"][1], 2.36, 7.8)
    if d.id == "sc-live-4" and c["id"].endswith(".xf_assign"):
        text(x, y - 9.0, "THRU", 2.28, 9)
        text(x, y - 6.1, "A — • — B", 2.28, 19)
        return True
    if d.id == "x1850-prime":
        if c.get("lever") and c.get("side_labels"):
            for sign, label in zip((-1, 1), c["side_labels"]):
                text(x + sign * (c["w"] / 2 + 5.4), y, label, 2.16, 9.3)
        if c["id"] == "fx.touch_strip":
            text(x, y + 68, "TIME DIVISION", 2.2, 19)
    return False


def wing_z(y):
    from math import tan

    # 102.9 and 84.5 mm above the desk at the back and load keys.
    return 18.89 + (-3.31 - y) * tan(radians(13))


def housing_print(dev, rear, front, x1, x2):
    """Printed directly on the inclined pod, including the RX3 extension."""
    from ink import lettering

    def art():
        s = 14
        img = Image.new("RGB", (round((x2 - x1) * s), round((front - rear) * s)), "#111217")
        draw = ImageDraw.Draw(img)

        def label(x, y, t, size, width):
            lines = t.splitlines()
            for i, line in enumerate(lines):
                v = y + (i - (len(lines) - 1) * 0.5) * size
                lettering(draw, ((x - x1) * s, (v - rear) * s), line, "#f0f1f4", size * s, width * s)

        if dev.id == "xdj-xz":
            for r in dev.m["screen_housing"]["prints"]:
                width = (
                    7.7
                    if r["id"] in ("screen.time_mode_text", "screen.auto_cue_text")
                    else 15
                    if r["id"] in ("screen.track_filter_text", "screen.tag_track_text")
                    else 24
                )
                label(r["x"], r["y"], r["text"], r["size"], width)
        else:
            label(503.42, 38.7, "LOAD", 3.24, 11.8)
            label(503.42, 57, "•• INST.DOUBLES", 2.48, 25)
        return img

    return (
        S.mat("Controller hood", r=0.39, image=art),
        lambda q: ((q.x + dev.W / 2 - x1) / (x2 - x1), (q.y - dev.D / 2 + front) / (front - rear)),
    )


def browse(dev, p, c, w, d, h):
    from math import cos
    import dials
    from ink import lettering

    rx = dev.id == "xdj-rx3"
    prefix = "browse." if rx else "screen."
    key = c["id"].removeprefix(prefix)
    if key not in ("encoder", "back", "tag_track", "track_filter", "shortcut", "short_cut") or not c[
        "id"
    ].startswith(prefix):
        return False
    center = next(q for q in dev.deck if q["id"] == prefix + "encoder")
    cx, cy = center["ring"].get("centre", (center["x"], center["y"]))
    radius = center["ring_dia"] / 2
    if key == "encoder":
        # The XZ dossier y refers to the projected top of the dial, not the spindle base.
        if rx:
            # Full-depth BACK and TAG keys extend underneath this overhanging
            # bezel. Its stepped underside and retainer clearance are estimates.
            def rim():
                g = S.M._Part()
                g.turn(
                    [
                        (12.5, 0.02),
                        (16.6, 0.02),
                        (16.6, 1.09),
                        (radius - 0.18, 1.09),
                        (radius, 1.27),
                        (radius, 1.93),
                        (radius - 0.21, 2.14),
                        (12.68, 2.14),
                        (12.5, 1.96),
                    ],
                    S.poly,
                    n=128,
                    ring=True,
                )
                return g

            S.turn(p, "Dished rim", ("RX3 rim", radius), rim)
        else:
            S.tube(p, 0, 0, 0.02, 12.5, radius, 0.82, S.poly, 128, "Dished rim")
        S.tube(
            p,
            0,
            0,
            0.03,
            w / 2 + 0.35,
            12.5,
            2.28 if rx else 0.95,
            S.steel if rx else S.ice,
            96,
            "Trim",
        )
        S.dial(p, c, w, h)
        for obj in p.children:
            obj.location.y += (c["y"] - cy) / cos(p.rotation_euler.x)
        return True
    x, y = c["x"] - cx, (cy - c["y"]) / cos(p.rotation_euler.x)

    def graphic():
        W, H = round(w * 20), round(d * 20)
        img = Image.new("RGB", (W, H), "#25262a")
        draw = ImageDraw.Draw(img)
        lines = c["cap_text"].splitlines()
        if key == "track_filter":
            lines.append("—EDIT")
        mid = H - 3.81 * 20 if y < 0 else 6.77 * 20
        for i, line in enumerate(lines):
            lettering(
                draw, (W / 2, mid + (i - (len(lines) - 1) * 0.5) * 43), line, "#eef1f3", 47, W - 32
            )
        return img

    mat = S.mat("Curved switch", "25262a", 0.52)
    cap = S.mat("Curved switch • " + key, r=0.52, image=graphic) if rx else mat
    # Each inward edge follows the spindle. Adjacent caps have independent bevels.
    g = S.M._Part()
    last = None
    cut = radius + 0.25
    # The lower shoulder retains the measured 22.9 mm key depth. The head
    # is relieved around the rim, with 0.3 mm between shoulder and underside.
    levels = [(0.09, 0.025, cut), (0, 0.17, cut)]
    if rx and y > 0:
        levels = [(0.09, 0.025, 16.92), (0, 0.17, 16.92), (0, 0.72, 16.92), (0.04, 0.79, cut)]
    levels.extend([(0, h - 0.23, cut), (0.08, h - 0.07, cut), (0.24, h, cut)])
    for bevel, z, notch in levels:
        loop = g.loop(dials._quad_profile(w, d, 1.19, x, y, notch, bevel, z))
        if last is None:
            dials._face(g, loop, mat, True)
        else:
            g.wall(last, loop, mat, False)
        last = loop
    dials._face(g, last, cap)
    obj = S.holder("Curved key", p, mesh=g.mesh("Key " + key, (w, d)))
    if rx:
        obj["printSurface"] = "integral"
    return True
