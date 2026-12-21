"""CDJ-2000NXS2. Dimensions in mm. DRI1290A pp 13, 16 and maker rear/top elevations."""

import __main__ as S
from math import pi, tau, sin, cos
from PIL import Image, ImageDraw
import cap_print
import mechanics as M


def shell(d, c, finish, face):
    base = 31.4 - d.H
    depth = d.D - 10.15
    S.box(
        c,
        0,
        5.075,
        base,
        319.5,
        depth - 0.42,
        -base - d.t,
        finish,
        2.81,
        0.54,
        "Unibody",
    )
    for x in (-125.4, 125.4):
        S.box(
            c,
            x,
            -d.D / 2 + 6.38,
            base,
            68.7,
            12.45,
            -base - d.t,
            finish,
            2.69,
            0.63,
            "Front wing",
        )
    S.box(
        c, 0, 5.075, 2 - d.H, 177.9, depth - 0.5, 30, S.poly, 2.58, 0.72, "Lower tray"
    )
    face(d, c, "Rear", 317.6, 52.4, 84.1, 160, 160, 0, pi)
    face(d, c, "Rear apron", 176.5, 28.9, 31.2, 160, 160, 0, pi)
    face(d, c, "Front", 178, 51, 83.4, 160, 160, depth, 0)
    # Six recessed screws flank the labelled output panel.
    from io_housing import F

    mount = S.holder("Output hardware", c, (0, d.D / 2, -d.H))
    mount.rotation_euler = (pi / 2, 0, pi)
    for x, z in (
        (54.6, 65),
        (159.9, 65),
        (265, 65),
        (54.6, 49),
        (131.1, 49),
        (228.9, 49),
    ):
        F.phillips(mount, x - 160, z, 0.05, 3.16)


def foot(d, c, x, y):
    p = S.holder("Isolation foot", c, (x - d.W / 2, d.D / 2 - y, -d.H))
    g = M._Part()
    g.turn(
        [
            (22.6, 0),
            (24.3, 0.1),
            (27.64, 2.94),
            (27.64, 26.4),
            (25.17, 29.2),
            (25.17, 31.4),
        ],
        S.rubber,
        100,
        seal=True,
    )
    g.turn(
        [
            (27.4, 3.6),
            (31.87, 3.6),
            (32.05, 3.85),
            (32.05, 25.46),
            (31.8, 25.79),
            (27.4, 25.79),
        ],
        S.steel,
        100,
        ring=True,
    )
    S.holder("Spun damper", p, mesh=g.mesh("Damper"))


def hood(d, rear, front, x1, x2):
    def art():
        s = 12
        img = Image.new(
            "RGB", (round((x2 - x1) * s), round((front - rear) * s)), "#131415"
        )
        dr = ImageDraw.Draw(img)

        def tag(x, y, t, w, h=2.84):
            S.ink.lettering(
                dr, ((x - x1) * s, (y - 17.68 - rear) * s), t, "#dddde0", h * s, w * s
            )

        for x, t in [(104, "SEARCH"), (180, "LINK INFO"), (213, "UTILITY")]:
            tag(x, 14, t, 27, 3.21)
        for x, y, t, w in [
            (52.5, 100, "TIME", 7.9),
            (52.5, 103, "MODE", 8.5),
            (72, 100, "AUTO", 8.6),
            (72, 103, "CUE", 7.6),
            (62.33, 125, "QUANTIZE", 19),
            (250.8, 29, "BACK", 11),
            (265.4, 27, "TAG TRACK", 14.8),
            (265.4, 30, "/ REMOVE", 14.8),
            (250.8, 101, "TRACK FILTER", 17.2),
            (250.8, 104, "EDIT", 8),
            (266.5, 101, "SHORT", 11),
            (266.5, 104, "CUT", 9),
        ]:
            tag(x, y, t, w)
        return img

    return S.mat("Canopy print", r=0.265, m=0.14, image=art), lambda q: (
        (q.x + d.W / 2 - x1) / (x2 - x1),
        (front - d.D / 2 + q.y) / (front - rear),
    )


