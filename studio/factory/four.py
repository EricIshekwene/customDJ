"""Rane Four details taken from the measured dossier and maker views."""

import __main__ as S
from PIL import Image, ImageDraw
import numpy as np
import ink
import mechanics as M

# Both decks shown in Hot Cue mode, as in the alternate straight-on maker view.
# The source dossier's left side was in a different pad mode.
palette = (
    "#ed373c",
    "#ff8d05",
    "#395de5",
    "#ecba02",
    "#00d945",
    "#eb39c2",
    "#20b4f6",
    "#922bea",
)


def diffuser(col):
    # Opal silicone over a central LED. The silicone and the aperture both
    # attenuate light around the edges. Give each channel a soft shoulder.
    x, y = np.meshgrid(np.linspace(-1, 1, 160), np.linspace(-1, 1, 120))
    light = np.exp(-1.78 * (x * x + y * y))
    edge = np.maximum(abs(x), abs(y)) ** 7
    base = np.array([int(col[i : i + 2], 16) for i in (1, 3, 5)])
    amount = light[:, :, None] * 0.24
    a = (0.84 - 0.42 * edge[:, :, None]) * (base * (1 - amount) + 255 * amount)
    return Image.fromarray(a.astype("uint8"))


def pad(p, c, w, d, h, r):
    n = int(c["id"].split("_")[-1]) - 1
    col = palette[n]
    a = S.mat("Diffuser • RGB " + col, r=0.48, glow=0.65, image=lambda: diffuser(col))

    def dome():
        g = M._Part()
        g.mould(
            [
                (w - 0.05, d - 0.05, 0.05),
                (w, d, 0.22 * h),
                (w - 0.1, d - 0.1, h * 0.65),
                (w - 0.22, d - 0.22, h * 0.84),
                (w - 0.69, d - 0.69, h * 0.95),
                (w - 1.1, d - 1.1, h * 0.985),
                (w - 1.85, d - 1.85, h),
            ],
            a,
            r,
            8,
        )
        return g

    S.make("Silicone pad", p, (0, 0, 0), ("pad4", w, d, h, col), dome, S.flat(w, d))


def transport(p, c, w, d, h):
    key = c["id"].split(".")[-1]
    border = S.mat("Diffuser • " + key, c["light"], 0.53, 0.0, 0.33)
    face = S.mat("Transport face", "19191b", 0.54)
    white = S.mat("Transport print", "e5e9f1", 0.59, 0.0, 0.05)
    # The black insert and the light pipe are separate mouldings. The play
    # pictogram uses small white inlays even with the green perimeter lit.
    S.box(p, 0, 0, 0.005, w + 0.85, d + 0.85, 0.15, S.recess, 1.35, 0.05, "Key reveal")
    S.box(p, 0, 0, 0.04, w, d, h - 0.04, border, 1.07, 0.26, "Guide")
    tw, td = w - 3.04, d - 3.04
    if key == "play":
        S.box(p, 0, 0, 0.42, tw, td, h - 0.37, face, 0.51, 0.21, "Actuator")
        g = M._Part()
        g.face(
            g.loop(
                [
                    (-5.87, -3.13, h + 0.07),
                    (-0.94, 0, h + 0.07),
                    (-5.87, 3.13, h + 0.07),
                ]
            ),
            white,
        )
        S.holder("Play triangle", p, mesh=g.mesh("Play"))
        for x in (1.01, 4.72):
            S.box(p, x, 0, h + 0.035, 1.74, 6.15, 0.052, white, 0.075, 0.015, "Pause")
    else:

        def artwork():
            image = Image.new("RGB", (384, 128), "#19191b")
            ink.lettering(
                ImageDraw.Draw(image), (192, 64), c["cap_text"], "#e4e5eb", 53, 226
            )
            return image

        label = S.mat("Transport " + key, r=0.53, glow=0.08, image=artwork)
        S.box(p, 0, 0, 0.42, tw, td, h - 0.37, label, 0.51, 0.21, "Actuator", True)


