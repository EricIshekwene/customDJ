"""Seventy. Local axes use mm, with the front panel viewed from the DJ."""

from math import cos, pi, sin, tau

import numpy as np
from PIL import Image

import __main__ as S


def front(dev, mark, draw, xy, fg):
    # Straight elevations in the p.9 drawing. The art rows already include
    # the two mic scales, contour/headphone brackets and the tension + / −.
    for face, q in dev.ctrls:
        if face != "front":
            continue
        x, z = q["x"], q["z"]
        k = q["id"]
        if q["type"] == "knob":
            if k == "front.tension":
                mark(x, z + 6.73, "TENSION", 2.48)
                continue
            for j in range(-5, 6):
                if k in ("front.mic2_level", "front.mic1_echo") and j % 2:
                    continue
                u = x + 9.3 * sin(j * 0.48)
                v = z + 9.3 * cos(j * 0.48)
                draw.ellipse((*xy(u - 0.33, v + 0.33), *xy(u + 0.33, v - 0.33)), fg)
            if q.get("label"):
                mark(x, z + 12.8, q["label"], 2.61)
            if q.get("sublabel"):
                mark(x, z - 12.67, q["sublabel"], 2.44)
            for sign, txt in zip((-1, 1), q.get("side_labels", [])):
                mark(x + sign * 8.1, z - 8.25, txt, 2.01)
        if q["type"] == "switch":
            mark(x, z + (7.45 if k == "front.mic2_on" else 4.21), q["label"], 2.57)
            for sign, txt in zip((-1, 1), q.get("side_labels", [])):
                mark(x + sign * 6, z, txt, 2.25)


def marks(items):
    for a in items:
        k = a.get("id", "")
        if k.startswith("beat_ray_") or "_src_" in k:
            continue
        if a.get("kind") == "printed_text":
            # PIL takes em sizes. Cap ink occupies roughly 70 percent.
            a = {**a, "text_size": min(3.03, a.get("text_size", 2.2) * 1.33)}
        if k.endswith("_tab"):
            a = {**a, "color": "#008ec8", "text_color": "#fcfcfc", "text_size": 2.95}
        if k in ("deck1_frame", "deck2_frame"):
            a = {**a, "color": "#008ec8"}
        if k == "fx_plate_lip":
            a = {**a, "color": "#0c0d0e"}
        yield a


