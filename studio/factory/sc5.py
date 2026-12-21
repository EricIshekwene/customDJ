"""SC5000 PRIME. Motorless capacitive plate, recessed LCD and lit-edge controls."""

from math import cos, radians, sin, tau

import sc6m
from PIL import ImageDraw

import __main__ as S


def hood(dev, obj):
    mesh = obj.data
    mesh.materials.append(S.bpy.data.materials["Silkscreen • Plate"])
    S.uvMap(mesh, S.flat(dev.W, dev.D))
    for f in mesh.polygons:
        if f.normal.z > 0.92:
            f.material_index = 1
    S.box(
        obj,
        0,
        dev.D / 2 - 133.78,
        0.03,
        314.46,
        8.48,
        1.22,
        S.black,
        0.61,
        0.47,
        "Hinge return",
    )
    for x, y in [
        (8, 146),
        (98, 146),
        (222, 146),
        (312, 146),
        (8, 232),
        (312, 232),
        (8, 327),
        (312, 327),
        (57, 198),
        (263, 198),
        (57, 311),
        (263, 311),
        (106, 361),
        (214, 361),
    ]:
        fastener(obj, dev, x, y, 0.013, 0)
    for x, y in [
        (8, 36),
        (64, 36),
        (8, 122.6),
        (64, 122.6),
        (256, 36),
        (312, 36),
        (256, 122.6),
        (312, 122.6),
    ]:
        fastener(obj, dev, x, y, 3.37 + (129.59 - y) * 0.33789, radians(18.67))


def fastener(obj, dev, x, y, z, tilt):
    bolt = S.holder("Fastener", obj, (x - dev.W / 2, dev.D / 2 - y, z))
    bolt.rotation_euler.x = tilt
    S.cyl(bolt, 0, 0, 0, 2.86, 0.22, S.black, 0.08, 36, "Socket seat")
    S.cyl(bolt, 0, 0, 0.213, 1.05, 0.045, S.recess, 0.01, 6, "Hex recess")


def graphics(draw, s):
    def at(*coords):
        return tuple(round(x * s) for x in coords)

    draw.rounded_rectangle(
        at(7.54, 52.25, 27.35, 103.34), s, outline="#b3b4b6", width=round(0.28 * s)
    )
    draw.rounded_rectangle(
        at(277.15, 169.58, 313.13, 192.48),
        2 * s,
        fill="#272a30",
        outline="#090a0d",
        width=round(0.87 * s),
    )
    for x, y, w, d in [
        (25.87, 193.57, 33.32, 12.42),
        (295.13, 209.67, 33.2, 12.4),
        (295.13, 396.16, 33.2, 12.4),
        (25.87, 284.32, 40, 18.5),
        (25.87, 316.42, 40, 18.5),
    ]:
        draw.rounded_rectangle(
            at(x - w / 2, y - d / 2, x + w / 2, y + d / 2),
            s * (8 if d > 16 else 2),
            "#131417",
            "#040405",
            round(s * 0.75),
        )
    for x, r, arc, steps in [(252.93, 8.5, 33, 5), (295.13, 8.92, 140, 11)]:
        for i in range(steps):
            theta = radians(arc * (i * 2 / (steps - 1) - 1))
            a, b = x + r * sin(theta), 154.44 - r * cos(theta)
            draw.ellipse(at(a - 0.33, b - 0.33, a + 0.33, b + 0.33), "#edeff2")
    draw.rounded_rectangle(
        at(282.67, 248.71, 307.59, 378.1), 2 * s, "#262830", "#08080a", round(0.83 * s)
    )
    for i in range(27):
        y = 263.41 + 100 * i / 26
        draw.line(
            at(285.31, y, 304.95, y),
            "#e6e9ee",
            round(s * (0.52 if i % 13 == 0 else 0.29)),
        )
    draw.line(at(277.02, 263.41, 277.02, 363.41), "#d3d6db", round(0.35 * s))
    draw.rectangle(at(274.4, 312.52, 279.64, 314.3), "#efefef")
    for y, sign in [(263.41, -1), (363.41, 1)]:
        draw.polygon(
            [at(277.02, y + sign * 4.67), at(274.6, y), at(279.44, y)], "#48f436"
        )
        S.ink.lettering(
            draw,
            at(277.02, y + sign * 6.56),
            "−" if sign < 0 else "+",
            "#eeeef1",
            3.34 * s,
            3.5 * s,
        )
    S.ink.lettering(draw, at(272.27, 313.41), "0", "#eeeff1", 2.72 * s, 3 * s)
    for x, k in [(70.25, "REV"), (249.75, "FWD")]:
        S.ink.lettering(draw, at(x, 332.77), k, "#eeeeef", 2.95 * s, 10 * s)
    for x, y, sgn in [(78.4, 328.4, 1), (241.6, 328.4, -1)]:
        draw.polygon(
            [at(x, y), at(x - sgn * 5.39, y - 1.52), at(x - sgn * 1.41, y - 4.62)],
            "#dce2e5",
        )
    for a, b in [(29, 41), (139, 151)]:
        draw.arc(at(46.33, 140.56, 273.67, 367.9), a, b, "#f0f1f1", round(s * 0.54))
    for x in (133.14, 187.13):
        draw.polygon(
            [at(x - 1.45, 412.45), at(x + 1.45, 412.45), at(x, 414.27)], "#edeef0"
        )


