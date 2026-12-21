"""DRI1489A. Top drawing dimensions and wall datums are in millimetres."""

import __main__ as S
from math import pi, tau, cos, sin
from PIL import Image, ImageDraw
import mechanics as M
import cap_print, xdj1000, club
import numpy as np


def shell(d, c, finish, face):
    # The central front edge is cut back below the second row of steps.
    g = M._Part()
    last = None
    for z, half, back, front, notch, scoop in [
        (26.8, 151, 0.34, 6, 0, 0),
        (31.43, 153, 0.34, 1.95, 0, 0),
        (31.65, 159.5, 0.29, 0.32, 0, 0),
        (81.48, 159.66, 0.29, 0.32, 0, 0),
        (85.5, 159.65, 0.29, 5.94, 3.62, 5.57),
    ]:
        a, b = -d.D / 2 + front, d.D / 2 - back
        y1, y2, y3, y4 = [d.D / 2 - i for i in [150, 157, 304, 311]]
        side = half - scoop
        row = g.loop(
            [
                (x, y, z - d.H)
                for x, y in [
                    (-half + 2.48, a),
                    (-94, a),
                    (-83, a + notch),
                    (83, a + notch),
                    (94, a),
                    (half - 2.48, a),
                    (half, a + 2.48),
                    (half, y4),
                    (side, y3),
                    (side, y2),
                    (half, y1),
                    (half, b - 2.48),
                    (half - 2.48, b),
                    (-half + 2.48, b),
                    (-half, b - 2.48),
                    (-half, y1),
                    (-side, y2),
                    (-side, y3),
                    (-half, y4),
                    (-half, a + 2.48),
                ]
            ]
        )
        if last:
            g.wall(last, row, finish, False)
        else:
            g.face(row[::-1], finish)
        last = row
    g.face(last, finish)
    S.holder("Unibody", c, mesh=g.mesh("Faceted upper shell"))
    S.box(
        c,
        0,
        2.94,
        2.71 - d.H,
        170.04,
        d.D - 6.5,
        28.94,
        S.poly,
        2.73,
        0.66,
        "Lower tray",
    )
    face(d, c, "Rear", 286.6, 36.92, 69.72, 160, 160, 0, pi)
    face(d, c, "Rear apron", 169.52, 30.02, 32.8, 160, 160, 0, pi)
    face(d, c, "Front", 314.02, 49.78, 81.45, 160, 160, d.D, 0)
    from io_housing import F

    mount = S.holder("Rear panel hardware", c, (0, d.D / 2, -d.H))
    mount.rotation_euler = (pi / 2, 0, pi)
    for x, z in [
        (48, 64.5),
        (63.7, 64.5),
        (104.7, 64.5),
        (153.7, 64.5),
        (140.49, 57.08),
        (166, 48.25),
        (206, 53.67),
        (228.7, 53.67),
        (237.7, 53.67),
        (260.1, 53.67),
        (284, 57.55),
        (298, 48),
    ]:
        F.phillips(mount, x - 160, z, 0.01, 3.15)


def foot(d, c, x, y):
    p = S.holder("Isolation foot", c, (x - d.W / 2, d.D / 2 - y, -d.H))
    g = M._Part()
    g.turn(
        [
            (16, 0),
            (16.6, 0.54),
            (31, 0.78),
            (31.52, 1.27),
            (32.68, 2),
            (32.68, 26.93),
            (31.95, 27.32),
        ],
        S.rubber,
        128,
        seal=True,
    )
    g.turn(
        [
            (32.47, 1.28),
            (33.14, 1.28),
            (33.37, 1.67),
            (33.37, 25.89),
            (33.08, 26.52),
            (32.48, 26.52),
        ],
        S.steel,
        128,
        ring=True,
    )
    S.holder("Foot assembly", p, mesh=g.mesh("Damper"))