def print_panel(dev, draw, P, text, line, fg, dim):
    # Individual scale bars from the guide, p.5. A few missing positions
    # on the crossfader are occluded by the cap in the diagram. The straight
    # overhead image shows a continuous eleven-station progression underneath.
    for item in dev.data["top_panel"]["panels_and_prints"]:
        if item.get("kind") != "printed_lines":
            continue
        x = item["x"]
        if "y_list" in item:
            for y in item["y_list"]:
                line(x[0], y, x[1], y, item["color"], item["line_mm"])
        else:
            if item["id"].startswith("xf_"):
                x = sorted(x + [138.57, 142.5, 146.45])
            if item["id"].startswith("cue_slider"):
                x = x + [263.41]
            for u in x:
                line(u, item["y"][0], u, item["y"][1], item["color"], item["line_mm"])
    for q in dev.deck:
        x, y = q["x"], q["y"]
        name = q["id"]
        if name == "fx.beat":
            for j in range(8):
                a = j * pi / 4
                line(x + 6.55 * sin(a), y - 6.55 * cos(a), x + 8 * sin(a), y - 8 * cos(a), dim, 0.38)
            text(x, y + 10.48, "BEAT", 2.62, 10)
        if name.endswith(".source"):
            # Two USB symbols flank the source names, above the switch.
            for sign, label, accent in ((-1, "A", "#85d440"), (1, "B", "#ff6831")):
                u, v = x + sign * 10.13, y - 9.18
                text(x + sign * 7.82, y - 6.64, label, 2.26, 3.4, accent)
                line(u, v - 2.5, u, v + 2.5, accent, 0.34)
                line(u, v + 0.73, u - 1.5, v - 0.27, accent, 0.34)
                line(u - 1.5, v - 0.27, u - 1.5, v - 1.24, accent, 0.34)
                line(u, v + 1.48, u + 1.5, v + 0.48, accent, 0.34)
                line(u + 1.5, v + 0.48, u + 1.5, v - 0.61, accent, 0.34)
                draw.polygon(P(u, v - 3.21, u - 0.79, v - 1.95, u + 0.79, v - 1.95), fill=accent)
                draw.rectangle(P(u + 1.08, v - 1.05, u + 1.92, v - 0.21), fill=accent)
                for a, b, r in [(u - 1.5, v - 1.36, 0.46), (u, v + 2.55, 0.64)]:
                    draw.ellipse(P(a - r, b - r, a + r, b + r), fill=accent)
            text(x - 4.3, y - 11.56, "PH/", 2.09, 5.8)
            text(x - 4.3, y - 9.35, "CD", 2.09, 5.8)
            text(x + 4.3, y - 10.61, "AUX", 2.17, 6.3)
            text(x, y + 12.12, "SOURCE", 2.85, 18)
        if q["type"] == "button" and name.startswith("fx."):
            text(x, 116.78, q["label"], 2.93, 15.5)
        if q["type"] != "knob":
            continue
        r = q["dia"] * 0.5 + q["scale"]["gap_mm"]
        for j in range(-5, 6):
            # Numbered positions are already drawn from the print rows.
            numbered = not q.get("side_labels")
            if numbered and j % 2:
                continue
            a = j * 0.495
            u = x + r * sin(a)
            v = y - r * cos(a)
            t = 0.40 if j == 0 else 0.31
            draw.ellipse(P(u - t, v - t, u + t, v + t), fill=dim)
        for sign, label in zip((-1, 1), q.get("side_labels", [])):
            text(x + sign * (8.4 if q["dia"] < 14 else 8.65), y + 8.43, label, 2.22, 6.98, dim)
        lines = q["sublabel"].split() if name in ("sampler.level", "cue.level") else [q["sublabel"]]
        for i, t in enumerate(lines):
            text(x, y + 11.86 + i * 3.18, t, 2.76, 24)


def _grip(p, q, w, h):
    import controls as C
    import mechanics as M

    r = w / 2
    plain = q.get("style") == "knob_pointer"
    tint = q.get("cap_color")
    marker = S.mat("Cap insert " + tint, tint, 0.34, 0.14) if tint else S.ice
    skirt = q.get("ring_dia")
    if skirt:
        S.tube(p, 0, 0, 0.026, r - 0.13, skirt / 2, 0.34, S.ice, 96, "Circular collar")
    if plain:
        # A rounded black end face with only the white pointer.
        C.knob(p, "small", w, 11.95)
        p.children[-1].scale.z = h / 11.966
        return
    # A 15.1 mm flange, a dark fluted barrel and a smaller coloured
    # press-fit crown. The marker strip is continuous down the rear land.
    g = M._Part()
    g.turn(
        [(r - 0.3, 0.05), (r, 0.24), (r, 0.68), (r - 0.13, 0.86), (r - 0.7, 1.15)],
        marker,
        80,
        seal=True,
    )

    def groove(i, j):
        if abs(i - 28) < 4:
            return 0
        return (
            -0.55 * (1, 0.88, 0.25, 0.02, 0, 0.02, 0.25, 0.88)[i % 8] * (0, 0, 0.4, 1, 1, 0.32, 0, 0)[j]
        )

    g.turn(
        [
            (r - 0.8, 1.03),
            (r - 0.37, 1.36),
            (r - 0.36, 1.71),
            (r - 0.4, 2.16),
            (r - 1.22, h - 1.36),
            (r - 1.29, h - 0.91),
            (r - 1.62, h - 0.47),
            (r - 1.87, h - 0.27),
        ],
        S.mat("Fluted rubber", "17181b", 0.51),
        112,
        seal=True,
        warp=groove,
    )
    g.turn([(4.31, h - 0.32), (4.26, h - 0.15), (4.06, h - 0.03), (3.83, h)], marker, 72, seal=True)
    last = None
    for j, row in enumerate(
        [
            (r - 0.38, 1.21),
            (r - 0.28, 1.92),
            (r - 1.12, h - 1.37),
            (r - 1.31, h - 0.7),
            (r - 1.72, h - 0.3),
            (r - 2, h - 0.065),
        ]
    ):
        y, z = row
        pts = g.loop([(-0.68, y - 2, z), (0.68, y - 2, z), (0.68, y, z), (-0.68, y, z)])
        if j:
            g.wall(last, pts, marker, False)
        else:
            g.face(pts[::-1], marker)
        last = pts
    g.face(last, marker)
    S.holder("Grip " + q["id"], p, mesh=g.mesh("Ribbed grip"))


