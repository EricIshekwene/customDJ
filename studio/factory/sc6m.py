"""SC6000M motorized deck. Manual v5.4.0 pp. 15 and 18.
Dimensions are mm. Rotary parts all share the moving spindle axis.
"""

from math import cos, radians, sin

from PIL import Image, ImageDraw

import __main__ as S


def hood(dev, obj):
    # Project panel artwork onto just the upper face, never the returns.
    mesh = obj.data
    mesh.materials.append(S.bpy.data.materials["Silkscreen • Plate"])
    S.uvMap(mesh, S.flat(dev.W, dev.D))
    for f in mesh.polygons:
        if f.normal.z > 0.92:
            f.material_index = 1
    S.box(
        obj,
        0,
        dev.D / 2 - 178.7,
        0.04,
        312.9,
        8.4,
        1.24,
        S.black,
        0.62,
        0.52,
        "Hinge reveal",
    )
    for x, y in [(7.84, 32.2), (35.04, 52.17), (35.04, 139.11), (7.84, 168.2)]:
        for xx in (x, dev.W - x):
            bolt = S.holder(
                "Hood bolt",
                obj,
                (xx - dev.W / 2, dev.D / 2 - y, 4.18 + (174.47 - y) * 0.33965),
            )
            bolt.rotation_euler.x = radians(18.76)
            S.cyl(bolt, 0, 0, 0, 2.92, 0.24, S.black, 0.09, 32, "Socket seat")
            S.cyl(bolt, 0, 0, 0.222, 1.05, 0.04, S.recess, 0.01, 6, "Hex drive")
    # Dark Torx recesses visible on the top-down press image.
    for x, y in [
        (9, 187),
        (9, 276),
        (9, 376),
        (310, 187),
        (310, 276),
        (310, 376),
        (121, 187),
        (199, 187),
        (57, 242),
        (262, 242),
        (57, 356),
        (262, 356),
        (106, 404),
        (213, 404),
    ]:
        S.cyl(
            obj,
            x - dev.W / 2,
            dev.D / 2 - y,
            0.004,
            2.9,
            0.15,
            S.recess,
            0.06,
            32,
            "Socket seat",
        )
        S.cyl(
            obj,
            x - dev.W / 2,
            dev.D / 2 - y,
            0.043,
            2.43,
            0.19,
            S.black,
            0.06,
            32,
            "Bolt head",
        )
        S.cyl(
            obj,
            x - dev.W / 2,
            dev.D / 2 - y,
            0.224,
            1.06,
            0.036,
            S.recess,
            0.006,
            6,
            "Hex drive",
        )


def graphics(draw, s):
    def scale(*pts):
        return tuple(round(a * s) for a in pts)

    for x, y, w, d in [
        (26.34, 238.6, 33.32, 12.42),
        (294.27, 254.6, 33.2, 12.4),
        (294.27, 440.83, 33.2, 12.4),
        (26.34, 329.23, 40, 18.3),
        (26.34, 361.22, 40, 18.3),
    ]:
        draw.rounded_rectangle(
            scale(x - w / 2, y - d / 2, x + w / 2, y + d / 2),
            s * (8 if d > 16 else 2),
            "#131417",
            "#040405",
            round(s * 0.75),
        )
    for x, y, r, arc, steps in [(294.27, 199.53, 8.85, 140, 11)]:
        for i in range(steps):
            a = radians(arc * (i * 2 / (steps - 1) - 1))
            a, b = x + r * sin(a), y - r * cos(a)
            draw.ellipse(scale(a - 0.32, b - 0.32, a + 0.32, b + 0.32), "#edefef")
    # Pitch percentage scale in the moulded dark channel.
    draw.rounded_rectangle(
        scale(281.97, 293.77, 306.55, 422), 2 * s, "#303033", "#080810", round(0.93 * s)
    )
    for i in range(27):
        y = 308.25 + i * 100 / 26
        draw.line(
            scale(284.45, y, 304.09, y),
            "#ebefef",
            round(s * (0.52 if i % 13 == 0 else 0.29)),
        )
    draw.line(scale(276.46, 308.25, 276.46, 408.25), "#d3d8dc", round(0.35 * s))
    draw.rectangle(scale(273.86, 357.33, 279.12, 359.17), "#edeef1")
    for y, sign in [(308.25, -1), (408.25, 1)]:
        draw.polygon(
            [scale(276.46, y + sign * 4.67), scale(274.04, y), scale(278.88, y)],
            "#0aefac",
        )
        S.ink.lettering(
            draw,
            scale(276.46, y + sign * 6.56),
            "−" if sign < 0 else "+",
            "#eeeeef",
            3.34 * s,
            3.5 * s,
        )
    S.ink.lettering(draw, scale(271.6, 358.25), "0", "#eeeeef", 2.76 * s, 3 * s)
    draw.rectangle(scale(157.02, 182.91, 162.56, 186.7), "#eeeeef")
    draw.polygon(
        [
            scale(241.5, 221),
            scale(245.05, 217.45),
            scale(248.6, 221),
            scale(245.05, 224.55),
        ],
        "#eeeeef",
    )
    for x, y in [(132.8, 457.4), (186.8, 457.4)]:
        draw.polygon(
            [scale(x - 1.45, y), scale(x + 1.45, y), scale(x, y + 1.85)], "#eeeeef"
        )
    for x, k in [(70, "REV"), (249.6, "FWD")]:
        S.ink.lettering(draw, scale(x, 377), k, "#eeeeef", 2.9 * s, 10 * s)
    for a, b in [(18, 34), (146, 162)]:
        draw.arc(scale(46.1, 185.31, 273.48, 412.71), a, b, "#c5c9cd", round(s * 0.5))


