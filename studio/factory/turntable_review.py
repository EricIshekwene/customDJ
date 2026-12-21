"""Mounted review corrections. All dimensions in mm and control origins preserved."""

from math import cos, sin, tau, atan2
import __main__ as S


def spindle(p, c, w, h):
    """Match the measured hub and the two-piece CRSS12 shaft inside its clamp."""
    r = w / 2
    g = S.M._Part()
    if c.get("top_dia"):
        a = c["top_dia"] / 2
        b = c["top_h"]
        profile = [
            (r, 0.04),
            (r, h - 0.22),
            (r - 0.2, h),
            (a, h),
            (a, b - 0.34),
            (a - 0.15, b - 0.08),
            (a - 0.41, b),
        ]
    else:
        profile = [
            (r, 0.04),
            (r, h - 1.18),
            (r - 0.15, h - 0.58),
            (r - 0.46, h - 0.22),
            (r - 1.14, h),
        ]
    g.turn(profile, S.nickel, n=72, seal=True)
    S.holder("Precision spindle", p, mesh=g.mesh("Turned shaft"))


def clamp(p, c):
    # Front elevation in gallery 4. Invisible bore diameters estimated to
    # leave 0.14 mm radial clearance on both diameters of the spindle.
    stations = [(2.14, 30.68), (2.14, 19.04), (3.74, 19.04), (3.74, 14.05)]
    stations.extend(c["profile_rh"][:-1])
    g = S.M._Part()
    # Small chamfers hold the sharp profile under smooth shading.
    molded = [stations[0]]
    for (r0, z0), (r, z), (r1, z1) in zip(stations, stations[1:], stations[2:]):
        for u, v in [(r0, z0), (r, z), (r1, z1)]:
            scale = 0.16 / max(0.33, abs(u - r), abs(v - z))
            molded.append((r + (u - r) * scale, z + (v - z) * scale))
    molded.append(stations[-1])
    g.turn(molded, S.black, n=128, seal=True)
    S.holder("Stepped pressure clamp", p, mesh=g.mesh("Clamp with blind central bore"))
    # Pad fills the measured gap between the felt top and clamp underside.
    S.tube(p, 0, 0, 13.20, 7.65, 29.62, 0.85, S.rubber, 128, "Grip pad")


def target(dev, p, c, w, h):
    plx = dev.id == "plx-crss12"
    rad = (c["rod_dia"] if plx else c["post_dia"]) / 2
    collar = c.get("bezel_dia", w) / 2
    S.tube(
        p,
        0,
        0,
        0,
        rad + 0.03,
        collar,
        0.82 if plx else 3.18,
        S.black if plx else S.nickel,
        64,
        "Lamp socket",
    )
    if plx:
        travel = h - c["h_down"]
        lamp = S.holder("Lamp:" + c["id"], p, (0, 0, travel))
        lamp["travelMm"] = travel
        lamp["raised"] = True
        lamp["switch"] = "deck.target_illuminator_switch"
        g = S.M._Part()
        profile = [(rad - 0.09, -travel)]
        for j in range(55):
            z = j * (h - 1.15) / 55 - travel
            profile += [(rad, z + 0.18), (rad - 0.075, z + 0.42)]
        profile += [(rad, 0.68)]
        g.turn(profile, S.black, n=48, seal=True)
        mesh = g.mesh("Lamp column")
        for edge in mesh.edges:
            if edge.vertices[0] // 48 == edge.vertices[1] // 48:
                edge.use_edge_sharp = True
        S.holder("Ribbed post", lamp, mesh=mesh)
        S.cyl(lamp, 0, 0, 0.65, rad, 0.85, S.steel, 0.2, 72, "Brushed crown")
    else:
        travel = 0
        lamp = p
        S.cyl(p, 0, 0, 0.05, rad, h - 0.05, S.black, 0.28, 72, "Removable post")
        S.tube(p, 0, 0, 3.1, rad - 0.09, rad + 0.12, 0.68, S.steel, 60, "Lock nut")
    # Face the record instead of a particular camera. Lens plane is radial.
    q = next(u for u in dev.deck if u["id"] == "deck.platter")
    angle = atan2(c["y"] - q["y"], q["x"] - c["x"])
    for offset, r, mat in [
        (-0.32, 1.30, S.recess),
        (-0.07, 0.94, S.gel(c.get("stylus_light", c["light"]))),
    ]:
        vec = S.arms.Vector((cos(angle), sin(angle), 0))
        obj = S.cyl(
            lamp,
            vec.x * (rad + offset),
            vec.y * (rad + offset),
            h - travel - 5.42,
            r,
            0.39,
            mat,
            0.12,
            36,
            "Lamp window",
        )
        obj.rotation_euler = vec.to_track_quat("Z", "Y").to_euler()


