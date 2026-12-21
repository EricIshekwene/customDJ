"""Chassis-integrated connector recesses. Local coordinates are millimetres."""

from math import pi, tau, cos, sin
import __main__ as S


def under_parts(dev):
    """Keep underside hardware separate from the transferable catalog parts.

    The recess and horizontal positions are manual measurements. Vertical
    positions, missing dimensions and mounting depths are estimates from the
    close-up of the rear recess. The rocker is above the IEC module.
    """
    underside = dev.body["underside"]
    y = underside["recess"]["rect"][3]
    dims = {
        "under.ac_in": (12.3, 31, 21.3),
        "under.power": (30.6, 30, 12),
        "under.motor_torque": (12.4, 11, 4.2),
        "under.usb_b": (12.4, 12.04, 11.1),
        "under.rca_r": (12.4, 10.5, 10.5),
        "under.rca_l": (12.4, 10.5, 10.5),
    }
    for q in underside["io"]:
        z, w, d = dims[q["id"]]
        yield dict(q, face="underside", y=y, z=z + dev.foot - dev.H, w=w, d=d)


def service_print(dev):
    from PIL import Image, ImageDraw

    s = 12
    image = Image.new("RGB", (210 * s, 21 * s), "#1a1b1e")
    dr = ImageDraw.Draw(image)
    white = "#f0f0f0"

    def label(x, y, line, size=3.45, width=32):
        S.ink.lettering(dr, (x * s, y * s), line, white, size * s, width * s)

    by_id = {q["id"]: dev.W / 2 + 105 - q["x"] for q in under_parts(dev)}
    x = by_id["under.ac_in"]
    label(x, 4, "AC IN")
    label(x, 9, "100–240 V~ 50/60 Hz 60 W", 2.72, 49)
    x = by_id["under.motor_torque"]
    for off, txt in ((-6, "HIGH"), (6, "LOW")):
        dr.line(((x + off) * s, 1 * s, (x + off) * s, 4 * s), white, 5)
        label(x + off, 5.6, txt, 3.0, 10.8)
    label(x, 10.6, "MOTOR", 3.2)
    label(x, 14, "TORQUE", 3.2)
    x = by_id["under.usb_b"]
    label(x, 9, "USB")
    u = x * s
    dr.line((u - 51, 42, u + 40, 42), white, 5)
    dr.ellipse((u - 55, 33, u - 37, 51), white)
    dr.line((u - 26, 42, u - 10, 25, u + 7, 25), white, 5)
    dr.ellipse((u, 19, u + 12, 31), white)
    dr.line((u - 6, 42, u + 12, 59, u + 21, 59), white, 5)
    dr.rectangle((u + 17, 52, u + 30, 65), white)
    dr.polygon([(u + 36, 32), (u + 36, 52), (u + 53, 42)], white)
    r, l = by_id["under.rca_r"], by_id["under.rca_l"]
    label(r, 4, "RIGHT", 3.3, 12)
    label(l, 4, "LEFT", 3.3, 12)
    label((r + l) / 2, 9, "AUDIO OUT")
    return image


