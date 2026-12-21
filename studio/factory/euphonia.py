"""Stepped rotary mixer with a raised master bridge, individual send and cue keys,
scalloped knobs, and turned copper inserts. No separate artwork meshes.
"""

from math import sin, cos, tau, radians
import __main__ as S
import numpy as np
from PIL import Image


def artwork(draw, s):
    draw.rectangle((13.1 * s, 4.9 * s, 416 * s, 117.8 * s), fill="#09090b")

    # Isolator crossover marks are curved paths on the bridge itself.
    def path(points, width=0.45):
        draw.line(
            [(round(x * s), round(y * s)) for x, y in points],
            fill="#e4e1de",
            width=max(1, round(s * width)),
        )

    for x in (47.37, 122.47, 197.58):
        path([(x - 21.5, 73.1), (x + 21.5, 73.1)])
    for x in (84.92, 160.02):
        for side in (-1, 1):
            start = x + 16.05 * side
            dots = []
            for i in range(41):
                t = i / 40
                dots.append(
                    (
                        (1 - t) ** 2 * start
                        + 2 * (1 - t) * t * (start - 5 * side)
                        + t * t * (start - 8.5 * side),
                        73.1 + 4.6 * t * t,
                    )
                )
            path(dots + [(x - 9.8 * side, 99.7)])
    for x in (378.84, 398.86):
        path([(x, 144.8), (x, 142.5)])
    for j in range(11):
        a = radians(-150 + 30 * j)
        x = 381.83 + 16.56 * sin(a)
        y = 97.64 - 16.56 * cos(a)
        draw.ellipse(
            [(s * (x - 0.48), s * (y - 0.48)), (s * (x + 0.48), s * (y + 0.48))],
            fill="#e3e2df",
        )
    for x, y in (
        [(40.36, n) for n in (176.76, 207.27, 237.82)]
        + [(388.84, n) for n in (176.76, 224.83, 255.4)]
        + [(x, 27.55) for x in (354.3, 391.85)]
        + [(82.82 + 75.3 * j, 176.76) for j in range(4)]
        + [(120.47 + 75.3 * j, y) for j in range(4) for y in (176.76, 207.27, 237.82)]
    ):
        for side in (-1, 1):
            path([(x + side * 3.68, y + 6.6), (x + side * 4.1, y + 7.34)])
        path([(x, y - 8.1), (x, y - 9.95)])


def wood():
    rng = np.random.default_rng(332)
    grain = rng.normal(0, 1, (850, 84)).astype("float32")
    for _ in range(7):
        grain = (np.roll(grain, 1, 0) + np.roll(grain, -1, 0) + grain * 3) / 5
    brightness = grain * 10 + rng.normal(0, 1, (1, 84)) * 2.75
    return Image.fromarray(
        np.clip(brightness[:, :, None] + [29, 27, 27], 5, 60).astype("uint8")
    )