def platter(p, c):
    g = S.M._Part()
    outer = c["dia"] / 2
    vinyl = c["vinyl_dia"] / 2
    hub = c["hub_dia"] / 2
    z = c["vinyl_z"]
    S.cyl(
        p,
        0,
        0,
        0.01,
        c["ring_dia"] / 2 + 1.75,
        0.51,
        S.recess,
        0.15,
        192,
        "Bearing well",
    )
    S.tube(
        p,
        0,
        0,
        0.35,
        outer + 0.45,
        c["ring_dia"] / 2,
        0.46,
        S.mat("Layer light", "2186ff", 0.3, 0.13, 0.42),
        192,
        "Layer light pipe",
    )
    rotor = S.holder("Rotor:" + c["id"], p)
    S.cyl(rotor, 0, 0, 0.65, 94.6, 7.21, S.black, 0.33, 128, "Motor bell")
    # Fluted drive rim, based on the oblique turntable image. Actual count unverified.
    g.turn(
        [
            (93, 1.01),
            (outer - 0.95, 1.01),
            (outer, 1.61),
            (outer, 2.02),
            (vinyl + 0.7, 6.4),
            (vinyl + 0.7, 6.55),
            (vinyl + 0.7, 14.84),
            (vinyl + 0.7, 15.08),
            (vinyl + 0.29, 15.42),
            (91, 15.42),
            (91, 2.05),
        ],
        S.mat("Diamond cut aluminium", "e1e2e3", 0.268, 0.57),
        864,
        ring=True,
        warp=lambda i, j: (0, 0, 0.85, 1.11, 0.85, 0)[i % 6] if j in [5, 6] else 0,
    )
    S.holder("Fluted rotor", rotor, mesh=g.mesh("Turned aluminium rim"))
    S.cyl(rotor, 0, 0, 15.41, vinyl - 0.4, 1.39, S.rubber, 0.21, 192, "Slipmat")

    # A single cut and printed record mesh. The timing stripe crosses the grooves.
    def print_face():
        a = Image.new("RGB", (1536, 1536), "#0b0c10")
        b = ImageDraw.Draw(a)
        b.rectangle((768, 746, 1536, 790), "#eeeeef")
        return a

    g = S.M._Part()
    profile = [
        (vinyl - 0.45, z - 1.94),
        (vinyl, z - 1.64),
        (vinyl, z - 0.22),
        (vinyl - 0.17, z),
    ]
    for j in range(22):
        r = vinyl - 0.83 - j * 2.53
        profile += [(r + 0.18, z), (r, z - 0.11), (r - 0.18, z)]
    profile += [(hub + 0.53, z), (hub - 0.15, z), (hub - 0.15, z - 1.94)]
    g.turn(
        profile,
        S.mat("Pressed control record", r=0.27, m=0.13, image=print_face),
        192,
        ring=True,
    )
    S.holder(
        "Control vinyl", rotor, mesh=g.mesh("Grooved record", (2 * vinyl, 2 * vinyl))
    )
    g = S.M._Part()
    zh = c["hub_z"]
    g.turn(
        [
            (hub - 0.8, z - 1.9),
            (hub, z + 0.14),
            (hub, zh - 0.9),
            (hub - 0.87, zh - 0.16),
            (hub - 1.34, zh),
            (5.09, zh),
            (4.82, zh - 0.33),
            (4.82, z - 1.9),
        ],
        S.poly,
        96,
        ring=True,
    )
    S.holder("Quick release clamp", rotor, mesh=g.mesh("Clamp"))
    S.cyl(rotor, 12.2, -12.2, z + 0.28, 3, 2.72, S.steel, 0.43, 32, "Release catch")
    S.cyl(rotor, 0, 0, z - 2, 4.9, zh - z + 1.64, S.black, 0.11, 64, "Spindle collar")
    S.cyl(rotor, 0, 0, z, c["pin_dia"] / 2, c["h"] - z, S.nickel, 1.31, 64, "Spindle")


