"""3000X overhung glass, browse flank, USB ports and panel artwork."""

from math import cos, sin, radians, tan, tau
from PIL import Image, ImageDraw
import __main__ as S


def support(c, dev, z):
    # The top and front elevations give a 12.6 degree rake. Tilted glass
    # extends 66.6 mm beyond the rear base. The wing has a shallow lip over the right return.
    levels = [
        (121.0, -0.09),
        (120.2, 1.88),
        (-60.6, z - 0.09),
        (-66.6, z - 26.43),
        (-1.1, -0.38),
        (118.65, -0.56),
    ]

    def height(y):
        return 2.25 + (120.2 - y) * tan(radians(12.6))

    edge = [
        (99.3, height(99.3)),
        (18.1, height(18.1)),
        (17.05, height(18.1) - 1.36),
        (17.05, -0.13),
        (100.53, -0.13),
        (100.53, height(99.3) - 1.33),
    ]
    S.housings.prism(
        c,
        "Browse wing",
        [(295.66 - dev.W / 2, dev.D / 2 - y, v) for y, v in edge],
        (36.34, 0, 0),
        S.poly,
    )
    return levels


def plate(draw, s):
    white = "#eeeef0"
    grey = "#b9b9bf"
    black = "#0e0e11"

    def p(*args):
        return [round(v * s) for v in args]

    def box(x, y, w, d, r):
        draw.rounded_rectangle(
            p(x - w / 2, y - d / 2, x + w / 2, y + d / 2),
            round(r * s),
            "#19191b",
            black,
            round(0.74 * s),
        )

    def line(x, y, u, v, w=0.36):
        draw.line(p(x, y, u, v), white, max(1, round(w * s)))

    for x, y in [(317.75, 139.26), (263.54, 193.27)]:
        for j in range(13):
            a = radians((j - 6) * 22.5)
            a, b = x + 8.57 * sin(a), y - 8.57 * cos(a)
            draw.ellipse(p(a - 0.3, b - 0.3, a + 0.3, b + 0.3), fill=white)
        line(x, y - 6.6, x, y - 9.52, 0.64)
    for x, y, w, d, r in [
        (317.77, 343.1, 24.29, 128, 3.08),
        (318, 163.84, 37.4, 15.32, 2.88),
        (317.74, 200.53, 37.48, 33.64, 2.37),
        (28.27, 285.42, 37.76, 18.21, 8.92),
        (28.27, 312.14, 37.76, 18.21, 8.92),
    ]:
        box(x, y, w, d, r)
    for j in range(-24, 25):
        if abs(j) < 2:
            continue
        y = 343.08 + j * 2
        draw.ellipse(p(302.91, y - 0.164, 303.32, y + 0.164), fill=grey)
    x = 317.82
    line(x - 10, 147.63, x - 8.29, 147.63)
    line(x - 8.29, 147.63, x - 8.29, 150.14)
    line(x - 8.29, 150.14, x - 6, 150.14)
    line(x + 5, 147.63, x + 7.46, 150.14)
    line(x + 7.46, 150.14, x + 9.86, 150.14)
    for x, y, title, w in [
        (18, 176.56, "IN ADJUST", 17.98),
        (43.69, 176.56, "OUT ADJUST", 20.04),
        (18, 199.96, "1/2X", 8.58),
        (43.69, 199.96, "2X", 8.54),
    ]:
        draw.rounded_rectangle(
            p(x - w / 2, y - 2.04, x + w / 2, y + 2.04), round(s * 0.58), fill="#d4d5d8"
        )
        S.ink.lettering(draw, p(x, y), title, black, s * 2.59, (w - 1) * s)
    # Computer port and power symbols on the horizontal surface.
    line(32.2, 11.84, 38.88, 11.84)
    draw.rectangle(p(33.2, 8.21, 37.88, 10.9), outline=white, width=round(0.46 * s))
    draw.arc(p(313.96, 5.54, 318.05, 9.63), -61, 241, white, max(1, round(0.39 * s)))
    line(316, 4.82, 316, 7.83, 0.49)


