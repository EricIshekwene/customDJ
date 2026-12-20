"""Artwork for cap_icon, cap_letter and light_bar in the measured layouts."""

from math import sin, cos, pi
from PIL import ImageDraw
from legends import glyph

PREFIX = "✦"


def label(c):
    """Use literal artwork when provided. A space means an unmarked key."""
    text = c.get("cap_text")
    mark = c.get("cap_mark") or ""
    print_note = c.get("cap_print") or ""
    if c.get("cap_symbol") == "gear":
        return PREFIX + "gear"
    if c.get("cap_icon_print", "").startswith("two white wedge"):
        return PREFIX + "wedges"
    if mark.startswith("two white triangles"):
        return PREFIX + "inward"
    if mark.startswith("white list") or (
        c["id"] == "mixer.assistant" and c.get("style") == "metal_bezel unlit"
    ):
        return PREFIX + "list"
    if mark.startswith("mode icon"):
        return PREFIX + "mode"
    if mark == "square" and text == "ON":
        return PREFIX + "on"
    if print_note.startswith("list icon"):
        return PREFIX + ("plus" if "+" in (text or "") else "list")
    if print_note.startswith("CLEAR ("):
        return "CLEAR"
    if " in a ring" in print_note:
        return PREFIX + "ring:" + print_note[0]
    if c.get("cap_marks"):
        return PREFIX + "meter:" + c["id"]
    if isinstance(text, str) and ("triangle in the lower-right" in mark or c.get("corner_mark")):
        corner = c.get("corner_mark")
        size = corner["size_mm"] if isinstance(corner, dict) else 3.2 if corner else 1.7
        number = corner[-1] if isinstance(corner, str) and corner[-1].isdigit() else "-"
        return PREFIX + f"corner:{size}:{number}:" + text
    if isinstance(text, str) and text.strip():
        return text.strip()
    kind = c.get("cap_icon")
    if c.get("cap_letter") and c.get("light_bar"):
        return PREFIX + "letter:" + c["cap_letter"]
    if "gear_icon" in c.get("style", ""):
        return PREFIX + "gear"
    if kind == "play_pause":
        return ">||"
    if kind:
        if c["id"] == "mixer.beatmatch_guide":
            kind = "guide"
        if c["id"].endswith(".eject"):
            kind = "eject"
        if "track_search" in c["id"] or "track_skip" in c["id"]:
            kind = "prev" if kind == "arrow_left" else "next"
        return PREFIX + kind
    return ""


