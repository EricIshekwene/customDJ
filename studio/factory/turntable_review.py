"""Mounted review corrections. All dimensions in mm and control origins preserved."""

from math import cos, sin, tau, atan2
import __main__ as S


def spindle(p, c, w, h):
    """Match the measured hub and the two-piece CRSS12 shaft inside its clamp."""
    r = w / 2
    g = S.M._Part()
    if c.get("top_dia"):
        a = c["top_dia"] / 2
        b = c["top_h"]
        profile = [
            (r, 0.04),
            (r, h - 0.22),
            (r - 0.2, h),
            (a, h),
            (a, b - 0.34),
            (a - 0.15, b - 0.08),
            (a - 0.41, b),
        ]
    else:
        profile = [
            (r, 0.04),
            (r, h - 1.18),
            (r - 0.15, h - 0.58),
            (r - 0.46, h - 0.22),
            (r - 1.14, h),
        ]
    g.turn(profile, S.nickel, n=72, seal=True)
    S.holder("Precision spindle", p, mesh=g.mesh("Turned shaft"))


def clamp(p, c):
    # Front elevation in gallery 4. Invisible bore diameters estimated to
    # leave 0.14 mm radial clearance on both diameters of the spindle.
    stations = [(2.14, 30.68), (2.14, 19.04), (3.74, 19.04), (3.74, 14.05)]
    stations.extend(c["profile_rh"][:-1])
    g = S.M._Part()
    # Small chamfers hold the sharp profile under smooth shading.
    molded = [stations[0]]
    for (r0, z0), (r, z), (r1, z1) in zip(stations, stations[1:], stations[2:]):
        for u, v in [(r0, z0), (r, z), (r1, z1)]:
            scale = 0.16 / max(0.33, abs(u - r), abs(v - z))
            molded.append((r + (u - r) * scale, z + (v - z) * scale))
    molded.append(stations[-1])
    g.turn(molded, S.black, n=128, seal=True)
    S.holder("Stepped pressure clamp", p, mesh=g.mesh("Clamp with blind central bore"))
    # Pad fills the measured gap between the felt top and clamp underside.
    S.tube(p, 0, 0, 13.20, 7.65, 29.62, 0.85, S.rubber, 128, "Grip pad")


def target(dev, p, c, w, h):
    plx = dev.id == "plx-crss12"
    rad = (c["rod_dia"] if plx else c["post_dia"]) / 2
    collar = c.get("bezel_dia", w) / 2
    S.tube(
        p,
        0,
        0,
        0,
        rad + 0.03,
        collar,
        0.82 if plx else 3.18,
        S.black if plx else S.nickel,
        64,
        "Lamp socket",
    )
    if plx:
        travel = h - c["h_down"]
        lamp = S.holder("Lamp:" + c["id"], p, (0, 0, travel))
        lamp["travelMm"] = travel
        lamp["raised"] = True
        lamp["switch"] = "deck.target_illuminator_switch"
        g = S.M._Part()
        profile = [(rad - 0.09, -travel)]
        for j in range(55):
            z = j * (h - 1.15) / 55 - travel
            profile += [(rad, z + 0.18), (rad - 0.075, z + 0.42)]
        profile += [(rad, 0.68)]
        g.turn(profile, S.black, n=48, seal=True)
        mesh = g.mesh("Lamp column")
        for edge in mesh.edges:
            if edge.vertices[0] // 48 == edge.vertices[1] // 48:
                edge.use_edge_sharp = True
        S.holder("Ribbed post", lamp, mesh=mesh)
        S.cyl(lamp, 0, 0, 0.65, rad, 0.85, S.steel, 0.2, 72, "Brushed crown")
    else:
        travel = 0
        lamp = p
        S.cyl(p, 0, 0, 0.05, rad, h - 0.05, S.black, 0.28, 72, "Removable post")
        S.tube(p, 0, 0, 3.1, rad - 0.09, rad + 0.12, 0.68, S.steel, 60, "Lock nut")
    # Face the record instead of a particular camera. Lens plane is radial.
    q = next(u for u in dev.deck if u["id"] == "deck.platter")
    angle = atan2(c["y"] - q["y"], q["x"] - c["x"])
    for offset, r, mat in [
        (-0.32, 1.30, S.recess),
        (-0.07, 0.94, S.gel(c.get("stylus_light", c["light"]))),
    ]:
        vec = S.arms.Vector((cos(angle), sin(angle), 0))
        obj = S.cyl(
            lamp,
            vec.x * (rad + offset),
            vec.y * (rad + offset),
            h - travel - 5.42,
            r,
            0.39,
            mat,
            0.12,
            36,
            "Lamp window",
        )
        obj.rotation_euler = vec.to_track_quat("Z", "Y").to_euler()


def component(dev, p, c, w, d, h):
    name = c["id"]
    if dev.id in ("plx-crss12", "plx-1000", "reloop-rp-8000-mk2"):
        if name == "deck.spindle":
            spindle(p, c, w, h)
            return True
        if name == "deck.magvel_clamp":
            clamp(p, c)
            return True
        if name == "deck.target_illuminator" or (
            dev.id == "reloop-rp-8000-mk2" and name == "deck.stylus_light"
        ):
            target(dev, p, c, w, h)
            return True
    return False


def print_control(d, c, draw, P, text, segment, white, dim):
    return False


def wall(dev, face, mark, draw, xy, fg):
    pass