def _meter(p, q):
    row = q["leds"]
    for j, xx in enumerate(row.get("columns", [q["x"]])):
        bank = "main" if q["id"] == "mix.meter" else "ch" + q["id"][4]
        for i, color in enumerate(row["colors"]):
            x = xx - q["x"]
            y = q["y"] - row["y0"] - row["pitch"] * i
            idx = row["count"] - 1 - i
            S.cyl(p, x, y, 0.014, 1.09, 0.09, S.recess, 0.04, 32, "Light well")
            S.cyl(
                p,
                x,
                y,
                0.08,
                row["dia"] / 2,
                0.17,
                S.gel(color),
                0.07,
                36,
                f"LED.mixer.{bank}_meter.{j}.{idx}",
            )


def _rocker(p, q, w, d, h):
    import mechanics as M

    housing = q["housing"]
    a, b = housing["well"]
    S.box(p, 0, 0, 0.012, housing["w"], housing["d"], 0.22, S.black, 1.15, 0.08, "FX pocket")
    S.box(p, 0, 0, 0.21, a, b, 0.16, S.recess, 1.06, 0.06, "FX lining")
    for key in ("led_dot", "led_bar"):
        led = housing[key]
        S.box(
            p,
            led["x"] - q["x"],
            q["y"] - led["y"],
            0.35,
            led["w"],
            led["d"],
            0.19,
            S.gel(q["light"]),
            0.7,
            0.08,
            "FX light",
        )
    lens = q["cap"]["lens"]
    g = M._Part()
    g.mould([(24, 17, -1.1), (24, 16, 0.43), (24, 11, 1.45), (w, d, h - 1.58)], S.black, 1.35, 7)
    g.mould(
        [
            (w, d, h - 1.67),
            (w, d, h - 1.3),
            (w - 0.63, d - 0.65, h - 0.65),
            (w - 1.23, d - 1.26, h - 0.14),
        ],
        S.steel,
        1.35,
        7,
    )
    g.mould(
        [
            (lens["w"] + 0.36, lens["d"] + 0.36, h - 0.27),
            (lens["w"] + 0.36, lens["d"] + 0.36, h - 0.094),
        ],
        S.black,
        0.92,
        8,
    )
    g.mould(
        [(lens["w"], lens["d"], h - 0.11), (lens["w"] - 0.03, lens["d"] - 0.03, h)],
        S.gel(q["light"]),
        0.74,
        8,
    )
    S.holder("FX rocker", p, mesh=g.mesh("LOCK FX lever"))


