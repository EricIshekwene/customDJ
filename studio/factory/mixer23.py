"""Two-input filter mixer. Reconstructed from AP9433 issue 5 and the
official front, rear and side photographs. Local dimensions are in mm.
"""

from math import cos, pi, radians, sin

import flx_housing as F

import __main__ as S


def shell(d, c, paint, face):
    width = d.m["pan_width_mm"]["v"]
    S.box(
        c,
        0,
        0,
        -d.H + d.foot,
        width,
        d.D - 0.52,
        d.H - d.foot - d.t,
        paint,
        1.6,
        0.6,
        "Unibody",
    )
    for name, y, rot in [("Front", d.D, 0), ("Rear", 0, pi)]:
        face(d, c, name, width - 3.6, 80, d.H - d.t - 0.5, d.W / 2, d.W / 2, y, rot)

    # Shallow pressed ribs follow the front and side wall outlines.
    def stamp(parent, outline):
        metal = S.mat("Pressed black steel", "212125", 0.54, 0.32, grain=True)
        g = S.M._Part()
        contour = []
        for i, (x, y) in enumerate(outline):
            a, b = outline[i - 1]
            u, v = outline[(i + 1) % len(outline)]
            left = ((a - x) ** 2 + (b - y) ** 2) ** 0.5
            right = ((u - x) ** 2 + (v - y) ** 2) ** 0.5
            for j in range(11):
                t = j / 10
                contour.append(
                    (
                        x
                        + 8 * ((a - x) * (1 - t) ** 2 / left + (u - x) * t * t / right),
                        y
                        + 8 * ((b - y) * (1 - t) ** 2 / left + (v - y) * t * t / right),
                    )
                )
        last = None
        for i, (z, s) in enumerate(
            [(-0.15, 1), (0.12, 0.998), (0.42, 0.99), (0.52, 0.984)]
        ):
            row = g.loop([(x * s, y * (1 - (1 - s) * 3), z) for x, y in contour])
            if i:
                g.wall(last, row, metal)
            else:
                g.face(row[::-1], metal)
            last = row
        g.face(row, metal)
        S.holder("Stamped return", parent, mesh=g.mesh("Pressed profile"))

    for sign in [-1, 1]:
        side = S.holder("Side stamp", c, (sign * width / 2, 0, -42))
        side.rotation_euler = (pi / 2, 0, sign * pi / 2)
        stamp(
            side,
            [
                (-132, -26),
                (-55, -26),
                (-45, -15),
                (45, -15),
                (55, -26),
                (132, -26),
                (132, 26),
                (-132, 26),
            ],
        )
    front = S.holder("Front stamp", c, (0, -150, -42))
    front.rotation_euler = (pi / 2, 0, 0)
    stamp(front, [(-81, -26), (30, -26), (81, 2), (81, 26), (-81, 26)])
    for x, y, r in d.data["top_panel"]["fasteners"]:
        F.phillips(c, x - 120, 150 - y, -0.68, r, True)
    rear = S.holder("Rear fasteners", c, (120, 150, -d.H))
    rear.rotation_euler = (pi / 2, 0, pi)
    for x, y in [(60, 64), (119, 64), (180, 64), (181, 28), (46, 28)]:
        F.phillips(rear, x, y, 0, 2.5, True)


def fader(p, c, h):
    x, y, hor, width, length = S.slot(c)
    w, d = (length, width) if hor else (width, length)
    S.box(p, 0, 0, 0.004, w, d, 0.084, S.recess, 0.31, 0.031, "Slot opening")
    cap = S.holder("Cap:" + c["id"], p, (c["x"] - x, y - c["y"], 0))
    if hor:
        cap = S.holder("Crossfader spindle", cap)
        cap.rotation_euler.z = pi / 2
    S.box(cap, 0, 0, 0.08, 3.7, 1.6, 2.2, S.nickel, 0.2, 0.1, "Blade")
    stripe = S.mat("Orange spine", "ff7715", 0.39, 0.05)
    g = S.M._Part()
    g.mould(
        [
            (19.6, 8.91, 1.75),
            (20.2, 9.6, 2.12),
            (20.2, 9.6, 2.7),
            (19.85, 6.78, h - 1.16),
            (19.58, 6.43, h - 0.58),
            (19.08, 5.86, h - 0.22),
            (18.44, 5.08, h - 0.047),
        ],
        S.rubber,
        1.31,
        8,
    )
    g.mould(
        [
            (19.77, 1.07, 1.83),
            (20.28, 1.075, 2.15),
            (20.27, 1.075, 2.69),
            (19.93, 1.075, h - 1.14),
            (19.67, 1.08, h - 0.56),
            (19.14, 1.08, h - 0.17),
            (18.46, 1.08, h),
        ],
        stripe,
        0.14,
    )
    S.holder("Fader mould", cap, mesh=g.mesh("Fader mould"))


