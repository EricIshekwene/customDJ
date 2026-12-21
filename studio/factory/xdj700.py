"""Compact player assembly. Plan from DRI1271B 12–13, side profile from maker plate 7."""

from math import sin, cos, pi, radians, tau, atan2, hypot
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import __main__ as S
import flx_housing as F, mechanics as M


def artwork(w, d, tone="#111114", grain=False):
    s = 10
    im = Image.new("RGB", (round(w * s), round(d * s)), tone)
    if grain:
        rng = np.random.default_rng(700)
        metal = np.array(im, dtype=np.int16)
        stripe = rng.normal(0, 1.68, (metal.shape[0], 1, 1))
        im = Image.fromarray(
            np.uint8(
                np.clip(
                    metal + stripe + rng.normal(0, 1.17, metal.shape[:2])[:, :, None],
                    0,
                    255,
                )
            )
        )
    dr = ImageDraw.Draw(im)
    white = "#e1e2e6"
    dark = "#151517"

    def p(*a):
        return tuple(round(s * n) for n in a)

    def word(x, y, t, h=3.12, width=24, ink=white):
        S.ink.lettering(dr, p(x, y), t, ink, h * s, width * s)

    def line(a, b, c, d, w=0.43, ink=white):
        dr.line(p(a, b, c, d), fill=ink, width=round(w * s))

    def rect(x, y, w, d, r, tone):
        dr.rounded_rectangle(
            p(x - w / 2, y - d / 2, x + w / 2, y + d / 2), round(r * s), fill=tone
        )

    return im, p, dr, word, line, rect


def plate(d):
    im, p, dr, word, line, rect = artwork(d.W, d.D, "#1d1d1f", True)
    for x, title in [
        (15.92, "• IN / 4BEAT"),
        (41.36, "OUT"),
        (71.96, "RELOOP/EXIT"),
        (191.53, "VINYL MODE"),
        (217.48, "TEMPO"),
    ]:
        word(x, 120.53, title, 3.81, 25 if x in (15.92, 191.53) else 28)
    word(217.48, 124.72, "±6 / ±10 / ±16 / WIDE", 2.78, 24.68)
    word(217.48, 141.35, "MASTER TEMPO", 3.53, 29.63)
    for x, a, b in [(15.92, "IN ADJUST", 17.5), (41.36, "OUT ADJUST", 20.37)]:
        rect(x, 144.97, b, 4.26, 0.71, "#dbdbdd")
        word(x, 144.97, a, 2.81, b - 1, "#101014")
    line(26.17, 131.63, 31.47, 131.63)
    line(51.65, 131.63, 62.25, 131.63)
    word(56.7, 127.58, "LOOP", 3.36, 11.3)
    for y, title in [(163.46, "TRACK SEARCH"), (189.15, "SEARCH")]:
        rect(24.04, y, 32.67, 15.84, 7.87, "#090a0c")
        word(24.04, y - 11.13, title, 3.56, 30)
    word(24.11, 257.02, "PLAY / PAUSE", 3.56, 25.94)
    rect(217.53, 228.74, 21.71, 124.78, 2.12, "#08080a")
    rect(217.53, 228.74, 20.26, 123.1, 1.62, "#303034")
    for i in range(-25, 26):
        y = 229.23 + 2 * i
        a = 9.05 if i % 5 == 0 else 8.1
        line(217.53 - a, y, 217.53 + a, y, 0.31)
        if 1 < abs(i) < 24:
            dr.ellipse(p(203.32, y - 0.32, 203.96, y + 0.32), fill="#e2e2e4")
    for y, title in [(179.23, "−"), (229.23, "0"), (279.23, "+")]:
        word(203.65, y, title, 3.78, 5)
    word(217.53, 285.35, "TEMPO", 3.29, 18)
    for sign, stroke, title in [(-1, "−", "REV"), (1, "+", "FWD")]:
        x = 119.2 + sign * 54.25
        word(x, 274.23, stroke, 3.71, 8)
        word(x, 278.88, title, 3.58, 12)
        points = []
        for i in range(25):
            a = radians(46.42 - i * 0.51)
            points.append(p(119.22 + sign * 79.45 * sin(a), 212.16 + 79.45 * cos(a)))
        dr.line(points, fill="#e0e0e1", width=5)
        x, y = points[-1]
        dr.polygon(
            [(x, y), (x + sign * 43, y - 22), (x + sign * 34, y - 33)], "#eeeeef"
        )
    return im