def _trim(dev):
    import bpy
    import mechanics as M

    chassis = bpy.data.objects["Chassis"]
    shell = S.holder("Faceplate fittings", chassis)
    panel = dev.data["top_panel"]
    fx = next(m for m in panel["panels_and_prints"] if m["id"] == "fx_plate")
    for x, y in panel["screw_positions"]["v"] + fx["screw_positions"]:
        S.screw(shell, x - dev.W / 2, dev.D / 2 - y, 0.085, 3.09)
    front = dev.data["front_panel"]
    mount = S.holder("Front fittings", chassis, (0, -dev.D / 2, -dev.H))
    mount.rotation_euler.x = pi / 2
    for x, z in front["screw_positions"]["v"]:
        S.screw(mount, x - dev.W / 2, z, 0.09, 2.66)
    # 6.08 mm round bars from p.9. The bar centrelines are 17 mm ahead
    # of the plate. Bend radius and trim collars are estimates.
    spec = front["handles"]
    r = spec["bar_w_mm"] / 2
    reach = spec["projection_mm"]["v"]
    top, bottom = spec["z1"], spec["z0"]
    bend = 7
    for x in spec["x"]:
        g = M._Part()
        path = [(bottom, -0.35, 0)]
        for i in range(13):
            a = pi * i / 24
            path.append((bottom + bend * (1 - cos(a)), reach - bend + bend * sin(a), a))
        for i in range(13):
            a = pi / 2 + pi * i / 24
            path.append((top - bend * (1 + cos(a)), reach - bend + bend * sin(a), a))
        path.append((top, -0.35, pi))
        last = None
        for y, z, a in path:
            row = g.loop(
                [
                    (r * cos(t), y + r * sin(t) * cos(a), z - r * sin(t) * sin(a))
                    for t in np.arange(40) * tau / 40
                ]
            )
            if last:
                g.wall(last, row, S.black)
            last = row
        S.holder("Bumper bar", mount, (x - dev.W / 2, 0, 0), g.mesh("Front rail"))


def _front_control(p, q, w, d, h):
    import mechanics as M

    k = q["id"]
    if q["style"] == "slide_2pos":
        S.box(p, 0, 0, 0.006, w, d, 0.22, S.recess, 0.23, 0.081, "Pivot")
        S.box(p, -1.55, 0, 0.19, 1.79, d - 0.44, h - 0.19, S.ice, 0.16, 0.13, "Slide")
    elif k == "front.tension":
        g = M._Part()

        def knurl(i, j):
            if j < 2 or j > 13:
                return 0
            return -0.23 * ((i + j) % 2)

        g.turn(
            [(w / 2 - 0.4, 0.09), (w / 2 - 0.15, 0.28)]
            + [(w / 2, 0.51 + (h - 1.03) * i / 11) for i in range(12)]
            + [(w / 2 - 0.12, h - 0.18), (w / 2 - 0.37, h)],
            S.steel,
            76,
            seal=True,
            warp=knurl,
        )
        S.holder("Knurled tension", p, mesh=g.mesh("Tension control"))
    elif k == "front.mic2_on":
        S.cyl(p, 0, 0, 0.012, w * 0.5, 1.31, S.nickel, 0.13, 6, "Toggle nut")
        S.cyl(p, 0, 0, 1.25, w * 0.38, 0.45, S.recess, 0.1, 36, "Pivot")
        g = M._Part()
        g.turn(
            [(1.0, 0), (0.84, 0.43), (0.63, 1.46), (0.99, 7.36), (1.01, 7.75), (0.81, 7.97)],
            S.nickel,
            36,
            seal=True,
            axis=(0, -0.36, 1),
            origin=(0, 0, 1.39),
        )
        S.holder("Mic switch", p, mesh=g.mesh("Toggle stem"))
    elif q["type"] == "knob":
        _grip(p, q, w, h)
    else:
        return False
    return True