def plate(draw, s):
    def xy(x, y):
        return (x * s, (y - 17.68) * s)

    def bounds(x, y, u, v):
        return (*xy(x, y), *xy(u, v))

    def line(x, y, u, v, col="#bdbec1", th=0.29):
        draw.line(bounds(x, y, u, v), col, max(1, round(s * th)))

    draw.rectangle(bounds(44.5, 0, 275.5, 407.6), "#121215")
    for x in (44.55, 275.45):
        line(x, 137.5, x, 407.6, "#08090b", 0.55)
    line(45, 138, 275, 138)
    for x in (8.75, 37.2):
        for y in (116.7, 142, 166.65, 191.45):
            line(x, y, x, y + 11.5)
    draw.rounded_rectangle(
        bounds(277.9, 165.5, 316.3, 183.9), radius=1.7 * s, fill="#0f0f13"
    )
    draw.rounded_rectangle(
        bounds(286.45, 266, 307.6, 391.5),
        radius=1.55 * s,
        fill="#151518",
        outline="#050509",
        width=round(0.48 * s),
    )
    for i in range(-25, 26):
        y = 329.36 + 2 * i
        line(
            288.63,
            y,
            305.39,
            y,
            "#aaaaad" if not i % 5 else "#efeef1",
            0.33 if not i % 5 else 0.15,
        )
        line(282.5, y, 283.01, y)
    for x, y, t in [
        (283, 279.36, "−"),
        (283, 329.36, "0"),
        (283, 379.36, "+"),
        (80, 356.2, "−"),
        (240, 356.2, "+"),
    ]:
        S.ink.lettering(draw, xy(x, y), t, "#dedee2", 3.6 * s, 4 * s)
    for x, y, r in [(297, 120.21, 8.6), (297, 148.09, 8.6), (251.46, 183.79, 9.3)]:
        for j in range(-5, 6):
            a = j * pi / 6
            line(
                x + r * sin(a),
                y - r * cos(a),
                x + (r - 1) * sin(a),
                y - (r - 1) * cos(a),
            )
    for a, b in ((39, 58), (122, 141)):
        draw.arc(bounds(45, 155.36, 275, 385.36), a, b, "#d5d6d9", round(0.3 * s))


def rear(draw, xy, s):
    white = "#dedfe1"
    for x, y, w, t in (
        (75.6, 59, 33, "AUDIO OUT"),
        (102.9, 59, 20, "DIGITAL OUT"),
        (149.5, 58.7, 24.6, "LINK"),
        (263, 52, 15, "USB"),
    ):
        draw.rounded_rectangle(
            (*xy(x - w / 2, y + 2.16), *xy(x + w / 2, y - 2.16)),
            radius=0.58 * s,
            fill=white,
        )
        S.ink.lettering(draw, xy(x, y), t, "#121315", 3.41 * s, (w - 1) * s)
    for x, y, w, t in (
        (22.9, 65, 18, "POWER"),
        (68.5, 38.7, 4, "R"),
        (82.75, 38.7, 4, "L"),
        (136, 17, 16, "AC IN"),
    ):
        S.ink.lettering(draw, xy(x, y), t, white, 3.4 * s, w * s)


def front(p, q, w, d):
    if q["style"] == "disc_light":
        S.box(p, 0, 0, -0.02, w, d, 0.24, S.gel("#96d7eb"), 0.28, 0.069, "Disc light")
    else:
        S.io_housing.open_well(p, w - 0.14, d - 0.14, 0.62, 6)
        S.io_housing.chisel(
            p,
            "Disc loading lip",
            w + 0.88,
            d + 0.79,
            w - 0.4,
            d - 0.42,
            0.68,
            0.34,
            -5.7,
            S.black,
        )
        if w > 50:
            for sign in (-1, 1):
                S.box(
                    p,
                    0,
                    sign * 1.22,
                    -4.7,
                    w - 0.39,
                    1.95,
                    2.96,
                    S.rubber,
                    0.29,
                    0.28,
                    "Dust brush",
                )
    return True


def control(p, q, w, d, h):
    k = q["id"]
    style = q["style"]
    if style == "wing":
        wing(p, q, w, d, h)
        return True
    if k == "wing.rotary_selector":
        import cdjx

        cdjx.control(p, q, w, d, h)
    elif style == "speed":
        g = M._Part()
        r = w / 2
        g.turn(
            [
                (r, 0.04),
                (r, 0.49),
                (r - 0.43, 1),
                (r - 0.48, h - 0.62),
                (r - 0.81, h - 0.03),
            ],
            S.black,
            96,
            seal=True,
            warp=lambda i, j: 0.175 * cos(tau * i / 4) if j in (2, 3) else 0,
        )
        S.holder("Speed dial", p, mesh=g.mesh("Fluted speed dial"))
        S.box(p, 0, 3.1, h - 0.13, 1.06, 5, 0.15, S.ice, 0.27, 0.06, "Pointer")
    elif k == "media.sd_slot":
        S.box(p, 0, 0, 0.01, w, d, 0.27, S.recess, 0.79, 0.076, "Card well")
        S.box(
            p, 0, 0.85, 0.22, w - 0.65, d - 2.35, 0.69, S.black, 1.33, 0.25, "Card door"
        )
        S.box(
            p,
            0,
            -8.29,
            0.23,
            w * 0.69,
            1.21,
            0.14,
            S.gel("#deedff"),
            0.14,
            0.055,
            "Card light",
        )
    elif style in (
        "soft_key",
        "cue_frame",
        "text",
        "wing",
        "sync",
        "eject",
        "dark",
        "dark_dome",
        "strip",
    ):
        rnd = "dia" in q
        color = q.get("light")
        if rnd:
            S.cyl(
                p,
                0,
                0,
                0.01,
                q.get("bezel_dia", w + 1.8) / 2,
                0.28,
                S.recess,
                0.08,
                72,
                "Seat",
            )
        elif style != "strip":
            S.box(
                p, 0, 0, 0.01, w + 0.72, d + 0.72, 0.24, S.recess, 0.99, 0.095, "Seat"
            )
        if style == "strip" and k not in (
            "transport.reverse",
            "right.vinyl_indicator",
            "right.cdj_indicator",
        ):
            S.box(
                p,
                0,
                0,
                0.01,
                w,
                d,
                h - 0.01,
                S.gel(color),
                0.25,
                0.075,
                "Flush indicator",
            )
            return True
        f = cap_print.Face(
            w,
            d,
            color
            if style == "strip"
            else "#28282a"
            if style == "cue_frame"
            else "#18191c",
        )
        if style in ("cue_frame", "soft_key"):
            m = (2.04 if style == "cue_frame" else 0.59) * f.scale
            for im in (f.surface, f.mask):
                ImageDraw.Draw(im).rounded_rectangle(
                    (m, m, im.width - m, im.height - m),
                    radius=0.48 * f.scale,
                    outline=color,
                    width=round(0.51 * f.scale),
                )
        label = q.get("cap_text")
        if style == "strip":
            label = "REV" if k == "transport.reverse" else q["name"]
        if style == "sync":
            color = "#ffa346" if k == "right.master" else "#e5e6e8"
            ImageDraw.Draw(f.surface).rounded_rectangle(
                (*f.point(-5.36, -2.21), *f.point(5.36, 2.21)),
                radius=f.scale,
                fill=color,
            )
        if label:
            f.lettering(
                label,
                "#08080b" if style in ("sync", "strip") else color or "#eeeef0",
                2.55 if style == "strip" else 2.26,
                w - 2.39,
            )
        if style == "eject":
            for im in (f.surface, f.mask):
                dr = ImageDraw.Draw(im)
                dr.polygon(
                    [f.point(0, -2), f.point(-1.9, 0.34), f.point(1.9, 0.34)], "#d0f45a"
                )
                dr.rectangle((*f.point(-1.9, 0.79), *f.point(1.9, 1.48)), "#d0f45a")
        cap_print.button(
            p,
            "Switch" if style != "strip" else "Mode",
            w,
            None if rnd else d,
            0.01,
            h,
            f.material(k, 0.54 if style in ("cue_frame", "eject", "soft_key") else 0),
            0.82,
            min(0.33, h / 4),
        )
    else:
        return False
    return True