def twelve(dev, c):
    import bpy
    import io_housing as I
    import flx_housing as F

    recess = dev.body["underside"]["recess"]
    x0, y0, x1, y1 = recess["rect"]
    z0 = dev.foot - dev.H
    die = S.box(
        c,
        (x0 + x1 - dev.W) / 2,
        (dev.D - y0 - y1) / 2,
        z0 - 1,
        x1 - x0,
        y1 - y0,
        S.v(recess["depth_mm"]) + 1,
        S.recess,
        2,
        0.26,
        "Pocket die",
    )
    die.data = die.data.copy()
    F.subtract(bpy.data.objects["Unibody"], die)
    # S.box tapers by .06 mm at its base so the connector wall can
    # seat the receptacles flush without leaving a gap.
    bay = S.holder("Recessed service bay", c, (dev.W / 2, dev.D / 2 - y1, z0))
    bay.rotation_euler = (pi / 2, 0, pi)
    for q in under_parts(dev):
        p = S.holder(q["id"], bay, (dev.W - q["x"], q["z"] - z0, 0))
        p["surface"] = "underside"
        p["role"] = q["type"]
        p["section"] = "under"
        p["name"] = q["name"]
        if q["id"] == "under.ac_in":
            I.iec(p, q)
        elif q["id"] == "under.power":
            S.box(p, 0, 0, -0.15, 30, 12, 1.56, S.black, 1.33, 0.36, "Power frame")
            S.box(p, 0, 0, 1.31, 25.5, 10.87, 0.46, S.recess, 0.8, 0.2, "Rocker pivot")
            cap = S.holder("Power toggle", p, (0, 0, 2.32))
            cap.rotation_euler.y = 0.093
            S.box(cap, 0, 0, -2.35, 23.78, 9.44, 3.4, S.poly, 1.12, 0.48, "Rocker")
            S.tube(cap, 6, 0, 1.045, 1.74, 2.22, 0.061, S.ice, 40, "Standby")
            S.box(cap, -6, 0, 1.045, 0.56, 4.35, 0.061, S.ice, 0.17, 0.022, "On")
        elif q["id"] == "under.motor_torque":
            S.box(p, 0, 0, -0.16, 11, 4.2, 0.48, S.recess, 0.53, 0.12, "Torque gate")
            S.box(p, 2.9, 0, 0.25, 2.89, 3.24, 3.3, S.ice, 0.29, 0.2, "Torque selector")
        elif q["id"] == "under.usb_b":
            I.data(p, q, q["w"], q["d"])
        else:
            I.phono(p, q, q["w"])
    F.phillips(bay, dev.W - (127.6 + 113.6) / 2, 12.4, 0.1, 1.74)
    legend = S.mat("Silkscreen • Service recess", r=0.59, m=0.13, image=lambda: service_print(dev))
    plate = S.box(
        c,
        0,
        dev.D / 2 - y1 - 10.6,
        z0 + 0.12,
        210,
        21,
        0.21,
        legend,
        0.36,
        0.06,
        "Underside legends",
        True,
    )
    plate.rotation_euler.y = pi
    for x in (-104.2, -49.6, 49.6, 104.2):
        for y in (y0 - 4, y1 + 20):
            seat = S.holder("Tray retainer", c, (x, dev.D / 2 - y, z0 - 0.06))
            seat.rotation_euler.y = pi
            F.phillips(seat, 0, 0, 0.06, 2.28)
    for xy in dev.body["feet"]["centres_mm"]:
        x, y = xy["x"] - dev.W / 2, dev.D / 2 - xy["y"]
        S.tube(c, x, y, -dev.H + 8.65, 29.55, 30.05, 0.89, S.nickel, 88, "Bright trim")
        for j in range(96):
            a = tau * j / 96
            o = S.box(
                c,
                x + 29.79 * cos(a),
                y + 29.79 * sin(a),
                -dev.H + 1.03,
                0.59,
                0.91,
                7.1,
                S.black,
                0.2,
                0.08,
                "Knurl",
            )
            o.rotation_euler.z = a


STEPPED = {
    "cdj-3000x",
    "cdj-3000",
    "xdj-az",
    "xdj-xz",
    "xdj-rx3",
    "prime-2",
    "denon-dj-prime-4",
    "prime-4-plus",
    "sc-live-2",
    "sc-live-4",
}