def hood(dev):
    im, p, dr, word, line, rect = artwork(238, 115, "#0e0e11")
    word(21.6, 53.36, "— USB STOP", 2.87, 21)
    word(209.26, 25.9, "BACK", 3, 10.15)
    line(199.83, 25.5, 203.15, 25.5)
    line(199.83, 25.5, 201.14, 24.56)
    line(199.83, 25.5, 201.14, 26.48)
    line(203.15, 25.5, 203.15, 26.83)
    line(203.15, 26.83, 199.83, 26.83)
    word(225.38, 24.57, "TAG TRACK", 2.41, 14.96)
    word(225.38, 27.37, "/ REMOVE", 2.47, 14.6)
    word(222.87, 10.5, "SLEEP", 2.73, 10.55)
    line(199, 7, 199, 10.5, 0.55)
    line(199, 10.5, 204.08, 10.5, 0.53)
    dr.arc(p(205.1, 8.27, 209.61, 12.78), -61, 241, "#efefef", 5)
    line(207.34, 7.88, 207.34, 10.37, 0.54)
    # Trident on the upper right of the USB door
    line(19.04, 21.2, 24.8, 21.2)
    line(20.4, 21.2, 21.8, 20.1)
    line(21.8, 20.1, 22.76, 20.1)
    line(21.76, 21.2, 22.55, 22.06)
    line(22.55, 22.06, 24, 22.06)
    dr.ellipse(p(18.36, 20.64, 19.58, 21.86), fill="white")
    dr.polygon([p(24.41, 20.62), p(25.72, 21.2), p(24.41, 21.8)], fill="white")
    word(21.62, 98.32, "MP3 / AAC / WAV / AIFF", 2.41, 27.31)
    mat = S.mat("Smoked upper panel", r=0.179, m=0.08, image=lambda: im)
    return mat, lambda q: (0.5 + q.x / dev.W, 1 - (dev.D / 2 - q.y) / 115)


def wall():
    im, p, dr, word, line, rect = artwork(208.5, 27.1, "#232326")
    for x, t in [
        (54.12, "DC IN"),
        (72.48, "R"),
        (89.37, "AUDIO OUT"),
        (106.47, "L"),
        (118.89, "LINK"),
        (187.83, "USB"),
    ]:
        word(x - 14.75, 23.74, t, 2.56, 18.52)
    word(39.38, 4.55, "12 V", 2.45, 10)
    dr.arc(p(21.45, 17.21, 25.98, 21.74), -61, 241, "#efefef", 5)
    line(23.72, 16.72, 23.72, 19.64, 0.54)
    line(23.72, 22.2, 23.72, 25.07, 0.51)
    dr.rectangle(p(193.55, 23.04, 196.61, 25.92), fill="white")
    dr.arc(p(194, 20.75, 196.2, 24), 180, 360, "white", 5)
    return im