def bridge(dev, case):
    # Use one crop from the physical plate material for the raised bridge.
    h = 12.47

    def print_bridge():
        im = S.ink.plate(dev)
        return im.crop((93, 35, 2911, 816))

    finish = S.mat("Master bridge lacquer", r=0.31, m=0.22, image=print_bridge)
    S.box(
        case,
        0,
        dev.D / 2 - 60.75,
        -0.25,
        403.56,
        112.66,
        h - 0.75,
        S.black,
        1.6,
        0.56,
        "Raised bridge",
    )
    S.box(
        case,
        0,
        dev.D / 2 - 60.75,
        h - 1.05,
        402.56,
        111.46,
        1.05,
        finish,
        1.01,
        0.15,
        "Upper face",
        uv=True,
    )
    # Sloping lip returns to the lower panel. A dark rim covers only the joint.
    S.housings.prism(
        case,
        "Bridge fold",
        [
            (-201.78, dev.D / 2 - y, z)
            for y, z in [
                (116.8, -0.1),
                (116.8, 11.32),
                (120.3, 11.32),
                (122, 10.85),
                (134.9, 0.12),
                (134.9, -0.1),
            ]
        ],
        (403.56, 0, 0),
        S.black,
    )
    for x, y in dev.data["top_panel"]["bridge_screws"]:
        S.screw(case, x - dev.W / 2, dev.D / 2 - y, h, 3.24)
    edge = S.mat("Smoked grain", r=0.49, m=0.04, image=wood)
    for side in (-1, 1):
        x = side * (dev.W / 2 - 6.37)
        S.box(
            case,
            x,
            0,
            -0.42,
            12.71,
            dev.D - 0.05,
            3.23,
            edge,
            1,
            0.57,
            "Timber cheek",
            uv=True,
        )
        S.box(
            case,
            x,
            dev.D / 2 - 62.3,
            2.6,
            12.7,
            124.35,
            12.76,
            edge,
            1,
            0.56,
            "High cheek",
            uv=True,
        )
        S.housings.prism(
            case,
            "Cheek return",
            [
                (x - 6.345, dev.D / 2 - y, z)
                for y, z in [
                    (124.1, 2.7),
                    (124.1, 15.2),
                    (124.8, 15.2),
                    (135.3, 2.8),
                    (135.3, 2.7),
                ]
            ],
            (12.69, 0, 0),
            S.black,
        )
        # Outer side runs the full case height. UV grain follows the depth.
        plank = S.holder("Side wood", case, (side * (dev.W / 2 - 0.36), 0, -41.24))
        plank.rotation_euler.y = side * tau / 4
        S.box(
            plank,
            0,
            0,
            -0.46,
            85.5,
            dev.D - 1,
            0.8,
            edge,
            0.82,
            0.18,
            "Side panel",
            uv=True,
        )


def lathe(p, c, w, h):
    style = c["style"]
    bronze = style == "bronze"
    r = w / 2
    stem = S.mat("Knob stem", "0e0e12", 0.43, 0.13)
    rubber = S.mat("Scalloped polymer", "19191c", 0.47, 0.09)
    top = (
        S.mat("Spin turned copper", "e19b82", 0.26, 0.81)
        if bronze
        else S.mat("Dark turned metal", "303033", 0.29, 0.67)
    )

    def form():
        g = S.M._Part()
        g.turn(
            [
                (r - 0.4, 0.03),
                (r, 0.28),
                (r, 1.7),
                (r - 0.3, 2.1),
                (r * 0.68, 2.1),
                (r * 0.68, 2.6),
            ],
            stem,
            96,
            seal=True,
        )

        def flute(i, j):
            return (
                -(1.24 if bronze else 0.42)
                * (1 + cos(tau * i / (8 if bronze else 4)))
                * 0.5
                * (0.48 if j == 0 else 1)
            )

        lip = h - (1.12 if bronze else 0.63)
        g.turn(
            [
                (r - 0.51, 2.32),
                (r - 0.42, 2.8),
                (r - 0.45, 3.4),
                (r - 0.68, lip - 1.1),
                (r - 1.09, lip - 0.26),
                (r - 1.54, lip),
            ],
            rubber,
            96,
            seal=True,
            warp=flute,
        )
        if style in ("bronze", "machined", "send_dial"):
            rr = r * (0.715 if bronze else 0.68)
            g.turn(
                [
                    (rr, lip - 0.16),
                    (rr, h - 0.4),
                    (rr - 0.35, h - 0.04),
                    (rr - 0.76, h),
                    (rr * 0.57, h - 0.23),
                    (rr * 0.15, h - 0.47),
                ],
                top,
                96,
                seal=True,
            )
            # Fine lathe tracks are part of the metal surface itself.
            for j in range(7):
                v = rr * (0.62 + j * 0.036)
                g.turn(
                    [
                        (v - 0.026, h - 0.27 + j * 0.023),
                        (v, h - 0.146 + j * 0.023),
                        (v + 0.031, h - 0.27 + j * 0.023),
                    ],
                    top,
                    96,
                    ring=True,
                )
        else:
            g.turn(
                [(r * 0.76, lip - 0.16), (r * 0.73, h - 0.07), (r * 0.7, h)],
                rubber,
                72,
                seal=True,
            )
        if style == "send_dial":
            silver = S.mat("Polished send ring", "cdd1d5", 0.27, 0.55)
            g.turn(
                [
                    (r * 0.695, h - 0.4),
                    (r * 0.683, h - 0.09),
                    (r * 0.64, h + 0.02),
                    (r * 0.514, h + 0.02),
                    (r * 0.5, h - 0.19),
                ],
                silver,
                96,
                ring=True,
            )
        edge = r * 0.96
        start = r * (0.735 if bronze else 0.69) if style != "ribbed" else r * 0.29
        if style == "ribbed":
            g.mould(
                [
                    (0.96, r * 0.52, h - 0.46),
                    (0.95, r * 0.52, h + 0.02),
                    (0.83, r * 0.52, h + 0.05),
                ],
                S.ice,
                0.1,
                offset=(0, r * 0.526, 0),
            )
        g.mould(
            [
                (1.3, edge - start, lip - 0.62),
                (1.17, edge - start, lip + 0.08),
                (0.98, edge - start, lip + 0.13),
            ],
            S.ice,
            0.14,
            offset=(0, (start + edge) * 0.5, 0),
        )
        g.mould(
            [(1.03, 0.4, 2.54), (1.05, 0.43, lip - 0.13)],
            S.ice,
            0.12,
            offset=(0, r - 0.81, 0),
        )
        return g

    S.turn(p, "Rotary grip " + style, ("rotary", style, w, h), form)