def slide(dev, p, c, w, d, h):
    """Horizontal switch frames and measured lever offsets in resting state."""
    elite = dev.id == "reloop-elite"
    mic = c["id"] == "vt.mic_switch"
    lever = c.get("lever", {})
    r = lever.get("dia", 0) / 2
    S.box(p, 0, 0, 0.006, w, d, 0.17, S.recess, d / 2 if r or mic else 0.55, 0.052, "Pivot")
    if mic:
        shift = -6.1
        S.cyl(p, shift, 0, 0.12, 1.9, h - 0.12, S.steel, 0.24, 56, "Slide")
        travel = 12.2
    else:
        if dev.id in ("prime-4-plus", "denon-dj-prime-4"):
            shift = 0
            travel = w - c["lever_w"] - 1.0
            lever = {"w": c["lever_w"], "hgt": c["lever_d"]}
        elif elite:
            shift = lever["x"] - c["x"]
            travel = 2 * abs(shift) if shift else 6.2
        else:
            shift = c["lever_x"] - c["x"]
            travel = c["positions_x"][-1] - c["positions_x"][0]
        if r:
            S.cyl(p, shift, 0, 0.07, r, h - 0.07, S.black, 0.31, 48, "Slide")
        else:
            breadth = lever.get("w", 4.85)
            depth = lever.get("hgt", 4.95)

            def index():
                from PIL import Image, ImageDraw

                im = Image.new("RGB", (192, 192), "#202125")
                ImageDraw.Draw(im).rounded_rectangle((82, 10, 110, 182), 4, fill="#eeeeea")
                return im

            material = S.mat("Indexed switch", r=0.36, image=index)
            obj = S.box(
                p, shift, 0, 0.07, breadth, depth, h - 0.07, material, 0.43, 0.24, "Slide", True
            )
            # Only the face carries the stripe.
            for poly in obj.data.polygons:
                if poly.normal.z < 0.99:
                    for li in poly.loop_indices:
                        obj.data.uv_layers.active.data[li].uv = (0.01, 0.01)
    p["slideTravelMm"] = travel
    p["slideOffsetMm"] = shift


def mixtour_paddle(p, c, w, d, h):
    x, y, a, b = c["well"]["rect"]
    S.box(p, 0, 0, 0.01, a - x, b - y, 0.31, S.recess, 0.81, 0.13, "FX pocket")
    rocker = S.holder("FX rocker " + c["id"], p)
    start = c["top"]["y0"]
    end = c["top"]["y1"]
    width = end - start
    part = S.M._Part()
    part.mould(
        [
            (w - 1, d, 0.2),
            (w - 0.6, d - 0.9, 0.13 * h),
            (w - 0.45, d - 4.5, 0.28 * h),
            (w - 0.17, width + 2, 0.69 * h),
            (w, width + 0.7, h - 0.78),
            (w - 0.7, width, h),
        ],
        S.mat("Black chrome rocker", "26272b", 0.24, 0.62),
        0.54,
        6,
    )
    S.holder("Thumb grip", rocker, mesh=part.mesh("Paddle mould"))
    S.box(
        rocker,
        0,
        c["y"] - c["top"]["strip_y"],
        h - 0.17,
        w - 0.82,
        1.18,
        0.22,
        S.gel(c["light"]),
        0.29,
        0.08,
        "Light guide",
    )


