"""XDJ-1000MK2, DRI1396B pp 13, 15. Coordinates are millimetres."""

import __main__ as S
import mechanics as M
import nxs, cap_print
from PIL import Image, ImageDraw
from math import pi, sin, cos


def shell(d, c, finish, face):
    # Rear section in the manual. Four bevels narrow at the lower casting.
    g = M._Part()
    last = None
    for z, half, back, front, cut in [
        (25.52, 142.1, 0.35, 8, 9.7),
        (52.5, 149.5, 0.27, 1.7, 9.3),
        (52.9, 152.2, 0.25, 0.59, 10.4),
        (77.3, 152.2, 0.23, 0, 10.52),
        (85.48, 152.16, 0.23, 8.3, 3.23),
    ]:
        a, b = -d.D / 2 + front, d.D / 2 - back
        row = g.loop(
            [
                (x, y, z - d.H)
                for x, y in [
                    (-half + cut, a),
                    (half - cut, a),
                    (half, a + cut),
                    (half, b - 3),
                    (half - 3, b),
                    (-half + 3, b),
                    (-half, b - 3),
                    (-half, a + cut),
                ]
            ]
        )
        if last:
            g.wall(last, row, finish, False)
        else:
            g.face(row[::-1], finish)
        last = row
    g.face(last, finish)
    S.holder("Unibody", c, mesh=g.mesh("Tapered casting"))
    S.box(
        c,
        0,
        5.65,
        4.46 - d.H,
        174.15,
        d.D - 12.01,
        21.6,
        S.poly,
        3.6,
        0.65,
        "Lower tray",
    )
    face(d, c, "Rear", 192, 47, 72.02, 152.5, 152.5, 0, pi)
    face(d, c, "Rear apron", 172.4, 19.7, 24.91, 152.5, 152.5, 0, pi)
    from io_housing import F

    mount = S.holder("Back panel hardware", c, (0, d.D / 2, -d.H))
    mount.rotation_euler = (pi / 2, 0, pi)
    for x, z in [
        (63.26, 60.87),
        (75.1, 46.93),
        (159.75, 47.1),
        (161.86, 60.95),
        (229.6, 60.87),
        (240.3, 56.7),
    ]:
        F.phillips(mount, x - 152.5, z, 0.03, 3.41)


def foot(d, c, x, y):
    p = S.holder("Isolation foot", c, (x - d.W / 2, d.D / 2 - y, -d.H))
    g = M._Part()
    g.turn(
        [
            (10.5, 0),
            (10.6, 0.94),
            (22, 0.98),
            (23.9, 2.5),
            (28, 2.56),
            (28, 20.97),
            (27.85, 21.33),
            (27.85, 25.55),
        ],
        S.rubber,
        96,
        seal=True,
    )
    g.turn(
        [
            (27.6, 5.48),
            (29.7, 5.48),
            (29.8, 5.59),
            (29.8, 21.35),
            (29.69, 21.48),
            (27.6, 21.48),
        ],
        S.steel,
        96,
        ring=True,
    )
    S.holder("Foot assembly", p, mesh=g.mesh("Damper"))


def rear(dr, xy, s):
    white = "#dfdfe2"
    for x, y, w, h, t in [
        (95.8, 39.7, 31, 19.6, "AUDIO OUT"),
        (120.9, 39.7, 18.91, 19.6, "DIGITAL OUT"),
        (142.95, 36.1, 22.6, 23.2, "LINK"),
        (194.96, 35.97, 17.16, 23.5, "USB"),
    ]:
        dr.rounded_rectangle(
            (*xy(x - w / 2, y + h), *xy(x + w / 2, y - 1.92)),
            radius=s,
            outline=white,
            width=round(0.45 * s),
        )
        dr.rectangle((*xy(x - w / 2, y + 1.94), *xy(x + w / 2, y - 1.9)), white)
        S.ink.lettering(dr, xy(x, y), t, "#191a1d", 3.35 * s, (w - 1) * s)
    for x, y, t in [(74.71, 21.75, "AC IN"), (82.58, 56.1, "R"), (108.45, 56.1, "L")]:
        S.ink.lettering(dr, xy(x, y), t, white, 3.04 * s, 11.5 * s)