def exhaust(draw, xy, scale, row):
    for i, (a, b) in enumerate(row["rows"]):
        for j in range(10):
            x = a + 3.1 + j * row["pitch_mm"]
            sign = 1 if i == 0 else -1
            draw.line(
                [
                    xy(x - 3.06 * sign, row["z"] + 4.3),
                    xy(x + 3.06 * sign, row["z"] - 4.3),
                ],
                "#050609",
                round(scale * 2.05),
            )


def jog(p, c):
    h = c["h"]
    edge = c["surround_dia"] / 2
    inner = c["window_dia"] / 2
    touch = c["touch_dia"] / 2
    ring = c["ring_dia"] / 2
    radius = c["dia"] / 2
    lcd = c["screen_dia"]
    S.cyl(p, 0, 0, 0.01, edge + 0.77, 0.53, S.recess, 0.15, 192, "Optical cradle")
    S.tube(p, 0, 0, 0.31, radius + 0.94, edge, 1.04, S.steel, 192, "Brushed skirt")
    rotor = S.holder("Rotor:" + c["id"], p)
    # The wall has 23 repeated cuts, traced at 15.65° intervals in plan.
    # Shift the tangential profile between the bottom and upper rings.
    g = S.M._Part()
    base = S.mat("Cast magnesium", "acafb2", 0.31, 0.72) if not c.get("graphite") else S.mat("Graphite casting","27292d",.34,.4)
    facet = S.mat("Diamond facets", "ced0d2", 0.25, 0.83) if not c.get("graphite") else S.mat("Graphite facets","36373b",.29,.5)
    n = c.get("facets",23) * 8
    last = None
    for r, z, offset, amplitude in [
        (radius - 0.65, 0.68, 0, 0),
        (radius + 1.92, 1.56, 0, 0),
        (radius + 1.91, 2.23, 0, 0.09),
        (radius + 1.22, 3.02, -0.11, 0.48),
        (ring + 5.25, h - 7.1, -0.36, 4.12),
        (ring + 1.78, h - 5.35, -0.45, 0.84),
        (ring + 1.49, h - 3.94, -0.48, 0.01),
        (ring + 0.1, h - 3.62, -0.48, 0),
        (ring - 2, h - 4.13, -0.48, 0),
        (ring - 2, 0.68, 0, 0),
    ]:
        points = []
        for i in range(n):
            a = tau * (i + offset * 8) / n
            d = r - amplitude * (0, 0, 0.12, 0.95, 1, 0.95, 0.89, 0.05)[i % 8]
            points.append((d * cos(a), d * sin(a), z))
        row = g.loop(points)
        if last is not None:
            for j in range(n):
                g.face(
                    (last[j - 1], last[j], row[j], row[j - 1]),
                    facet if j % 8 in [2, 3, 7] else base,
                    False,
                )
        else:
            first = row
        last = row
    g.wall(last, first, base, False)
    S.holder("Scalloped ring", rotor, mesh=g.mesh("Faceted lower wheel"))
    S.tube(
        rotor,
        0,
        0,
        h - 4.2,
        touch - 0.35,
        ring,
        3.72,
        S.mat("Layer RGB ring", c.get("ring_hex","43f053"), 0.27, 0.05, 0.41),
        192,
        "Layer lens",
    )
    g = S.M._Part()

    def spin():
        y, x = S.np.mgrid[-1:1:1024j, -1:1:1024j]
        r = (x * x + y * y) ** 0.5
        grain = (
            27 + 4 * S.np.sin(r * 970) + 2 * S.np.cos(r * 337) + 3 * S.np.cos(r * 132)
        )
        return S.ink.Image.fromarray(
            S.np.stack([grain, grain + 1, grain + 3], axis=-1).astype("uint8")
        )

    g.turn(
        [
            (touch - 0.3, h - 4.32),
            (touch, h - 3.83),
            (touch, h - 0.28),
            (touch - 0.26, h),
            (inner + 0.25, h),
            (inner, h - 0.21),
            (inner, h - 4.32),
        ],
        S.mat("Spun graphite", r=0.285, m=0.64, image=spin),
        192,
        ring=True,
    )
    S.holder(
        "Capacitive surface", rotor, mesh=g.mesh("Touch ring", (touch * 2, touch * 2))
    )
    # The glass and LCD stay stationary when the mechanical rim is moved.
    S.cyl(p, 0, 0, 0.41, inner - 0.12, h - 1.05, S.poly, 0.17, 144, "LCD carrier")
    S.tube(
        p,
        0,
        0,
        h - 0.8,
        lcd / 2 - 0.06,
        inner - 0.12,
        0.59,
        S.mat("Tinted annulus", "15181c", 0.19, 0.22),
        144,
        "Window edge",
    )
    S.glass(p, c, lcd, lcd, h - 0.42, True)