def mixtour_dial(p, c, w, h):
    r = w / 2
    R = c.get("skirt_dia", w) / 2
    g = S.M._Part()
    g.turn(
        [
            (R - 0.53, 0.03),
            (R, 0.4),
            (R, 1.52),
            (R - 0.4, 2.0),
            (r, 2.5),
            (r, h - 1.06),
            (r - 0.36, h - 0.45),
        ],
        S.nickel,
        128,
        seal=True,
        warp=lambda i, j: -0.22 if i % 2 and j in (4, 5) else 0,
    )
    g.turn([(r - 0.46, h - 0.47), (r - 0.58, h - 0.17), (r - 0.9, h)], S.black, 96, seal=True)
    g.mould(
        [(0.64, 3.61, h - 0.15), (0.62, 3.57, h + 0.02)],
        S.gel(c.get("light") or "#2f9bff"),
        0.18,
        4,
        offset=(0, r - 2.82, 0),
    )
    S.holder("Electroplated grip", p, mesh=g.mesh("Fluted dial"))


def mixon_bar(name):
    section, base = name.split(".", 1)
    if base.startswith("fx") and (base.endswith("_arm") or base == "fx_tap"):
        return section + ".fx_key_bar_" + ("4" if base == "fx_tap" else base[2])
    return name + "_bar"


def legend(name, w, d, cx, cy, items, base="#141416"):
    """Absolute millimetre labels integral to the glass or tilted hood."""

    def paint():
        from PIL import Image, ImageDraw

        ppm = 10
        im = Image.new("RGB", (round(w * ppm), round(d * ppm)), base)
        draw = ImageDraw.Draw(im)
        for x, y, txt, sz, span in items:
            S.ink.lettering(
                draw,
                ((x - cx + w / 2) * ppm, (y - cy + d / 2) * ppm),
                txt,
                "#edeeee",
                sz * ppm,
                span * ppm,
            )
        return im

    return S.mat(name, r=0.255 if base == "#0a0b0e" else 0.42, m=0.12, image=paint)


def opus_print(dev, rear, front, x1, x2):
    w = x2 - x1
    d = front - rear
    m = legend(
        "Selector panel",
        w,
        d,
        (x1 + x2) / 2,
        (rear + front) / 2,
        [
            (599.5, -11.7, "BACK", 2.65, 14),
            (622.5, -11.7, "TAG TRACK", 2.65, 18),
            (611, 61, "LOAD", 2.8, 14),
            (611, 82, "••INST.DOUBLES", 2.55, 29),
            (318.7, 7, "-UTILITY", 2.38, 20),
            (319, 31.3, "SMOOTH ECHO", 2.55, 26),
            (318.7, 82, "-SETTING", 2.38, 20),
            (310.5, 55.9, "-∞", 2.23, 7),
            (327.5, 55.9, "0", 2.23, 6),
        ],
    )
    return m, lambda q: ((q.x + dev.W / 2 - x1) / w, 1 - (dev.D / 2 - q.y - rear) / d)


def opus_key(p, c, w, d, h):
    # Curve the two thumb keys around the selector. Keep their measured origins.
    g = S.M._Part()
    g.mould(
        [
            (w - 0.16, d - 0.16, 0.03),
            (w, d, h - 0.5),
            (w - 0.3, d - 0.3, h - 0.18),
            (w - 0.94, d - 0.94, h),
        ],
        S.rubber,
        1.14,
        8,
    )
    off = c["x"] - 611
    g.v = [(x, y - ((x + off) ** 2 - off**2) / 67, z) for x, y, z in g.v]
    S.holder("Arced thumb key", p, mesh=g.mesh("Selector key"))


