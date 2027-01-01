"""Turntable mechanisms. Use each unit's own arm centerline and platter radii."""

from math import sin, cos, atan2, tau, pi, radians
from mathutils import Vector
import mechanics as M
from datum import v
import __main__ as S
import numpy as np
from PIL import Image, ImageDraw
import ink


def rod(p, a, b, r, m, n=32, name="Tube"):
    a, b = Vector(a), Vector(b)
    o = S.cyl(p, *a, r, (b - a).length, m, 0.11, n, name)
    o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    return o


def force_ring(carrier, spec, radius):
    """Scale on the tapered pressure collar facing the pivot. No decal mesh."""
    k = S.dev.id
    silver = k == "plx-1000"
    length = spec["counterweight"]["pressure_ring"]["len_mm"]
    # PLX-1000 p11 and RP-8000 p9. The parked readings are from product
    # three-quarter views. Estimate the third static reading on the CRSS12.
    zero = {"plx-1000": 3, "plx-crss12": 3, "reloop-rp-8000-mk2": 2.5}[k]
    face = "#c6c8ce" if silver else "#1e2025"
    print_color = "#15161b" if silver else "#eef2fa"

    def artwork():
        im = Image.new("RGB", (768, 768), face)
        dr = ImageDraw.Draw(im)
        for j in range(40):
            a = (j - zero * 10) * tau / 40

            def point(rad):
                return round(384 + rad * sin(a)), round(384 - rad * cos(a))

            dr.line([point(173), point(222 if j % 5 else 268)], print_color, 5)
            if j % 5 == 0:
                mask = Image.new("L", (126, 126))
                ImageDraw.Draw(mask).text(
                    (63, 63), f"{j / 10:g}", font=ink.font(65), anchor="mm", fill=255
                )
                x, y = point(312)
                im.paste(
                    print_color,
                    (x - 63, y - 63, x + 63, y + 63),
                    mask.rotate(-a * 360 / tau, resample=Image.Resampling.BICUBIC),
                )
        return im

    grad = S.mat("Tracking force scale", r=0.4, m=0.55 if silver else 0.12, image=artwork)
    g = M._Part()
    # Profile reversed through the flange so the printed face normal points
    # toward the pivot. Knurl the grip edge only.
    half = length / 2
    r = radius
    g.turn(
        [
            (4.58, -half + 0.4),
            (5.15, -half),
            (r * 0.43, -half),
            (r - 0.33, -half + 0.98),
            (r, -half + 1.32),
            (r, half - 0.3),
            (r - 0.38, half),
            (4.58, half),
        ],
        grad,
        240,
        ring=True,
        warp=lambda i, j: -0.26 if j in (4, 5) and i % 2 else 0,
    )
    m = g.mesh("Pressure collar")
    S.uvMap(m, lambda p: (0.5 - p.x / (2 * r), 0.5 + p.y / (2 * r)))
    uv = m.uv_layers.active.data
    for j in range(m.polygons[3 * 240].loop_start, len(m.loops)):
        uv[j].uv = (0.03, 0.03)
    S.holder("Graduated collar", carrier, mesh=m)["printSurface"] = "integral"


def slipmat(parent, spec, r, bottom, top):
    """Felt ring with actual spindle bore and integral pale edge print."""
    inner = spec.get("ring_r0", spec.get("ring_r", 141) - spec.get("ring_w", 0.6) / 2)
    outer = spec.get("ring_r1", spec.get("ring_r", 141) + spec.get("ring_w", 0.6) / 2)

    def art():
        im = Image.new("RGB", (1536, 1536), spec["color"])
        dr = ImageDraw.Draw(im)
        for rad, col in [(outer, spec["ring_color"]), (inner, spec["color"])]:
            pix = round(rad * 768 / r)
            dr.ellipse((768 - pix, 768 - pix, 768 + pix, 768 + pix), fill=col)
        return im

    felt = S.mat("Printed felt", r=0.85, image=art)
    mat = S.tube(parent, 0, 0, bottom, 3.75, r, top - bottom, felt, 180, "Slipmat")
    S.uvMap(mat.data, S.flat(2 * r, 2 * r))