def stand(c, d):
    # Each arm spans opposite feet. The separate twist locks meet the lower tray.
    base = S.holder("Removable stand", c, (0, 0, -d.H))
    stock = S.mat("Stand polymer", "1b1b1c", 0.41, 0.18)
    for q in d.body["feet"]["centres_mm"]:
        x, y = q["x"] - 119, d.D / 2 - q["y"]
        leg = M._Part()
        leg.turn(
            [(21.38, 0.03), (22.14, 0.39), (22.32, 1.83), (21.62, 2.24)],
            S.rubber,
            n=112,
            seal=True,
        )
        leg.turn(
            [
                (26.74, 1.76),
                (29.63, 4.53),
                (29.9, 5.24),
                (29.21, 21.72),
                (28.62, 22.96),
                (26.28, 25.1),
                (23.06, 25.65),
                (16.24, 25.78),
                (15.81, 27.7),
            ],
            stock,
            n=132,
            seal=True,
        )
        S.holder("Stand foot", base, (x, y, 0), leg.mesh("Stand foot"))
        # Flare the root at the central hub, narrow each diagonal near the foot.
        arm = S.holder("Stand spoke", base)
        arm.rotation_euler.z = atan2(y, x)
        g = M._Part()
        for i, (x0, w, z) in enumerate(
            [
                (0, 59, 4.85),
                (35, 51.84, 5.27),
                (73, 41.75, 6.28),
                (109, 40.75, 5.73),
                (hypot(x, y) - 13, 44.12, 4.73),
            ]
        ):
            points = [
                (x0, b * w / 2 + a, h)
                for b, a, h in [
                    (-1, 1, z),
                    (1, -1, z),
                    (1, 0, z + 1.67),
                    (1, 0, 20.79),
                    (1, -2, 23.11),
                    (-1, 2, 23.11),
                    (-1, 0, 20.79),
                    (-1, 0, z + 1.67),
                ]
            ]
            row = g.loop(points)
            if i:
                g.wall(prev, row, stock, False)
            else:
                g.face(row[::-1], stock)
            prev = row
        g.face(prev, stock)
        S.holder("Spoke", arm, mesh=g.mesh("Stand beam"))
        for r in (9.7, 16.1):
            S.tube(base, x, y, 0.001, r, r + 0.32, 0.17, S.black, 80, "Grip ring")
    S.cyl(base, 0, 0, 4.52, 37.15, 19.12, stock, 1.36, 112, "Stand bridge")
    for y in (-27.41, 23.55):
        S.box(base, 0, y, 22.42, 17, 12.8, 6.66, S.poly, 2.2, 0.82, "Latch")


def shell(d, c, finish):
    D = d.D
    # Fold at the front, taper down below the stand attachment points.
    g = M._Part()
    g.mould(
        [
            (216.12, D - 24, 27.5 - d.H),
            (232.53, D - 11, 41 - d.H),
            (233.29, D - 6, 51.66 - d.H),
        ],
        S.poly,
        3.29,
        9,
    )
    S.holder("Lower tray", c, mesh=g.mesh("Lower tray"))
    S.box(c, 0, 0, -35.61, d.W - 0.19, D - 0.17, 33.52, finish, 3.82, 0.57, "Unibody")
    # Recess for connector panel through the rear return and rear edge of the plate.
    for label in ["Plate", "Unibody"]:
        tool = S.box(
            c,
            0,
            D / 2 - 3.64,
            62.95 - d.H,
            209.42,
            28.36,
            29.44,
            S.black,
            2.38,
            1.1,
            "Bay die",
        )
        tool.data = tool.data.copy()
        F.subtract(S.bpy.data.objects[label], tool)
    mat = S.mat("Rear inset", r=0.53, m=0.13, image=wall)
    mount = S.holder("Mount rail", c, (0, D / 2, -d.H))
    mount.rotation_euler = (pi / 2, 0, pi)
    S.box(
        c,
        0,
        D / 2 - 4.1,
        76.69 - d.H,
        208.5,
        27.1,
        0.78,
        mat,
        3.61,
        0.18,
        "Rear apron",
        True,
    ).rotation_euler = (pi / 2, 0, pi)
    S.box(
        c,
        0,
        D / 2 - 16,
        76.69 - d.H,
        209.1,
        29.68,
        11.74,
        S.recess,
        2.53,
        0.31,
        "Rear block",
    ).rotation_euler = (pi / 2, 0, pi)
    for x in (-45.14, 45.14):
        F.phillips(mount, x, 57.62, -0.07, 3.16)
    stand(c, d)


def return_cut(d, c):
    tool = S.box(
        c,
        0,
        d.D / 2 - 3.64,
        62.95 - d.H,
        209.42,
        28.36,
        29.44,
        S.black,
        2.38,
        1.1,
        "Bay die",
    )
    tool.data = tool.data.copy()
    F.subtract(S.bpy.data.objects["Display hood"], tool)