def opus_dial(p, c, w, h):
    def arrows():
        from PIL import Image, ImageDraw

        im = Image.new("RGB", (512, 512), "#141416")
        draw = ImageDraw.Draw(im)
        for a, b in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            draw.polygon(
                [
                    (256 + a * r + b * t, 256 + b * r - a * t)
                    for r, t in [(214, 0), (189, 16), (189, -16)]
                ],
                "#eeeef0",
            )
        return im

    radius = c["ring_dia"] / 2
    g = S.M._Part()
    g.turn(
        [
            (radius - 0.15, 0.02),
            (radius, 0.56),
            (radius - 0.23, 0.86),
            (radius - 1.3, 0.91),
            (radius - 3.5, 0.43),
            (13, 0.31),
        ],
        S.mat("Selector compass", r=0.4, image=arrows),
        96,
        seal=True,
    )
    S.holder("Selector well", p, mesh=g.mesh("Dished collar", (radius * 2, radius * 2)))
    r = w / 2
    g = S.M._Part()
    g.turn(
        [
            (12.55, 0.27),
            (12.49, 2.5),
            (r, 3.3),
            (r, h - 0.51),
            (r - 0.4, h),
            (r - 1.6, h),
            (r - 1.87, h - 0.28),
        ],
        S.mat("Satin bronze", c["body_color"][1:], 0.34, 0.74),
        128,
        seal=True,
    )
    g.turn(
        [(r - 1.9, h - 0.29), (r - 1.95, h - 0.22), (r - 2.25, h - 0.15)], S.black, 96, seal=True
    )
    S.holder("Copper jog selector", p, mesh=g.mesh("Turned collar"))


def cable_clamp(p, w, h):
    # Bracket dimensions below the screw are estimates from the straight rear render.
    S.box(p, 0, -4.3, 0.01, w - 1, 13.4, 1.15, S.black, 1.5, 0.18, "Strain relief")
    S.box(p, 0, -10.45, 0.94, w - 1, 1.1, h - 1.64, S.black, 0.32, 0.13, "Cable saddle")
    S.box(p, 0, -8.45, h - 1.63, w - 1, 5.02, 0.95, S.black, 0.44, 0.16, "Retaining lip")
    S.cyl(p, 0, 0, 1.1, 1.73, 3.12, S.nickel)
    g = S.M._Part()
    r = w / 2
    g.turn(
        [(r - 0.39, 4.03), (r, 4.34), (r, h - 0.43), (r - 0.33, h - 0.12), (1.6, h - 0.12)],
        S.steel,
        96,
        seal=True,
        warp=lambda i, j: -0.3 if i % 2 and j in (1, 2) else 0,
    )
    S.holder("Knurled thumbscrew", p, mesh=g.mesh("Power cord lock"))
    S.cyl(p, 0, 0, h - 0.15, 1.55, 0.15, S.black, 0.035, 32, "Screw recess")


def glass(p, c, w, d):
    s = c["screen"]
    x, y = s["x"] - c["x"], c["y"] - s["y"]
    mat = legend(
        "Touchscreen ceramic trim",
        w,
        d,
        c["x"],
        c["y"],
        [
            (130.48, 25.85, "MENU ↑", 2.85, 14),
            (130.48, 38.4, "VIEW", 2.85, 14),
            (154.62, 25.85, "TAP ↑", 2.85, 14),
            (154.62, 38.4, "EFFECTS", 2.85, 14),
        ],
        "#0a0b0e",
    )
    S.box(p, 0, 0, 0.016, w, d, 0.52, mat, 1.77, 0.18, "Cover glass", True)
    S.box(p, x, y, 0.516, s["w"] + 1, s["d"] + 1, 0.15, S.recess, 0.52, 0.055, "Optical mask")
    S.club.pixels(p, c, s["w"], s["d"], (x, y, 0.688), "mixer")