def rear(dr, xy, s):
    white = "#e0e2e8"
    for x0, x1, caption in [
        (74.13, 110.2, "AUDIO OUT"),
        (110.2, 133.48, "DIGITAL OUT"),
        (166.1, 189.82, "LINK"),
    ]:
        dr.rectangle(
            (*xy(x0, 65.67), *xy(x1, 36.15)), outline=white, width=round(0.38 * s)
        )
        dr.rectangle((*xy(x0, 40.44), *xy(x1, 36.15)), fill=white)
        S.ink.lettering(
            dr,
            xy((x0 + x1) / 2, 38.21),
            caption,
            "#0e0e10",
            3.18 * s,
            (x1 - x0 - 1.48) * s,
        )
    for x, z, label in [(80.44, 60, "R"), (104.2, 60, "L"), (84, 30.37, "AC IN")]:
        S.ink.lettering(dr, xy(x, z), label, white, s * 3, 13 * s)
    dr.rectangle(
        (*xy(249.9, 50.33), *xy(254.53, 47.87)), outline=white, width=round(0.39 * s)
    )
    dr.line((*xy(248.7, 46.58), *xy(255.58, 46.58)), fill=white, width=round(0.52 * s))
    dr.arc((*xy(26.2, 71), *xy(31.4, 65.8)), -61, 241, white, max(1, round(0.39 * s)))
    dr.line((*xy(28.8, 71.88), *xy(28.8, 68.6)), fill=white, width=round(0.44 * s))


def nfc():
    im = Image.new("RGB", (256, 256), "#17171a")
    pen = ImageDraw.Draw(im)
    for i in (0, 1):
        for j in (0, 1):
            x, y = 13 + i * 230, 14 + j * 228
            pen.line(
                [(x + (1 - 2 * i) * 24, y), (x, y), (x, y + (1 - 2 * j) * 24)],
                "#919195",
                5,
            )
    pen.rounded_rectangle((94, 57, 162, 183), 6, outline="#eeeeec", width=5)
    pen.polygon(
        [(128, 95), (145, 113), (128, 145), (112, 112)], outline="#eeeeec", width=4
    )
    pen.rounded_rectangle((106, 218, 150, 230), 4, fill="#eeeeef")
    return im


def control(p, q, w, d, h):
    name = q["id"]
    if name == "front.nfc":
        S.box(
            p,
            0,
            0,
            -0.16,
            w,
            d,
            0.35,
            S.mat("NFC window", r=0.31, m=0.08, image=nfc),
            1,
            0.12,
            "NFC glass",
            True,
        )
    elif name in ("media.usb1", "media.usb2"):
        S.box(
            p, 0, 0, 0.003, w + 0.75, d + 0.75, 0.17, S.recess, 1.44, 0.07, "USB pocket"
        )
        S.box(p, 0, 0, 0.16, w, d, 0.46, S.black, 0.81, 0.21, "Spill guard")
        S.box(
            p, 0, 1.83, 0.6, w - 1.53, 14.24, 0.36, S.poly, 0.74, 0.16, "Socket bezel"
        )
        a, b, r = (14, 6, 0.6) if name.endswith("1") else (9.12, 3.52, 1.59)
        S.box(p, 0, 2.84, 0.91, a, b, 0.25, S.nickel, r, 0.12, "Metal lip")
        S.box(
            p,
            0,
            2.84,
            1.15,
            a - 0.6,
            b - 0.52,
            0.085,
            S.recess,
            r - 0.27,
            0.034,
            "Recess",
        )
        S.box(
            p,
            0,
            2.84 + (0.86 if a > 10 else 0),
            1.229,
            a - 2.38,
            1.62 if a > 10 else 0.51,
            0.07,
            S.poly,
            0.25,
            0.03,
            "USB key",
        )
        S.box(
            p,
            0,
            -8.39,
            0.61,
            w - 2.82,
            1.32,
            0.18,
            S.gel("#e8e9ff"),
            0.27,
            0.08,
            "Pilot",
        )
    elif name == "hotcue.call_delete":
        S.box(p, 0, 0, 0.01, w, d, 0.47, S.recess, 0.87, 0.08, "Call pocket")
        S.box(p, 0, 0, 0.33, w - 1.24, d - 1.27, 0.36, S.poly, 0.76, 0.13, "Call seat")
        S.box(p, 0, 0, 0.64, 8.64, 7.21, 0.31, S.black, 0.65, 0.12, "Key shoulder")
        S.box(p, 0, 0, 0.89, 7.51, 6.35, 0.77, S.nickel, 0.65, 0.31, "Call switch")
    elif name in ("loop.in", "loop.out"):
        S.cyl(p, 0, 0, 0.02, 8.86, 0.42, S.black, 0.15, 86, "Loop seat")
        S.tube(p, 0, 0, 0.36, 5.51, 7.15, 1.24, S.gel("#ffac22"), 84, "Loop light")
        S.cyl(p, 0, 0, 0.38, 5.47, h - 0.38, S.poly, 0.62, 84, "Loop key")
    elif name == "wing.rotary_selector":
        S.cyl(p, 0, 0, -0.29, 16.67, 1.37, S.black, 0.38, 106, "Rotary dish")
        S.tube(p, 0, 0, 1.05, 10.42, 12.35, 0.75, S.gel("#f7f7ff"), 98, "Browse ring")
        S.tube(p, 0, 0, 0.99, 9.46, 10.46, 0.72, S.steel, 88, "Metal trim")
        g = S.M._Part()
        g.turn(
            [
                (9, 0.71),
                (9.09, 1.95),
                (9, 2.61),
                (9, h - 1.24),
                (8.61, h - 0.71),
                (7.65, h - 0.55),
            ],
            S.poly,
            128,
            seal=True,
            warp=lambda i, j: -0.61 * (0.5 + 0.5 * cos(tau * i / 8)) if j >= 2 else 0,
        )
        g.turn(
            [(7.72, h - 0.56), (7.56, h - 0.11), (6.99, h), (0.42, h - 0.37)],
            S.mat("Machined browse cap", "5a5a5c", 0.32, 0.78),
            92,
            seal=True,
        )
        S.holder("Browse encoder", p, mesh=g.mesh("Browse encoder"))
    elif name in ("right.tempo_range", "right.master_tempo"):
        S.cyl(p, 0, 0, 0, w / 2 + 0.34, 0.34, S.recess, 0.16, 76, "Tempo seat")
        S.cyl(p, 0, 0, 0.31, w / 2, h - 0.31, S.nickel, 0.43, 84, "Spun key")
        if name == "right.master_tempo":
            S.cyl(
                p, 0, 0, h - 0.03, 1.52, 0.13, S.gel("#ff1010"), 0.06, 36, "Tempo lens"
            )
    else:
        return False
    return True