def dial(p, c, w, h):
    if c["style"] == "torque":
        S.cyl(p, 0, 0, 0.01, w / 2, 2.26, S.recess, 0.29, 64, "Torque well")
        toggle = S.holder("Torque selector", p)
        toggle.rotation_euler.z = 0.27
        S.cyl(toggle, 0, 0, 1.35, w / 2 - 0.74, 7.2, S.poly, 0.54, 64, "Shank")
        g = S.M._Part()
        g.mould(
            [
                (8.1, w - 0.9, 6.32),
                (7.32, w - 0.9, 9.13),
                (4.4, w - 1.3, h - 0.41),
                (4, w - 1.7, h),
            ],
            S.black,
            0.9,
        )
        S.holder("Selector paddle", toggle, mesh=g.mesh("Paddle"))
        S.box(
            toggle,
            0,
            3.7,
            h - 0.03,
            0.92,
            4.02,
            0.09,
            S.ice,
            0.06,
            0.02,
            "Torque inlay",
        )
        return
    if c["type"] == "encoder":
        S.tube(
            p,
            0,
            0,
            0.04,
            w / 2 - 0.63,
            c["ring_dia"] / 2,
            1.22,
            S.mat("Encoder diffuser", "eff2f6", 0.26, 0.14, 0.42),
            72,
            "Frosted lens",
        )
    S.cyl(p, 0, 0, 0.01, w / 2 + 0.57, 1.89, S.recess, 0.18, 64, "Bushing")
    g = S.M._Part()
    g.turn(
        [
            (w / 2 - 0.4, 1.3),
            (w / 2, 1.81),
            (w / 2 - 0.55, h - 1.35),
            (w / 2 - 0.68, h - 0.35),
            (w / 2 - 1.25, h - 0.08),
            (w / 2 - 1.55, h),
            (w / 2 - 3.4, h - 0.1),
        ],
        S.black,
        96,
        seal=True,
        warp=lambda i, j: -0.36 if i % 3 == 0 and j in (1, 2) else 0,
    )
    S.holder("Fluted encoder", p, mesh=g.mesh("Dial grip"))
    if c["style"] == "stop_time":
        S.box(p, 0, 3.62, h - 0.17, 0.84, 4.79, 0.26, S.ice, 0.13, 0.03, "Index inlay")


