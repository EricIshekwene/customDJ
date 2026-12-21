"""Machined key seats, dust-cover receivers and recessed connector panels."""

from math import pi
import __main__ as S
import bpy
import mechanics as M
import flx_housing as F


def cut_box(base, p, x, y, z, w, d, h, r=0.36):
    # A disposable copy keeps the corresponding shared tool template intact.
    tool = S.box(p, x, y, z, w, d, h, S.recess, r, 0.06, "Trim die")
    tool.data = tool.data.copy()
    F.subtract(base, tool)


def shell(d, c, finish):
    import housings as H

    if d.id in ("sc6000-prime", "sc6000m-prime", "sc5000-prime"):
        player(d, c, finish)
        return True
    if d.id != "technics-sl-1200gr2":
        return False
    # Vertical side faces and tapered lower return from manual p11.
    W, D, dz = d.W, d.D, d.H
    lower = d.m["lower_body"]
    upper = d.m["upper_wall"]
    g = M._Part()
    g.mould(
        [
            (W - 2 * a, D - 2 * a, b - dz)
            for a, b in [
                (lower["inset_bottom_mm"], lower["z0"]),
                (upper["inset_mm"], upper["z0"]),
                (upper["inset_mm"], upper["z1"]),
            ]
        ],
        finish,
        3.1,
        8,
    )
    S.holder("Unibody", c, mesh=g.mesh("Tapered enclosure"))
    S.box(
        c,
        0,
        0,
        upper["z1"] - dz,
        W - 0.31,
        D - 0.31,
        dz - d.t - upper["z1"],
        S.mat("Brushed crown", "b4b5b8", 0.38, 0.62),
        d.radius,
        0.32,
        "Plate return",
    )
    dome = d.m["under_dome"]
    g = M._Part()
    g.turn(
        [(dome["r_bottom"], dome["z_bottom"]), (dome["r_top"], dome["z_top"])], S.poly, 96, seal=True
    )
    S.holder("Platter dome", c, (dome["x"] - W / 2, D / 2 - dome["y"], -dz), g.mesh("Dust shield"))
    b = d.m["foot_boss"]
    for xy in d.body["feet"]["centres_mm"]:
        g = M._Part()
        g.turn(
            [(b["dia_bottom"] / 2, b["z_bottom"]), (b["dia_top"] / 2, b["z_top"])],
            S.poly,
            72,
            seal=True,
        )
        S.holder("Tapered isolator", c, (xy["x"] - W / 2, D / 2 - xy["y"], -dz), g.mesh("Boss"))
    H.face(d, c, "Rear", W - 9, upper["z1"] - upper["z0"], upper["z1"], W / 2, W / 2, 0.75, pi)
    return True


def on_rear(d, c, face, name, x0, x1, z0, z1, y):
    plate = S.mat(
        "Silkscreen • " + name,
        r=0.6,
        m=0.15,
        image=lambda: S.io_housing.wall(
            d, face, x1 - x0 - 0.14, z1 - z0 - 0.14, z1 - 0.07, (x0 + x1) / 2
        ),
    )
    sign = 1 if face == "rear" else -1
    o = S.box(
        c,
        sign * (d.W / 2 - (x0 + x1) / 2),
        d.D / 2 - y - sign * 0.33,
        (z0 + z1) / 2 - d.H,
        x1 - x0,
        z1 - z0,
        0.43,
        plate,
        0.49,
        0.07,
        name,
        True,
    )
    o.rotation_euler = (pi / 2, 0, pi if sign == 1 else 0)
    return o