def component(dev, p, c, w, d, h):
    k = c["id"]
    style = c["style"]
    if (
        k.startswith(("phones.", "rear.booth", "rear.insert", "rear.external"))
        or k == "rear.power"
    ):
        import mixer_a7

        if k.startswith(("rear.insert", "rear.external")):
            c = dict(c, id="rear.booth_" + k)
        return mixer_a7.part(p, c, w, d, h)
    if p["surface"] != "top":
        return False
    if c["type"] == "knob":
        lathe(p, c, w, h)
    elif style == "blade":
        import dials

        dials._flx(dev, p, c, w, h)
    elif style == "pearl_meter":
        S.box(p, 0, 0, 0, w, d, 0.13, S.recess, 2, 0.045, "Light well")
        name = k.split(".")[1]
        for j in range(15):
            S.cyl(
                p,
                0,
                (j - 7) * 5.006,
                0.13,
                0.9,
                0.18,
                S.mat("Smoked LED", "3d3c40", 0.21),
                0.065,
                28,
                f"LED.mixer.{name}.0.{j}",
            )
    elif style in ("dark_key", "red_key", "cue_lens"):
        r = w / 2
        S.tube(
            p,
            0,
            0,
            0.01,
            r - 0.32,
            (c.get("bezel_ring_dia", w + 0.36)) / 2,
            0.49,
            S.black,
            64,
            "Key shoulder",
        )
        S.cyl(p, 0, 0, 0.1, r - 0.36, h - 0.11, S.poly, 0.49, 72, "Button")
        if style != "dark_key":
            S.cyl(
                p,
                0,
                0,
                h - 0.04,
                1.51 if style == "cue_lens" else 1.22,
                0.09,
                S.mat("Cue light", "f0a325", 0.26, 0.07, 0.32)
                if style == "cue_lens"
                else S.mat("Insert light", "ef151b", 0.26, 0.08, 0.28),
                0.035,
                44,
                "Pilot lens",
            )
    elif style == "send_dark":
        S.keys(p, c, w, d, h)
        S.tube(
            p,
            0,
            0,
            h - 0.03,
            8.95,
            9.39,
            0.13,
            S.mat("Send light", "ff9e18", 0.35, 0.11, 0.28),
            96,
            "Send bezel",
        )
    elif style in ("mode", "boost"):
        S.box(p, 0, 0, 0.01, w, d, 0.29, S.recess, 4.65, 0.08, "Switch pocket")
        S.cyl(p, 0, 0, 0.24, 3.28, h - 0.28, S.poly, 0.42, 48, "Slide")
        S.box(
            p,
            0,
            0,
            h - 0.09,
            4.1 if style == "boost" else 0.56,
            0.56 if style == "boost" else 4.1,
            0.13,
            S.black,
            0.21,
            0.04,
            "Slide index",
        )
    else:
        return False
    return True