def oleds(p, c, w, d):
    # A single live canvas in the web player. Each OLED is a separate
    # rectangle in the same mesh with its own interval in U.
    active = c["oleds"]
    n = len(active)
    lens = S.mat("OLED • smoked cover", "08090c", 0.19, 0.06)
    S.box(p, 0, 0, 0.006, w + 0.42, d + 0.42, 0.13, S.recess, 0.81, 0.04, "OLED recess")
    S.box(p, 0, 0, 0.10, w, d, 0.19, lens, 0.75, 0.075, "OLED cover")

    def idle():
        im = Image.new("RGB", (128 * n, 32), "#10131a")
        dr = ImageDraw.Draw(im)
        names = (
            [
                ("INTRO", "VERSE"),
                ("CHORUS", "BUILD UP"),
                ("VERSE", "BRIDGE"),
                ("CHORUS", "OUTRO"),
            ]
            if n > 1
            else [("ECHO", "1/2   BEAT")]
        )
        for i, (a, b) in enumerate(names):
            x = 128 * i + 64
            ink.lettering(dr, (x, 8), a, "#dce5f3", 14, 106)
            ink.lettering(dr, (x, 24), b, "#dce5f3", 14, 106)
            dr.line((x - 55, 16, x + 55, 16), "#bbc5d9", 1)
        return im

    a = S.mat("Display • " + c["id"], r=0.19, m=0.06, glow=0.55, image=idle)
    g = M._Part()
    for rect in active:
        x, y = rect["x"] - c["x"], c["y"] - rect["y"]
        u, v = rect["w"] / 2, rect["d"] / 2
        g.face(
            g.loop(
                [
                    (x - u, y - v, 0.302),
                    (x + u, y - v, 0.302),
                    (x + u, y + v, 0.302),
                    (x - u, y + v, 0.302),
                ]
            ),
            a,
        )
    name = "Pixels:" + c["id"]
    m = g.mesh(name)
    uv = m.uv_layers.new(name="Panel UV")
    for l in m.loops:
        i, j = divmod(l.vertex_index, 4)
        uv.data[l.index].uv = ((i + int(j in (1, 2))) / n, int(j > 1))
    o = S.holder(name, p, mesh=m)
    o["screen"] = True
    o["modules"] = n
    o["pixelsPerModule"] = [128, 32]


def shell(d, c):
    # The removable lower mixer plate has four recessed screw heads.
    for x in (288.1, 495.1):
        for y in (241.5, 365.1):
            S.screw(c, x - d.W / 2, d.D / 2 - y, 0.045, 3.18)
    for seam in d.body["seams"]:
        if "x" in seam:
            S.box(
                c,
                seam["x"] - d.W / 2,
                0,
                0.005,
                seam["width_mm"],
                d.D - 0.5,
                0.075,
                S.recess,
                0.24,
                0.02,
                "Panel joint",
            )
        else:
            S.box(
                c,
                seam["front_face_x"] - d.W / 2,
                -d.D / 2 + 0.025,
                -d.H + d.foot + 2,
                0.87,
                0.21,
                d.H - d.foot - d.t - 2.5,
                S.recess,
                0.07,
                0.02,
                "Vertical joint",
            )
    side = S.mat("ABS • side cheek", "1e1e20", 0.52)
    for sign in (-1, 1):
        # Satin end cap and four horizontal channels with a central break.
        x = sign * (d.W / 2 - 0.18)
        for j in range(4):
            for bank in (-1, 1):
                S.box(
                    c,
                    x,
                    bank * 115,
                    -10.45 - j * 10,
                    0.32,
                    139.6,
                    2.15,
                    S.recess,
                    0.13,
                    0.08,
                    "Side channel",
                )
        S.box(
            c,
            sign * (d.W / 2 - 10),
            -d.D / 2 - 5.94,
            -d.H + d.foot + 0.37,
            19.86,
            20.12,
            d.H - d.foot - 2,
            side,
            2.22,
            1.16,
            "Front bumper",
        )


