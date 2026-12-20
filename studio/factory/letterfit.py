"""Cap-specific lettering from overhead measurements. Dimensions are in mm."""

from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Match both the writable face dimensions and the legend. Identical names on
# different products can be printed at different sizes, or with opposite polarity.
# Each line specifies the measured ink width and height, independent of the
# switch size. Select a natural typeface and point size. Never resample a glyph.
_REGULAR = "Arial"
_BOLD = "Arial Bold"
_NARROW = "Arial Narrow Bold"
_TALL = "DIN Condensed Bold"

_S11 = {
    (31.11, 5.83): {"AUTO LOOP": (19.21, 2.53)},
    (10.65, 7.36): {"BACK": (8.93, 2.53)},
    (16.87, 13.83): {"LOAD": (9.53, 2.53)},
    (11.15, 5.81): {"1/2X": (7.0, 2.53), "2X": (4.17, 2.53)},
    (21.7, 4.11): {
        "HOT CUE": (14.44, 2.53),
        "ROLL": (8.64, 2.53),
        "SAVED LOOP": (19.66, 2.45),
        "SAMPLER": (15.64, 2.45),
    },
    (18.65, 7.36): {"SHIFT": (9.38, 2.53), "TAP": (6.55, 2.38)},
    (9.88, 5.48): {"ON": (4.77, 2.53)},
    (10.12, 7.14): {
        "ECHO": (8.19, 2.23),
        "FLANGER": (9.38, 2.23),
        "REVERB": (9.0, 2.23),
        "PHASER": (9.23, 2.23),
        "BACK\nSPIN": [(8.19, 2.23), (6.65, 2.23)],
        "VINYL\nBRAKE": [(8.45, 2.23), (9.52, 2.23)],
        **{f"FX{bank}\n{key}": [(4.15, 1.82), (1.7, 2.58)] for bank in (1, 2) for key in (1, 2, 3)},
    },
}

_CDJ = {
    (27.81, 7.10): {
        "SOURCE": (14.05, 2.57),
        "BROWSE": (14.65, 2.57),
        "TAG LIST": (14.95, 2.57),
        "PLAY LIST": (16.47, 2.57),
        "SEARCH": (13.6, 2.57),
        "MENU": (9.67, 2.42),
    },
    (10.53, 10.53): {"4": (2.87, 4.08), "8": (2.87, 4.23)},
    (14.57, 7.56): {"SLIP": (7.1, 2.42), "QUANTIZE": (10.42, 2.11)},
    (11.06, 8.56): {
        "BEAT\nSYNC": [(8.35, 2.41), (8.61, 2.41)],
        "JOG\nMODE": [(6.48, 2.42), (9.52, 2.42)],
        "MASTER": (9.82, 2.57),
    },
    (17.06, 4.06): {"KEY SYNC": (15.56, 2.57)},
    (13.26, 12.56): {"BACK": (7.7, 2.11), "TAG TRACK\n/ REMOVE": [(11.63, 1.98), (10.27, 1.98)]},
    (13.26, 15.56): {
        "TRACK\nFILTER\n- EDIT": [(9.67, 2.02), (9.25, 2.02), (8.97, 2.02)],
        "SHORT\nCUT": [(9.52, 2.02), (6.19, 2.02)],
    },
}

_MODES = ("HOT CUE", "BEAT LOOP", "SLIP LOOP", "BEAT JUMP")
_XDJ = {
    # RX3, AZ and XZ have different apertures. A long word can be slightly
    # narrower than its reference to preserve a clear gap to the light guide.
    size: dict(zip(_MODES, zip(widths, heights)))
    for size, widths, heights in (
        ((22.18, 4.28), (14.56, 18.68, 17.41, 18.99), (2.53,) * 4),
        ((23.18, 3.18), (14.32, 18.5, 16.71, 17.9), (2.39,) * 4),
        ((23.99, 4.0), (14.34, 18.73, 16.97, 18.44), (2.34, 2.63, 2.63, 2.34)),
    )
}
_ART = {**_S11, **_CDJ, **_XDJ}


@lru_cache(maxsize=192)
def _font(family, size):
    return ImageFont.truetype(str(Path("/System/Library/Fonts/Supplemental") / (family + ".ttf")), size)


@lru_cache(maxsize=128)
def _line(text, target_w, target_h):
    """Pick a real width variant at the closest whole-pixel size."""
    best = None
    for family, penalty in ((_BOLD, 0.0), (_REGULAR, 0.055), (_NARROW, 0.05), (_TALL, 0.09)):
        # Estimate the size with the same glyphs, and check nearby integers
        # against rasterized bounds to account for hinting.
        f = _font(family, 128)
        x, y, a, b = f.getbbox(text)
        width = 128 * target_w / max(a - x, 1)
        height = 128 * target_h / max(b - y, 1)
        px = round(0.37 * width + 0.63 * height)
        for size in range(max(6, px - 3), px + 4):
            font = _font(family, size)
            left, top, right, bottom = font.getbbox(text)
            dims = (right - left, bottom - top)
            im = Image.new("L", dims, 0)
            ImageDraw.Draw(im).text((-left, -top), text, font=font, fill=255)
            im = im.crop(im.getbbox())
            dw = abs(im.width - target_w) / target_w
            dh = abs(im.height - target_h) / target_h
            score = dw + dh + penalty
            if im.width > target_w * 1.04:
                score += dw
            if best is None or score < best[0]:
                best = (score, im)
    return best[1]


def paint(im, text, ink, base, width_mm, depth_mm):
    """Draw measured cap artwork. Other parts fall through to the standard printer."""
    size = (round(width_mm, 2), round(depth_mm, 2))
    target = _ART.get(size, {}).get(text)
    if target is None:
        return False
    ppm = min(im.width / width_mm, im.height / depth_mm)
    if text in ("SLIP", "SHIFT"):
        w, h, bg, box, ink = (
            (10.56, 3.54, "#1e1f23", base, ink)
            if text == "SLIP"
            else (11.1, 4.03, "#1d1e22", "#c7c7ca", "#15151a")
        )
        dr = ImageDraw.Draw(im)
        dr.rectangle((0, 0, *im.size), bg)
        cx, cy = im.width / 2, im.height / 2
        dr.rounded_rectangle(
            (cx - w * ppm * 0.5, cy - h * ppm * 0.5, cx + w * ppm * 0.5, cy + h * ppm * 0.5),
            radius=0.23 * ppm,
            fill=box,
        )
    if not isinstance(target, list):
        target = [target]
    lines = [
        _line(line, round(w * ppm), round(h * ppm))
        for line, (w, h) in zip(text.splitlines(), target, strict=True)
    ]
    gap = round(
        ppm * (0.95 if size in _S11 else 0.52 if size in ((13.26, 12.56), (13.26, 15.56)) else 0.96)
    )
    total = sum(line.height for line in lines) + gap * (len(lines) - 1)
    if total >= im.height or any(line.width >= im.width for line in lines):
        raise ValueError(f"Oversized cap lettering {text!r}, {size}")
    y = (im.height - total) // 2
    for line in lines:
        x = (im.width - line.width) // 2
        im.paste(ink, (x, y, x + line.width, y + line.height), line)
        y += line.height + gap
    return True