def foot(d, c, x, y):
    # Diameters and layer heights from the separate elevation records.
    import mechanics as M

    layers = d.body["feet"].get("stack_mm")
    if not layers:
        return False
    g = M._Part()
    alloy = S.mat("Turned black alloy", "242426", .32, .72) if d.id == "cdj-3000x" else S.mat("Satin alloy", "999b9f", .28, .78)
    for row, stock in zip(layers, [S.rubber, alloy, S.poly]):
        a, b = row["z0"], row["z1"]
        r = row.get("dia", row.get("dia0")) / 2
        t = row.get("dia", row.get("dia1")) / 2
        g.turn(
            [
                (r - 0.47, a),
                (r - 0.13, a + 0.12),
                (r, a + 0.48),
                (t, b - 0.48),
                (t - 0.13, b - 0.12),
                (t - 0.47, b),
            ],
            stock,
            96,
            seal=True,
        )
    p = S.holder("Isolation foot", c, (x - d.W / 2, d.D / 2 - y, -d.H), g.mesh("Isolation foot"))
    for radius in (6, 10, 14):
        S.tube(p, 0, 0, -0.031, radius, radius + 0.3, 0.07, S.poly, 64, "Grip ring")
    return True


def lower_pan(d, c):
    """Draw the base from the measured box, avoiding the corner feet."""
    import flx_housing as F

    box = d.m.get("lower_box_mm") or d.m["base_mm"]
    b = box.get("main", box)
    x0 = b.get("x0", b.get("inset_sides"))
    x1 = b.get("x1", d.W - x0)
    y0 = S.v(b.get("y0"), S.v(d.m.get("rear_bay_mm", {}).get("depth"), 0))
    y1 = S.v(b.get("y1"), d.D - b.get("inset_front", 0))
    z0, z1 = box["z0"], box["z1"]
    r = box.get("corner_chamfer_mm", 2.4)
    tray = S.box(
        c,
        (x0 + x1 - d.W) / 2,
        (d.D - y0 - y1) / 2,
        z0 - d.H,
        x1 - x0,
        y1 - y0,
        z1 - z0,
        S.black,
        r,
        0.52,
        "Lower tray",
    )
    lean = b.get("front_lean_mm")
    if lean:
        for v in tray.data.vertices:
            if v.co.y < 0:
                v.co.y += lean * (1 - v.co.z / (z1 - z0))
    feet = d.body["feet"]
    radius = S.v(feet["diameter_mm"]) / 2
    for xy in feet.get("centres_mm", []):
        x, y = xy["x"], xy["y"]
        if (
            min(abs(x - x0), abs(x - x1)) < radius + 0.4
            and min(abs(y - y0), abs(y - y1)) < radius + 0.4
        ):
            die = S.cyl(
                c,
                x - d.W / 2,
                d.D / 2 - y,
                -d.H - 1,
                radius + 0.42,
                d.foot + 2,
                S.recess,
                0.13,
                72,
                "Foot socket",
            )
            die.data = die.data.copy()
            F.subtract(tray, die)
    pads = feet.get("centre_pads")
    if pads:
        for xy in pads["centres_mm"]:
            S.cyl(
                c,
                xy["x"] - d.W / 2,
                d.D / 2 - xy["y"],
                -d.H,
                pads["diameter_mm"] / 2,
                pads["height_mm"],
                S.rubber,
                0.34,
                64,
                "Centre pad",
            )
    if "wings" in box:
        wing = box["wings"]
        for side in (-1, 1):
            center = (wing["x_out"] + x0) / 2
            rim = S.box(
                c,
                side * (d.W / 2 - center),
                (d.D - wing["y0"] - wing["y1"]) / 2,
                z0 - d.H,
                x0 - wing["x_out"] + 0.1,
                wing["y1"] - wing["y0"],
                z1 - z0,
                S.black,
                2.38,
                0.37,
                "Base wing",
            )
            vents = wing["vents"]
            for i in range(10):
                pos = vents["y0"] + vents["pitch_mm"] * i
                slat = S.box(
                    c,
                    side * (d.W / 2 - wing["x_out"] - 0.09),
                    d.D / 2 - pos,
                    (vents["z0"] + vents["z1"]) / 2 - d.H,
                    0.29,
                    3.7,
                    20,
                    S.recess,
                    0.12,
                    0.045,
                    "Diagonal vent",
                )
                slat.rotation_euler.x = pi / 4
                slat.location.y += 7
                slat.location.z -= 7
        cover = S.box(
            c,
            566 - d.W / 2,
            d.D / 2 - 258.5,
            z0 - d.H - 0.43,
            122,
            91,
            0.72,
            S.poly,
            1.46,
            0.32,
            "Drive hatch",
        )
        for x in (511, 621):
            for y in (219, 298):
                s = S.holder("Hatch retainer", c, (x - d.W / 2, d.D / 2 - y, z0 - d.H - 0.35))
                s.rotation_euler.y = pi
                F.phillips(s, 0, 0, 0.12, 2.4)
        for y in (90, 307):
            S.tube(c, 0, d.D / 2 - y, z0 - d.H - 0.31, 20.9, 22, 0.48, S.poly, 64, "Tray emboss")
    return x0, x1, z0