def touch(p, c, w, d, h):
    # Pressure sensor PT1204406. Both sets of dividers and the eight colour windows
    # share the actual membrane surface. No additional top decal geometry.
    bezel = c["bezel"]
    x, y, u, v = bezel["rect"]
    g = S.M._Part()
    g.mould(
        [
            (u - x - 0.3, v - y - 0.3, 0.01),
            (u - x, v - y, 0.85),
            (u - x - 0.76, v - y - 0.76, bezel["h"]),
            (w + 0.85, d + 0.85, bezel["h"]),
            (w - 0.08, d - 0.08, h - 0.06),
        ],
        S.poly,
        bezel["r"],
        10,
    )
    S.holder("Pressure strip frame", p, mesh=g.mesh("Rounded pocket"))

    def paint():
        from PIL import Image, ImageDraw

        ppm = 11
        im = Image.new("RGB", (round(ppm * w), round(ppm * d)), c["surface_color"])
        draw = ImageDraw.Draw(im)
        for group in ("ticks", "leds"):
            k = c[group]
            for i in range(k["count"]):
                cx = (k["x0"] + i * k["pitch"] - c["x"] + w / 2) * ppm
                a = k["w"] * ppm / 2
                b = k["d"] * ppm / 2
                color = k["color"] if group == "ticks" else k["colors"][i]
                for yy in k["rows_y"] if group == "ticks" else [k["y"]]:
                    cy = (yy - c["y"] + d / 2) * ppm
                    draw.rounded_rectangle(
                        (cx - a, cy - b, cx + a, cy + b), min(a, b) * 0.72, fill=color
                    )
        return im

    S.box(
        p,
        0,
        0,
        0.1,
        w,
        d,
        h - 0.1,
        S.mat("Cue windows", r=0.61, glow=0.14, image=paint),
        4.1,
        0.036,
        "Touch membrane",
        True,
    )


def rane_stick(p, c, h):
    S.cyl(p, 0, 0, 0.02, c["bezel_dia"] / 2, 0.48, S.recess)
    S.cyl(p, 0, 0, 0.46, 1.31, h - 5.36, S.steel)
    r = c["top_dia"] / 2
    g = S.M._Part()
    g.turn(
        [(r - 0.43, h - 5.28), (r, h - 4.6), (r, h - 0.63), (r - 0.38, h - 0.12), (r - 1, h)],
        S.rubber,
        52,
        seal=True,
    )
    S.holder("Joystick grip", p, mesh=g.mesh("Black FX lever"))


def component(dev, p, c, w, d, h):
    name = c["id"]
    if dev.id in ("prime-4-plus", "denon-dj-prime-4") and name.endswith(".xf_assign"):
        slide(dev, p, c, w, d, h)
        return True
    if dev.id == "prime-go-plus" and name == "rear.cable_clamp":
        cable_clamp(p, w, h)
        return True
    if dev.id == "opus-quad":
        if name.endswith((".loop_in", ".loop_out")) and c.get("dia"):
            S.keys(p, {**c, "style": "round_framed"}, w, d, h)
            return True
        if name == "screen.selector":
            opus_dial(p, c, w, h)
            return True
        if name in ("screen.tag_track", "screen.back"):
            opus_key(p, c, w, d, h)
            return True
    if dev.id == "rane-twelve-mkii" and name == "strip.touch_strip":
        touch(p, c, w, d, h)
        return True
    if dev.id == "rane-one-mkii" and name == "mixer.fx_joystick":
        rane_stick(p, c, h)
        return True
    if dev.id == "rane-seventy-two-mkii" and name == "screen":
        glass(p, c, w, d)
        return True
    if (
        dev.id in ("rane-one", "rane-one-mkii", "rane-seventy-two-mkii")
        and name.endswith(".cue")
        and c.get("label") == "CUE"
    ):
        # The tray carries CUE. The diffuser itself is blank on these units.
        hole = c["hole"]
        S.box(
            p,
            0,
            0,
            0.02,
            hole["w"],
            hole["d"],
            0.15,
            S.recess,
            c["corner_r"] + 0.1,
            0.045,
            "Button seat",
        )
        S.box(p, 0, 0, 0.13, w, d, h - 0.13, S.gel(c["light"]), c["corner_r"], 0.42, "Cue key")
        return True
    if c["type"] == "switch":
        if (dev.id == "roland-dj-808" and (name == "vt.mic_switch" or c.get("positions_x"))) or (
            dev.id == "reloop-elite"
            and name.startswith("front.")
            and c.get("frame")
            and c.get("lever")
        ):
            slide(dev, p, c, w, d, h)
            return True
    if dev.id == "reloop-mixtour-pro":
        if c["type"] == "paddle_lever":
            mixtour_paddle(p, c, w, d, h)
            return True
        if c["type"] == "knob" and "electroplated" in c.get("style", ""):
            mixtour_dial(p, c, w, h)
            return True
    if dev.id in ("plx-crss12", "plx-1000", "reloop-rp-8000-mk2"):
        if name == "deck.spindle":
            spindle(p, c, w, h)
            return True
        if name == "deck.magvel_clamp":
            clamp(p, c)
            return True
        if name == "deck.target_illuminator" or (
            dev.id == "reloop-rp-8000-mk2" and name == "deck.stylus_light"
        ):
            target(dev, p, c, w, h)
            return True
    return False