def spindle(p, q, h):
    r = q["dia"] / 2
    top = q["top_dia"] / 2
    hub = S.holder("Rotor:" + q["id"], p)
    S.tube(
        p,
        0,
        0,
        0.01,
        r - 0.27,
        q["recess_dia"] / 2,
        0.41,
        S.mat("Jog throat", "101113", 0.14, 0.27),
        180,
        "Jog recess",
    )
    g = M._Part()
    finish = S.mat("Graphite jog collar", "252529", 0.31, 0.27)
    count = q["scallop"]["count"]
    n = count * 24

    def indent(i, j):
        rho = r + (top + 1.9 - r) * j / 20
        da = (i * 360 / n) % 18 - 9
        a = radians(da) * rho / 7.84
        b = (rho - 63.36) / 5.64
        return -2.15 * max(0, 1 - a * a - b * b) ** 1.28

    g.turn(
        [(r + (top + 1.9 - r) * j / 20, 0.21 + 10.18 * j / 20) for j in range(21)],
        finish,
        n=n,
        warp=indent,
    )
    for i in range(count):
        for j, rho in enumerate(q["bumps"]["r_mm"]):
            a = tau * i / count + radians(0.82 if j == 1 else -1.09)
            z = 0.21 + 10.18 * (r - rho) / (r - top - 1.9)
            row = g.turn(
                [(1.03, -0.22), (0.9, 0.17), (0.58, 0.37)],
                S.poly,
                14,
                origin=(rho * cos(a), rho * sin(a), z),
                axis=(0.625 * cos(a), 0.625 * sin(a), 0.78),
            )
            g.face(row[-1], S.poly)
    g.turn(
        [(r - 0.42, 0.12), (r + 0.13, 0.37), (r, 0.73), (r - 0.68, 0.85)],
        S.black,
        162,
        ring=True,
    )
    g.turn(
        [
            (top + 1.86, 10.23),
            (top + 1.73, 11.19),
            (top + 0.24, 11.52),
            (top + 0.2, 12.95),
            (top - 0.22, 13.47),
            (top - 0.84, 13.37),
            (top - 0.84, 10.17),
        ],
        S.black,
        170,
        ring=True,
    )
    plate = S.mat("Machined touch plate", "38383b", 0.342, 0.49)
    rings = [(top - 0.53, 13.2), (top - 0.72, 13.77)]
    for i in range(110):
        a = top - 0.91 - i * 0.48
        rings.extend([(a, h), (a - 0.22, h - 0.023)])
    g.turn(rings, plate, 164, seal=True)
    S.holder("Jog platter", hub, mesh=g.mesh("Radial touch plate"))


def transport(p, q, w, h):
    r = w / 2
    S.cyl(p, 0, 0, 0.007, 15.39, 0.15, S.recess, 0.07, 120, "Transport recess")
    g = M._Part()
    g.turn(
        [
            (12.77, 0.1),
            (12.98, 0.18),
            (14.68, 0.89),
            (15.14, 0.83),
            (15.35, 0.32),
            (15.35, 0.08),
        ][::-1],
        S.black,
        136,
        ring=True,
    )
    g.turn(
        [
            (r - 0.48, 0.1),
            (r, 0.64),
            (r - 0.04, 1.07),
            (r - 1.08, h - 0.07),
            (r - 1.19, h),
            (r - 1.24, 0.1),
        ],
        S.steel,
        140,
        ring=True,
    )
    S.holder("Transport shoulder", p, mesh=g.mesh("Machined shoulder"))

    def art():
        import club_keys

        img = club_keys.face(q["id"].endswith("play"), True, True)
        a = np.array(img).copy()
        from PIL import ImageFilter

        mask = Image.fromarray(np.uint8(a[:, :, 0] < 50) * 255)
        a[np.asarray(mask.filter(ImageFilter.MaxFilter(13))) > 0] = [7, 7, 8]
        isInk = np.asarray(mask.filter(ImageFilter.MaxFilter(3))) > 0
        a[isInk] = [int(q["light"][i : i + 2], 16) for i in (1, 3, 5)]
        return Image.fromarray(a)

    mat = S.mat(
        "Ink on disc " + q["id"].split(".")[-1], r=0.247, m=0.68, image=art, glow=0.16
    )
    g = M._Part()
    g.turn([(r - 1.15, 0.11), (r - 1.16, h - 0.02), (r - 1.21, h)], mat, 146, seal=True)
    S.holder("Spun metal cap", p, mesh=g.mesh("Transport face", (w - 2.42, w - 2.42)))