def base(p, q, w, h):
    r = w / 2
    rim = q.get("rim") or {}
    lip = v(rim.get("cone_top_r"), r * 0.907)
    top = v(rim.get("top_h"), h - 0.25)
    bottom = v(rim.get("cone_bottom_h"), v(rim.get("lip_top_h"), v(rim.get("chamfer_h"), 1.4)))
    above = v(rim.get("cone_top_h"), top - 1.02)
    p = S.holder("Rotor:" + q["id"], p)
    rows = q.get("strobe", {}).get("rows") if isinstance(q.get("strobe"), dict) else None
    if not isinstance(rows, list) or not all(isinstance(t, dict) for t in rows):
        rows = [
            {
                "r_top_view": lip + 2.1 + i * 3.05,
                "count": 168 + 6 * i,
                "dot_mm": 3.4 if i == 2 else 2.28,
            }
            for i in range(4)
        ]
    bored = S.dev.id in ("plx-1000", "plx-crss12", "reloop-rp-8000-mk2")
    g = M._Part()
    g.turn(
        ([(3.74, 0.12)] if bored else [])
        + [
            (r - 0.9, 0.12),
            (r, 0.39),
            (r, bottom - 0.3),
            (r - 0.4, bottom),
            (r - 2, bottom + 0.07),
            (lip, above),
            (lip - 1.8, top),
            (lip - 2.25, top + 0.01),
        ]
        + ([(3.74, top + 0.01)] if bored else []),
        S.black,
        212,
        seal=not bored,
        ring=bored,
    )
    for i, row in enumerate(rows):
        radius = v(row.get("r_top_view"), lip + 2.1 + i * 3.05)
        count = int(v(row.get("count"), 168 + 6 * i))
        dot = v(row.get("dot_mm"), 2.5) / 2
        level = above - (above - bottom) * (radius - lip) / (r - 2 - lip)
        for j in range(count):
            a = (j + i * 0.5) * tau / count
            x, y = cos(a), sin(a)
            studs = g.turn(
                [(dot, -0.12), (dot, 0.1), (dot - 0.13, 0.25)],
                S.nickel,
                n=8,
                axis=(0.53 * x, 0.53 * y, 0.84),
                origin=(x * radius, y * radius, level),
            )
            g.face(studs[-1], S.steel)
    g.turn(
        [(r - 0.36, 0.79), (r + 0.035, 0.8), (r + 0.035, 1.19), (r - 0.4, 1.28)],
        S.nickel,
        176,
        ring=True,
    )
    g.turn(
        [
            (lip - 0.45, above - 0.31),
            (lip + 0.19, above),
            (lip - 1.51, top + 0.05),
            (lip - 2.25, top + 0.09),
            (lip - 2.55, top - 0.55),
        ],
        S.steel,
        176,
        ring=True,
    )
    S.holder("Stroboscope platter", p, mesh=g.mesh("Die-cast platter"))
    mat = q.get("slipmat") or q.get("mat") or {}
    radius = v(mat.get("dia"), (lip - 3) * 2) / 2
    z = max(top + 0.17, v(mat.get("top_h"), h))
    if bored:
        return slipmat(p, mat, radius, top + 0.01, z)
    S.cyl(p, 0, 0, top - 0.06, radius, z - top + 0.06, S.rubber, 0.15, 156, "Slipmat")

    if "groove_r" in mat:
        for r in mat["groove_r"]:
            S.tube(
                p,
                0,
                0,
                z - 0.043,
                r - mat["groove_w_mm"] / 2,
                r + mat["groove_w_mm"] / 2,
                0.09,
                S.recess,
                144,
                "Mat channel",
            )
    elif S.dev.id == "plx-1000":
        S.tube(p, 0, 0, z - 0.04, radius - 8.4, radius - 7.6, 0.07, S.steel, 144, "Mat pinstripe")
    else:
        for i in range(4):
            S.tube(
                p,
                0,
                0,
                z - 0.04,
                radius - 8 + i * 1.4,
                radius - 7.6 + i * 1.4,
                0.07,
                S.black,
                128,
                "Mat detail",
            )


def coupling(p, point, u, h, metal, open=False):
    # The nut follows the tube axis and has a clear bayonet aperture.
    length = h.get("nut_len_mm", 13)
    r = h.get("nut_dia_mm", 11.7) / 2
    turn = S.holder("Bayonet coupling", p, point - u * (length / 2))
    turn.rotation_euler = u.to_track_quat("Z", "Y").to_euler()
    S.tube(turn, 0, 0, 0, r * 0.63, r, length, metal, 64, "Retaining collar")
    S.tube(
        turn, 0, 0, length * 0.17, r - 0.44, r + 0.35, length * 0.66, S.black, 72, "Knurled collar"
    )
    for i in range(12):
        z = length * (0.18 + i * 0.05)
        S.tube(turn, 0, 0, z, r, r + 0.58, 0.27, metal, 52, "Groove")
    if open:
        S.cyl(turn, 0, 0, 1, r * 0.7, 1, S.recess, 0.08, 36)
        for x in (-1.24, 1.24):
            for y in (-1.24, 1.24):
                S.cyl(turn, x, y, 2, 0.42, 5, S.brass, 0.09, 12, "Contact pin")


