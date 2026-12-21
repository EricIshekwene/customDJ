"""Draw pictograms for descriptive dossier labels at millimetre-scale print sizes.

Wall coordinates are supplied by the shell builder. The top-edge callouts
already have independent measured rectangles in panels_and_prints.
"""

import re


def glyph(draw, rect, kind, ink):
    """Paint a small symbol into a pixel rectangle, returning whether it was recognized."""
    left, top, right, bottom = rect
    w, h = right - left, bottom - top
    if min(w, h) < 1:
        return False

    def at(x, y):
        return round(left + w * x), round(top + h * y)

    def area(x, y, x1, y1):
        return (*at(x, y), *at(x1, y1))

    pen = max(1, round(min(w, h) * 0.115))

    def line(*points):
        draw.line([at(*q) for q in points], ink, pen, joint="curve")

    if kind == "power":
        draw.arc(area(0.055, 0.11, 0.945, 0.985), 301, 599, fill=ink, width=pen)
        line((0.5, 0), (0.5, 0.54))
    elif kind == "headphones":
        draw.arc(area(0.03, 0.045, 0.97, 0.925), 180, 360, fill=ink, width=pen)
        for x in (0.03, 0.75):
            draw.rounded_rectangle(area(x, 0.48, x + 0.22, 0.96), pen * 0.6, fill=ink)
    elif kind == "lock":
        draw.arc(area(0.24, 0.025, 0.76, 0.68), 180, 360, fill=ink, width=pen)
        draw.rectangle(area(0.12, 0.36, 0.88, 0.91), outline=ink, width=pen)
        line((0.5, 0.55), (0.5, 0.70))
    elif kind == "speaker":
        draw.polygon(
            [
                at(*p)
                for p in [(0.03, 0.32), (0.24, 0.32), (0.5, 0.07), (0.5, 0.93), (0.24, 0.68), (0.03, 0.68)]
            ],
            ink,
        )
        draw.arc(area(0.36, 0.26, 0.73, 0.74), -64, 64, fill=ink, width=pen)
        draw.arc(area(0.12, 0.05, 0.96, 0.95), -64, 64, fill=ink, width=pen)
    elif kind == "plug":
        for x in (0.32, 0.68):
            line((x, 0.04), (x, 0.37))
        draw.rectangle(area(0.17, 0.34, 0.83, 0.56), fill=ink)
        draw.pieslice(area(0.17, 0.29, 0.83, 0.76), 0, 180, fill=ink)
        line((0.5, 0.68), (0.5, 0.98))
    elif kind in ("phone", "tablet"):
        pad = 0.23 if kind == "phone" else 0.12
        draw.rounded_rectangle(area(pad, 0.02, 1 - pad, 0.98), pen, outline=ink, width=pen)
        draw.point(at(0.5, 0.77), fill=ink)
    elif kind == "laptop":
        draw.rectangle(area(0.11, 0.12, 0.89, 0.72), outline=ink, width=pen)
        line((0, 0.88), (1, 0.88))
    elif kind == "dot":
        draw.ellipse(rect, fill=ink)
    elif kind in ("arrow_up", "arrow_right", "arrow_down", "arrow_left"):
        triangles = {
            "arrow_up": [(0.5, 0), (1, 1), (0, 1)],
            "arrow_right": [(1, 0.5), (0, 1), (0, 0)],
            "arrow_down": [(0.5, 1), (0, 0), (1, 0)],
            "arrow_left": [(0, 0.5), (1, 0), (1, 1)],
        }
        draw.polygon([at(*p) for p in triangles[kind]], fill=ink)
    else:
        return False
    return True


def wall_tokens(label):
    """Return symbols and literal print, excluding placement notes."""
    if not isinstance(label, str) or re.search(r"\b(?:top edge|top face)\b", label, re.I):
        return []
    if not re.search(r"\bicons?\b", label, re.I):
        return [("text", label)] if label.strip() else []
    tokens = []
    for m in re.finditer(
        r"\b(headphones|power|lock|laptop|plug|speaker|phone|tablet|usb|20W|5V 3A)\b", label, re.I
    ):
        s = m.group(0)
        if s.upper() in ("USB", "20W", "5V 3A"):
            tokens.append(("text", s))
        else:
            tokens.append(("glyph", s.lower()))
    return tokens


def wall_label(draw, center, label, color, size, width, lettering):
    """Lay out a single horizontal wall legend using the caller's font renderer."""
    tokens = wall_tokens(label)
    if not tokens:
        return False
    if len(tokens) == 1 and tokens[0][0] == "text":
        lettering(draw, center, tokens[0][1], color, size, width)
        return True
    widths = [1 if kind == "glyph" else len(value) * 0.52 for kind, value in tokens]
    span = sum(widths) + 0.31 * (len(widths) - 1)
    scale = min(size, width / span)
    x, y = center
    x -= span * scale / 2
    for (kind, value), factor in zip(tokens, widths):
        w = factor * scale
        if kind == "glyph":
            glyph(draw, (x, y - scale / 2, x + w, y + scale / 2), value, color)
        else:
            lettering(draw, (x + w / 2, y), value, color, scale, w)
        x += w + 0.31 * scale
    return True