def part(p, c, w, d, h):
    key = c["id"]
    if c["type"].endswith("fader"):
        fader(p, c, h)
        return True
    if c["type"] == "button":
        import cap_print
        from PIL import ImageDraw

        face = cap_print.Face(w, d, c["light"])
        dark = "#14161e"
        face.mask.paste(face.surface)
        if key in ("fx.hpf", "fx.lpf"):
            # Printed filter response glyph sits below its name, on the same mould.
            face.cy -= face.scale * 1.46
            face.lettering(c["cap_text"], dark, 2.4, 7.5)
            face.cy += face.scale * 1.46
            direction = 1 if key == "fx.hpf" else -1
            for image in [face.surface, face.mask]:
                ImageDraw.Draw(image).line(
                    [
                        face.point(x * direction, y)
                        for x, y in [
                            (-2.45, 3.06),
                            (-1, 0.57),
                            (-0.44, 1.02),
                            (2.55, 1.02),
                        ]
                    ],
                    dark,
                    width=round(0.32 * face.scale),
                )
        else:
            face.lettering(c["cap_text"], dark, 2.48, 13.3)
        cap_print.button(
            p,
            "Opal key",
            w,
            d,
            0.014,
            h,
            face.material("23 " + c["cap_text"], 0.14),
            0.81,
            0.28,
        )
        return True
    if key == "mic.socket":
        F.dmx(p)
        for child in tuple(p.children):
            if child.name.startswith("Latch "):
                S.bpy.data.objects.remove(child, do_unlink=True)
        S.io_housing.open_well(p, 19.03)
        return True
    if key in ("rear.master_l", "rear.master_r"):
        S.io_housing.microphone(p, c, w)
        for child in tuple(p.children[0].children):
            if child.name.startswith(("Flange ear", "Cross recess screw")):
                child.location.x = 9.5 if child.location.x > 0 else -9.5
                child.scale.x = child.scale.y = 0.84
                for mesh in [child, *child.children]:
                    for slot in mesh.material_slots:
                        if slot.material == S.poly:
                            slot.link = "OBJECT"
                            slot.material = S.steel
        return True
    if key == "rear.ground":
        S.cyl(p, 0, 0, -0.08, 3.41, 7.42, S.nickel, 0.25, 64, "Post")
        S.cyl(p, 0, 0, 6.54, 7.75, 3.06, S.nickel, 0.42, 96, "Ground wheel")
        for i in range(7):
            r = 6.8 - i * 0.94
            S.tube(p, 0, 0, 9.58, r - 0.09, r, 0.024, S.steel, 76, "Turned rim")
        return True
    if key == "rear.power":
        S.box(p, 0, 0, 0.01, w, d, 1.19, S.poly, 0.98, 0.34, "Power fascia")
        S.box(p, 0, 0, 1.18, 10.22, 15.6, 0.24, S.recess, 1.46, 0.12, "Switch recess")
        rocker = S.box(p, 0, 0, 1.41, 9.7, 14.7, 2.73, S.black, 1.16, 0.56, "Rocker")
        rocker.rotation_euler.x = -0.098
        return True
    if c["type"] == "switch":
        S.box(p, 0, 0, 0.014, w, d, 0.14, S.recess, 0.6, 0.03, "Slide pocket")
        S.box(p, 0, 0, 0.15, 4.66, d - 0.3, h - 0.47, S.poly, 0.56, 0.16, "Slide")
        for x in [-1.7, -0.86, 0, 0.86, 1.7]:
            S.box(p, x, 0, h - 0.34, 0.42, d - 0.67, 0.34, S.black, 0.14, 0.08, "Rib")
        return True
    if c["type"] != "knob":
        return False

    def shape():
        tall = c["style"] == "tall"
        r = 4.81 if tall else 5.97
        g = S.M._Part()
        g.turn([(w * 0.44, 0), (w * 0.44, 1.12)], S.steel, 6, seal=True)
        g.turn(
            [
                (w * 0.48, 1.07),
                (w * 0.5, 1.25),
                (w * 0.5, 2.24),
                (w * 0.467, 2.74),
                (r + 0.31, 3.25),
                (r - 0.41, 3.33),
            ],
            S.rubber,
            96,
            seal=True,
        )

        def flute(i, j):
            return (
                -0.33
                * (0.5 + 0.5 * cos(8 * i * pi / 48)) ** 5
                * (0, 0, 1, 1, 0.7, 0, 0)[j]
            )

        g.turn(
            [
                (r + 0.35, 3.18),
                (r + 0.34, 3.51),
                (r + 0.29, 4.31),
                (r, h - 1.2),
                (r - 0.115, h - 0.73),
                (r - 0.48, h - 0.33),
                (r - 1.18, h - 0.12),
            ],
            S.mat("Dry grip", "1d1e23", 0.58, 0.07),
            96,
            seal=True,
            warp=flute,
        )
        g.mould(
            [(1.15, r, h - 0.71), (1.1, r - 0.16, h - 0.14), (0.93, r - 0.73, h)],
            S.ice,
            0.38,
            5,
            offset=(0, r / 2, 0),
        )
        g.mould(
            [
                (1.02, 1.16, 3.07),
                (1.04, 0.95, h - 1),
                (0.91, 0.77, h - 0.45),
                (0.81, 0.33, h - 0.13),
            ],
            S.ice,
            0.2,
            5,
            offset=(0, r - 0.27, 0),
        )
        return g

    S.turn(p, "Filter mixer dial", ("filter mixer", c["style"], w, h), shape)
    return True


