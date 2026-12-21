"""Spun metal faces, local millimetres. See TRANSPORT.md for reference method."""

import __main__ as S
import mechanics as M
from PIL import Image, ImageDraw, ImageFont
import numpy as np


def face(play, bright, silver=False):
    y, x = np.mgrid[-256:256, -256:256]
    r = np.hypot(x, y)
    # Restrained radial brushing. Highlights also reflect the environment.
    angle = np.arctan2(y, x)
    color = np.array([76, 77, 80]) if bright else np.array([63, 64, 66])
    if silver:
        color = np.array([195,196,198])
    texture = 1 + 0.11 * np.cos(4 * angle + 1.5) + 0.042 * np.sin(2.3 * r)
    art = Image.fromarray(np.uint8(texture[:, :, None] * color))
    dr = ImageDraw.Draw(art)
    ink = "#17171c" if silver else "#f1f1f1"
    if play:
        dr.polygon([(165, 231), (165, 281), (229, 256)], ink)
        dr.line((239, 282, 264, 230), ink, 6)
        for at in (285, 319):
            dr.rectangle((at, 231, at + 18, 281), ink)
    else:
        f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 74)
        dr.text((256, 255), "CUE", fill=ink, font=f, anchor="mm")
    return art


def build(p, q, w, h):
    player = S.dev.id in ("cdj-3000", "cdj-3000x", "cdj-2000nxs2")
    # Concentric edge fits from the manufacturer's top images.
    # Preserve the independent XDJ-AZ elevation (2.0 rim vs 1.5 face).
    lip, outer, inner, shoulder, flat = (
        (0.99, 17.77, 15.46, 14.58, 13.31)
        if player
        else (q["ring_h"], 17.52, 14.96, 14.03, 13.01)
    )
    seat = w / 2 + 0.48 if player else q["hole_dia"] / 2
    color = q["light"] if player else q["ring_light"]["color"]
    S.cyl(p, 0, 0, 0.005, seat, 0.14, S.recess, 0.055, 128, "Transport reveal")
    S.tube(
        p, 0, 0, 0.067, outer, seat - 0.08, lip - 0.115, S.black, 144, "Retaining ring"
    )
    S.tube(
        p, 0, 0, 0.082, inner, outer, lip - 0.082, S.gel(color), 144, "Illuminated ring"
    )
    S.tube(
        p, 0, 0, 0.13, shoulder + 0.02, inner, lip - 0.18, S.recess, 144, "Inner gasket"
    )
    g = M._Part()
    g.turn(
        [
            (shoulder, 0.15),
            (shoulder, h - 0.78),
            (shoulder - 0.19, h - 0.53),
            (flat + 0.17, h - 0.045),
            (flat, h),
            (flat, 0.15),
        ],
        S.mat("Spun chamfer", "5f6064", 0.235, 0.85),
        144,
        ring=True,
    )
    S.holder("Polished shoulder", p, mesh=g.mesh("Polished shoulder"))
    art = S.mat(
        "Ink on disc " + q["id"].split(".")[-1],
        r=0.314,
        m=0.6,
        image=lambda: face(q["id"].endswith("play"), player, S.dev.id == "cdj-2000nxs2"),
    )
    g = M._Part()
    g.turn([(flat, 0.14), (flat, h - 0.02), (flat - 0.04, h)], art, 144, seal=True)
    S.holder("Spun metal cap", p, mesh=g.mesh("Spun cap", (2 * flat, 2 * flat)))