def rear_panel(d, c):
    """Cut through the upper body and seat a printed plate on the bay.

    Coordinates here are X in the rear view and height from the desk.
    """
    import flx_housing as F
    import housings
    import io_housing as I
    import bpy

    x0, x1, z0 = lower_pan(d, c)
    W = d.W
    top = d.H - d.t - 0.18
    u0, u1 = d.radius + 0.42, W - d.radius - 0.42
    # A separate upper plate carries legends outside recessed connector bays.
    bay = d.m.get("rear_bay_mm")
    xy = None
    if d.id == "cdj-3000x":
        depth = S.v(d.m["rear_plate_mm"]["recess"])
        xy = [(42.65,top),(42.65,61.65),(17.1,61.65),(17.1,40),(21.55,31.85),
              (W-x1,31.85),(W-x1,z0),(W-x0,z0),(W-x0,31.85),(323.05,31.85),
              (327.5,40),(327.5,61.65),(301.95,61.65),(301.95,top)]
    elif d.id == "cdj-3000":
        depth = S.v(d.m["rear_plate_mm"]["recess"])
        xy = [
            (49.3, 78.3),
            (49.3, 62),
            (17, 62),
            (17, 40),
            (21, 31.6),
            (W - x1, 31.6),
            (W - x1, z0),
            (W - x0, z0),
            (W - x0, 31.6),
            (308, 31.6),
            (312, 40),
            (312, 62),
            (279.6, 62),
            (279.6, 78.3),
        ]
    elif bay:
        depth = S.v(bay["depth"])
        l, r = W - bay["x1"], W - bay["x0"]
        b, t = bay["z0"], bay["z1"]
        xy = [(l, t), (l, b), (r, b), (r, t)]
    elif d.id == "prime-2":
        panel = d.data["rear_panel"]["io_panel"]
        depth = S.v(panel["recess_mm"])
        b, t = panel["z"]
        l, r = panel["trapezoid_x_rear_view"]["top"]
        a, h = panel["trapezoid_x_rear_view"]["bottom"]
        xy = [(l, t), (a, b), (h, b), (r, t)]
    else:
        depth = 0
    finish = S.mat(
        "Silkscreen • Connector plate",
        r=0.57,
        m=0.13,
        image=lambda: I.wall(d, "rear", W, top - z0, top, W / 2),
    )
    back = S.holder("Panel hardware", c, (W / 2, d.D / 2 - depth, -d.H))
    back.rotation_euler = (pi / 2, 0, pi)

    def plate(pts, name, inside, outside):
        o = housings.prism(
            c,
            name,
            [(W / 2 - x, d.D / 2 - inside, z - d.H) for x, z in pts],
            (0, inside - outside, 0),
            finish,
            lambda p: (0.5 - p.x / W, (p.z + d.H - z0) / (top - z0)),
        )
        return o

    shoulder = d.foot + 0.25
    if depth:
        shell = plate([(u0, top), (u0, shoulder), (u1, shoulder), (u1, top)], "Rear", 0.33, 0.017)
        for target in (shell, bpy.data.objects["Unibody"]):
            die = plate(xy, "Bay die", depth + 0.55, -1)
            F.subtract(target, die)
        plate(xy, "Rear apron", depth + 0.76, depth - 0.13)
    else:
        l, r = W - x1, W - x0
        xy = [
            (u0, top),
            (u0, shoulder),
            (l, shoulder),
            (l, z0),
            (r, z0),
            (r, shoulder),
            (u1, shoulder),
            (u1, top),
        ]
        plate(xy, "Rear", 0.76, -0.078)
    if d.id == "cdj-3000":
        cdj(d, back)
    else:
        for row in d.data["rear_panel"].get("prints", []):
            if row.get("kind") != "screws":
                continue
            pts = row.get("points_x_rear_view_z", row.get("x_rear_view_list", []))
            if not pts and "z" in row:
                pts = [
                    (u, row["z"]) for u in row.get("x_rear_view", [W - x for x in row.get("x", [])])
                ]
            for u, z in pts:
                F.phillips(back, u, z, 0.01, row.get("dia", 5.8) / 2 - 0.22)