def wall(face, dr, xy, s):
    white = "#dedfe1"

    def text(x, y, t, w=12, h=2.81, col=white):
        S.ink.lettering(dr, xy(x, y), t, col, h * s, w * s)

    if face == "front":
        text(32.47, 68.5, "PHONES", 17)
        text(73.39, 68.5, "LEVEL", 14)
        for i in range(-5, 6):
            x, y = xy(73.39 + 10 * sin(i * pi / 6), 55.43 + 10 * cos(i * pi / 6))
            dr.ellipse((x - 0.34 * s, y - 0.34 * s, x + 0.34 * s, y + 0.34 * s), white)
        for x, u in [(29.7, 37.29), (46.21, 61.94)]:
            dr.line([xy(x, 55.43), xy(u, 55.43)], white, round(0.38 * s))
        text(65.6, 44.6, "−∞", 6.1)
        text(81.1, 44.6, "0", 3.7)
        return
    for x, w, t in [
        (63.6, 33.39, "INPUT"),
        (104.7, 37.53, "THRU / OUTPUT 2"),
        (140.5, 35.06, "OUTPUT 1"),
        (186.28, 25, "LINK"),
        (233.08, 69.6, "MIDI"),
        (284, 19.6, "USB"),
    ]:
        dr.rounded_rectangle(
            (*xy(x - w / 2, 62.48), *xy(x + w / 2, 36.95)),
            radius=s,
            outline=white,
            width=round(0.38 * s),
        )
        dr.rectangle((*xy(x - w / 2, 41.06), *xy(x + w / 2, 37.17)), white)
        text(x, 39.1, t, w - 1, 3.12, "#14151a")
    for x, y, t, w in [
        (53.9, 57.95, "R", 4),
        (73.2, 57.95, "L (MONO)", 14),
        (95.07, 57.95, "R", 4),
        (114.37, 57.95, "L", 4),
        (133.74, 57.95, "R", 4),
        (147.23, 57.95, "L", 4),
        (217.3, 43.07, "OUT / THRU", 17),
        (248.9, 43.07, "IN", 7),
        (82.5, 13.37, "AC IN", 10),
        (222.6, 27, "LOCK", 10),
        (31, 62.49, "POWER", 13),
    ]:
        text(x, y, t, w, 2.68)


def hood(d, rear, front, x1, x2):
    def art():
        s = 12
        im = Image.new(
            "RGB", (round((x2 - x1) * s), round((front - rear) * s)), "#121315"
        )
        dr = ImageDraw.Draw(im)

        def xy(x, y):
            return ((x - x1) * s, (y - rear) * s)

        dr.rectangle((*xy(41, -7.1), *xy(78, 94.95)), "#191a1d")
        for x, y, t, w, h in [
            (252.98, 9.01, "BACK", 12.7, 3.12),
            (271.46, 4.92, "UTILITY", 15, 2.67),
            (271.46, 9.01, "HOME", 11, 3.12),
            (271.46, 23.03, "WAKE UP", 13, 2.6),
        ]:
            S.ink.lettering(dr, xy(x, y), t, "#e3e3e8", h * s, w * s)
        return im

    return S.mat("Canopy print", r=0.28, m=0.07, image=art), lambda v: (
        (v.x + d.W / 2 - x1) / (x2 - x1),
        (front - d.D / 2 + v.y) / (front - rear),
    )