def control(p, q, w, d, h):
    name = q["id"]
    if name == "hood.display":
        import club, cdjx

        club.display(p, q, w, d, False)
        cdjx.glass(p, q, w, d)
    elif name == "jog.wheel":
        spindle(p, q, h)
    elif name == "hood.rotary":
        S.cyl(p, 0, 0, 0.007, 15.06, 0.37, S.black, 0.14, 96, "Browse seat")
        g = M._Part()
        g.turn(
            [
                (14.86, 0.24),
                (13.42, 0.83),
                (10.79, 1.18),
                (9.37, 1.26),
                (9.73, 1.96),
                (9.37, h - 0.71),
                (8.95, h - 0.21),
                (8.21, h),
            ],
            S.mat("Polished encoder", "161619", 0.198, 0.21),
            144,
            warp=lambda i, j: (
                -0.47 * (1 + cos(i * tau * 9 / 144)) if j in (4, 5) else 0
            ),
            seal=True,
        )
        S.holder("Encoder skirt", p, mesh=g.mesh("Encoder"))
        S.cyl(
            p,
            0,
            0,
            h - 0.37,
            8.24,
            0.46,
            S.mat("Smoked chrome", "39393c", 0.23, 0.67),
            0.15,
            105,
            "Encoder crown",
        )
    elif name == "hood.usb":
        S.box(p, 0, 0, 0, w, d, 0.43, S.recess, 3.55, 0.14, "Slide pocket")
        S.box(
            p,
            0,
            1.17,
            0.31,
            w - 2.67,
            d - 3.97,
            0.56,
            S.mat("USB shutter", "414143", 0.48, 0.43),
            2.4,
            0.21,
            "Dust door",
        )
        S.box(p, 0, -5, 0.818, 10.12, 1.52, 0.51, S.poly, 0.59, 0.18, "Tab")
    elif name == "hood.usb_led":
        S.box(p, 0, 0, 0, w, d, 0.38, S.gel(q["light"]), 0.72, 0.15, "USB LED")
    elif name == "hood.sleep":
        S.cyl(p, 0, 0, 0, 0.71, 0.42, S.gel(q["light"]), 0.15, 32, "Sleep lamp")
    elif name in ("transport.cue", "transport.play"):
        transport(p, q, w, h)
    elif name.startswith("transport."):
        import cap_print

        cap_print.search(p, q, w, h)
    elif q["type"] == "button":
        r = q["bezel_dia"] / 2
        S.cyl(p, 0, 0, 0.019, r, 0.29, S.recess, 0.12, 78, "Button recess")
        if r > 5:
            g = M._Part()
            g.turn(
                [
                    (r - 0.18, 0.15),
                    (r - 0.22, 0.74),
                    (r - 0.46, 0.76),
                    (r - 1.36, 0.33),
                    (r - 1.36, 0.16),
                ],
                S.mat("Slot rim", "262628", 0.24, 0.45),
                86,
                ring=True,
            )
            S.holder("Key bowl", p, mesh=g.mesh("Finger bowl"))
        if name == "hood.back":
            S.tube(p, 0, 0, 0.57, 5.16, 5.55, 0.29, S.ice, 68, "Back rim")
        if name in ("loop.in", "loop.out"):
            S.cyl(
                p, 0, 0, 0.24, w / 2, h - 0.24, S.gel(q["light"]), 0.64, 78, "Loop lamp"
            )
        else:
            radius = min(w / 2, r - 1.38 if r > 5 else r - 0.45)
            S.cyl(p, 0, 0, 0.17, radius, h - 0.17, S.black, 0.58, 72, "Key")
            if q.get("light"):
                S.cyl(
                    p,
                    0,
                    0,
                    h - 0.035,
                    1.55,
                    0.14,
                    S.gel(q["light"]),
                    0.06,
                    46,
                    "Status LED",
                )
    else:
        return False
    return True