def cdj(d, p):
    import flx_housing as F

    # Based on the maker rear elevation. The USB subplate has a thin
    # raised perimeter and five countersunk mounting screws.
    for x, z, r in [
        *((x, 73.1, 3.12) for x in (67.35, 132.1, 196.6, 261.8)),
        *((x, 48.0, 2.92) for x in (53.4, 124.25, 142.8)),
        *((x, z, 3.18) for x in (218.1, 248.5) for z in (65.5, 39.7)),
        (218.1, 48, 3.18),
        (76.6, 57, 2.75),
        (113, 57, 2.75),
    ]:
        F.phillips(p, x, z, 0.04, r)

    def frame(x, y, w, h):
        seat = S.holder("Pocket surround", p, (x, y, 0))
        F.frame(
            seat,
            "Raised reveal",
            [
                (w, h, 0.87, -0.06),
                (w, h, 0.87, 0.24),
                (w - 0.18, h - 0.18, 0.81, 0.39),
                (w - 0.75, h - 0.75, 0.59, 0.39),
                (w - 0.96, h - 0.96, 0.51, -0.06),
            ],
            S.poly,
        )

    frame(233.4, 53.55, 43.6, 38.1)
    frame(193.85, 23.75, 64.7, 20.3)
    # Hexagonal grille. The channel immediately behind the webs is black.
    S.box(p, 193.85, 23.75, 0.14, 63.66, 19.26, 0.15, S.recess, 0.3, 0.052, "Vent shadow")
    for row in range(-2, 3):
        for j in range(-2, 3):
            x = 193.85 + 13.68 * j + abs(row % 2) * 6.84
            y = 23.75 + row * 3.95
            if x > 225:
                continue
            for i in range(6):
                # Clip the half cells at the rectangular frame.
                a, b = tau * i / 6, tau * (i + 1) / 6
                x0, y0 = x + 4.56 * cos(a), y + 4.56 * sin(a)
                x1, y1 = x + 4.56 * cos(b), y + 4.56 * sin(b)
                if not (161.8 <= (x0 + x1) / 2 <= 225.9 and 13.8 <= (y0 + y1) / 2 <= 33.7):
                    continue
                if i >= 3 and row > -2 and j > -2:
                    continue
                x0, x1 = [min(225.78, max(161.91, v)) for v in (x0, x1)]
                y0, y1 = [min(33.52, max(13.98, v)) for v in (y0, y1)]
                length = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
                if length < 0.1:
                    continue
                S.box(
                    p,
                    (x0 + x1) / 2,
                    (y0 + y1) / 2,
                    0.22,
                    length + 0.37,
                    0.91,
                    0.68,
                    S.black,
                    0.19,
                    0.09,
                    "Vent web",
                ).rotation_euler.z = (
                    (i + 2) * tau / 6
                )