def player(d, c, finish):
    # SC6000 chin and terminal wall sit inside the projection of the lid.
    import housings as H

    W, D, dz = d.W, d.D, d.H
    b = d.m["base_mm"]
    io = d.data["rear_panel"]["io_plate"]
    rear = io["y_from_rear_mm"]
    front = D - d.data["front_panel"]["controls"][0]["face_setback_mm"]
    # Trim the blank below the tilted lid and preserve the flat jog region.
    cut_box(bpy.data.objects["Plate"], c, 0, D / 2 - 55, -6, W + 6, 114, 9)
    S.box(
        c,
        0,
        -56.08,
        b["z1"] - dz,
        W - 0.5,
        D - 112.23,
        dz - d.t - b["z1"],
        finish,
        2.3,
        0.42,
        "Unibody",
    )
    back_z = io.get("wall_bottom_mm", b["z0"])
    xr = io["x_rear_view"]
    x0, x1 = W - xr[1], W - xr[0]
    S.box(
        c,
        (x0 + x1 - W) / 2,
        (D - rear - 196) / 2,
        back_z - dz,
        x1 - x0,
        196 - rear,
        65.2 - back_z,
        finish,
        1.44,
        0.31,
        "Rear block",
    )
    lu = d.m["lid_underside"]
    top = lu["z_at_y0"] + lu["slope"] * rear
    pts = [(rear, top), (115, dz - 0.32), (115, 59.81), (rear, 59.81)]
    H.prism(
        c,
        "Raised rear shoulder",
        [(x0 - W / 2, D / 2 - y, z - dz) for y, z in pts],
        (x1 - x0, 0, 0),
        finish,
    )
    on_rear(d, c, "rear", "Rear", xr[0], xr[1], back_z, top, rear)
    if d.id == "sc5000-prime":
        import sc5
        sc5.tray(d,c,front,finish)
    else:
        S.box(
            c,
            0,
            (D - 156 - front) / 2,
            b["z0"] - dz,
            b["x1"] - b["x0"],
            front - 156,
            b["z1"] - b["z0"],
            finish,
            2.6,
            0.45,
            "Lower tray",
        )
    ch = b["chin"]
    on_rear(d, c, "front", "Front", ch["top_x0"], ch["top_x1"], b["z0"], b["z1"], front)
    S.box(
        c,
        0,
        D / 2 - front - 0.14,
        54.8 - dz,
        125.2,
        0.62,
        2,
        S.mat("Warm edge lamp", "ffd9a8", 0.43, 0.13, 0.67),
        0.23,
        0.11,
        "Media lamp",
    )
    for p in d.body["feet"]["centres_mm"]:
        base = d.body["feet"]["upper_front" if p["y"] > 250 else "upper_rear"]
        S.cyl(
            c,
            p["x"] - W / 2,
            D / 2 - p["y"],
            d.foot - dz,
            base["dia"] / 2,
            base["z1"] - d.foot,
            S.poly,
            0.89,
            64,
            "Support pillar",
        )


def trim(d, c):
    if d.id == "technics-sl-1200gr2":
        plate = bpy.data.objects["Plate return"]
        body = bpy.data.objects["Unibody"]
        rear = bpy.data.objects["Rear"]
        b = d.data["rear_panel"]["terminal_bracket"]
        S.box(
            c,
            (b["x0"] + b["x1"] - d.W) / 2,
            d.D / 2 - 13.5,
            b["z0"] - d.H,
            b["x1"] - b["x0"],
            21,
            b["z1"] - b["z0"],
            S.poly,
            1.18,
            0.38,
            "Phono bracket",
        )
        ac = d.data["rear_panel"]["ac_recess"]
        depth = S.v(ac["depth_mm"])
        # Bore out an open-bottom cable recess. The inlet pointer is
        # 5.4 mm from the right edge in rear view, so relieve that corner.
        for target in (body, rear):
            cut_box(
                target,
                c,
                (ac["x0"] + ac["x1"] - d.W) / 2,
                d.D / 2 - depth / 2 + 1,
                ac["z0"] - d.H,
                ac["x1"] - ac["x0"],
                depth + 2,
                ac["z1"] - ac["z0"],
                1.21,
            )
        for face, q in d.ctrls:
            if q["type"] == "hinge_block":
                for target in (plate, body, rear):
                    cut_box(
                        target,
                        c,
                        q["x"] - d.W / 2,
                        d.D / 2 - 2,
                        q["z0"] - d.H - 0.18,
                        q["w"] + 0.46,
                        7,
                        q["z1"] - q["z0"] + 0.36,
                        0.61,
                    )
        return
    if d.id in ("plx-1000", "sl-1200mk7", "audio-technica-at-lp140xp"):
        q = next(q for q in d.deck if q["type"] == "headshell_stand")
        p = bpy.data.objects[q["id"]]
        for target in (bpy.data.objects["Plate"], bpy.data.objects["Unibody"]):
            die = S.cyl(p, 0, 0, -9, q["dia"] / 2 + 0.03, 10, S.recess, 0.1, 64, "Seat bore")
            die.data = die.data.copy()
            F.subtract(target, die)
            if q.get("slot"):
                cut_box(
                    target,
                    p,
                    0,
                    0,
                    -9,
                    q["slot"]["w"] + 0.06,
                    q["slot"]["y1"] - q["slot"]["y0"] + 0.1,
                    10,
                    0.24,
                )
    if d.id not in ("plx-1000", "plx-crss12"):
        return
    rp = d.data["rear_panel"]
    b = rp.get("recess") or rp["well"]
    depth = S.v(b["depth_mm"])
    x = (b["x0"] + b["x1"] - d.W) / 2
    targets = [bpy.data.objects["Rear"], bpy.data.objects["Unibody"]]
    if d.id == "plx-crss12":
        pl = d.m["body_layers"]["plinth"]
        tray = S.box(
            c,
            (pl["x0"] + pl["x1"] - d.W) / 2,
            0,
            pl["z0"] - d.H,
            pl["x1"] - pl["x0"],
            d.D - 2 * pl["inset_y"],
            d.foot - pl["z0"] + 0.5,
            S.poly,
            1.8,
            0.47,
            "Lower tray",
        )
        targets.append(tray)
    bottom = b["z0"] - (0.25 if d.id == "plx-1000" else 0)
    for target in targets:
        cut_box(
            target,
            c,
            x,
            d.D / 2 - depth / 2 + 1,
            bottom - d.H,
            b["x1"] - b["x0"],
            depth + 2,
            b["z1"] - bottom,
            0.56,
        )
    on_rear(
        d,
        c,
        "rear",
        "Rear apron",
        d.W - b["x1"] + 0.09,
        d.W - b["x0"] - 0.09,
        bottom + 0.13,
        b["z1"] - 0.13,
        depth,
    )
    panel = S.holder("Recess fasteners", c, (d.W / 2, d.D / 2 - depth, -d.H))
    panel.rotation_euler = (pi / 2, 0, pi)
    if d.id == "plx-1000":
        points = [
            (130.9, 49.5),
            (182.3, 60.9),
            (153, 60.9),
            (195.8, 49.5),
            (281.4, 49.5),
            (321.0, 49.5),
        ]
    else:
        points = [(82.7, 39.9), (124.4, 35.8), (164.9, 27.7), (189.8, 27.7)]
    for x, z in points:
        F.phillips(panel, x, z, 0.13, 2.5 if x != 124.4 else 1.78)


