"""Shell profiles, tilted display pods and instrument-specific chassis details."""

from math import tan, radians, pi, sin, cos
from mathutils import Vector
import mechanics as M
from datum import v
import __main__ as S
import service_bays

# Top plane endpoints in y, plane at front z above main top, angle,
# horizontal shell extents and overhanging rear foot.
pods = {
    "denon-dj-lc6000-prime": (0,63.58,.12,19.05,0,319.5,-7.44),
    "xdj-700": (4.92,114.46,.44,9.04,0,238,0),
    "djs-1000": (-8.08,98.72,.56,11.665418,39.73,280.53,-15.10),
    "xdj-1000mk2": (-12.76,96.95,.52,11.34,20.05,284.91,-21.4),
    "cdj-2000nxs2": (-9.9,120.88,.49,11.03,44.5,275.5,-17.68),
    "cdj-3000x": (-60.6, 120.2, 1.97, 12.6, 42.65, 301.95, -66.6),
    "cdj-3000": (-21, 117.3, 1.36, 11.7, 49.4, 279.5, -29.2),
    "opus-quad": (-67.31, 95.15, -8.3, 14, 290.84, 634.84, -75.53),
    "prime-2": (-35.47, 77.06, 0.4, 19.8, 232.5, 412.2, -35.47),
    "denon-dj-prime-4": (-43.9, 90.7, 2.4, 32, 244.34, 484.14, -53.3),
    "prime-4-plus": (-43.9, 90.7, 2.4, 32, 244.34, 484.14, -53.3),
    "sc-live-2": (-48.4, 72, 1, 19.7, 195.59, 456.09, -57),
    "sc-live-4": (-50.3, 70.2, 2, 19, 229.1, 489.6, -58.7),
    "sc5000-prime": (0, 129.59, 3.48, 18.67, 0, 320, 0),
    "sc6000m-prime": (0, 174.47, 4.32, 18.76, 0, 319.5, 0),
    "sc6000-prime": (0, 174.45, 5.09, 18.35, 0, 319.5, 0),
    "xdj-az": (-54.5, 123.49, 1.95, 13.995, 302, 594, -60.07),
    "xdj-rx3": (-88.45, 82.85, 1.5, 12.8, 237.87, 489.6, -88.45),
    "xdj-xz": (-14.8, 109.99, 1.62, 13.26, 298.5, 579.5, -23.08),
}


def plane(d, c):
    y = c["y"]
    if d.id == "xdj-rx3" and c.get("on_wing"):
        import mk3_review
        return mk3_review.wing_z(y), radians(d.m["browse_wing_z_mm"]["tilt_deg"])
    z = d.height(y) + v(c.get("base_z"))
    tilt = d.tilt
    if d.id in pods:
        rear, front, z0, angle, x1, x2, foot = pods[d.id]
        if (
            c["type"] == "display"
            and (c.get("d") or 0) > 75
            or c.get("section") in ("hood", "wing", "screen", "screen_pod", "screen_panel")
            or ((y < 0 or c.get("base_z")) and x1 < c["x"] < x2)
        ) and y <= front + 2:
            tilt = radians(angle)
            z = z0 + (front - y) * tan(tilt)
            if c.get("section") == "wing":
                z += .3 if d.id == "cdj-3000x" else 0 if d.id in ("djs-1000","cdj-2000nxs2","xdj-1000mk2") else -2
            if c["type"] == "display":
                z -= 0.11
    return z, tilt


def prism(p, name, pts, vec, material, uv=None):
    g = M._Part()
    pts = [Vector(v) for v in pts]
    vector = Vector(vec)
    if (pts[1] - pts[0]).cross(pts[-1] - pts[0]).dot(vector) < 0:
        pts.reverse()
    a = g.loop(pts)
    b = g.loop(q + vector for q in pts)
    g.face(a[::-1], material)
    g.wall(a, b, material, False)
    g.face(b, material)
    mesh = g.mesh(name)
    if uv:
        S.uvMap(mesh, uv)
    return S.holder(name, p, mesh=mesh)