def deck_print(text, segment, draw, P):
    for x in (0, 504.4):
        for y, no in ((75.2, 1), (98.1, 3)):
            text(237 + x, y, str(no + int(x > 0)), 4.7, 5)
        segment(x + 27.8, 313.1, x + 27.8, 315.5, "#a7a7b2", 0.45)
        draw.polygon(P(x + 28.25, 314.3, x + 30.9, 313.1, x + 30.9, 315.5), "#a7a7b2")
        text(x + 208.5, 273.1, "PARAMETER", 2.95, 28)
        text(x + 248.7, 273.1, "PITCH BEND", 2.95, 28)
        text(x + 248.7, 297.8, "KEY ADJUST", 2.95, 27, "#4f93e4")
        text(x + 261.4, 150.6, "–", 4, 5)
        text(x + 261.4, 250.6, "+", 4, 5)
        draw.rounded_rectangle(
            P(x + 157.34, 269.44, x + 184.21, 274.18), 4, fill="#2258a2"
        )
        text(x + 170.8, 271.8, "S T E M S", 3.35, 24)
    for x in (345.8, 437.1):
        text(x, 325.7, "STEM-SPLIT", 3.75, 24, "#568ede")
        segment(x - 18.5, 325.7, x - 13, 325.7, "#407dcc", 0.54)
        segment(x + 13, 325.7, x + 18.5, 325.7, "#407dcc", 0.54)
    for x, i in zip((338.5, 373.9, 409.4, 445.1), (3, 1, 2, 4)):
        text(x - 12, 140.74, str(i), 4.2, 4)
    for j, label in enumerate(("0", "-12", "-15", "-18", "-21", "-24", "-30", "-36")):
        text(472.25, 64.5 + 5 * j, label, 2.55, 4.44, "#bec0c8")

    # Register the small silk-screen details in the straight-on maker view.
    # Panel extent x 69..1611 at 1680 px, 783.3 mm. Dimensions are in mm.
    white, blue, gray = "#d1d3dc", "#4173ad", "#a2a5b0"

    def triangle(x, y, right, vertical=False):
        side = 1 if right else -1
        points = [(1.1 * side, 0), (-0.8 * side, -1), (-0.8 * side, 1)]
        if vertical:
            points = [(b, a) for a, b in points]
        draw.polygon(P(*(v for a, b in points for v in (x + a, y + b))), white)

    def symbol(x, y, mic):
        draw.rounded_rectangle(P(x - 4, y - 4, x + 4, y + 4), 4, outline=blue, width=2)
        if mic:
            draw.ellipse(P(x + 0.1, y - 2.5, x + 2.4, y - 0.2), fill=white)
            segment(x - 2.2, y + 2.2, x + 0.6, y - 0.6, white, 0.9)
        else:
            draw.rectangle(P(x - 2.5, y - 1.7, x + 2.5, y + 1.7), fill=white)
            for dx in (-1.25, 0, 1.25):
                segment(x + dx, y - 1.7, x + dx, y + 0.5, "#1c2028", 0.65)

    for x in (0, 504.4):
        text(x + 41.2, 30.8, "BEAT JUMP", 3, 21)
        for middle, y, spread in (
            (41.2, 30.8, 13.9),
            (208.5, 273.1, 13.4),
            (248.7, 273.1, 13.5),
            (248.7, 297.8, 12.8),
        ):
            for side in (-1, 1):
                triangle(x + middle + side * spread, y, side == 1)
        text(x + 248.7, 86.6, "DECK", 3.2, 12)
        for y, mic in ((75.2, True), (98.1, False)):
            symbol(x + 265.8, y, mic)
        for y, down in ((150.6, False), (250.6, True)):
            triangle(x + 236.2, y, down, True)

    for x, i in zip((322.7, 368.7, 414.6, 460.6), (3, 1, 2, 4)):
        text(x, 255.3, str(i), 5.4, 5)
        symbol(x, 325.7, i in (1, 2))
    for x in (345.7, 437.6):
        text(x, 242, "CUE", 3.1, 10)
        for k in (-1, 1):
            segment(x + k * 5, 242, x + k * 14.4, 242, gray, 0.42)
        text(x, 229, "FX ON", 2.9, 14)
    for x, i in ((316.5, 1), (466.6, 2)):
        for y in (203.8, 218.4):
            text(x, y, "CH " + str(i), 3.05, 10)
            i += 2
    for x, mark in ((470.7, "−"), (490, "+")):
        text(x, 183.5, "BPM", 2.75, 7.8)
        text(x + (-4.9 if x < 480 else 4.9), 183.5, mark, 2.7, 2.8)
    for dx, dy in ((-6.18, 0), (6.18, 0), (0, -6.18), (0, 6.18)):
        x, y = 480.3 + dx, 183.5 + dy
        draw.ellipse(P(x - 0.35, y - 0.35, x + 0.35, y + 0.35), fill=white)
