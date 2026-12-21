"""A7-specific details in the local frame of each mounted component."""

import __main__ as S


def part(p, c, w, d, h):
    key = c["id"]
    if key in ("computer.usb", "send.usb"):
        # Both sets of ports are shown with the sliding dust seal closed.
        S.box(p, 0, 0, 0, w, d, 0.35, S.poly, 1.35, 0.08, "USB surround")
        S.box(p, 0, 0, 0.31, w - 1.3, d - 1.3, 0.24, S.recess, 1, 0.08, "Cover track")
        dual = key == "computer.usb"
        x, y = (-1.96, 0) if dual else (0, 3.04)
        a, b = (w - 7, d - 3.5) if dual else (w - 3.5, d - 10)
        S.box(p, x, y, 0.5, a, b, h - 0.5, S.black, 0.49, 0.2, "Sliding cover")
        for sign in [-1, 1]:
            S.box(
                p,
                x + sign * (a / 2 - 0.87) if dual else x,
                y if dual else y + sign * (b / 2 - 0.87),
                h - 0.05,
                0.8 if dual else a - 0.5,
                b - 0.5 if dual else 0.8,
                0.32,
                S.poly,
                0.2,
                0.12,
                "Grip rib",
            )
        S.box(
            p,
            10.22 if dual else 0,
            0 if dual else -7.29,
            0.55,
            1.73 if dual else 14.4,
            36.25 if dual else 1.73,
            0.22,
            S.mat("USB guide", "1263f5", 0.36, 0.07, 0.38),
            0.4,
            0.07,
            "Port illumination",
        )
    elif key == "rear.power":
        S.box(p, 0, 0, 0, w, d, 0.54, S.black, 1.28, 0.24, "Power surround")
        S.box(p, 0, 0, 0.49, w - 3, d - 2.2, 0.58, S.recess, 0.8, 0.12, "Rocker well")
        S.box(p, 0, 0, 0.91, w - 6.5, d - 10, h - 0.91, S.poly, 1, 0.53, "Power rocker")
    elif key == "rear.attenuator":
        S.tube(p, 0, 0, 0.01, 3.78, 5.18, 0.64, S.black, 48, "Attenuator collar")
        S.cyl(p, 0, 0, 0, 3.72, h, S.poly, 0.14, 48, "Attenuator")
        S.box(
            p, 0, 0, h - 0.03, 0.68, 5.45, 0.08, S.black, 0.12, 0.03, "Adjustment slot"
        )
    elif key == "front.pair":
        S.box(p, 0, 0, 0.01, w, d, 0.44, S.recess, 3.8, 0.16, "Pairing well")
        S.box(
            p, 0, 0, 0.39, w - 3.5, d - 3, h - 0.39, S.poly, 2.1, 0.17, "Pairing button"
        )
    elif key.startswith("phones."):
        small = key.endswith("3_5")
        bore = 1.8 if small else 3.26
        S.cyl(p, 0, 0, 0.01, w / 2, 0.16, S.recess, 0.06, 64, "Socket floor")
        S.tube(p, 0, 0, 0.17, bore, w / 2, h - 0.17, S.black, 64, "Jack")
        S.tube(
            p,
            0,
            0,
            h - 0.05,
            bore,
            bore + (0.36 if small else 0.93),
            0.16,
            S.poly if small else S.mat("Brass sleeve", "ddab44", 0.28, 0.8),
            64,
            "Jack lip",
        )
    elif key in ("texture.air", "texture.low"):
        S.cyl(p, 0, 0, 0, w / 2, 1.4, S.black, 0.34, 56, "Texture collar")
        S.cyl(p, 0, 0, 1.32, w * 0.436, h - 1.32, S.poly, 0.42, 56, "Texture dial")
        air = key == "texture.air"
        S.box(
            p,
            0,
            w * 0.21,
            h - 0.04,
            0.86,
            w * 0.43,
            0.09,
            S.mat("Air", "226efa") if air else S.mat("Low end", "ff7731"),
            0.25,
            0.03,
            "Color index",
        )
    elif key == "mixer.quantize":
        S.cyl(p, 0, 0, 0, 4.75, 0.49, S.recess, 0.15, 64, "Quantize bezel")
        S.cyl(p, 0, 0, 0.4, 3.55, h - 0.4, S.black, 0.27, 64, "Quantize key")
        S.cyl(
            p,
            0,
            0,
            h - 0.06,
            1.54,
            0.1,
            S.mat("Quantize lens", "ea181b", 0.24, 0.09, 0.37),
            0.05,
            52,
            "Red lens",
        )
    elif key.startswith("rear.booth_"):
        S.io_housing.phone(p, c, w, h)
        S.tube(
            p,
            0,
            0,
            h - 0.08,
            3.24,
            4.58,
            0.19,
            S.mat("Brass sleeve", "ddab44", 0.28, 0.8),
            56,
            "Brass ferrule",
        )
    elif key == "mixer.fx_on":
        S.cyl(p, 0, 0, 0, 12.42, 0.48, S.recess, 0.11, 96, "Bezel")
        S.tube(
            p,
            0,
            0,
            0.46,
            8.85,
            10.08,
            h - 0.69,
            S.mat("FX light", "155cff", 0.34, 0.11, 0.7),
            96,
            "Light pipe",
        )
        S.cyl(p, 0, 0, 0.38, 8.8, h - 0.38, S.black, 0.67, 96, "FX key")
    else:
        return False
    return True
