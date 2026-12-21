"""Silkscreen and shot-through legends specific to the DDJ-200."""

from math import cos, sin, radians
from PIL import ImageDraw


def panel(draw, s, white):
    def p(*xy):
        return tuple(round(x * s) for x in xy)

    def width(i):
        return max(1, round(i * s))

    def line(*xy, n=0.29):
        draw.line(p(*xy), white, width(n))

    def ring(x, y, r, a=0, b=360, n=0.39):
        draw.arc(p(x - r, y - r, x + r, y + r), a, b, white, width(n))

    def frame(x, y, w, d, r=0.52, n=0.27):
        draw.rounded_rectangle(
            p(x - w / 2, y - d / 2, x + w / 2, y + d / 2),
            r * s,
            outline=white,
            width=width(n),
        )

    def dot(x, y, r=0.61, c=white):
        draw.ellipse(p(x - r, y - r, x + r, y + r), fill=c)

    for i, x in enumerate((163.01, 214.99)):
        o = i * 235.94
        mid = x + (20.6 if i else -20.6)
        line(mid, 3.75, mid, 200.44, n=0.53)
        bracket = x + (14.04 if i else -14.04)
        for y1, y2 in [(17.02, 39.41), (45.61, 68.01)]:
            line(bracket, y1, bracket, y2)
            yy = y1 if y1 == 17.02 else y2
            line(bracket, yy, bracket + (1.7 if not i else -1.7), yy)
        for y in (17.02, 42.49, 68.01):
            for t in range(-2, 3):
                if t:
                    a = radians(30 * t)
                    for sign in (-1, 1):
                        dot(x + sign * 9.63 * cos(a), y + 9.63 * sin(a))
            line(x, y - 10.05, x, y - 7.47, n=0.8)
            for sign in [-1, 1]:
                dot(x + sign * 9.63, y)
        ring(x, 93.49, 9.68, 124, 416, 1.04)
        for j in range(11):
            y = 121.76 + j * 3.9
            line(x - 11.31, y, x + 11.31, y, n=0.93 if j in (0, 10) else 0.27)
        frame(126.55 + o, 153.87, 20.6, 82.79, 2.91)
        for j in range(31):
            y = 123.87 + j * 2
            l = 9 if j % 5 == 0 else 7.89
            line(126.55 + o - l, y, 126.55 + o + l, y, n=0.36 if j % 5 == 0 else 0.17)
            if 0 < abs(15 - j) < 14:
                dot(113.28 + o, y, 0.21)
        for y in (158.07, 184.97):
            ring(o + 18.35, y, 12.245, n=0.74)
        for y in (159.92, 184.96):
            for xx in [41.35, 61.21, 81.07, 100.94]:
                frame(xx + o, y, 17.83, 17.78, 0.75)
        line(o + 32.37, 145, o + 51.42, 145, n=0.52)
        line(o + 90.71, 145, o + 109.78, 145, n=0.52)
        line(o + 82.97, 129.48, o + 91.21, 129.48, n=0.48)
        for a in (31, 133):
            ring(71.03 + o, 65.9, 59.24, a, a + 16)
        ring(71.03 + o, 65.9, 59.24, 208 if i else 300, 239 if i else 331, n=0.85)
    for j in range(-5, 6):
        x = 189 + 3.8 * j
        line(x, 177.4, x, 200.08, n=0.94 if abs(j) in (0, 5) else 0.26)
    for t in (-1, 1):
        x = 189 + 28.38 * t
        line(x - 0.94 * t, 187.08, x, 188.71, x - 0.94 * t, 190.34, n=0.47)
    line(181.8, 168.94, 189, 172.17, 196.2, 168.94, n=0.97)
    for j in range(32):
        y = 49.21 + j * 1.21
        if abs(y - 52.55) < 2.23 or abs(y - 70.59) < 2:
            continue
        for i in range(16):
            dot(176.41 + i * 1.59 + (j % 2) * 0.79, y, 0.13, "#818285")
    ring(189, 8.85, 1.92, n=0.46)
    line(188, 7.89, 189.99, 9.91, 189, 10.3, 189, 7.4, 190, 8.06, 188, 9.98, n=0.25)


def small(p, c, w, d, h):
    import __main__ as S
    from cap_print import Face, button

    shift = c["cap_text"] == "SHIFT"
    a, b = w - 0.39, d - 0.39
    face = Face(a, b, "#171719")
    for im in [face.surface, face.mask]:
        pen = ImageDraw.Draw(im)
        u, v = (5.72, 1.91) if shift else (a / 2, b / 2)
        pen.rectangle(
            (*face.point(-u, -v), *face.point(u, v)),
            outline=c["light"],
            width=round(face.scale * (4 if shift else 0.54)),
        )
    face.lettering(
        c["cap_text"],
        "#19191b" if shift else c["light"],
        2.79 if d > 6.7 else 2.24,
        w * 0.72,
    )
    S.box(p, 0, 0, 0.01, w + 1.23, d + 1.23, 0.16, S.recess, 0.79, 0.06, "Recess")
    button(
        p,
        "Key",
        w,
        d,
        0.08,
        h,
        face.material(c["id"], 0 if shift else 0.49),
        bevel=0.195,
    )