def print_control(d, c, draw, P, text, segment, white, dim):
    k = c["id"]
    x, y = c["x"], c["y"]
    if d.id == "opus-quad" and c.get("section") == "screen":
        return True
    if d.id in ("prime-4-plus", "denon-dj-prime-4") and k.endswith(".xf_assign"):
        text(x, y + 8.54, c["sublabel"], 2.15, 9.75, white)
        return True
    if d.id == "rane-one-mkii":
        if k == "mixer.fx_joystick":
            for sign, word in zip((-1, 1), c["side_labels"]):
                text(x + sign * 9.14, y, word, 2.05, 7.2)
                text(x, y + sign * 7.6, "BEAT", 2.25, 10)
            return True
        if c.get("label") and c.get("label_color") and c.get("section", "").startswith("deck_"):
            depth = c.get("d") or c.get("dia")
            text(
                x,
                y - depth / 2 - 2.66,
                c["label"],
                2.48,
                20 if ".scroll" in k else 17,
                c["label_color"],
            )
            if c.get("sublabel"):
                bar = next(
                    (
                        a
                        for a in d.data["top_panel"]["panels_and_prints"]
                        if a.get("id") == k + "_subbox"
                    ),
                    None,
                )
                if bar:
                    x0, y0, x1, y1 = bar["rect"]
                    text(
                        (x0 + x1) / 2,
                        (y0 + y1) / 2,
                        c["sublabel"],
                        2.25,
                        x1 - x0 - 0.6,
                        c["sublabel_color"],
                    )
                else:
                    text(x, y + depth / 2 + 1.98, c["sublabel"], 2.16, 16.4, c["sublabel_color"])
            return True
    if d.id == "reloop-buddy" and k.endswith(".loop"):
        text(x, y - 14.0, "LOOP", 2.55, 11, white)
        return True
    if d.id == "reloop-mixon-8-pro" and c.get("sublabel"):
        bar = next(
            (a for a in d.data["top_panel"]["panels_and_prints"] if a.get("id") == mixon_bar(k)),
            None,
        )
        if bar:
            # Right-hand silk boxes were mirrored as a group, while the controls
            # preserve left-to-right order. Select by the measured x within the row.
            if k.startswith("deck_right."):
                row = bar["rect"][1]
                bar = next(
                    a
                    for a in d.data["top_panel"]["panels_and_prints"]
                    if a.get("id", "").startswith("deck_right.")
                    and "_bar" in a["id"]
                    and a["rect"][1] == row
                    and a["rect"][0] <= x <= a["rect"][2]
                )
            x0, y0, x1, y1 = bar["rect"]
            text(
                (x0 + x1) / 2,
                (y0 + y1) / 2,
                c["sublabel"],
                min(2.2, (y1 - y0) * 0.69),
                x1 - x0 - 0.8,
                c["sublabel_color"],
            )
            return True
    if d.id == "reloop-mixtour-pro":
        if k.endswith(".eq_low"):
            import ink

            ink._rotary_scale(
                d,
                c,
                c["dia"] / 2,
                dim,
                draw,
                P,
                P(100, 0)[0] / 100,
                segment,
                d.data["top_panel"]["panels_and_prints"],
            )
            text(x, y + 10.22, c["sublabel"], 2.28, 18)
            return True
        if c["type"] == "paddle_lever":
            text(x, y + 15.76, "HOLD", 2.1, 10)
            return True
    if d.id == "roland-dj-808":
        if k == "vt.mic_switch":
            for u in (-6.1, 0, 6.1):
                draw.ellipse(P(x + u - 0.29, y - 3.46, x + u + 0.29, y - 2.88), fill=white)
            return True
        if k.endswith((".slip", ".censor")):
            text(x, y - 9.45, c["label"], 2.32, 14.1)
            text(x, y + 8.05, c["sublabel"], 2.06, 12.5, c["sublabel_color"])
            return True
        if k.endswith((".deck1", ".deck2", ".deck3", ".deck4")):
            if c.get("label"):
                text(x, y - 9.28, c["label"], 2.7, 12.4, c["legend_color"])
            text(x, y + 9.14, c["sublabel"], 2.48, 12.4, c["sublabel_color"])
            return True
    return False