def key(p, c, w, d, h):
    name = c["id"].split(".")[1]
    tone = c["light"]
    cap = c.get("cap_text", "")
    rounded = c["style"] == "round_sc"
    transport = name in ("cue", "play_pause")
    rim = min(w, d) * 0.49 if rounded else 1.18
    rw, rd = (33.81, 28.69) if transport else (w + 1.28, d + 1.28)
    if name == "media_eject":
        S.cyl(
            p, 0, 0, 0.02, c["ring_dia"] / 2, 0.39, S.recess, 0.18, 64, "Eject socket"
        )
        S.tube(
            p,
            0,
            0,
            0.28,
            w / 2 + 0.2,
            c["ring_dia"] / 2 - 0.4,
            0.71,
            S.poly,
            64,
            "Eject surround",
        )
    if name == "motor":
        rw, rd = 33.2, 22.7
        S.box(
            p,
            0,
            0,
            0.174,
            rw - 1.36,
            rd - 1.36,
            0.184,
            S.black,
            1.86,
            0.078,
            "Motor switch bezel",
        )
    S.box(p, 0, 0, 0.016, rw, rd, 0.21, S.recess, rim + 0.63, 0.05, "Cap channel")
    if not cap and name in ("back", "fwd"):
        S.box(p, 0, 0, 0.04, w, d, h, S.black, 0.66, 0.34, "Rocker")
        return

    def paint():
        img = S.ink.cap("", tone, "#1b1c20", w - 0.7, d - 0.7)
        brush = ImageDraw.Draw(img)
        u, v = img.size

        def at(a, b):
            return round(u * a), round(v * b)

        def tri(x, sgn=1, sz=0.135):
            brush.polygon(
                [
                    at(x + sgn * sz, 0.5),
                    at(x - sgn * sz, 0.5 + sz * u / v),
                    at(x - sgn * sz, 0.5 - sz * u / v),
                ],
                tone,
            )

        if transport or name == "shift":
            brush.rounded_rectangle(
                [at(0.015, 0.02), at(0.985, 0.98)],
                6,
                outline=tone,
                width=round(u * (0.028 if name == "shift" else 0.014)),
            )
        if c["type"] == "performance_pad":
            brush.rounded_rectangle([at(0.096, 0.116), at(0.904, 0.19)], 4, tone)
        elif name == "play_pause":
            tri(0.364, 1, 0.072)
            brush.line([at(0.457, 0.61), at(0.521, 0.39)], tone, round(u * 0.024))
            for x in (0.583, 0.664):
                brush.rectangle([at(x - 0.017, 0.42), at(x + 0.017, 0.58)], tone)
        elif name.startswith("track_skip"):
            sgn = 1 if name.endswith("fwd") else -1
            for x in (0.35, 0.6):
                tri(0.5 + sgn * (x - 0.5), sgn, 0.123)
            x = 0.5 + sgn * 0.283
            brush.rectangle([at(x - 0.023, 0.37), at(x + 0.023, 0.63)], tone)
        elif name.startswith("beat_jump"):
            sgn = 1 if name.endswith("fwd") else -1
            brush.arc(
                [at(0.254, 0.37), at(0.746, 0.85)], 180, 358, tone, round(u * 0.078)
            )
            brush.polygon(
                [
                    at(0.5 + sgn * x, y)
                    for x, y in [(0.088, 0.486), (0.324, 0.379), (0.301, 0.669)]
                ],
                tone,
            )
        elif name.startswith("param"):
            tri(0.5, 1 if name.endswith("right") else -1, 0.086)
        elif name == "media_eject":
            brush.polygon([at(0.5, 0.32), at(0.32, 0.5), at(0.68, 0.5)], tone)
            brush.rectangle([at(0.33, 0.559), at(0.67, 0.633)], tone)
        elif name.startswith("pitch_bend"):
            brush.rectangle([at(0.33, 0.433), at(0.67, 0.567)], tone)
            if name.endswith("up"):
                brush.rectangle([at(0.456, 0.241), at(0.544, 0.759)], tone)
        elif name == "key_lock":
            brush.ellipse([at(0.36, 0.596), at(0.53, 0.81)], tone)
            brush.line(
                [at(0.51, 0.68), at(0.51, 0.17), at(0.65, 0.35)], tone, round(u * 0.05)
            )
        else:
            S.ink.lettering(
                brush,
                at(0.5, 0.5),
                cap,
                tone,
                v * (0.247 if transport or rounded else 0.374),
                u * (0.69 if rounded else 0.805),
            )
        return img

    finish = S.mat("Cap • " + c["id"], r=0.49, glow=0.13, image=paint)
    S.box(p, 0, 0, 0.085, w, d, h - 0.085, finish, rim, 0.35, "Key lens", True)


def component(p, c, w, d, h):
    if c.get("surface") != "top":
        return False
    kind = c["type"]
    if kind == "jog_wheel":
        platter(p, c)
    elif kind in ("button", "performance_pad"):
        key(p, c, w, d, h)
    elif kind in ("encoder", "knob", "rotary_switch"):
        dial(p, c, w, h)
    elif kind == "led":
        S.cyl(
            p,
            0,
            0,
            0.01,
            w / 2,
            h,
            S.mat(c["name"], c["light"], 0.28, 0, 0.63),
            0.13,
            32,
            "Media LED",
        )
    else:
        return False
    return True