def _key(p, q, w, d, h):
    k = q["id"]
    clr = q["light"]
    pair = k.endswith("loop_on_off")
    pad = q["type"] == "performance_pad"
    radius = q.get("corner_r", 0.8)
    seat = q.get("hole") or {}
    S.box(
        p,
        0,
        0,
        0.002,
        seat.get("w", w + 0.65),
        seat.get("d", d + 0.65),
        0.116,
        S.recess,
        radius + 0.32,
        0.048,
        "Key recess",
    )

    def lens():
        # Broad silicone diffusion with a warmer centre and a darkened
        # perimeter. Both extended loop buttons have two visible emitters.
        x, y = np.meshgrid(np.linspace(-1, 1, 172), np.linspace(-1, 1, 152))
        rgb = np.array([int(clr[i : i + 2], 16) for i in (1, 3, 5)]) / 255.0
        a = (np.abs(x) - 0.45) * 2.5 if pair else x
        spot = np.exp(-2.37 * (a * a + y * y))[:, :, None]
        edge = np.maximum(abs(x), abs(y))[:, :, None] ** 7
        # The cyan lens has strong colour at its centre, whereas the
        # magenta and blue lenses diffuse toward a visibly paler core.
        rgb = rgb**2.15
        center = 0.14 if pair else 0.09
        if pad:
            center = {"#2ff0e0": 0.0, "#c77dff": 0.22, "#ff6b74": 0.32, "#8a9cff": 0.33}.get(clr, 0.19)
            if clr == "#c77dff":
                rgb[0] = 0.76
            if clr == "#2ff0e0":
                rgb[1:] = [0.98, 0.84]
        if clr == "#ffb43c":
            rgb[1] = 0.61
        intensity = (1 - 0.59 * edge) * (rgb * (0.82 + 0.16 * spot) + center * spot * (1 - rgb))
        return Image.fromarray(np.uint8(255 * intensity))

    mat = S.mat(
        "Diffuser " + ("paired " if pair else "pad " if pad else "key ") + clr,
        r=0.49,
        glow=1.45 if pad else 1.13,
        image=lens,
    )
    S.box(p, 0, 0, 0.035, w, d, h - 0.035, mat, radius, 0.44 if pad else 0.25, "Soft key", True)


def _display(p, q, w, d):
    import mechanics as M

    scr = q["screen"]
    x, y = scr["x"] - q["x"], q["y"] - scr["y"]
    a, b = scr["w"], scr["d"]
    S.box(p, 0, 0, 0.01, w, d, 0.42, S.recess, 1.62, 0.175, "Bezel")
    S.box(
        p,
        0,
        0,
        0.38,
        w - 2 * q["bezel_mm"],
        d - 2 * q["bezel_mm"],
        0.39,
        S.mat("Glossy surround", "090a0e", 0.16, 0.08),
        0.96,
        0.16,
        "Cover glass",
    )
    S.box(p, x, y, 0.74, a + 0.52, b + 0.52, 0.05, S.recess, 0.34, 0.019, "Optical mask")

    def paint():
        if (S.HERE / "idle_screen.py").is_file():
            import idle_screen

            art = idle_screen.draw("rane-seventy", q, a, b)
            if art is not None:
                return art
        return S.ink.idle(a, b, False)

    mat = S.mat("Display • display", r=0.217, m=0.027, glow=0.54, image=paint)
    g = M._Part()
    g.face(
        g.loop([(-a / 2, -b / 2, 0), (a / 2, -b / 2, 0), (a / 2, b / 2, 0), (-a / 2, b / 2, 0)]), mat
    )
    o = S.holder("Pixels:display", p, (x, y, 0.80), g.mesh("OLED", (a, b)))
    o["screen"] = True


def control(dev, p, q, w, d, h):
    if p["surface"] == "front":
        return _front_control(p, q, w, d, h)
    if p["surface"] != "top":
        return False
    if q["id"] == "deck1.scroll_load":
        _trim(dev)
    t = q["type"]
    if t == "rotary_switch":
        import controls as C

        C.knob(p, "selector", w, h)
        p.children[-1].rotation_euler.z = -q["angle_deg"] * pi / 180
    elif t == "knob":
        _grip(p, q, w, h)
    elif t == "led_meter":
        _meter(p, q)
    elif t == "paddle_lever":
        _rocker(p, q, w, d, h)
    elif t == "display":
        _display(p, q, w, d)
    elif t in ("performance_pad", "button"):
        _key(p, q, w, d, h)
    else:
        return False
    return True