def legend_backdrop(dev, draw, xy, scale):
    """The rear panel has its own finish on each Prime model."""
    panel = dev.data["rear_panel"].get("io_panel")
    if not panel:
        return
    z, t = panel["z"]
    if dev.id == "prime-2":
        a, b = panel["trapezoid_x_rear_view"]["top"]
        c, d = panel["trapezoid_x_rear_view"]["bottom"]
    else:
        a, b = panel["x_rear_view"]
        c, d = a + 18, b - 18
    draw.polygon([xy(a, t), xy(b, t), xy(d, z), xy(c, z)], panel["color"])
    if dev.id == "prime-2":
        for i in range(17):
            x = 106 + 6.1 * i
            draw.rounded_rectangle((*xy(x - 1.2, 82.5), *xy(x + 1.2, 67.5)), scale, fill="#060608")


def live_legends(dev, rows, draw, xy, mark, scale, fg):
    w = "#ededf0"
    dark = "#131315"
    sections = next(p for p in rows if p.get("kind") == "label_strip")
    b, t = sections["z"]
    for item in sections["groups"]:
        l, r = item["x_rear_view"]
        if not item.get("plain"):
            draw.rectangle((*xy(l, t), *xy(r, b)), w)
            if l > 214:
                draw.line((xy(l - 0.62, t + 1.3), xy(l - 0.62, 36)), fg, max(1, round(scale * 0.28)))
        mark(
            (l + r) / 2,
            (b + t) / 2,
            item["text"],
            3 if t - b > 3 else 2.74,
            w if item.get("plain") else dark,
            r - l - 1,
        )
    vent = next(p for p in rows if p.get("kind") == "printed_pattern")
    a, b, c, d = vent["rect_xz_rear_view"]
    n = vent.get("rows", 4)
    for col in range(8):
        for row in range(n):
            x = a + (c - a) * (col + 0.5) / 8
            z = b + (d - b) * (row + 0.5) / n
            draw.rounded_rectangle(
                (*xy(x - 3.95, z + 0.6), *xy(x + 3.95, z - 0.6)), scale * 0.24, fill="#060608"
            )
    live4 = dev.id == "sc-live-4"
    for side, q in dev.ctrls:
        if side != "rear":
            continue
        x = q["x_rear_view"]
        z = q["z"]
        key = q["id"].split(".")[-1]
        if key.startswith("usb_a"):
            mark(x, 32.1 if live4 else 31, key[-1], 2.4)
        elif key == "usb_b":
            draw.line((xy(x - 3.45, 30.45), xy(x + 2.62, 30.45)), fg, max(1, round(scale * 0.39)))
            draw.ellipse((*xy(x - 3.6, 31.08), *xy(x - 2.34, 29.82)), fg)
            draw.line(
                (xy(x - 2.18, 30.45), xy(x - 0.85, 31.81), xy(x + 0.48, 31.81)),
                fg,
                max(1, round(scale * 0.38)),
            )
            draw.ellipse((*xy(x + 0.1, 32.3), *xy(x + 1, 31.41)), fg)
            draw.line(
                (xy(x - 0.62, 30.45), xy(x + 0.83, 29.1), xy(x + 1.7, 29.1)),
                fg,
                max(1, round(scale * 0.38)),
            )
            draw.rectangle((*xy(x + 1.27, 29.61), *xy(x + 2.22, 28.66)), fg)
            draw.polygon([xy(x + 2.38, 31.12), xy(x + 2.38, 29.78), xy(x + 3.57, 30.45)], fg)
        elif key.startswith(("main_xlr", "main_rca", "aux_in", "booth_")):
            off = 13.43 if "xlr" in key else 7.72
            if "aux" in key:
                off = -7.7
            mark(x + off, z + (7 if "xlr" in key else 0), key[-1].upper(), 2.5)
        elif key == "power":
            mark(x, z + 9, "POWER", 2.5)
        elif key == "sd":
            draw.rounded_rectangle(
                (*xy(x - 2.2, z + 9), *xy(x + 2.2, z + 4)),
                scale * 0.51,
                outline=w,
                width=max(1, round(scale * 0.35)),
            )
            mark(x, z + 6.5, "SD", 1.75)
        elif key == "mic2_aux_switch":
            mark(x, 13.45, "MIC 2   AUX", 2.18)
        elif key == "dc_in" and live4:
            mark(x, 10.7, "12.0V ⎓ 3.0A", 2.36)
    if live4:
        mark(237.1, 34.2, "1", 2.4)
        mark(258.1, 28.8, "2", 2.4)