def hood(d, rear, front, x1, x2):
    def art():
        s = 12
        im = Image.new(
            "RGB", (round((x2 - x1) * s), round((front - rear) * s)), "#111215"
        )
        dr = ImageDraw.Draw(im)

        def xy(x, y):
            return ((x - x1) * s, (y - 21.4 - rear) * s)

        dr.rectangle((*xy(20.05, 7.8), *xy(70.12, 118.35)), "#242529")
        for x, y, word, w, h in [
            (49.52, 21.23, "5V   2.1A", 19, 3.15),
            (49.52, 57.2, "USB", 12, 3.28),
            (49.52, 61.12, "STOP", 12, 3.28),
            (38.5, 90.67, "TIME", 9.5, 2.9),
            (38.5, 94.14, "MODE", 9.5, 2.9),
            (58.32, 90.67, "AUTO", 9, 2.9),
            (58.32, 94.14, "CUE", 8, 2.9),
            (49.56, 101.6, "QUANTIZE", 20, 2.84),
            (255.6, 18.25, "STANDBY", 14.5, 2.67),
            (248.5, 29.41, "BACK", 11, 2.92),
            (263.4, 26.7, "TAG TRACK", 15.5, 2.82),
            (263.4, 30.4, "/ REMOVE", 15.5, 2.82),
            (248.5, 104.72, "TRACK FILTER", 17.19, 2.73),
            (248.5, 108.1, "EDIT", 10.6, 2.66),
            (263.45, 104.72, "SHORT", 10.93, 2.84),
            (263.45, 108.1, "CUT", 9, 2.73),
        ]:
            S.ink.lettering(dr, xy(x, y), word, "#e6e6e7", h * s, w * s)
        return im

    return S.mat("Canopy print", r=0.29, m=0.14, image=art), lambda q: (
        (q.x + d.W / 2 - x1) / (x2 - x1),
        (front - d.D / 2 + q.y) / (front - rear),
    )


def plate(draw, s):
    def xy(x, y):
        return (x * s, (y - 21.4) * s)

    def rect(x, y, u, v):
        return (*xy(x, y), *xy(u, v))

    def line(x, y, u, v, col="#bfc0c4", t=0.28):
        draw.line(rect(x, y, u, v), col, max(1, round(s * t)))

    draw.rectangle(rect(43.6, 245, 260.75, 382.5), "#1c1d21")
    draw.ellipse(rect(43.6, 138.84, 261.32, 356.36), "#141517")
    draw.rounded_rectangle(
        rect(272.28, 234.06, 292.57, 359.32),
        radius=1.62 * s,
        fill="#24252a",
        outline="#0f0f13",
        width=round(0.57 * s),
    )
    for i in range(-25, 26):
        y = 296.63 + i * 2
        line(
            274,
            y,
            290.75,
            y,
            "#d7d7dc" if not i % 5 else "#a2a3a5",
            0.28 if not i % 5 else 0.16,
        )
        line(269.4, y, 270.6, y)
    for x, y, t in [
        (269.28, 246.63, "−"),
        (269.28, 296.63, "0"),
        (269.28, 346.63, "+"),
        (69.1, 336.4, "−"),
        (235.82, 336.4, "+"),
    ]:
        S.ink.lettering(draw, xy(x, y), t, "#dedee2", 3.85 * s, 4 * s)
    for i in range(-5, 6):
        a = i * pi / 6
        line(
            282.24 + 9.4 * sin(a),
            142.77 - 9.4 * cos(a),
            282.24 + 7.9 * sin(a),
            142.77 - 7.9 * cos(a),
        )
    for a, b in ((38, 53), (127, 142)):
        draw.arc(rect(38.4, 133.54, 266.52, 361.66), a, b, "#d5d6d9", round(0.31 * s))


