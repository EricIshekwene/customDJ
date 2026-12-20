"""Artwork for cap_icon, cap_letter and light_bar in the measured layouts."""

from math import sin, cos, pi
from PIL import ImageDraw
from legends import glyph

PREFIX = "✦"


def label(c):
    """Use literal artwork when provided. A space means an unmarked key."""
    text = c.get("cap_text")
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