def cartridge(p, c, q, spec, z, u, h):
    hs = spec["headshell"]
    root = hs["root_xy"]
    # The shell root is the datum of the socket, not the center of the control.
    deck = S.holder("Head shell", p, (root[0] - q["x"], q["y"] - root[1], h))
    deck.rotation_euler.z = atan2(u.x, -u.y)
    metal = S.steel if S.dev.id == "plx-1000" else S.black
    geom = np.load(S.dev.home / "headshell.npz")
    m = S.bpy.data.meshes.new("Slotted cartridge carrier")
    m.from_pydata(geom["v"].tolist(), [], geom["f"].tolist())
    m.update()
    m.materials.append(metal)
    S.holder("Slotted cartridge carrier", deck, mesh=m)
    length = hs["plate_len_mm"]
    w = hs["plate_w_mm"]
    t = hs["plate_t_mm"]
    rod(deck, (0, 6, z - h), (0, -7, z - h), 3.85, metal, 42, "Bayonet stem")
    # Stepped wire lift with a short horizontal grip.
    tip = hs["finger_lift_len_mm"]
    a = (w * 0.33, -length * 0.6, -t / 2)
    b = (w * 0.65, -length * 0.58, 3.8)
    e = (tip + w * 0.23, -length * 0.56, 4.7)
    rod(deck, a, b, 1.21, metal)
    rod(deck, b, e, 1.23, metal)
    rod(deck, Vector(e) - Vector((4, 0, 0.22)), e, 1.59, metal)
    if S.dev.id in ("audio-technica-at-lp140xp", "plx-1000"):
        S.box(deck, 0, -length + 9.1, -t - 9.2, 15.73, 18.4, 9.2, S.poly, 1.6, 0.52, "Cartridge")
        for x in (-6.35, 6.35):
            S.screw(deck, x, -length + 8.6, 0, 2.23)
        # Pose at the stylus point from the original arm drawing.
        end = spec["rest_stylus"]
        dx = end["x"] - root[0]
        dy = root[1] - end["y"]
        local_tip = (dx * (-u.y) + dy * u.x, -dx * u.x - dy * u.y, -t - 14.4)
        sty = S.mat("Stylus • blue", "3477a5", 0.36) if S.dev.id.startswith("audio") else S.poly
        S.box(deck, 0, -length + 5, -t - 11.42, 11, 9.56, 3.68, sty, 1.1, 0.43, "Needle mount")
        rod(deck, (0, -length + 4, -t - 11.38), local_tip, 0.37, S.nickel, 20, "Cantilever")
        S.cyl(
            deck,
            local_tip[0],
            local_tip[1],
            local_tip[2] - 0.66,
            0.22,
            0.88,
            S.ice,
            0.06,
            14,
            "Diamond",
        )
        for j, col in enumerate(("da4c45", "e0e3e7", "4074d8", "23944e")):
            wire = S.mat("Wire • " + col, col, 0.62)
            d = j * 2 - 3
            rod(deck, (0.51 * d, -7, z - h - 1), (d, -length + 18, -t - 5), 0.39, wire, 10)
    else:
        for i in range(4):
            rod(
                deck,
                (i * 1.5 - 2.25, -7, z - h - 1),
                (i * 1.5 - 2.25, -11, z - h - 2),
                0.45,
                S.brass,
                10,
                "Contact",
            )


def pivot(p, c, w, h, z, spec, rear, metal):
    S.cyl(p, 0, 0, 0.02, w / 2, 0.32, S.recess, 0.12, 98, "Base well")
    S.tube(p, 0, 0, 0.18, w * 0.471, w * 0.495, 0.42, S.black, 96, "Turned bezel")
    for d in (spec.get("base_well") or {}).get("rings_dia_mm", []):
        S.tube(p, 0, 0, 0.34, d / 2 - 0.74, d / 2, 0.78, S.poly, 96, "Well shoulder")
    turret = spec.get("turret") or {}
    r = v(turret.get("dia_mm"), 49) / 2
    top = v(turret.get("h_mm"), 19)
    S.cyl(p, 0, 0, 0.36, r, top - 0.36, S.black, 0.75, 88, "Turret")
    S.tube(p, 0, 0, top - 2.75, r - 2, r + 0.12, 1.28, S.poly, 88, "Turret seat")
    S.cyl(p, 0, 0, top - 1, 13.7, z - top + 1, S.poly, 0.65, 56, "Pivot")
    g = spec.get("gimbal_yoke") or {}
    length = v(g.get("len_mm"), 54.7)
    width = v(g.get("w_mm"), 10)
    yoke = S.holder("Pivot yoke", p)
    yoke.rotation_euler.z = -radians(v(g.get("yaw_deg"), 34.2))
    # Two curved half-rings form the stationary yoke around the bearing.
    r = length * 0.5
    arc = M._Part()
    arc.turn(
        [
            (r - 2, -width / 2),
            (r - 0.31, -width / 2),
            (r, -width / 2 + 0.9),
            (r, width / 2 - 0.91),
            (r - 0.52, width / 2),
            (r - 5.6, width / 2),
            (r - 6.4, width / 2 - 0.72),
            (r - 6.4, -width / 2 + 0.81),
            (r - 5.53, -width / 2),
        ],
        S.black,
        88,
        ring=True,
    )
    hoop = S.holder("Gimbal ring", yoke, (0, 0, z), arc.mesh("Gimbal ring"))
    hoop.rotation_euler.x = pi / 2
    hoop.scale.y = (h - 0.91 - z) / r
    S.box(yoke, 0, 0, z - 8.3, length - 14, width + 7, 16.6, S.poly, 3.34, 1.04, "Bearing block")
    for sign in (-1, 1):
        rod(yoke, (sign * (r - 11), 0, z), (sign * (r + 0.58), 0, z), 3.92, S.black)
        rod(yoke, (sign * (r - 0.57), 0, z), (sign * (r + 0.94), 0, z), 2.46, S.nickel)
        rod(yoke, (sign * (r - 1), 0, z), (sign * (r + 1.02), 0, z), 1.12, S.recess)
    S.cyl(yoke, 0, 0, h - 1.8, 4, 0.99, S.poly)
    S.screw(yoke, 0, 0, h - 0.51, 2.55)
    stub = spec.get("rear_stub")
    if not stub:
        return
    rod(
        p,
        (0, 0, z),
        Vector((0, 0, z)) + rear * v(stub["length_mm"], 62),
        v(stub["dia_mm"], 10) / 2,
        metal,
    )