def pod(d, c):
    W, D, H = d.W, d.D, d.H
    if d.id in pods:
        rear, front, z0, angle, x1, x2, foot = pods[d.id]
        z1 = z0 + (front - rear) * tan(radians(angle))
        pts = [
            (front, z0 - 0.09),
            (rear, z1 - 0.09),
            (foot, z1 - 16.5),
            (max(rear, 0), -3.5),
            (front, z0 - 2.3),
        ]
        if d.id == "cdj-3000x":
            import cdjx
            cdjx.chamfer(c,d)
            pts = cdjx.support(c, d, z1)
        if d.id in ("sc6000-prime", "sc6000m-prime", "sc5000-prime"):
            underside = d.m["lid_underside"]
            pts = [
                (front, z0 - 0.09),
                (rear, z1 - 0.09),
                (rear, underside["z_at_y0"] - d.H),
                (front, underside["z_at_y0"] + front * underside["slope"] - d.H),
            ]
        if d.id in ("prime-4-plus", "denon-dj-prime-4"):
            pts = [(front, z0 - 0.09), (rear, z1 - 0.09), (foot, z1 - 13), (front - 8, -9)]
        if d.id == "opus-quad":
            pts = [(front, z0 - 0.09), (rear, z1 - 0.09), (foot, -0.8), (0, -42.4), (front, z0 - 2.9)]
        material, uv = S.poly, None
        if d.id == "denon-dj-lc6000-prime":
            import lc6000
            pts = [(front,z0-.07),(rear,z1-.07),(foot,z1-29.8),(front,-32.4)]
            material,uv=lc6000.hood(d)

        if d.id=="xdj-700":
            import xdj700
            pts=[(front,z0-.07),(rear,z1-.07),(foot,-.13),(front,-.1)]
            material,uv=xdj700.hood(d)

        if d.id == "djs-1000":
            import djs
            pts = [(front,z0-.09),(rear,z1),(foot,z1-.08),(foot,-8.21),(0,-10.22),(front,-.5)]
            material, uv = djs.hood(d, rear, front, x1, x2)
        if d.id == "xdj-1000mk2":
            import xdj1000
            pts = [(front,z0-.09),(rear,z1),(foot,z1-22.2),(foot,-12.7),(0,-13.4),(front,-.5)]
            material, uv = xdj1000.hood(d, rear, front, x1, x2)
        if d.id == "cdj-2000nxs2":
            import nxs
            pts = [(front,z0-.09), (rear,z1), (foot,z1-37), (0,-12), (front,-.6)]
            material, uv = nxs.hood(d, rear, front, x1, x2)
        if d.id == "xdj-xz":
            import mk3_review
            material, uv = mk3_review.housing_print(d, rear, front, x1, x2)
        if d.id == "xdj-rx3":
            import mk3_review
            # Sloping return from the edge of the glass to the browse wing.
            # The top plane is measured, the lower bevel and return are estimated.
            low, high = -51.0, 61.0
            support = [(high, mk3_review.wing_z(high)-.06), (low, mk3_review.wing_z(low)-.06),
                       (low, 16.1), (0, -1.2), (high, -1.2)]
            prism(c, "Browse wing", [(x2-W/2, D/2-y, z) for y,z in support],
                  (528.27-x2, 0, 0), *mk3_review.housing_print(d, low, high, x2, 528.27))
        if d.id == "opus-quad":
            import turntable_review
            material, uv = turntable_review.opus_print(d, rear, front, x1, x2)
        hood = prism(
            c, "Display hood", [(x1 - W / 2, D / 2 - y, z) for y, z in pts], (x2 - x1, 0, 0), material, uv
        )
        if d.id == "xdj-700":
            xdj700.return_cut(d,c)
        if d.id == "denon-dj-lc6000-prime":
            hood.data.materials.append(S.poly)
            for f in hood.data.polygons:
                if f.normal.z < 0.9:
                    f.material_index = 1
        if d.id == "sc6000m-prime":
            import sc6m
            sc6m.hood(d, hood)
        if d.id == "sc5000-prime":
            import sc5
            sc5.hood(d, hood)
        if d.id == "cdj-3000":
            pts = [(99, 2.97), (11, 21.19), (11, -1), (99, -1)]
            prism(
                c,
                "Browse wing",
                [(279.5 - W / 2, D / 2 - y, z) for y, z in pts],
                (32.1, 0, 0),
                S.black,
            )
    if d.id == "djm-s11":
        outline = d.body["upper_panel_outline"]["points"]
        prism(
            c,
            "Raised controls",
            [(x - W / 2, D / 2 - y, 0) for x, y in outline],
            (0, 0, 2.3),
            S.bpy.data.materials["Silkscreen • Plate"],
            lambda q: (q.x / W + 0.5, q.y / D + 0.5),
        )
    if d.id == "djm-a9":
        # Operational pose from DRH1701A and DRI1785B, 140.7 mm tip. A rod
        # folded parallel to the rear wall would cut across the MIC 1 connection.
        x = 25.65 - W / 2
        pos = (x, D / 2, 57.5 - H)
        hinge = S.holder("Antenna", c, pos)
        S.box(hinge, 0, 7.1, -5.4, 10, 14.2, 10.8, S.black, 1, 0.4, "Mount")
        S.cyl(hinge, -6, 9.2, 0, 3.62, 12, S.nickel, 0.2).rotation_euler.y = pi / 2
        S.box(hinge, 0, 20, -4.48, 9.33, 20, 8.96, S.rubber, 1.8, 0.55, "Hinge")
        mast = S.holder("Aerial", hinge, (0, 29.81, 0))
        S.cyl(mast, 0, 0, -4.5, 4.67, 16.1, S.poly, 0.35)
        S.cyl(mast, 0, 0, 8.7, 3.95, 74.5, S.black, 0.57)
        S.tube(mast, 0, 0, 73, 3.86, 4, 0.76, S.recess)
    if d.id == "opus-quad":
        bronze = S.mat("Satin bronze", "a77148", 0.34, 0.74)
        S.box(c, 0, 28, -H + 2.72, 835, 351, 11.8, S.poly, 3, 0.42, "Lower tray")
        S.box(c, 0, -D / 2, -H + 35, 243.25, 0.38, 3.1, bronze, 0.18, 0.06, "Bronze band")
        for sign in (-1, 1):
            S.box(
                c,
                sign * 292.3,
                -D / 2 + 12.1,
                -H + 35,
                339,
                0.5,
                3.1,
                bronze,
                0.16,
                0.06,
                "Band wing",
            ).rotation_euler.z = (
                sign * 0.0735
            )
            p = S.holder("Fluted cheek", c, (sign * (W / 2 - 17), 7, -7))
            p.rotation_euler.z = sign * 0.075
            for j in range(11):
                rail = S.box(p, 0, 0, -12 - j * 3.87, 1, 384, 2.31, bronze, 0.46, 0.16, "Reed")
                rail.rotation_euler.x = radians(5)