def part(d, p, q, w, h):
    if q["type"] == "headshell_stand":
        # PLX-1000 p9 specifies a two-sided keyway. The LP140XP drawing
        # shows an open C. The MK7 notch width remains an estimate.
        slot = q.get("slot")
        length = slot["y1"] - slot["y0"] if slot else w / 2 + 0.69
        width = slot["w"] if slot else 3.0 if d.id == "audio-technica-at-lp140xp" else 1.4
        S.cyl(p, 0, 0, -9.16, w / 2, 0.44, S.recess, 0.08, 64, "Key seat floor")
        if slot:
            S.box(p, 0, 0, -9.03, width, length, 0.23, S.recess, 0.21, 0.06, "Key channel floor")
        socket = S.tube(
            p, 0, 0, -8.97, q["hole_dia"] / 2, w / 2, 8.97 + h, S.black, 64, "Spare shell sleeve"
        )
        cut_box(socket, p, 0, 0 if slot else -w / 4, -9.3, width, length, 11, 0.19)
        S.tube(
            p,
            0,
            0,
            -8.98,
            q["hole_dia"] / 2 - 0.18,
            q["hole_dia"] / 2,
            0.47,
            S.nickel,
            64,
            "Sleeve stop",
        )
        return True
    if d.id == "plx-crss12" and q["id"] == "rear.power":
        S.box(p, 0, 0, -0.03, 21.1, 17.6, 0.97, S.poly, 1.2, 0.18, "Switch well")
        S.box(p, 0, 0, 0.76, 17.8, 13.8, 1.72, S.black, 1.02, 0.42, "Power key")
        return True
    if d.id != "technics-sl-1200gr2":
        return False
    if q["type"] == "hinge_block":
        r = q["recess"]
        S.box(
            p,
            0,
            (r["z0"] + r["z1"]) / 2 - q["z"],
            -1.12,
            r["w"],
            r["z1"] - r["z0"],
            0.73,
            S.rubber,
            0.89,
            0.18,
            "Hinge gasket",
        )
        block = S.box(
            p,
            0,
            0.05,
            -5.52,
            w,
            q["hgt"],
            5.52 + S.v(q["protrude"]),
            S.black,
            1.5,
            0.48,
            "Hinge block",
        )
        cut_box(block, p, 0, 1.9, -0.02, q["slot_w"], q["hgt"] - 1, 2, 0.38)
        S.box(
            p,
            0,
            1.75,
            -0.09,
            q["slot_w"] - 0.87,
            q["hgt"] - 1.5,
            0.21,
            S.poly,
            0.29,
            0.07,
            "Cover tongue",
        )
        for dx in q["screws_dx"]:
            S.cyl(p, dx, 0, 0.52, 4.12, 0.16, S.recess, 0.06, 52, "Hinge counterbore")
            F.phillips(p, dx, 0, 0.57, 3.33)
        return True
    if q["id"] == "rear.ac_in":
        # The rear drawing gives a pointer only. Leave contact type
        # unspecified and the interior dark as in the rear photograph.
        I = S.io_housing
        I.chisel(p, "AC cable inlet", w, q["hgt"], w - 3.2, q["hgt"] - 2.2, 1.01, 0.75, -7.2, S.poly)
        I.open_well(p, w - 2.77, q["hgt"] - 1.78, 0.91, 8.3)
        return True
    return False