def mechanism(p, q, w, d, h):
    t = q["type"]
    c = next((x for x in S.dev.deck if x["type"] == "tonearm"), None)
    if not c:
        return False
    spec = c["tonearm"]
    f = lambda k, default: v(spec.get(k), default)
    z = f("arm_axis_h_mm", 32.5)
    metal = S.steel if S.dev.id not in ("plx-crss12", "reloop-rp-8000-mk2") else S.black
    path = spec["tube_path_rest_xy"]["points"]
    u = Vector((path[-1][0] - path[-2][0], path[-2][1] - path[-1][1], 0)).normalized()
    if "headshell_axis_deg" in spec:
        a = radians(f("headshell_axis_deg", 0))
        u = Vector((sin(a), -cos(a), 0))
    names = [x for x in S.dev.deck if x["type"] == "counterweight"]
    if names:
        rear = Vector((names[0]["x"] - c["x"], c["y"] - names[0]["y"], 0)).normalized()
    else:  # no counterweight: straight on behind the tube
        rear = Vector((path[0][0] - path[1][0], path[1][1] - path[0][1], 0)).normalized()
    if t == "turntable_platter":
        base(p, q, w, h)
    elif t == "tonearm":
        pivot(p, c, w, h, z, spec, rear, metal)
        # Smooth Catmull-Rom interpolation between the drawing stations.
        pts = [Vector((a - c["x"], c["y"] - b, z)) for a, b in path]
        pts = [pts[0] * 2 - pts[1]] + pts + [pts[-1] * 2 - pts[-2]]
        center = []
        for a, b, cc, dd in zip(pts, pts[1:], pts[2:], pts[3:]):
            for step in range(5):
                t0 = step / 5
                center.append(
                    0.5
                    * (
                        (2 * b)
                        + (-a + cc) * t0
                        + (2 * a - 5 * b + 4 * cc - dd) * t0 * t0
                        + (-a + 3 * b - 3 * cc + dd) * t0**3
                    )
                )
        center.append(pts[-2])
        g = M._Part()
        radius = f("tube_dia_mm", 9.5) / 2
        last = None
        for i, vv in enumerate(center):
            normal = Vector((0, 0, 1))
            side = normal.cross(
                (center[min(i + 1, len(center) - 1)] - center[max(i - 1, 0)]).normalized()
            )
            rim = g.loop(
                vv + radius * (side * cos(j * tau / 32) + normal * sin(j * tau / 32))
                for j in range(32)
            )
            if last:
                g.wall(last, rim, metal)
            else:
                g.face(rim[::-1], metal)
            last = rim
        g.face(last, metal)
        S.holder("Tonearm tube", p, mesh=g.mesh("S tube"))
        sleeve = spec.get("headshell") or {}
        if not any(e["type"] == "locking_nut" for e in S.dev.deck):
            coupling(
                p,
                center[-1] + u * (sleeve.get("nut_len_mm", 13) * 0.5),
                u,
                sleeve,
                metal,
                not sleeve,
            )
    elif t == "locking_nut":
        coupling(p, Vector((0, 0, z)), u, spec.get("headshell") or {}, metal)
    elif t == "arm_height_ring":
        r = w / 2
        inner = v((spec.get("height_ring") or {}).get("inner_dia_mm"), 2 * r - 16) / 2
        S.tube(p, 0, 0, 0.14, inner, r, h, S.black, 96, "Adjustment dial")
        S.tube(p, 0, 0, h - 0.33, r - 0.87, r + 0.1, 0.34, S.poly, 96, "Rim")
        for i in range(74):
            a = tau * i / 74
            S.box(
                p,
                (r - 2.3) * cos(a),
                (r - 2.3) * sin(a),
                h,
                0.36,
                2 if i % 5 else 3,
                0.1,
                S.ice,
                0.13,
                0.03,
                "Tick",
            ).rotation_euler.z = a - pi / 2
    elif t in ("counterweight", "stylus_pressure_ring", "aux_weight_mount"):
        l = v(spec["counterweight"].get("length_mm"), 27) if t == "counterweight" else 6.5
        carrier = S.holder("Balance bearing", p, (0, 0, z))
        carrier.rotation_euler = rear.to_track_quat("Z", "Y").to_euler()
        w *= 0.5
        if S.dev.id in ("plx-1000", "plx-crss12", "reloop-rp-8000-mk2"):
            if t == "stylus_pressure_ring":
                force_ring(carrier, spec, w)
                return True
            if t == "counterweight":
                # The published PLX assembly length includes the dial. End
                # the weight at the rear shoulder of the measured collar.
                ring = next(x for x in S.dev.deck if x["type"] == "stylus_pressure_ring")
                dist = Vector((ring["x"] - q["x"], ring["y"] - q["y"], 0)).length
                start = max(
                    -l / 2, -dist + spec["counterweight"]["pressure_ring"]["len_mm"] / 2 + 0.06
                )
                S.tube(carrier, 0, 0, start, 4.4, w, l / 2 - start, metal, 96, "Balance")
                g = M._Part()
                for z0 in (start + 0.33, l / 2 - 2.92):
                    g.turn(
                        [
                            (w - 0.15, z0),
                            (w + 0.27, z0 + 0.24),
                            (w + 0.27, z0 + 2.39),
                            (w - 0.15, z0 + 2.53),
                        ],
                        metal,
                        224,
                        ring=True,
                        warp=lambda i, j: -0.27 if i % 2 else 0,
                    )
                S.holder("End knurls", carrier, mesh=g.mesh("End knurls"))
                return True
        S.tube(
            carrier,
            0,
            0,
            -l * 0.5,
            4.4,
            w,
            l,
            metal if t == "counterweight" else S.poly,
            72,
            "Balance",
        )
        for j in range(6):
            S.tube(carrier, 0, 0, (j / 6 - 0.5) * l, w - 0.35, w + 0.1, 0.28, S.black, 52, "Groove")
        if t == "stylus_pressure_ring":
            g = M._Part()
            for j in range(50):
                a = tau * j / 50
                g.mould(
                    [(0.34, 0.17, 0), (0.34, 0.17, l * (0.44 if j % 5 else 0.75))],
                    S.ice,
                    0.06,
                    2,
                    offset=((w + 0.14) * cos(a), (w + 0.14) * sin(a), -l / 2 + 0.43),
                )
            S.holder("Tracking force scale", carrier, mesh=g.mesh("Tracking force ticks"))
    elif t == "headshell":
        cartridge(p, c, q, spec, z, u, h)
    elif t == "arm_lift":
        S.cyl(p, 0, 0, 0.006, 3.54, h, S.poly, 0.52)
        S.box(p, 10, 0, h - 2.54, 32, 3.2, 2.5, S.black, 0.65, 0.36, "Cue platform")
        S.box(p, 12, 0, h - 0.3, 26, 2.41, 0.74, S.rubber, 0.73, 0.25, "Cue strip")
        S.screw(p, 0, 0, h, 1.62)
    elif t == "arm_rest":
        S.cyl(p, 0, 0, 0, 4.64, z - 6, S.poly, 0.46)
        cradle = S.holder("Cradle", p)
        if S.dev.id == "plx-crss12":
            cradle.rotation_euler.z = pi / 2
        S.box(cradle, 0, 0, z - 8.94, 15.2, 5, 4, S.black, 1.25, 0.47, "Bridge")
        for sign in (-1, 1):
            S.box(cradle, sign * 6.48, 0, z - 6.7, 2.66, 5.3, 8.95, S.black, 1.23, 0.55, "Fork")
    elif t == "arm_clamp":
        clamp = S.holder("Keeper", p)
        if S.dev.id == "plx-crss12":
            clamp.rotation_euler.z = pi / 2
        S.box(clamp, -1.8, 0, z + 5.44, 17.4, 4, 2.52, S.black, 0.81, 0.34, "Latch")
        S.box(clamp, 5.97, 0, z - 7, 2.6, 4, 14, S.black, 0.58, 0.28, "Hinge")
    elif t in ("tonearm_lock", "tonearm_dial"):
        bearing_switch(p, q, w, h)
    elif t == "cue_lever":
        S.cyl(p, 0, 0, 0, 4.3, h - 2, S.poly, 0.57)
        tip = Vector((0.5, -d * 0.59, 0)) if S.dev.id != "plx-crss12" else Vector((12, -3, 0))
        end = Vector((0, 0, h - 1.4)) + tip
        rod(p, (0, 0, h - 7), end, 1.24, metal)
        rod(p, end - tip.normalized() * 7, end, 1.89, S.black)
    elif t == "strobe_light" and q.get("arc"):
        g = M._Part()
        arc = q["arc"]
        col = S.gel(ink.color(q.get("light"), "#cfcfcf"))
        r = arc["r"]
        floor = 0.18
        for i in range(25):
            a = radians(arc["to_deg"] + (arc["from_deg"] - arc["to_deg"]) * i / 24)
            x0, y0 = arc["centre"]
            row = g.loop(
                [
                    (x0 - q["x"] + cos(a) * r0, q["y"] - y0 - sin(a) * r0, z0)
                    for r0, z0 in (
                        (r - w * 0.4, floor),
                        (r + w * 0.4, floor),
                        (r + w * 0.4, h - 0.27),
                        (r + w * 0.4 - 0.27, h),
                        (r - w * 0.4, h),
                    )
                ]
            )
            if i:
                g.wall(row, last, col)
            else:
                g.face(row, col)
            last = row
        g.face(row[::-1], col)
        S.holder("Strobe lens", p, mesh=g.mesh("Strobe lens"))
    elif t == "led" and not q.get("dia"):
        color = ink.color(q.get("light"), "#dadde3")
        lit = q.get("lit", True)
        mat = S.gel(color) if lit else S.poly
        if q.get("window_text"):
            mat = S.mat(
                "Scale • " + q["window_text"],
                r=0.41,
                glow=0.36,
                image=lambda: ink.cap(
                    q["window_text"],
                    "#132f53" if lit else "#aeb7bb",
                    color if lit else "#26282a",
                    w - 0.16,
                    d - 0.16,
                ),
            )
        S.box(
            p, 0, 0, 0.005, w, d, h, mat, 0.37, 0.08, "Indicator lens", bool(q.get("window_text"))
        )
    elif t == "button" and q.get("style") == "unlit" and not q.get("dia") and q.get("cap_text"):
        led = q.get("led")

        def legend():
            text = q["cap_text"]
            lines = text if isinstance(text, list) else [text]
            bg = "#8d9096" if S.dev.id.startswith("technics-") else "#232427"
            img = Image.new("RGB", (round(w * 8), round(d * 8)), bg)
            fg = (
                ink.color(q.get("light"), "#dedee1")
                if q.get("lit")
                else "#19191b"
                if bg == "#8d9096"
                else "#e8e8e8"
            )
            x = q.get("legend_x", q["x"]) - q["x"] + w / 2
            if led:
                x = w * 0.245
            for i, line in enumerate(lines):
                ink.lettering(
                    ImageDraw.Draw(img),
                    (x * 8, (d * 0.5 + (i - (len(lines) - 1) * 0.5) * 3) * 8),
                    line,
                    fg,
                    min(d * 5, 25),
                    min(x, w - x) * 15,
                )
            return img

        a = S.mat("Key lens " + q["id"], r=0.41, glow=0.15, image=legend)
        S.box(p, 0, 0, 0.015, w + 0.86, d + 0.86, 0.14, S.recess, 0.64, 0.06, "Key reveal")
        S.box(p, 0, 0, 0.07, w, d, h - 0.07, a, 0.64, 0.32, "Actuator", True)
        if led:
            dx = (led["x1"] + led["x0"]) / 2 - q["x"]
            dy = q["y"] - (led["y1"] + led["y0"]) / 2
            S.box(
                p,
                dx,
                dy,
                h - 0.02,
                led["x1"] - led["x0"],
                led["y1"] - led["y0"],
                0.11,
                S.gel(q["light"]) if led["lit"] else S.recess,
                0.29,
                0.04,
                "Diode",
            )
    elif t == "ep_adaptor":
        S.cyl(p, 0, 0, 0.013, w * 0.59, 0.14, S.recess)
        S.tube(p, 0, 0, 0.12, 3.6, w / 2, h, S.steel, 99, "EP adapter")
    elif (
        t == "button"
        and q["id"] == "deck.start_stop"
        and S.dev.id in ("plx-1000", "plx-crss12", "audio-technica-at-lp140xp")
    ):
        start_key(p, q, w, h)
    elif (
        t == "target_light"
        and q["id"] == "deck.stylus_light"
        and S.dev.id in ("plx-1000", "technics-sl-1200gr2")
    ):
        # The maker stills show this spring-loaded lamp raised. Both heights
        # are specified above the deck surface in the elevation drawing.
        plx = S.dev.id == "plx-1000"
        z = q["h_up"]
        r = q.get("body_dia", q.get("post_dia")) / 2
        if plx:
            S.box(p, 6.5, 0, 0.005, 26.8, 13.8, 0.23, S.recess, 6.89, 0.097, "Shared lamp pocket")
        S.tube(p, 0, 0, 0.01, r + 0.05, w / 2, h - 0.01, S.steel, 76, "Collar")
        S.tube(p, 0, 0, 0.013, r - 0.14, r + 0.10, h * 0.7, S.black, 76, "Wiper")
        lamp = S.holder("Lamp:" + q["id"], p, (0, 0, z - h))
        lamp["travelMm"] = z - h
        lamp["raised"] = True
        lamp["switch"] = "deck.stylus_light_switch"
        S.cyl(lamp, 0, 0, h - z, r, z - 0.6, S.poly if plx else S.steel, 0.28, 82, "Spring post")
        S.cyl(lamp, 0, 0, h - 0.73, r - 0.12, 0.73, S.steel, 0.24, 82, "Button")
        S.tube(lamp, 0, 0, h - 1, r - 0.31, r + 0.02, 0.28, S.black, 82, "Seal")
        theta = 0.32
        for width, depth, y, material in [
            (3.33, 0.54, r - 0.038, S.recess),
            (2.2, 0.48, r + 0.09, S.gel(q["light"])),
        ]:
            S.box(
                lamp,
                -y * sin(theta),
                y * cos(theta),
                h - 8.46,
                width,
                depth,
                width * 1.44,
                material,
                0.24,
                0.14,
                "Lamp window",
            ).rotation_euler.z = theta
    elif t in (
        "spindle",
        "target_light",
        "power_switch_knob",
        "headshell_stand",
        "record_clamp",
        "clamp_storage",
    ):
        a = metal if t in ("spindle", "target_light", "locking_nut", "ep_adaptor") else S.black
        S.cyl(p, 0, 0, 0.04, w / 2, h, a, 0.38, 60, "Precision spindle")
        if t == "power_switch_knob":
            g = M._Part()
            for j in range(50):
                a = tau * j / 50
                g.turn(
                    [(0.33, 0), (0.33, h * 0.54), (0.26, h * 0.57)],
                    S.poly,
                    6,
                    seal=True,
                    origin=(w * 0.498 * cos(a), w * 0.498 * sin(a), h * 0.35),
                )
            S.holder("Grip ribs", p, mesh=g.mesh("Flutes"))
            S.cyl(p, 0, 0, h - 0.25, w * 0.425, 0.32, S.poly, 0.08, 64)
            S.box(p, 0, w * 0.28, h + 0.04, 1, w * 0.22, 0.11, S.ice, 0.33, 0.03, "Index")
        if w > 14:
            S.tube(p, 0, 0, h - 0.2, w * 0.385, w * 0.411, 0.28, S.steel, 64, "Scale")
    else:
        return False
    return True