def recess(p, r, seat):
    g = S.M._Part()
    a = S.mat("Turned jog recess", "464647", 0.215, 0.82)
    g.turn(
        [
            (seat, 0.02),
            (seat, 0.47),
            (seat - 0.39, 0.62),
            (r + 5.8, 0.53),
            (r + 1.26, 0.15),
            (r - 0.28, 0.012),
        ],
        a,
        n=192,
        ring=True,
    )
    S.holder("Jog recess", p, mesh=g.mesh("Spun rim"))


def glass(p, q, w, d):
    lens = S.mat("Cover glass", "fcfdff", 0.085, 0.0)
    bs = lens.node_tree.nodes["Principled BSDF"]
    bs.inputs["Transmission Weight"].default_value = 1
    bs.inputs["IOR"].default_value = 1.47
    bs.inputs["Specular IOR Level"].default_value = 0.13
    S.box(
        p, 0, 0, 0.641, w - 1.12, d - 1.12, 0.31, lens, 1.63, 0.119, "Lens." + q["id"]
    )


def chamfer(c, dev):
    """Five sections of the palm rest, deeper under the platter than at the ends."""
    import flx_housing as F

    stations = [
        (-176, 6.15),
        (-104.2, 6.15),
        (-92.8, 9.73),
        (92.8, 9.73),
        (104.2, 6.15),
        (176, 6.15),
    ]
    for label in ("Plate", "Front", "Unibody"):
        g = S.M._Part()
        for i, (x, step) in enumerate(stations):
            y = -dev.D / 2
            row = g.loop([(x, y - 2, -step - 2), (x, y + step + 2, 2), (x, y - 2, 2)])
            if i:
                g.wall(prev, row, S.black, False)
            else:
                g.face(row[::-1], S.black)
            prev = row
        g.face(prev, S.black)
        tool = S.holder("Palm rest die", c, mesh=g.mesh("Palm die"))
        F.subtract(S.bpy.data.objects[label], tool)
    # Satin strip over the clipped edge of the plate and top of the front wall.
    finish = S.mat("Palm rest", "252527", 0.325, 0.48)
    g = S.M._Part()
    for i, (x, step) in enumerate(stations):
        x = min(168.5, max(-168.5, x))
        y = -dev.D / 2
        row = g.loop(
            [
                (x, y + 0.04, -step - 0.22),
                (x, y + step - 0.31, -0.02),
                (x, y + step - 0.04, -0.01),
                (x, y, -step + 0.03),
            ]
        )
        if i:
            g.wall(prev, row, finish, False)
        else:
            g.face(row[::-1], finish)
        prev = row
    g.face(prev, finish)
    S.holder("Front fold", c, mesh=g.mesh("Front fold"))