def wall(dev, face, mark, draw, xy, fg):
    for f, c in dev.ctrls:
        if f != face:
            continue
        k = c["id"]
        z = c["z"]
        if face == "rear":
            x = c.get("x_rear_view", dev.W - c["x"])
            if dev.id in ("rane-seventy", "rane-seventy-two-mkii") and k.endswith("_line_mic"):
                mark(x, z + 5.9, c["label"], 2.25)
                mark(x, z - 5.9, c["sublabel"], 2.25)
            if dev.id == "rane-system-one" and k == "rear.usb_computer":
                panel = c["panel"]
                z0 = panel["z"]
                draw.rounded_rectangle(
                    (
                        *xy(x - panel["w"] / 2, z0 + panel["h"] / 2),
                        *xy(x + panel["w"] / 2, z0 - panel["h"] / 2),
                    ),
                    4,
                    fill="#111216",
                )
                for r, color in [(1.52, "#53545a"), (1.2, "#060608")]:
                    draw.ellipse((*xy(x - r, z + 5.9 + r), *xy(x + r, z + 5.9 - r)), fill=color)
        if face != "front":
            continue
        x = c["x"]
        if dev.id == "opus-quad" and k == "front.mic2_switch":
            mark(x, z + 6.9, "OFF   ON   TALKOVER", 2.2, fg, 23.8)
        if dev.id in ("rane-one", "rane-one-mkii") and c["type"] == "knob":
            mark(x, z + 12.74, c["label"], 2.48, fg, 29 if "contour" in k else 20)
            for j in range(-5, 6):
                xx, zz = x + 9.55 * sin(j * 0.48), z + 9.55 * cos(j * 0.48)
                draw.ellipse((*xy(xx - 0.35, zz + 0.35), *xy(xx + 0.35, zz - 0.35)), fill=fg)
            if "contour" in k:
                mark(x - 7, z - 10.2, "SLOW", 2.11, fg, 7)
                mark(x + 7, z - 10.2, "FAST", 2.11, fg, 7)
        if dev.id == "rane-seventy-two-mkii" and c.get("label"):
            gap = {"front.tension": 6.82, "front.mic2_on": 8, "front.footswitch": 10}.get(
                k, 12.91 if c["type"] == "knob" else 5.6
            )
            mark(x, z + gap, c["label"], 2.55, fg, 22)


def panels(d, marks):
    if d.id in ("reloop-mixon-8-pro", "opus-quad"):
        return [
            dict(a, text_color=a["color"])
            if a.get("kind") == "printed_text" and a.get("color")
            else a
            for a in marks
        ]
    if d.id == "reloop-buddy":
        out = []
        for a in marks:
            k = a.get("id", "")
            if k in ("mixer.browse_text", "mixer.enter_text", "mixer.back_text"):
                x, y, u, v = a["rect"]
                off = 2.2 if k == "mixer.back_text" else -2.35
                delta = {"mixer.enter_text": 1.1, "mixer.browse_text": -1.1}.get(k, 0)
                a = dict(a, rect=[x + delta, y + off, u + delta, v + off])
            out.append(a)
        return out
    return marks
