"""DJM-750MK2 external details matched to the 2017 mixer images."""

import __main__ as S
import mixer_a7


def part(p, c, w, d, h):
    key = c["id"]
    if key.startswith(("phones.", "rear.booth_")) or key == "rear.power":
        return mixer_a7.part(p, c, w, d, h)
    if key.startswith(("rear.send_", "rear.return_")):
        return mixer_a7.part(p, dict(c, id="rear.booth_" + key[-1]), w, d, h)
    if key == "send.usb":
        # Closed shutter above a green port indicator recessed in the surround.
        S.box(p, 0, 0, 0, w, d, 0.38, S.poly, 1.3, 0.09, "USB surround")
        S.box(
            p, 0, 2.4, 0.35, w - 1.15, d - 6, 0.17, S.recess, 0.9, 0.07, "Shutter track"
        )
        S.box(
            p,
            0,
            4.6,
            0.48,
            w - 3.65,
            d - 12,
            h - 0.48,
            S.black,
            0.56,
            0.21,
            "Sliding dust cover",
        )
        S.box(p, 0, 10.9, h - 0.09, w - 5.25, 0.96, 0.41, S.poly, 0.4, 0.14, "Grip")
        S.box(
            p, 0, -7.35, 0.36, 11.65, 2.8, 0.26, S.recess, 0.24, 0.11, "USB light well"
        )
        S.box(
            p,
            0,
            -7.35,
            0.58,
            10.5,
            2.11,
            0.17,
            S.mat("USB indicator", "bcd536", 0.39, 0.07, 0.28),
            0.17,
            0.05,
            "Indicator",
        )
        return True
    if key == "fx.wake":
        S.tube(p, 0, 0, 0.04, 2.56, 3.76, 0.6, S.nickel, 64, "Switch seat")
        S.cyl(p, 0, 0, 0.02, 3.04, h - 0.02, S.black, 0.37, 64, "Utility switch")
        S.cyl(
            p,
            0,
            0,
            h - 0.04,
            1.38,
            0.14,
            S.mat("Wake indicator", "f8292d", 0.31, 0.08, 0.27),
            0.06,
            48,
            "Wake indicator",
        )
        return True
    return False


def lip(dev, case):
    # DRI1470C p.5 paths 4/1774 show the separate front rail beyond the
    # working plate. The recessed lower wall remains visible below it.
    from math import pi

    rail = S.mat("Folded front rail", "222225", 0.42, 0.45)
    S.box(
        case,
        0,
        -dev.D / 2 - 2.97,
        -31,
        317.8,
        5.94,
        29.1,
        rail,
        2.54,
        0.63,
        "Front rail",
    )
    for x in (-149.1, 149.1):
        seat = S.holder("Rail seat", case, (x, -dev.D / 2 - 5.94, -15.5))
        seat.rotation_euler = (pi / 2, 0, 0)
        S.screw(seat, 0, 0, 0, 2.94)