def art(dev, draw, s):
    grey = "#e1e2e6"
    amber = "#e88121"

    def path(points, col=grey, width=0.35):
        draw.line(
            [(round(x * s), round(y * s)) for x, y in points],
            col,
            max(1, round(width * s)),
            joint="curve",
        )

    def ring(x, y, r):
        return ((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s)

    for c in dev.deck:
        if c["type"] != "knob":
            continue
        x, y = c["x"], c["y"]
        if c["id"] == "fx.frequency":
            for i, r in enumerate([0.95, 1.3, 1.51, 1.89, 2.24, 2.79, 3.45]):
                a = radians(i * 45 - 135)
                draw.ellipse(
                    ring(x + (10 + i * 0.42) * sin(a), y - (10 + i * 0.42) * cos(a), r),
                    fill=amber,
                )
            continue
        if x == 147 and y != 90.5:
            continue
        orange = c["style"] != "tall" or x == 93 and y > 61
        r = c["dia"] / 2 + (0.98 if orange else 0.37)
        if orange:
            draw.ellipse(ring(x, y, r), outline=amber, width=round(s))
        for deg in range(-144, 145, 36):
            if deg == 0 and y == 30.5:
                continue
            a = radians(deg)
            path(
                [
                    (x + u * sin(a), y - u * cos(a))
                    for u in [r, r + (1.94 if orange else 1.38)]
                ],
                amber if orange else grey,
                0.32,
            )
        if c["style"] == "eq" or y == 30.5 or x == 93 and y > 61:
            u = y - r - (1.25 if y == 30.5 else 3)
            draw.polygon(
                [((x + i) * s, (u + j) * s) for i, j in [(-1, -2), (1, -2), (0, 0)]],
                fill=grey,
            )
    for sign in [-1, 1]:

        def mirrored(points):
            path([(120 + sign * x, y) for x, y in points])

        mirrored([(76, 154.5), (45, 154.5), (42, 156.5), (42, 242.5)])
        mirrored(
            [
                (42, 47),
                (42, 131.5),
                (44, 134.5),
                (74, 134.5),
                (76, 131.5),
                (76, 87),
                (86.5, 75),
                (86.5, 47),
                (83.5, 44),
                (45, 44),
                (42, 47),
            ]
        )
        for j in range(12):
            mirrored([(47, 190 + j * 4), (52 if j in (0, 11) else 51, 190 + j * 4)])
    draw.rounded_rectangle(
        (110 * s, 28.4 * s, 130 * s, 110.8 * s),
        radius=3 * s,
        outline=grey,
        width=round(0.37 * s),
    )
    from PIL import Image

    # The two kill-EQ legends run along the outside channel borders.
    badge = Image.new("L", (round(26 * s), round(3.8 * s)))
    from PIL import ImageDraw

    S.ink.lettering(
        ImageDraw.Draw(badge),
        (badge.width / 2, badge.height / 2),
        "TOTAL KILL EQ",
        255,
        3.1 * s,
        24 * s,
    )
    for x, angle in [(38.5, 90), (201.5, -90)]:
        draw.bitmap(
            ((x - 1.9) * s, 48 * s), badge.rotate(angle, expand=True), fill=amber
        )
    path([(93, 69.9), (93, 77.4)])
    path([(93, 99.1), (93, 107)])
    path([(147, 44.2), (147, 50.0)])
    path([(147, 99.1), (147, 110.1)])
    path([(139, 187), (144, 188.4)])
    path([(139, 188.4), (144, 187)])
    path([(150.6, 188.5), (150.6, 186.9), (155, 186.9), (155, 188.5)])
    draw.arc(ring(195, 292, 3.6), 180, 360, grey, 3)
    for x in (192, 198):
        path([(x, 292), (x, 294.5)], grey, 1.3)


def wall(which, draw, xy, grey, s):
    def line(*pts):
        draw.line([xy(*p) for p in pts], grey, max(1, round(0.32 * s)), joint="curve")

    if which == "rear":
        for x in (60, 119, 180):
            line((x - 16, 68.4), (x - 16, 78.4), (x - 15, 79.4), (x - 10, 79.4))
            line((x - 16, 59.7), (x - 16, 50), (x - 15, 49), (x - 10, 49))
            if x != 119:
                line((x - 20, 64), (x - 12, 64))
        draw.rounded_rectangle(
            [xy(113, 43.7), xy(165.4, 10)],
            radius=1.2 * s,
            outline=grey,
            width=round(0.34 * s),
        )
        for x in [174, 188]:
            line((x - 2, 43.7), (x - 7.2, 43.7), (x - 7.8, 43), (x - 7.8, 31))
            line((x - 7.8, 25), (x - 7.8, 10.8), (x - 7.2, 10), (x - 2, 10))
        line((206, 27.8), (206, 26.4))
        for i in range(3):
            line((202.5 + 1.3 * i, 26.4 - 1.5 * i), (209.5 - 1.3 * i, 26.4 - 1.5 * i))
        # Reproduce the polarity icon from the rear marking.
        line((85.13, 13), (87.9, 13))
        line((90, 13), (94.9, 13))
        draw.arc(
            (xy(87.87, 15.13), xy(92.13, 10.87)), 39, 321, grey, width=round(0.31 * s)
        )
        draw.ellipse((xy(89.53, 13.47), xy(90.47, 12.53)), fill=grey)
        for x in [83, 97]:
            draw.ellipse(
                (xy(x - 2.13, 15.13), xy(x + 2.13, 10.87)),
                outline=grey,
                width=round(0.29 * s),
            )
            line((x - 1.31, 13), (x + 1.31, 13))
        line((97, 11.7), (97, 14.3))
    if which == "front":
        line((178, 10.9), (178, 10.1), (195, 10.1), (195, 11.2))
        draw.arc([xy(182, 15.3), xy(190, 7.3)], 180, 360, grey, round(0.41 * s))
        for x in [182.6, 189.4]:
            line((x, 12.8), (x, 11.4))