def dial(p, c, w, h):
    if c["style"] == "friction":
        S.cyl(p, 0, 0, 0.01, w / 2, 1.65, S.recess, 0.18, 64, "Wheel adjustment well")
        ob = S.holder("Friction spindle", p)
        ob.rotation_euler.z = -0.52
        S.cyl(ob, 0, 0, 1.05, w / 2 - 0.64, 7, S.poly, 0.48, 64, "Shank")
        g = S.M._Part()
        g.mould(
            [
                (7.82, w - 1, 6.12),
                (6.53, w - 0.81, 10.42),
                (4.22, w - 1.4, h - 0.47),
                (3.98, w - 1.63, h),
            ],
            S.black,
            0.93,
        )
        S.holder("Wheel adjustment lever", ob, mesh=g.mesh("Ridge"))
        S.box(ob, 0, 3.49, h - 0.07, 0.97, 4.2, 0.12, S.ice, 0.05, 0.01, "Index inlay")
    elif c["type"] == "encoder":
        S.tube(
            p,
            0,
            0,
            0.04,
            w / 2 - 0.67,
            c["ring_dia"] / 2,
            1.15,
            S.mat("Encoder lens", "e8e9f1", 0.29, 0.08, 0.45),
            96,
            "Frosted diffuser",
        )
        S.cyl(p, 0, 0, 0.16, w / 2 + 0.22, 1.41, S.black, 0.17, 64, "Collet")
        g = S.M._Part()
        g.turn(
            [
                (w / 2 - 0.45, 1.39),
                (w / 2, 1.69),
                (w / 2, h - 1.64),
                (w / 2 - 0.37, h - 0.56),
                (w / 2 - 0.85, h - 0.16),
                (w / 2 - 1.49, h),
                (w / 2 - 2.51, h),
            ],
            S.nickel,
            72,
            seal=True,
            warp=lambda i, j: -0.92 if i % 6 in (1, 2) and j in (1, 2) else 0,
        )
        S.holder("Chrome encoder", p, mesh=g.mesh("Cast grip"))
    else:
        sc6m.dial(p, c, w, h)