def jog_display(p, q, hub, dis, h, pixels):
    # The physical LED ring sits in a larger circular cavity. The upper
    # aperture leaves room for parallax through the clear stationary lens.
    z = q["display_window"]["pixel_z_mm"]["v"]
    rim = hub - 0.06
    S.tube(p, 0, 0, 0.12, rim - 1.04, rim, h - 0.51, S.poly, 144, "Window support")
    S.tube(p, 0, 0, z - 0.34, dis - 0.19, rim - 0.99, 0.3, S.recess, 160, "LED carrier")
    S.tube(p, 0, 0, h - 0.48, rim - 1.08, rim, 0.24, S.black, 144, "Lens seal")
    pixels(p, q, 2 * dis, 2 * dis, (0, 0, z), "jog")
    lens = S.mat("Jog window glass", "f9fbfd", 0.065, 0)
    bs = lens.node_tree.nodes["Principled BSDF"]
    bs.inputs["Transmission Weight"].default_value = 1
    bs.inputs["IOR"].default_value = 1.48
    bs.inputs["Specular IOR Level"].default_value = 0.16
    S.cyl(p, 0, 0, h - 0.58, rim - 1.03, 0.31, lens, 0.078, 144, "Lens." + q["id"])


def wing(p, q, w, d, h):
    """A fixed gap follows the selector cup at the inside edge of all four caps."""
    from math import sqrt

    dial = next(c for c in S.dev.deck if c["id"] == "wing.rotary_selector")
    left = q["x"] - dial["x"]
    delta = dial["y"] - q["y"]
    distance = abs(delta) / cos(p.rotation_euler.x)

    def mould(name, hw, hd, clearance, base, top, material):
        g = M._Part()
        previous = None
        bevel = min(0.245, (top - base) * 0.28)
        for inset, z in [
            (bevel, base),
            (0, base + bevel),
            (0, top - bevel),
            (bevel * 0.32, top - bevel * 0.24),
            (bevel, top),
        ]:
            row = []
            for i in range(29):
                x = (hw - inset) * (i / 14 - 1)
                arc = sqrt(max(0, (clearance + inset) ** 2 - (x + left) ** 2))
                inner = max(-hd + inset, arc - distance)
                row.append((x, inner, z))
            row.extend([(hw - inset, hd - inset, z), (-hw + inset, hd - inset, z)])
            if delta < 0:
                row = [(x, -y, z) for x, y, z in reversed(row)]
            boundary = g.loop(row)
            if previous:
                g.wall(previous, boundary, material, False)
            else:
                g.face(boundary[::-1], material)
            previous = boundary
        g.face(previous, material)
        S.holder(name, p, mesh=g.mesh(name))

    mould("Key reveal", w / 2 + 0.24, d / 2 + 0.2, 16.88, 0.005, 0.175, S.recess)
    mould(
        "Switch",
        w / 2,
        d / 2,
        17.23,
        0.045,
        h,
        S.mat("Browse cluster", "26282b", 0.44, 0.1),
    )
