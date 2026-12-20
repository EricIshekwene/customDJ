"""Round FX pivot and a separate black thumb lever in local millimetres."""

import mechanics as M

import __main__ as S


def build(p, w, h):
    # The Four dossier measures the moving cap. The Seventy drawing
    # measures the outer seat. The oblique photos constrain the stem and
    # its taper only approximately. Both reported heights are estimates.
    four = S.dev.id == "rane-four"
    collar = 5.2 if four else w / 2
    r = w / 2 if four else 3.68
    S.cyl(p, 0, 0, 0.011, collar, 0.18, S.recess, 0.07, 72, "Pivot")
    tip = S.mat("Black thumb lever", "1b1c20", 0.39, 0.07)
    g = M._Part()
    g.turn(
        [
            (collar, 0.08),
            (collar, 0.32),
            (collar - 0.15, 0.46),
            (collar - 0.44, 0.52),
            (collar - 0.77, 0.49),
            (2.57, 0.21),
            (2.57, 0.08),
        ],
        S.black,
        72,
        ring=True,
    )
    S.holder("Pivot ring", p, mesh=g.mesh("Pivot ring"))
    g = M._Part()
    g.turn(
        [
            (1.77, 0.13),
            (1.86, 0.34),
            (1.93, h - 4.6),
            (2.1, h - 4.4),
            (r - 0.49, h - 4.23),
            (r - 0.17, h - 3.93),
            (r, h - 3.54),
            (r, h - 1.0),
            (r - 0.13, h - 0.63),
            (r - 0.38, h - 0.31),
            (r - 0.68, h - 0.14),
            (r - 1.18, h - 0.035),
            (0.87, h),
        ],
        tip,
        72,
        seal=True,
    )
    S.holder("Thumb lever", p, mesh=g.mesh("Thumb lever"))