def print_icon(im, text, color, width, depth, font):
    if not text.startswith(PREFIX):
        return False
    kind = text[len(PREFIX) :]
    draw = ImageDraw.Draw(im)
    w, h = im.size
    ppm = min(w / width, h / depth)
    if kind.startswith("letter:"):
        # In the OPUS top view the A-H glyph sits above the illuminated strip.
        draw.text(
            (0.102 * w, 0.19 * h), kind.split(":")[1], fill=color, font=font(round(3.25 * ppm)), anchor="lm"
        )
        return True
    size = min(w * 0.58, h * 0.56, ppm * 4.2)
    cx, cy = w / 2, h / 2
    pen = max(1, round(size * 0.11))

    def at(x, y):
        return cx + (x - 0.5) * size, cy + (y - 0.5) * size

    def rect(x, y, x1, y1):
        return (*at(x, y), *at(x1, y1))

    def line(*pts):
        draw.line([at(*p) for p in pts], color, pen, joint="curve")

    def symbol(token, x=0, y=0, r=1):
        return glyph(draw, rect(x, y, x + r, y + r), token, color)

    if kind.startswith("corner:"):
        _, mm, number, word = kind.split(":", 3)
        mx = min(ppm * float(mm), 0.39 * h)
        face = font(round(min(ppm * 3.45, h * 0.53)))
        if face.getlength(word) > w * 0.78:
            face = font(round(face.size * w * 0.78 / face.getlength(word)))
        draw.text((cx, cy * 0.97), word, fill=color, font=face, anchor="mm")
        x, y = w - ppm * 0.31, h - ppm * 0.31
        draw.polygon([(x - mx, y), (x, y - mx), (x, y)], fill=color)
        if number.isdigit():
            draw.text(
                (x - 0.27 * mx, y - 0.27 * mx),
                number,
                font=font(round(mx * 0.53)),
                anchor="mm",
                fill="#191a1d",
            )
        return True
    if kind.startswith("meter:"):
        # Xone 96 ring/dot diameters, line weight and type sizes come from cap_marks.
        key = kind.split(":", 1)[1]

        def disc(dia, **options):
            r = 0.5 * ppm * dia
            draw.ellipse((cx - r, cy - r, cx + r, cy + r), **options)

        if key.startswith("master.midi"):
            disc(8.2, fill="#c9f3c9")
            draw.text((cx, cy), key[-1], fill="#6fae6f", font=font(round(4.6 * ppm)), anchor="mm")
        else:
            disc(7.4, outline="#f4f4f4", width=round(0.9 * ppm))
            if key == "rtn_c.on":
                disc(3.4, fill="#59e35c")
        return True
    if kind.startswith("ring:"):
        r = 0.33 * min(w, h)
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=pen)
        draw.text((cx, cy), kind[-1], font=font(round(0.45 * h)), fill=color, anchor="mm")
        return True
    if kind == "wedges":
        for side in (-1, 1):
            draw.polygon(
                [(cx + side * x * ppm, cy + y * ppm) for x, y in [(5.2, -1.4), (1.4, -1.4), (1.9, 1.8)]],
                fill=color,
            )
        return True
    if kind in ("list", "plus"):
        for i in range(4):
            y = 0.04 + i * 0.30
            draw.ellipse(rect(0, y - 0.07, 0.14, y + 0.07), fill=color)
            line((0.26, y), (0.62 if kind == "plus" else 1, y))
        if kind == "plus":
            line((0.77, 0.48), (1.3, 0.48))
            line((1.03, 0.21), (1.03, 0.75))
        return True
    if kind == "mode":
        draw.rectangle(rect(0.02, 0.02, 0.98, 0.98), outline=color, width=pen)
        line((0.03, 0.97), (0.97, 0.03))
        return True
    if kind == "on":
        x, y = ppm * 1.2, ppm * 1.04
        side = ppm * 1.35
        draw.rectangle((x, y, x + side, y + side), fill=color)
        draw.text(
            (x + side + ppm * 0.65, y + side / 2),
            "ON",
            font=font(round(ppm * 2.22)),
            fill=color,
            anchor="lm",
        )
        return True
    if kind == "inward":
        symbol("arrow_right", -1, 0.08, 0.84)
        symbol("arrow_left", 1.16, 0.08, 0.84)
        return True
    if symbol(kind):
        return True
    if kind in ("prev", "next", "skip_back", "skip_fwd", "search_back", "search_fwd", "rew", "ffw"):
        left = kind in ("prev", "skip_back", "search_back", "rew")
        arrow = "arrow_left" if left else "arrow_right"
        if kind.startswith("search") or kind in ("rew", "ffw"):
            symbol(arrow, -0.36, 0.07, 0.86)
            symbol(arrow, 0.5, 0.07, 0.86)
        else:
            symbol(arrow)
            dx = -0.1 if left else 1.1
            line((dx, 0), (dx, 1))
    elif kind == "guide":
        symbol("arrow_left", -1.04, 0.06, 0.88)
        symbol("arrow_right", 1.16, 0.06, 0.88)
    elif kind == "record":
        draw.ellipse(rect(0.04, 0.04, 0.96, 0.96), outline=color, width=pen)
        draw.ellipse(rect(0.31, 0.31, 0.69, 0.69), fill=color)
    elif kind == "play":
        symbol("arrow_right")
    elif kind == "note":
        line((0.4, 0.8), (0.4, 0.1), (0.92, 0.02), (0.92, 0.25), (0.4, 0.34))
        draw.ellipse(rect(0.02, 0.62, 0.44, 1), fill=color)
    elif kind == "gear":
        draw.ellipse(rect(0.11, 0.11, 0.89, 0.89), outline=color, width=pen * 2)
        for i in range(8):
            a = pi * i / 4
            line(*[(0.5 + r * cos(a), 0.5 + r * sin(a)) for r in (0.29, 0.51)])
    elif kind == "eject":
        draw.polygon([at(0.5, 0.03), at(0, 0.62), at(1, 0.62)], fill=color)
        line((0, 0.88), (1, 0.88))
    elif kind == "clock":
        draw.ellipse(rect(0.03, 0.03, 0.97, 0.97), outline=color, width=pen)
        line((0.5, 0.21), (0.5, 0.5), (0.74, 0.67))
    elif kind in ("loop", "slip", "back_arrow", "cue_return"):
        draw.arc(rect(0.04, 0.18, 0.93, 0.88), 180, 455, fill=color, width=pen)
        symbol("arrow_left", -0.03, -0.04, 0.52)
    else:
        return False
    return True


def light_bar(scene, parent, c, h):
    """Measured strip on the button surface, dy toward the player."""
    bar = c["light_bar"]
    tint = bar.get("color") or c.get("photo_color") or "#eeeff0"
    scene.box(
        parent,
        0,
        -bar["dy"],
        h - 0.031,
        bar["w"],
        bar["d"],
        0.065,
        scene.gel(tint),
        min(0.22, 0.36 * bar["d"]),
        0.012,
        "Pad light strip",
    )