# The condensed panel font lacks these pictographs. Draw them to the same
# cap height as the surrounding words so they remain legible on small keys.
PANEL_MARKS = "⎓⏻↗↘▯▶◀◢◣↻▷⏏△▽◉◎★🎧"
_MARKS = re.compile("([" + PANEL_MARKS + "])")


def _mark(draw, symbol, x, y, size, fill):
    from math import pi, sin, cos

    k = 0.78 * size
    pen = max(1, round(k * 0.12))

    def pt(a, b):
        return round(x + a * k), round(y + b * k)

    def rect(a, b, c, d):
        return (*pt(a, b), *pt(c, d))

    def line(*pts):
        draw.line([pt(*p) for p in pts], fill, pen, joint="curve")

    if symbol == "🎧":
        glyph(draw, rect(-0.48, -0.48, 0.48, 0.48), "headphones", fill)
    elif symbol in "▶◀⏻":
        kind = {"▶": "arrow_right", "◀": "arrow_left", "⏻": "power"}[symbol]
        glyph(draw, rect(-0.45, -0.5, 0.45, 0.5), kind, fill)
    elif symbol == "⎓":
        line((-0.53, -0.16), (0.53, -0.16))
        for xx in (-0.53, -0.13, 0.27):
            line((xx, 0.16), (xx + 0.25, 0.16))
    elif symbol in "↗↘":
        sign = -1 if symbol == "↗" else 1
        line((-0.42, -0.42 * sign), (0.42, 0.42 * sign))
        line((-0.16, 0.42 * sign), (0.42, 0.42 * sign), (0.42, -0.16 * sign))
    elif symbol == "▯":
        draw.rectangle(rect(-0.32, -0.48, 0.32, 0.48), outline=fill, width=pen)
    elif symbol in "◢◣":
        sign = 1 if symbol == "◢" else -1
        draw.polygon([pt(-0.47, 0.47), pt(0.47, 0.47), pt(0.47 * sign, -0.47)], fill=fill)
    elif symbol == "↻":
        draw.arc(rect(-0.43, -0.43, 0.43, 0.43), 0, 315, fill=fill, width=pen)
        draw.polygon([pt(0.08, -0.17), pt(0.47, -0.12), pt(0.44, -0.51)], fill=fill)
    elif symbol == "▷":
        line((-0.42, -0.45), (0.46, 0), (-0.42, 0.45), (-0.42, -0.45))
    elif symbol == "⏏":
        draw.polygon([pt(-0.5, 0.14), pt(0.5, 0.14), pt(0, -0.47)], fill=fill)
        line((-0.47, 0.4), (0.47, 0.4))
    elif symbol in "△▽":
        up = 1 if symbol == "△" else -1
        line((0, -0.47 * up), (0.46, 0.36 * up), (-0.46, 0.36 * up), (0, -0.47 * up))
    elif symbol in "◉◎":
        draw.ellipse(rect(-0.47, -0.47, 0.47, 0.47), outline=fill, width=pen)
        draw.ellipse(
            rect(-0.22, -0.22, 0.22, 0.22), outline=fill, width=pen, fill=fill if symbol == "◉" else None
        )
    elif symbol == "★":
        corners = []
        for i in range(10):
            angle = i * pi / 5
            radius = 0.5 if i % 2 == 0 else 0.22
            corners.append(pt(radius * sin(angle), -radius * cos(angle)))
        draw.polygon(corners, fill=fill)


def mixed_legend(draw, center, text, ink, size, width, font):
    """Paint mixed text and vector marks. Fall through for ordinary words."""
    if not _MARKS.search(text):
        return False
    parts = [s for s in _MARKS.split(text) if s]

    def advance(run, height):
        if len(run) == 1 and run in PANEL_MARKS:
            return height * (0.98 if run == "⎓" else 0.91)
        return font(round(height)).getlength(run)

    scale = min(1, width / sum(advance(p, size) for p in parts))
    height = size * scale
    widths = [advance(p, height) for p in parts]
    if sum(widths) > 1.2 * width:
        return True
    x, y = center
    x -= sum(widths) / 2
    for p, w in zip(parts, widths):
        if len(p) == 1 and p in PANEL_MARKS:
            _mark(draw, p, x + w / 2, y, height, ink)
        else:
            draw.text((x + w / 2, y), p, anchor="mm", fill=ink, font=font(round(height)))
        x += w
    return True
