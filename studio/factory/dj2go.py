"""Pocket controller based on User Guide 1.0, p3."""

from math import tau, cos, sin
from PIL import ImageDraw
import __main__ as S
import numpy as np
from PIL import Image
from xdj700 import artwork
import io_housing as io


def plate(d):
    im, p, dr, word, line, rect = artwork(314, 86, "#202024", True)
    for x, s in [
        (89.73, "MASTER LEVEL"),
        (114.43, "LEVEL"),
        (157, "BROWSE"),
        (199.59, "LEVEL"),
        (224.26, "CUE LEVEL"),
    ]:
        word(x, 5.35 if x == 157 else 7.22, s, 2.34, 21.09)
        if x != 157:
            dr.arc(p(x - 7.46, 10.37, x + 7.46, 25.29), 136, 403, "#a4a4a5", 3)
            word(x - 7.2, 27, "MIN", 1.97, 5.1)
            word(x + 7.2, 27, "MAX", 1.97, 5.1)
    for j, x in enumerate([137.65, 176.39]):
        word(x, 10.66, "LOAD", 2.34, 9.63)
        a = 114.44 + j * 85.14
        rect(a, 36.16, 11.42, 11.84, 2, "#efefef")
        rect(a, 36.16, 10.15, 10.61, 1.68, "#121216")
        word(a, 36.16, str(j + 1), 8.2, 5)
    for i, s in enumerate(["CUE", "AUTO", "MANUAL", "SAMPLER"]):
        x = 142 + 10 * i
        rect(x, 54.33, 5.29, 1.99, 0.25, "#fc4443" if i == 0 else "#692323")
        word(x, 57.76, s, 1.99, 9.18)
    word(157, 51.63, "— LOOP —", 1.69, 14)
    for x in (15.48, 298.43):
        shift = 10.69 if x < 40 else -10.69
        for i in range(-5, 6):
            line(
                x - 8.53,
                34.5 + 3.12 * i,
                x + 8.53,
                34.5 + 3.12 * i,
                0.23 if i % 5 else 0.56,
            )
        for i, t in enumerate(["−", "0", "+"]):
            word(x + shift, 19.21 + 15.32 * i, t, 2.6, 3.23)
    for x in (134.21, 179.81):
        line(x, 63.29, x, 82.11, 0.65)
    word(8.6, 8.6, "MAIN", 2.84, 9.52)
    word(306.4, 8.6, "USB", 2.84, 8.33)
    for x in (100.22, 213.35):
        line(x - 19.6, 63.28, x + 19.6, 63.28, 0.28)
        line(x, 48.16, x, 78.69, 0.25)
    for sign in (-1, 1):
        for dx in (12.91, 15.74):
            a = 157 + sign * dx
            dr.polygon(
                [
                    p(a + sign * x, 46.14 + y)
                    for x, y in [
                        (0, -2),
                        (1.36, -2),
                        (3, 0),
                        (1.36, 2),
                        (0, 2),
                        (1.62, 0),
                    ]
                ],
                "white",
            )
    for x in (55.61, 258.43):
        for a in (38, 218):
            dr.arc(
                p(x - 24.41, 34.19 - 24.41, x + 24.41, 58.6), a, a + 52, "#eeeeef", 5
            )
    return im


def shell(d, c, mat):
    S.box(c, 0, 0, -18.24, 313.86, 85.98, 16.65, mat, 2.11, 0.48, "Unibody")
    S.box(c, 0, 0, -19.24, 311.66, 84.96, 9.4, S.poly, 1.7, 0.74, "Lower tray")
    for x in (-155.23, 155.23):
        S.box(
            c,
            x,
            0,
            -19.26,
            3.54,
            86,
            17.65,
            S.black,
            1.27,
            0.49,
            "Left" if x < 0 else "Right",
        )
    for y in (-42.94, 42.94):
        S.box(c, 0, y, -10.11, 308, 0.16, 0.4, S.black, 0.037, 0.036, "Seam")