def key(p, c, w, d, h):
    name = c["id"].split(".")[1]
    if name == "media_eject":
        return sc6m.key(p, c, w, d, h)
    rounded = c["style"] == "round_sc"
    status = c["style"] == "status_lens"
    transport = name in ("cue", "play_pause")
    pad = c["type"] == "performance_pad"
    tone = c["light"]
    caption = c.get("cap_text", "")
    bevel = 0.14 if status else 0.29
    ink = "#f9fbff"

    def paint():
        face = S.ink.cap("", ink, "#111316", w - 2 * bevel, d - 2 * bevel)
        u, v = face.size
        if transport:
            # Brushed metal is continuous underneath the perimeter and legend.
            y, x = S.np.mgrid[0:v, 0:u]
            phase = S.np.arctan2(y - v / 2, x - u / 2)
            luma = (
                46
                + 46 * S.np.cos(2 * phase + 0.49) ** 6
                + 7 * S.np.sin(S.np.hypot(y - v / 2, x - u / 2) * 1.2)
            )
            face = S.ink.Image.fromarray(
                S.np.stack([luma, luma + 2, luma + 4], axis=-1).astype("uint8")
            )
        brush = ImageDraw.Draw(face)

        def pos(x, y):
            return round(u * x), round(v * y)

        if status:
            brush.rectangle((0, 0, u, v), tone)
            S.ink.lettering(
                brush, pos(0.5, 0.51), caption, "#11151b", v * 0.54, u * 0.84
            )
            return face
        if rounded:
            brush.ellipse((1, 1, u - 2, v - 2), outline=tone, width=round(0.079 * v))
        else:
            brush.rounded_rectangle(
                (2, 2, u - 3, v - 3),
                radius=max(3, v * 0.085),
                outline=tone,
                width=max(3, round(v * (0.055 if pad or transport else 0.094))),
            )

        def tri(x, sign=1, size=0.117):
            brush.polygon(
                [
                    pos(x + sign * size, 0.5),
                    pos(x - sign * size, 0.5 + size * u / v),
                    pos(x - sign * size, 0.5 - size * u / v),
                ],
                tone,
            )

        if pad:
            return face
        if name == "play_pause":
            tri(0.354, 1, 0.068)
            brush.line([pos(0.462, 0.604), pos(0.525, 0.396)], tone, round(u * 0.023))
            for x in (0.578, 0.658):
                brush.rectangle([pos(x - 0.017, 0.42), pos(x + 0.017, 0.58)], tone)
        elif name.startswith("track_skip"):
            sign = 1 if name.endswith("fwd") else -1
            for x in (0.35, 0.6):
                tri(0.5 + sign * (x - 0.5), sign, 0.115)
            x = 0.5 + sign * 0.276
            brush.rectangle([pos(x - 0.023, 0.372), pos(x + 0.023, 0.628)], tone)
        elif name.startswith("beat_jump"):
            sign = 1 if name.endswith("fwd") else -1
            brush.arc(
                [pos(0.264, 0.37), pos(0.736, 0.87)], 180, 358, tone, round(u * 0.079)
            )
            brush.polygon(
                [
                    pos(0.5 + sign * x, y)
                    for x, y in [(0.094, 0.486), (0.315, 0.383), (0.294, 0.669)]
                ],
                tone,
            )
        elif name.startswith("param"):
            tri(0.5, 1 if name.endswith("right") else -1, 0.076)
        elif name.startswith("pitch_bend"):
            brush.rectangle([pos(0.34, 0.43), pos(0.66, 0.57)], tone)
            if name.endswith("up"):
                brush.rectangle([pos(0.455, 0.25), pos(0.545, 0.75)], tone)
        elif name == "key_lock":
            brush.ellipse([pos(0.36, 0.582), pos(0.53, 0.782)], tone)
            brush.line(
                [pos(0.51, 0.661), pos(0.51, 0.21), pos(0.65, 0.37)],
                tone,
                round(u * 0.05),
            )
        else:
            S.ink.lettering(
                brush,
                pos(0.5, 0.5),
                caption,
                tone,
                v * (0.251 if transport or rounded else 0.348),
                u * (0.665 if rounded else 0.76),
            )
        return face

    mat = S.mat(
        "Cap • " + c["id"],
        r=0.32 if transport else 0.48,
        m=0.31 if transport else 0.07,
        glow=0.22,
        image=paint,
    )
    rw, rd = (33.92, 28.79) if transport else (w + 1.21, d + 1.21)
    if rounded:
        S.cyl(p, 0, 0, 0.01, rw / 2, 0.23, S.recess, 0.07, 64, "Key seat")
        g = S.M._Part()
        g.turn(
            [(w / 2 - 0.32, 0.11), (w / 2, 0.34), (w / 2, h - 0.32), (w / 2 - 0.32, h)],
            mat,
            64,
            seal=True,
        )
        S.holder(
            "Circular key", p, mesh=g.mesh("Illuminated key", (w - 0.58, w - 0.58))
        )
    else:
        S.box(p, 0, 0, 0.012, rw, rd, 0.18, S.recess, 1.55, 0.06, "Key channel")
        S.box(p, 0, 0, 0.081, w, d, h - 0.081, mat, 1.22, bevel, "Key lens", True)


