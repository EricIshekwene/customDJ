"""Dark rubber keys with masked light paths. Dimensions are mm.

The 5000 px maker top image has 4035 px across the 511.4 mm body. The
ring dimensions come from the dossier. Symbol paths follow the measured
bounding boxes at 7.89 px/mm, rounded to 0.1 mm. These are original paths.
"""

import __main__ as S
from math import cos, sin, pi
from PIL import ImageDraw

from cap_print import Face, button


def icon(face, symbol, color):
    pt = face.point

    def rect(x, y, a, b):
        return (*pt(x, y), *pt(a, b))

    def line(mm):
        return max(1, round(face.scale * mm))

    for target in face.surface, face.mask:
        pen = ImageDraw.Draw(target)
        if symbol == "two_notes":
            for x, y in ((-1.18, 0.86), (1.18, 1.62)):
                pen.ellipse(rect(x - 0.76, y - 0.56, x + 0.76, y + 0.56), color)
                pen.line([pt(x + 0.56, y), pt(x + 0.56, y - 3.04)], color, line(0.42))
        elif symbol == "hotcue":
            pen.polygon([pt(-1.27, -2.22), pt(1.27, -2.22), pt(0, -0.91)], color)
            pen.line([pt(0, -1.2), pt(0, 2.22)], color, line(0.43))
        elif symbol == "stems":
            for y in (-1.22, 1.22):
                for x in (-2.15, 0):
                    for i, half in enumerate((0.99, 0.62, 0.25)):
                        pen.rectangle(rect(x + i * 0.71, y - half, x + (i + 1) * 0.71, y + half), color)
        elif symbol == "pattern":
            for i in range(3):
                for j in range(2):
                    x, y = (i - 1) * 2.11, (j - 0.5) * 2.11
                    box = rect(x - 0.79, y - 0.79, x + 0.79, y + 0.79)
                    filled = i == 1 if j else i != 1
                    pen.rectangle(box, fill=color if filled else None, outline=color, width=line(0.33))
        elif symbol == "flux_loop":
            pen.arc(rect(-3.17, -1.62, 0.07, 1.62), 90, 270, color, line(0.46))
            pen.arc(rect(-0.07, -1.62, 3.17, 1.62), -90, 90, color, line(0.46))
            pen.rectangle(rect(-1.55, -1.62, 1.55, -1.16), color)
            pen.rectangle(rect(0.4, 1.16, 1.55, 1.62), color)
            pen.polygon([pt(-0.46, 1.62), pt(1.08, 0.08), pt(1.08, 1.62)], color)
        elif symbol == "★":
            pts = []
            for i in range(10):
                r, t = (1.8 if i % 2 == 0 else 0.84), i * pi / 5
                pts.append(pt(r * sin(t), 0.16 - r * cos(t)))
            pen.polygon(pts, color)
        elif symbol == "play":
            pen.polygon([pt(-1.52, -1.71), pt(-1.52, 1.71), pt(1.52, 0)], color)
        elif symbol in ("←", "→"):
            sign = 1 if symbol == "→" else -1
            pen.line([pt(-2.38 * sign, 0), pt(2.03 * sign, 0)], color, line(0.49))
            pen.line([pt(sign * 0.85, -1.36), pt(sign * 2.2, 0), pt(sign * 0.85, 1.36)],
                     color, line(0.49), joint="curve")
        elif symbol == "headphones":
            pen.arc(rect(-2, -2, 2, 2), 170, 370, color, line(0.43))
            for x in (-1.53, 1.53):
                pen.rounded_rectangle(rect(x - 0.51, 0, x + 0.51, 1.94), line(0.24), fill=color)
        else:
            raise ValueError("Missing symbol " + symbol)


def key(p, c, w, d, h):
    ring = c.get("ring_light")
    round_key = bool(c.get("dia"))
    bevel = 0.42 if round_key else 0.32
    corner = c.get("corner_r", 1.0)
    color = c.get("photo_color") or c["light"]
    name = "Silicone pad" if c["type"] == "performance_pad" else "Key lens"
    if round_key:
        S.cyl(p, 0, 0, 0.01, c["hole_dia"] / 2, 0.11, S.recess, 0.042, 96, "Key reveal")
        face = Face(w, w, c["cap_color"])
    else:
        hole = c["hole"]
        S.box(p, 0, 0, 0, hole["w"], hole["d"], 0.11, S.recess, corner + 0.17, 0.04, "Key reveal")
        face = Face(w - 2 * bevel, d - 2 * bevel, c["cap_color"])
    if ring:
        line = round(ring["line_mm"] * face.scale)
        for image in face.surface, face.mask:
            pen = ImageDraw.Draw(image)
            if round_key:
                r = ring["dia"] / 2
                pen.ellipse((*face.point(-r, -r), *face.point(r, r)), outline=ring["color"], width=line)
            else:
                a, b = ring["w"] / 2, ring["d"] / 2
                pen.rounded_rectangle((*face.point(-a, -b), *face.point(a, b)),
                                      ring["r"] * face.scale, outline=color, width=line)
    label = c.get("cap_text")
    symbol = c.get("icon_print") or c.get("cap_icon")
    if symbol or label in ("★", "←", "→"):
        icon(face, symbol or label, color)
    elif label:
        face.lettering(label, color, 2.03 if round_key else 2.66, 7.1 if round_key else w - 2.08)
    elif not ring:
        raise ValueError("Missing MX2 light pattern on " + c["id"])
    # Shift is plain ink. The left Pattern key is inactive in the source.
    glow = 0 if label == "SHIFT" else 0.04 if color == "#8a8b8f" else 0.92
    button(p, name, w, None if round_key else d, 0.05, h, face.material(c["id"], glow), corner, bevel)