def plate(draw, s):
    white = "#d9d9df"

    def xy(x, y):
        return x * s, y * s

    def line(x, y, u, v, t=0.28):
        draw.line([xy(x, y), xy(u, v)], white, round(max(1, s * t)))

    def rect(x, y, u, v):
        return *xy(x, y), *xy(u, v)

    def text(x, y, word, w, h=3.25, col=white):
        S.ink.lettering(draw, xy(x, y), word, col, h * s, w * s)

    draw.rounded_rectangle(
        rect(79.08, 150.94, 241.18, 307.21),
        1.74 * s,
        fill="#131416",
        outline="#bbbbbf",
        width=round(s * 2.4),
    )
    draw.polygon(
        [
            xy(x, y)
            for x, y in [
                (65.35, 98.79),
                (254.79, 98.79),
                (241.55, 128.69),
                (78.66, 128.69),
            ]
        ],
        fill="#141516",
    )
    draw.rounded_rectangle(rect(264, 107.58, 299.26, 125.43), 8 * s, fill="#1b1b1d")
    draw.rounded_rectangle(rect(17.73, 149.04, 59.23, 170.8), 1.64 * s, fill="#111214")
    draw.rounded_rectangle(rect(25.57, 174.54, 51.71, 263.22), 1.71 * s, fill="#141518")
    draw.rounded_rectangle(
        rect(271.04, 156.17, 292.27, 281.57),
        1.5 * s,
        fill="#252527",
        outline="#0e0f10",
        width=round(s * 0.8),
    )
    for i in range(4):
        text(
            50.76,
            152.57 + i * 4.98,
            ["PITCH", "REPEAT", "USER 1", "USER 2"][i],
            11.34,
            2.91,
            "#cce84b",
        )
        text(55.45, 192.07 + i * 18, ["1/8", "1/4", "1/2", "1/1"][i], 5, 2.55)
        for j in [-1, 1]:
            y = 192.07 + 18 * i
            line(55.45, y + j * 2.71, 55.45, y + j * 7.9)
            line(53.49, y + j * 7.9, 55.45, y + j * 7.9)
        x = 89.84 + (i % 2) * 80.33
        y = 318.55 + (i // 2) * 37.97
        draw.rectangle(
            rect(x - 6.82, y - 2.12, x + 6.82, y + 2.12),
            outline=white,
            width=round(s * 0.32),
        )
    for x, y, t in [
        (55.45, 178.41, "+"),
        (55.45, 259.46, "−"),
        (268.2, 168.87, "−"),
        (268.2, 218.87, "0"),
        (268.2, 268.87, "+"),
    ]:
        text(x, y, t, 3.74)
    for i in range(-25, 26):
        y = 218.87 + 2 * i
        line(273.43, y, 289.84, y, 0.31 if not i % 5 else 0.16)
        if 0 < abs(i) < 24:
            line(268.13, y, 268.45, y)
    for r in (8.92, 9.33):
        draw.arc(
            rect(21.65 - r, 127.92 - r, 21.65 + r, 127.92 + r),
            122,
            418,
            white,
            round(s * 0.49),
        )
    text(17.7, 13.86, "USB", 11, 2.89)


def dial(p, q, w, h):
    r = w / 2
    g = M._Part()
    param = q["style"] == "parameter"
    if param:
        S.tube(p, 0, 0, 0.01, 8.82, 9.29, 0.32, S.steel, 88, "Encoder collar")
        S.cyl(p, 0, 0, 0.02, 8.79, 0.81, S.black, 0.23, 90, "Rotary recess")
    g.turn(
        [
            (r, 0.03),
            (r, 0.77),
            (r - 0.23, 1.21),
            (r - 0.67, h - 0.83),
            (r - 1.12, h - 0.28),
            (r - 1.32, h - 0.04),
        ],
        S.black,
        96,
        seal=True,
        warp=lambda i, j: 0.23 * cos(tau * i / 6) if j in (2, 3, 4) else 0,
    )
    S.holder("Fluted cap", p, mesh=g.mesh("Fluted dial"))
    if not param:
        S.box(
            p,
            0,
            r * 0.39,
            h - 0.16,
            1.08,
            r * 0.89,
            0.16,
            S.ice,
            0.24,
            0.071,
            "Pointer",
        )


def key(p, q, w, d, h):
    name = q["id"]
    style = q["style"]
    col = q.get("light") or "#dfdfe1"
    rnd = "dia" in q
    if rnd:
        S.cyl(
            p,
            0,
            0,
            0.01,
            q.get("bezel_dia", w + 0.91) / 2,
            0.25,
            S.recess,
            0.093,
            80,
            "Key seat",
        )
    else:
        S.box(
            p, 0, 0, 0.01, w + 0.78, d + 0.82, 0.23, S.recess, 0.97, 0.094, "Key seat"
        )
    if style == "diffuser":
        S.cyl(p, 0, 0, 0.1, w / 2, h - 0.11, S.gel(col), 0.72, 88, "Illuminated dome")
        return
    f = cap_print.Face(w, d, "#16171a")
    if style == "lit_frame":
        for im in (f.surface, f.mask):
            border = 1.22 if q.get("cap_text") else 0.71
            # The physical rim continues around the sides of the translucent mould.
            b = round(f.scale * border)
            dr = ImageDraw.Draw(im)
            dr.rectangle((0, 0, im.width - 1, im.height - 1), fill=col)
            dr.rounded_rectangle(
                (b, b, im.width - b - 1, im.height - b - 1),
                radius=f.scale * 0.25,
                fill="#16171a" if im is f.surface else "#000000",
            )
    if style == "tag":
        for im in (f.surface, f.mask):
            width = (w - 7 if not rnd else w * 0.7) / 2
            ImageDraw.Draw(im).rounded_rectangle(
                (*f.point(-width, -1.83), *f.point(width, 1.83)),
                radius=f.scale * 0.34,
                fill=col,
            )
        f.lettering(q["cap_text"], "#111115", 2.16 if rnd else 2.57, w * 0.65)
    elif style in ("dot", "record"):
        r = 1.8 if style == "record" else 1.26
        for im in (f.surface, f.mask):
            dr = ImageDraw.Draw(im)
            dr.ellipse((*f.point(-r, -r), *f.point(r, r)), fill=col)
            if style == "record":
                dr.ellipse(
                    (0, 0, im.width - 1, im.height - 1),
                    outline=col,
                    width=round(1.14 * f.scale),
                )
    elif q.get("cap_text"):
        f.lettering(q["cap_text"], col, 4.07 if "nudge" in name else 2.53, w - 3.74)
    if q.get("cap_text") or q.get("cap_icon") or style == "lit_frame":
        cap_print.button(
            p,
            "Key cap",
            w,
            None if rnd else d,
            0.11,
            h,
            f.material(name, 0.62 if q.get("light") else 0),
            min(w, d) * 0.36
            if name.startswith("tempo.") or name == "hood.back"
            else 0.76,
            0.28,
        )
    elif rnd:
        S.cyl(p, 0, 0, 0.13, w / 2, h - 0.13, S.black, 0.5, 92, "Dome")
    else:
        S.box(p, 0, 0, 0.13, w, d, h - 0.13, S.black, 3.5, 0.35, "Key")


def diffuser(color, step):
    # Hard transparent keycaps on the sequencer. The rubber playing pads
    # have a softer edge and a narrower central hotspot.
    y, x = np.mgrid[-1:1:224j, -1:1:188j]
    rgb = np.array([int(color[i : i + 2], 16) for i in (1, 3, 5)])
    light = np.exp(-2.6 * (x * x + y * y))
    rim = np.maximum(abs(x), abs(y))
    core = rgb * (1 - 0.15 * light[:, :, None]) + 255 * 0.28 * light[:, :, None]
    brightness = 0.94 - 0.37 * rim ** (9 if step else 16)
    if step:
        brightness += 0.24 * (rim > 0.93)
    return Image.fromarray(
        np.clip(core * brightness[:, :, None], 0, 255).astype("uint8")
    )


def control(p, q, w, d, h):
    style = q.get("style")
    if style == "din":
        # DRI1489A p8 and the maker rear render put the key above the five contacts.
        import io_housing
        mount = S.holder("MIDI mount", p)
        mount.rotation_euler.z = pi
        io_housing.din(mount, q, w)
    elif style in ("parameter", "fluted"):
        dial(p, q, w, h)
    elif q["type"] == "display":
        club.display(p, q, w, d, False)
    elif style == "transport_metal_cap":
        transport(p, q, w, h)
    elif style in ("selector", "usb_cover"):
        return xdj1000.control(p, q, w, d, h)
    elif style in ("step", "pad"):
        col = q["light"]
        a = S.mat(
            "Diffuser " + col,
            r=0.23 if style == "step" else 0.4,
            glow=0.91,
            image=lambda: diffuser(col, style == "step"),
        )
        r = 1.73 if style == "pad" else 0.7
        S.box(p, 0, 0, 0.01, w + 1.2, d + 1.2, 0.23, S.recess, r, 0.06, "Pad well")
        S.box(
            p,
            0,
            0,
            0.06,
            w,
            d,
            h - 0.06,
            a,
            r,
            0.61 if style == "pad" else 0.31,
            "Silicone pad",
            True,
        )
    elif style == "strip":
        S.box(p, 0, 0, 0.016, w, d, 0.28, S.gel(q["light"]), 0.27, 0.08, "Indicator")
    elif style == "resistive":
        S.box(
            p, 0, 0, 0.015, w + 6.22, d + 6.22, 0.52, S.black, 1.04, 0.2, "Strip frame"
        )
        S.box(p, 0, 0, 0.44, w, d, 0.14, S.rubber, 0.34, 0.066, "Sensor")
    elif q["type"] == "button":
        key(p, q, w, d, h)
    else:
        return False
    return True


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

    y, x = np.mgrid[-256:256, -256:256]
    field = (
        1
        + 0.41 * np.cos(4 * np.arctan2(y, x) + 1.5)
        + 0.04 * np.sin(1.9 * np.hypot(x, y))
    )
    f.surface = Image.fromarray(
        np.uint8(field[:, :, None] * np.array([150, 152, 155]))
    ).resize(f.mask.size)
    if q["id"] == "transport.stop":
        f.bar(0, 3.15, 3.15, q["light"])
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