def component(p, c, w, d, h):
    if c.get("surface") != "top":
        return False
    if c["type"] == "jog_wheel":
        jog(p, c)
    elif c["type"] in ("encoder", "knob"):
        dial(p, c, w, h)
    elif c["type"] in ("performance_pad", "button", "led"):
        key(p, c, w, d, h)
    else:
        return False
    return True


def tray(d, c, front, finish):
    # The chin narrows from 162.32 mm to 125.24 mm across its drop.
    from housings import prism

    b = d.m["base_mm"]
    prism(
        c,
        "Lower tray",
        [
            (x, d.D / 2 - front, z - d.H)
            for x, z in [
                (-81.16, b["z1"]),
                (81.16, b["z1"]),
                (62.62, b["z0"]),
                (-62.62, b["z0"]),
            ]
        ],
        (0, front - 111, 0),
        finish,
    )
    # Cast-in cooling slots follow the sloping wall, as seen from below.
    from mathutils import Matrix, Vector

    slope = (81.16 - 62.62) / (b["z1"] - b["z0"])
    height = 33.5
    for side in (-1, 1):
        normal = Vector((side, 0, -slope)).normalized()
        long = Vector((side * slope, 0.74, 1)).normalized()
        axis = Matrix((long.cross(normal), long, normal)).transposed()
        for n in range(9):
            origin = (
                side * (62.62 + slope * (height - b["z0"])),
                d.D / 2 - 157 - n * 8.65,
                height - d.H,
            )
            hole = S.holder("Cooling slot", c, origin)
            hole.rotation_euler = axis.to_euler()
            S.io_housing.open_well(hole, 4.36, 21.2, 1.28, 5.6)
    for foot in d.body["feet"]["centres_mm"]:
        S.tube(
            c,
            foot["x"] - d.W / 2,
            d.D / 2 - foot["y"],
            1.1 - d.H,
            34.93,
            35.5,
            d.foot - 1.36,
            S.mat("Satin damper skirt", "999ba1", 0.46, 0.44),
            96,
            "Damper sleeve",
        )
    for x in [-136.1, 0, 136.1]:
        base = S.holder("Front bolt", c, (x, -d.D / 2 + 0.12, 62.76 - d.H))
        base.rotation_euler.x = tau / 4
        S.cyl(base, 0, 0, 0, 2.79, 0.32, S.black, 0.06, 40, "Flange")
        S.cyl(base, 0, 0, 0.31, 1.06, 0.03, S.recess, 0.01, 6, "Socket")
    for x, z in [(48.2, 67), (157.4, 67), (275.4, 43.3)]:
        base = S.holder("Rear bolt", c, (d.W / 2 - x, d.D / 2 - 51.26, z - d.H))
        base.rotation_euler.x = -tau / 4
        S.cyl(
            base, 0, 0, 0, 2.4, 0.36, S.black if x < 270 else S.steel, 0.1, 40, "Flange"
        )
        S.cyl(base, 0, 0, 0.35, 1.07, 0.02, S.recess, 0.006, 6, "Socket")
