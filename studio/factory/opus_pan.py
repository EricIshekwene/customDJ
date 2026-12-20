"""OPUS-QUAD shell returns from the maker's 1:1 dimensions drawing, p1.

The nominal plate width (925.7 mm) is the dimension across the outer lips.
The top face and the recessed middle band stop short of those lips. The old
mesh inset every elevation by the same 1.5 mm as the top panel.
"""

from math import pi, sin, cos


def profiles(d):
    # Each tuple gives desk Z, leftmost X, front Y at the corner, and the
    # original base taper. The right is symmetric. Plan paths 17209 and
    # 32497–32521, left elevation 10192–10219, front 38060–38099 and
    # 50257–50312. The transitions between the two measured lips are fitted.
    stations = [
        (16.26, 1.59, 389.84, 0.954),
        (17.39, 0.55, 391.65, 0.969),
        (20.39, 0, 393.04, 0.979),
        (26.78, 0.15, 395.39, 0.992),
        (31.08, 0.36, 395.63, 0.997),
        (31.37, 0.84, 395.92, 0.998),
        (31.56, 1.5, 396.16, 1),
        (57.43, 1.5, 396.16, 1),
        (57.54, 0.74, 397.48, 1),
        (57.65, 0.35, 397.48, 1),
        (57.91, 0.10, 397.48, 1),
        (58.28, 0, 397.48, 1),
        (59.54, 0, 397.48, 1),
        (59.66, 0.12, 397.44, 1),
        (63.21, 0.14, 397.15, 0.999),
        (None, 1.54, 397.6, 0.9985),
    ]
    W, D = d.W, d.D
    for z, x, y, taper in stations:
        # Blend the returns into the original tapered rear and the V nose.
        # Keep the spanned dimension at the side tangency, before the radius.
        rear = (W / 2 + (30.15 - W / 2) * taper, D / 2 * (1 - taper))
        radius = 0.74
        corner = [
            (x + radius * (1 - cos(step * pi / 12)), y - radius * (1 - sin(step * pi / 12)))
            for step in range(7)
        ]
        middle = (W / 2 + (338.94 - W / 2) * taper, D / 2 * (1 + taper))
        left = [rear, *corner, middle]
        ring = [*reversed(left), *((W - a, b) for a, b in left)]
        yield [(a - W / 2, D / 2 - b, d.height(b) - d.t - 0.08 if z is None else z - d.H) for a, b in ring]