def transport(p, q, w, h):
    # These keys have a dark retaining ring. Just the icon transmits light.
    S.cyl(p, 0, 0, 0.01, w / 2, 0.31, S.recess, 0.12, 112, "Seat")
    S.tube(p, 0, 0, 0.12, 14.13, w / 2 - 0.18, 0.49, S.black, 112, "Retaining ring")
    g = M._Part()
    g.turn(
        [(14.02, 0.11), (14.02, h - 0.51), (13.5, h - 0.12), (13.13, h), (13.13, 0.11)],
        S.steel,
        128,
        ring=True,
    )
    S.holder("Chamfer", p, mesh=g.mesh("Polished chamfer"))
    f = cap_print.Face(26.26, 26.26, "#cfcfd2")
    # Rebuild a clean spun field before masking the two different icons.
    import numpy as np

    y, x = np.mgrid[-256:256, -256:256]
    field = (
        1
        + 0.2 * np.cos(4 * np.arctan2(y, x) + 1.5)
        + 0.04 * np.sin(1.9 * np.hypot(x, y))
    )
    f.surface = Image.fromarray(
        np.uint8(field[:, :, None] * np.array([191, 192, 195]))
    ).resize(f.mask.size)
    if q["id"] == "transport.cue":
        f.lettering("CUE", q["light"], 3.14, 10.45)
    else:
        f.arrow(1, 3.52, 3.14, q["light"], -4.15)
        for x in [2.37, 4.8]:
            f.bar(x, 1.33, 3.14, q["light"])
        for im in f.surface, f.mask:
            ImageDraw.Draw(im).line(
                (*f.point(-1.57, 1.6), *f.point(0.23, -1.6)),
                q["light"],
                round(f.scale * 0.51),
            )
    cap_print.button(
        p,
        "Spun metal cap",
        26.26,
        None,
        0.12,
        h,
        f.material(q["id"], 0.81, True),
        bevel=0.05,
    )


def control(p, q, w, d, h):
    k = q["id"]
    style = q.get("style")
    if style == "transport_metal_cap":
        transport(p, q, w, h)
    elif style == "usb_cover":
        S.box(p, 0, 0, 0.014, w, d, 0.44, S.steel, 0.79, 0.17, "USB lip")
        S.box(
            p, 0, 0, 0.34, w - 1.3, d - 1.36, 0.47, S.recess, 0.63, 0.097, "Door reveal"
        )
        S.box(
            p,
            0,
            0.9,
            0.67,
            w - 2.15,
            d - 3.91,
            0.43,
            S.black,
            0.55,
            0.14,
            "Sliding cover",
        )
    elif style == "lightbox":
        S.box(p, 0, 0, 0.02, 25.5, 16.35, 0.21, S.recess, 1.47, 0.082, "Key pocket")
        S.box(p, 0, 0, 0.14, 22.2, 13.05, 0.19, S.black, 1.11, 0.067, "Bezel")
        f = cap_print.Face(w, d, q["light"])
        if k == "right.jog_mode":
            ImageDraw.Draw(f.surface).rounded_rectangle(
                (
                    *f.point(-w / 2 + 0.91, -d / 2 + 0.93),
                    *f.point(w / 2 - 0.91, d / 2 - 0.93),
                ),
                radius=f.scale * 0.45,
                fill="#191e2d",
            )
        f.lettering(
            q["cap_text"],
            q["light"] if k == "right.jog_mode" else "#191a1e",
            2.75,
            w - 2.6,
        )
        cap_print.button(p, "Switch", w, d, 0.19, h, f.material(k, 0.38), 0.66, 0.23)
    elif k == "wing.rotary_selector":
        import cdjx

        cdjx.control(p, q, w, d, h)
        for o in p.children:
            if o.name.startswith("Browse encoder"):
                for slot in o.material_slots:
                    slot.link = "OBJECT"
                    slot.material = S.steel
    elif style in ("wing", "speed", "strip"):
        return nxs.control(p, q, w, d, h)
    else:
        return False
    return True