def bearing_switch(p, q, w, h):
    # These h values include the base plinth and are relative to the deck.
    base = v(q.get("base_z"))
    dial = q["type"] == "tonearm_dial"
    r = w / 2
    dz = h - base
    assert dz > 0
    gr2 = S.dev.id == "technics-sl-1200gr2"
    if base:
        S.cyl(p, 0, 0, -base, r + (1.79 if dial else 0.47), base, S.black, 0.41, 80, "Dial plinth")
        S.tube(p, 0, 0, -0.28, r - 0.31, r + 0.73, 0.31, S.recess, 72, "Dial seal")
    g = M._Part()
    count = 86 if dial else 42

    def knurl(i, j):
        if j >= 6:
            return 0
        return -0.27 * (1, 1, 0.3, 0)[i % 4] * (0, 0.56, 1, 1, 0.34, 0)[j]

    def profile(finish):
        g.turn(
            [
                (r - 0.34, 0.03),
                (r, 0.17),
                (r, 0.4),
                (r, dz - 0.45),
                (r - 0.11, dz - 0.19),
                (r - 0.33, dz if dial else dz - 0.09),
            ]
            + (
                [
                    (r * 0.378, dz),
                    (r * 0.352, dz - 0.16),
                    (r * 0.33, dz - 0.16),
                    (r * 0.308, dz - 0.04),
                ]
                if dial
                else []
            ),
            finish,
            n=count * 4,
            seal=True,
            warp=knurl,
        )

    if not dial:
        profile(S.black)
        S.holder("Latch", p, mesh=g.mesh("Knurled body"))
        x, y = (-5.77, 4.08) if S.dev.id == "plx-crss12" else (0, 7.2)
        angle = atan2(y, x)
        S.box(
            p, x, y, dz - 2.54, 13.61, 3.26, 2.54, S.poly, 1.24, 0.54, "Height lock"
        ).rotation_euler.z = angle
        return

    def scale():
        # Numbers follow the circumference. The parked zero shifts with
        # the index tab, including the 90-degree battle orientation.
        k = S.dev.id
        lp = k == "audio-technica-at-lp140xp"
        plx = k.startswith("plx-")
        zero = {"plx-crss12": 90, "technics-sl-1200gr2": 270}.get(k, 180)
        im = Image.new("RGB", (448, 448), "#676971" if gr2 else "#28292d")
        dr = ImageDraw.Draw(im)
        color = "#ffffff"

        def pt(angle, d):
            a = radians(angle)
            return (round(224 + d * cos(a)), round(224 + d * sin(a)))

        def letter(c, angle, rad, size, rot):
            mask = Image.new("L", (88, 88), 0)
            ImageDraw.Draw(mask).text((44, 44), c, anchor="mm", fill=255, font=ink.font(size))
            x, y = pt(angle, rad)
            im.paste(
                color,
                (x - 44, y - 44, x + 44, y + 44),
                mask.rotate(rot, resample=Image.Resampling.BICUBIC),
            )

        if lp:
            for j in range(29):
                a = zero - 9.5 * j
                dr.line([pt(a, 166 if j % 4 == 0 else 190), pt(a, 213)], color, 5)
                if j % 4 == 0:
                    letter(str(j // 4), a, 140, 40, 180 - a)
            label = "ANTI-SKATE"
            for i, c in enumerate(label):
                a = 193 + i * 7.15
                letter(c, a, 176, 31, 270 - a)
            return im
        for i, c in enumerate("ANTI-SKATING"):
            a = zero + 39 + i * 9.1
            letter(c, a, 181, 45, 270 - a)
        x, y = pt(zero, 188)
        dr.ellipse((x - 10, y - 10, x + 10, y + 10), color)
        letter("0", zero, 145, 54, 180 - zero)
        for j in range(10, 31):
            a = zero - 7 * j
            dr.line([pt(a, 160 if j % 5 == 0 else 188), pt(a, 215)], color, 5)
            if j % 10 == 0:
                letter(str(j // (5 if plx else 10)), a, 126, 52, 180 - a)
        return im

    a = S.mat("Anti-skating scale", r=0.41, m=0.32 if gr2 else 0.02, image=scale)
    # Ink resides on the turned face itself. The grip takes the base
    # colour from an unprinted corner of the same material.
    profile(a)
    mesh = g.mesh("Anti-skate wheel", (w - 0.66, w - 0.66))
    uv = mesh.uv_layers.active.data
    for loop in range(mesh.polygons[5 * count * 4].loop_start):
        uv[loop].uv = (0.03, 0.03)
    for loop in mesh.polygons[-2].loop_indices:
        uv[loop].uv = (0.03, 0.03)
    S.holder("Anti-skate wheel", p, mesh=mesh)["printSurface"] = "integral"


def start_key(p, q, w, h):
    """Three distinct transport caps on the deck plane. Source top renders and p9/p15/p5."""
    from PIL import ImageFont

    k = S.dev.id
    silver = k == "plx-1000"
    dome = k == "audio-technica-at-lp140xp"
    r = w / 2
    hole = q["hole_dia"] / 2
    bezel = hole if dome else q["bezel_dia"] / 2 if silver else q["lit_ring"]["outer_dia"] / 2
    S.cyl(p, 0, 0, 0.007, bezel + 0.11, 0.204, S.recess, 0.069, 128, "Start reveal")
    if dome:
        S.tube(p, 0, 0, 0.182, bezel - 0.47, bezel, 0.43, S.black, 144, "Black bezel")
    else:
        color = q["ring"]["light"] if silver else q["lit_ring"]["color"]
        g = M._Part()
        g.turn(
            [
                (hole, 0.207),
                (bezel, 0.207),
                (bezel, 0.46),
                (bezel - 0.25, 0.68),
                (hole + 0.13, 0.69),
                (hole, 0.52),
            ],
            S.gel(color),
            144,
            ring=True,
        )
        S.holder("Start light", p, mesh=g.mesh("Annular diffuser"))

    def paint():
        # Artwork never emits. Light comes from a separate annular insert.
        side = 640
        s = side / w
        if silver:
            y, x = np.mgrid[-320:320, -320:320]
            angle = np.arctan2(y, x)
            radius = np.hypot(x, y)
            gray = (
                187
                + 13 * np.cos(6 * angle)
                + 22 * np.cos(angle + 1.23) ** 28
                + 4 * np.cos(1.54 * radius)
            )
            image = Image.fromarray(np.uint8(gray)).convert("RGB")
        else:
            image = Image.new("RGB", (side, side), q.get("cap_color", "#202125"))
        draw = ImageDraw.Draw(image)
        fg = "#131416" if silver else "#ededee"
        size, offset = (3.45, 2.28) if silver else (3.0, 2.02) if dome else (2.87, 1.84)
        face = ImageFont.truetype(
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf", round(size * s)
        )
        for label, y in (("START" if dome else "START/", -offset), ("STOP", offset)):
            left, top, right, bottom = face.getbbox(label)
            draw.text(
                (320 - (right + left) / 2, 320 + y * s - (bottom + top) / 2), label, fg, font=face
            )
        if dome:
            draw.line((320 - 5 * s, 320, 320 + 5 * s, 320), fg, round(0.35 * s))
        return image

    finish = S.mat(
        "Transport legend", r=0.29 if silver else 0.46, m=0.67 if silver else 0.05, image=paint
    )
    g = M._Part()
    edge = [(r - 0.19, 0.21), (r, 0.43)]
    if dome:
        edge.extend([(r, h - 2.3), (r - 0.17, h - 1.96), (r - 0.45, h - 1.74)])
        edge.extend(((r - 0.45) * a / 30, h - 1.74 * (a / 30) ** 2) for a in range(29, 0, -1))
        edge.append((0.21, h))
    else:
        edge.extend([(r, h - 0.89), (r - 0.19, h - 0.62), (r - 1.38, h - 0.043), (r - 1.49, h)])
    g.turn(edge, finish, n=144, seal=True)
    mesh = g.mesh("Start button", (w, w))
    S.holder("Start button", p, mesh=mesh)["printSurface"] = "integral"