def usb3(p):
    """Upper superspeed chamber above the legacy B tongue on the player."""
    import ports
    import io_housing as I

    blue = S.mat("Superspeed blue", "105799", 0.41)
    outer = [
        (5.29, 0),
        (5.29, 5.92),
        (5.14, 6.05),
        (-5.14, 6.05),
        (-5.29, 5.92),
        (-5.29, 0),
        (-5.29, -5.92),
        (-5.1, -6.05),
        (5.1, -6.05),
        (5.29, -5.92),
    ]
    inner = [
        (4.73, 0.13),
        (3.03, 1.66),
        (3.03, 5.66),
        (-3.03, 5.66),
        (-3.03, 1.66),
        (-4.73, 0.13),
        (-4.73, -5.28),
        (-4.42, -5.59),
        (4.42, -5.59),
        (4.73, -5.28),
    ]
    ports._mouth(p, "Dual chamber", outer, inner, -0.16, 0.64, -8.2, S.steel, S.poly)
    for y, w, h in [(-1.79, 5.77, 3.14), (2.29, 4.89, 3.27)]:
        S.box(p, 0, y, -8.18, w, h, 8.31, blue, 0.21, 0.11, "USB carrier")
        for x in (-1.36, 1.36):
            for off in (-1.43, 1.43):
                S.box(p, x, y + off, -5.03, 1.04, 0.6, 5.2, S.brass, 0.12, 0.06, "USB signal")
    I.open_well(p, 9.8, 11.59, 0.38, 8.69)


def power_button(p, q, w, h):
    import mechanics as M
    from PIL import Image, ImageDraw
    import legends

    def stamp():
        image = Image.new("RGB", (192, 192), "#b8bbbf")
        legends.wall_label(
            ImageDraw.Draw(image),
            (96, 96),
            "power icon",
            "#252628",
            133 if S.dev.id in ("prime-4-plus", "denon-dj-prime-4") else 102,
            134,
            S.ink.lettering,
        )
        return image

    outer = q.get("ring_outer_dia", w + 2.19) / 2
    S.tube(p, 0, 0, -0.12, w / 2 - 0.15, outer, 0.89, S.poly, 52, "Power rim")
    S.tube(p, 0, 0, 0.65, w / 2 - 0.12, w / 2 + 0.37, 0.33, S.steel, 52, "Power bezel")
    finish = S.mat("Power icon", r=0.39, m=0.58, image=stamp)
    # The press surface and rounded return are one lathe profile. The only
    # printed face is the top polygon. All side loops sample the bare alloy.
    r = w / 2
    g = M._Part()
    g.turn(
        [
            (r - 0.19, -0.12),
            (r, 0.12),
            (r, h - 0.34),
            (r - 0.08, h - 0.14),
            (r - 0.19, h - 0.03),
            (r - 0.34, h),
        ],
        finish,
        n=80,
        seal=True,
    )
    width = w - 0.68
    mesh = g.mesh("Power switch", (width, width))
    uv = mesh.uv_layers.active.data
    for loop in range(mesh.polygons[-1].loop_start):
        uv[loop].uv = (0.03, 0.03)
    S.holder("Power switch", p, mesh=mesh)["printSurface"] = "integral"