def shell(d, c, finish):
    if d.id=="numark-dj2go2-touch":
        import dj2go
        return dj2go.shell(d,c,finish)
    if d.id == "denon-dj-lc6000-prime":
        import lc6000
        return lc6000.shell(d,c,finish)

    if d.id == "numark-ndx500":
        import ndx
        return ndx.shell(d,c,finish,face)
    import turntable_io
    if d.id == "xdj-700":
        import xdj700
        return xdj700.shell(d,c,finish)

    if d.id == "djs-1000":
        import djs
        return djs.shell(d,c,finish,face)
    if d.id == "xdj-1000mk2":
        import xdj1000
        return xdj1000.shell(d,c,finish,face)
    if d.id == "cdj-2000nxs2":
        import nxs
        return nxs.shell(d,c,finish,face)
    if d.id == "allen-heath-xone-23c":
        import mixer23
        return mixer23.shell(d, c, finish, face)
    if turntable_io.shell(d, c, finish):
        return
    W, D, H = d.W, d.D, d.H
    bottom = -H + d.foot
    r = d.radius
    if d.id == "opus-quad":
        from opus_pan import profiles

        g = M._Part()
        prev = None
        for contour in profiles(d):
            ring = g.loop(reversed(contour))
            if prev:
                g.wall(prev, ring, finish, False)
            else:
                g.face(ring[::-1], finish)
            prev = ring
        g.face(prev, finish)
        S.holder("Splayed shell", c, mesh=g.mesh("Splayed shell"))
        # Connector plate from the rear view. Return the mounting surface
        # into the taper at the bottom, directly under the upper reveal.
        face(d, c, "Rear", 795.5, 60.37, 66.62, 462.85, W - 462.85, -0.14, pi, 12.2)
        p = S.holder("Rear service hardware", c, (W / 2, D / 2, -H))
        p.rotation_euler = (pi / 2, 0, pi)
        import flx_housing as F

        for row in d.data["rear_panel"]["prints"]:
            if row["kind"] == "screws":
                for x, z in row["points_xz"]:
                    F.phillips(p, W - x, z, 0.08, row["dia_mm"] / 2 - 0.63)
        face(d, c, "Front", 244, 25.1, 60.55, 462.84, 462.84, 422.44, 0, 0.63)
        face(d, c, "Front wing", 331, 25.1, 60.55, 170.22, 170.22, 410.37, -0.0735, 0.63)
        return
    draft = d.m.get("base_chamfer_mm", {}).get("profile_z_inset")
    if d.id == "ddj-flx4":
        draft = [(6.7, 0), (3.2, 7.28), (1.71, 12.88)]
    if d.id in ("ddj-rev7", "djm-s11"):
        draft = [
            (d.m["end_chamfer"]["vertical_to_z"], 0),
            (d.foot, d.m["end_chamfer"]["bottom_inset_mm"]),
        ]
    if draft and d.id in ("ddj-flx4", "ddj-flx10", "djm-s11", "ddj-rev7"):
        g = M._Part()
        stations = [(W - 0.6 - 2 * x, D - 0.6 - 2 * x, z - H) for z, x in reversed(draft)] + [
            (W - 0.6, D - 0.6, -d.t - 0.48),
            (W - 0.93, D - 0.93, -d.t - 0.09),
        ]
        if d.id == "ddj-flx4":
            # The p34 elevation only fixes the taper at the two ends.
            # The upright rear wall carries the 5V legend at z=6 mm.
            stations = [
                (a, D - 0.6 if i < len(draft) else b, z) for i, (a, b, z) in enumerate(stations)
            ]
        g.mould(stations, finish, r, 10)
        S.holder("Chamfered pan", c, mesh=g.mesh("Pan"))
    else:
        S.box(
            c, 0, 0, bottom, W - 0.58, D - 0.52, H - d.foot - d.t - 0.15, finish, r, 0.64, "Unibody"
        )
    for sign in (-1, 1):
        if sign > 0 and d.id in service_bays.STEPPED:
            service_bays.rear_panel(d, c)
            continue
        label = "Front" if sign < 0 else "Rear"
        depth = H - d.foot - d.t - 2
        if d.id in ("prime-go-plus", "reloop-ready"):
            depth = H - d.foot - d.t - 0.26
        if draft and d.id in ("ddj-flx4", "ddj-flx10", "djm-s11", "ddj-rev7"):
            depth = H - draft[0][0] - d.t - 0.4
        if d.id == "ddj-flx4":
            depth = H - d.foot - d.t - 0.42
        face(
            d,
            c,
            label,
            W - r * 2 - 0.9,
            depth,
            H - d.t - 0.18,
            W / 2,
            W / 2,
            0 if sign > 0 else D,
            pi if sign > 0 else 0,
        )
    for name, x, angle in [("Left", 0, -pi / 2), ("Right", W, pi / 2)]:
        if any(s == name.lower() for s, _ in d.ctrls):
            face(d, c, name, D - r * 2 - 0.9, depth, H - d.t - 0.18, D / 2, x, D / 2, angle)


def face(d, c, label, width, depth, top, mid, x, y, angle, t=0.27):
    which = label.split()[0].lower()
    a = S.mat(
        "Silkscreen • " + label,
        r=0.59,
        m=0.12,
        image=lambda: S.io_housing.wall(d, which, width - 0.16, depth - 0.16, top - 0.08, mid),
    )
    # The UV projection used by S.box leaves a 0.08 mm fillet on each edge.
    o = S.box(
        c,
        x - d.W / 2 - (t + 0.01) * sin(angle),
        d.D / 2 - y + (t + 0.01) * cos(angle),
        top - depth / 2 - d.H,
        width,
        depth,
        t,
        a,
        0.46,
        0.08,
        label,
        True,
    )
    o.rotation_euler = (pi / 2, 0, angle)