def key(p, q, w, d, h):
    ink = q["light"]
    icon = q.get("cap_icon")

    def face():
        im = S.ink.cap("", ink, "#0e0f11", w, d)
        dr = ImageDraw.Draw(im)
        x, y = im.size

        def f(a, b):
            return round(x * a), round(y * b)

        if icon == "headphones":
            dr.arc([f(0.21, 0.24), f(0.79, 0.82)], 155, 385, ink, round(x * 0.064))
            for a in (0.23, 0.66):
                dr.rounded_rectangle([f(a, 0.5), f(a + 0.11, 0.76)], 3, ink)
        if q.get("shape") == "round":
            if icon:
                dr.ellipse(
                    [f(0.035, 0.035), f(0.965, 0.965)],
                    outline=ink,
                    width=round(x * 0.064),
                )
        else:
            dr.rounded_rectangle(
                [f(0, 0), f(1, 1)], 9, outline=ink, width=round(y * 0.077)
            )
        if icon == "play_pause":
            dr.polygon([f(0.3, 0.2), f(0.3, 0.8), f(0.54, 0.5)], ink)
            for a in (0.58, 0.68):
                dr.rectangle([f(a, 0.18), f(a + 0.049, 0.82)], ink)
        elif not icon:
            pad = q["type"] == "performance_pad"
            S.ink.lettering(
                dr,
                f(0.2, 0.3) if pad else f(0.5, 0.5),
                q["cap_text"],
                ink,
                y * (0.46 if pad else 0.7),
                x * 0.76,
            )
        return im

    mat = S.mat("Printed button " + q["id"], r=0.38, glow=0.21, image=face)
    r = w / 2 if q.get("shape") == "round" else 0.64
    S.box(p, 0, 0, 0.01, w + 0.72, d + 0.72, 0.32, S.recess, r + 0.32, 0.12, "Pocket")
    S.box(p, 0, 0, 0.24, w, d, h - 0.24, mat, r, 0.32, "Key lens", True)


def component(p, q, w, d, h):
    k = q["id"]
    t = q["type"]
    if k == "right.usb":
        io.chisel(p, "Mini B", w, d, 7.12, 3.27, 0.61, 0.27, -5.63, S.steel)
        io.open_well(p, 7.51, 3.62, 0.46, 6.38)
        S.box(p, 0, 0.44, -5.6, 5.48, 0.98, 5.42, S.poly, 0.14, 0.056, "Tongue")
        for i in range(-2, 3):
            S.box(
                p, i * 0.84, -0.16, -5.4, 0.25, 0.13, 5.15, S.brass, 0.051, 0.02, "Leaf"
            )
    elif t == "jog_wheel":
        r = w / 2
        S.cyl(p, 0, 0, 0.03, r + 0.2, 0.61, S.recess, 0.15, 109, "Well")
        hub = S.holder("Rotor:" + k, p)
        g = S.M._Part()
        g.turn(
            [
                (r - 0.19, 0.46),
                (r, 1),
                (r - 0.63, 4.81),
                (r - 1.27, 5.46),
                (19.88, 5.54),
                (19.61, 0.47),
            ],
            S.black,
            176,
            ring=True,
            warp=lambda i, j: -0.63 if i % 8 in (0, 1) and j in (1, 2) else 0,
        )
        S.holder("Grip", hub, mesh=g.mesh("Grip"))

        def spin():
            y, x = np.mgrid[-1:1:512j, -1:1:512j]
            v = (
                198
                + 25 * np.cos(4 * np.arctan2(y, x) + 0.46)
                + 8 * np.sin(600 * np.hypot(x, y))
            )
            return Image.fromarray(np.stack([v, v, v + 2], axis=-1).astype("uint8"))

        g = S.M._Part()
        g.turn(
            [(19.83, 4.23), (19.9, h - 0.19), (19.71, h)],
            S.mat("Turned steel", r=0.415, m=0.49, image=spin),
            152,
            seal=True,
        )
        S.holder("Capacitive disc", hub, mesh=g.mesh("Spun face", (39.8, 39.8)))
    elif t in ("button", "performance_pad"):
        key(p, q, w, d, h)
    elif t in ("knob", "encoder"):
        r = w / 2
        metal = k in ["mixer.master_level", "mixer.cue_level"]
        if t == "encoder":
            S.tube(p, 0, 0, 0.05, r + 0.32, r + 1.03, 0.23, S.steel, 96, "Ring")
        g = S.M._Part()
        g.turn(
            [(r, 0.02), (r, 0.86), (r - 0.68, h - 0.71), (r - 1.36, h)],
            S.mat("Level alloy", "adadb0", .43, .47) if metal else S.black,
            96,
            seal=True,
            warp=lambda i, j: -0.42 if i % 8 in (0, 1, 2) and j == 2 else 0,
        )
        S.holder("Knurled cap", p, mesh=g.mesh("Rotary"))
        if t == "knob":
            S.box(p, 0, 2.11, h - 0.02, 0.66, 4.58, 0.13, S.ice, 0.19, 0.04, "Pointer")
    else:
        return False
    return True
