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


def slide(dev, p, c, w, d, h):
    """Horizontal switch frames and measured lever offsets in resting state."""
    elite = dev.id == "reloop-elite"
    mic = c["id"] == "vt.mic_switch"
    lever = c.get("lever", {})
    r = lever.get("dia", 0) / 2
    S.box(p, 0, 0, 0.006, w, d, 0.17, S.recess, d / 2 if r or mic else 0.55, 0.052, "Pivot")
    if mic:
        shift = -6.1
        S.cyl(p, shift, 0, 0.12, 1.9, h - 0.12, S.steel, 0.24, 56, "Slide")
        travel = 12.2
    else:
        if elite:
            shift = lever["x"] - c["x"]
            travel = 2 * abs(shift) if shift else 6.2
        else:
            shift = c["lever_x"] - c["x"]
            travel = c["positions_x"][-1] - c["positions_x"][0]
        if r:
            S.cyl(p, shift, 0, 0.07, r, h - 0.07, S.black, 0.31, 48, "Slide")
        else:
            breadth = lever.get("w", 4.85)
            depth = lever.get("hgt", 4.95)

            def index():
                from PIL import Image, ImageDraw

                im = Image.new("RGB", (192, 192), "#202125")
                ImageDraw.Draw(im).rounded_rectangle((82, 10, 110, 182), 4, fill="#eeeeea")
                return im

            material = S.mat("Indexed switch", r=0.36, image=index)
            obj = S.box(
                p, shift, 0, 0.07, breadth, depth, h - 0.07, material, 0.43, 0.24, "Slide", True
            )
            # Only the face carries the stripe.
            for poly in obj.data.polygons:
                if poly.normal.z < 0.99:
                    for li in poly.loop_indices:
                        obj.data.uv_layers.active.data[li].uv = (0.01, 0.01)
    p["slideTravelMm"] = travel
    p["slideOffsetMm"] = shift


def mixtour_paddle(p, c, w, d, h):
    x, y, a, b = c["well"]["rect"]
    S.box(p, 0, 0, 0.01, a - x, b - y, 0.31, S.recess, 0.81, 0.13, "FX pocket")
    rocker = S.holder("FX rocker " + c["id"], p)
    start = c["top"]["y0"]
    end = c["top"]["y1"]
    width = end - start
    part = S.M._Part()
    part.mould(
        [
            (w - 1, d, 0.2),
            (w - 0.6, d - 0.9, 0.13 * h),
            (w - 0.45, d - 4.5, 0.28 * h),
            (w - 0.17, width + 2, 0.69 * h),
            (w, width + 0.7, h - 0.78),
            (w - 0.7, width, h),
        ],
        S.mat("Black chrome rocker", "26272b", 0.24, 0.62),
        0.54,
        6,
    )
    S.holder("Thumb grip", rocker, mesh=part.mesh("Paddle mould"))
    S.box(
        rocker,
        0,
        c["y"] - c["top"]["strip_y"],
        h - 0.17,
        w - 0.82,
        1.18,
        0.22,
        S.gel(c["light"]),
        0.29,
        0.08,
        "Light guide",
    )


def mixtour_dial(p, c, w, h):
    r = w / 2
    R = c.get("skirt_dia", w) / 2
    g = S.M._Part()
    g.turn(
        [
            (R - 0.53, 0.03),
            (R, 0.4),
            (R, 1.52),
            (R - 0.4, 2.0),
            (r, 2.5),
            (r, h - 1.06),
            (r - 0.36, h - 0.45),
        ],
        S.nickel,
        128,
        seal=True,
        warp=lambda i, j: -0.22 if i % 2 and j in (4, 5) else 0,
    )
    g.turn([(r - 0.46, h - 0.47), (r - 0.58, h - 0.17), (r - 0.9, h)], S.black, 96, seal=True)
    g.mould(
        [(0.64, 3.61, h - 0.15), (0.62, 3.57, h + 0.02)],
        S.gel(c.get("light") or "#2f9bff"),
        0.18,
        4,
        offset=(0, r - 2.82, 0),
    )
    S.holder("Electroplated grip", p, mesh=g.mesh("Fluted dial"))


def mixon_bar(name):
    section, base = name.split(".", 1)
    if base.startswith("fx") and (base.endswith("_arm") or base == "fx_tap"):
        return section + ".fx_key_bar_" + ("4" if base == "fx_tap" else base[2])
    return name + "_bar"


def component(dev, p, c, w, d, h):
    name = c["id"]
    if c["type"] == "switch":
        if (dev.id == "roland-dj-808" and (name == "vt.mic_switch" or c.get("positions_x"))) or (
            dev.id == "reloop-elite"
            and name.startswith("front.")
            and c.get("frame")
            and c.get("lever")
        ):
            slide(dev, p, c, w, d, h)
            return True
    if dev.id == "reloop-mixtour-pro":
        if c["type"] == "paddle_lever":
            mixtour_paddle(p, c, w, d, h)
            return True
        if c["type"] == "knob" and "electroplated" in c.get("style", ""):
            mixtour_dial(p, c, w, h)
            return True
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
    k = c["id"]
    x, y = c["x"], c["y"]
    if d.id == "reloop-buddy" and k.endswith(".loop"):
        text(x, y - 14.0, "LOOP", 2.55, 11, white)
        return True
    if d.id == "reloop-mixon-8-pro" and c.get("sublabel"):
        bar = next(
            (a for a in d.data["top_panel"]["panels_and_prints"] if a.get("id") == mixon_bar(k)),
            None,
        )
        if bar:
            x0, y0, x1, y1 = bar["rect"]
            text(
                (x0 + x1) / 2,
                (y0 + y1) / 2,
                c["sublabel"],
                min(2.2, (y1 - y0) * 0.69),
                x1 - x0 - 0.8,
                c["sublabel_color"],
            )
            return True
    if d.id == "reloop-mixtour-pro":
        if k.endswith(".eq_low"):
            import ink

            ink._rotary_scale(
                d,
                c,
                c["dia"] / 2,
                dim,
                draw,
                P,
                P(100, 0)[0] / 100,
                segment,
                d.data["top_panel"]["panels_and_prints"],
            )
            text(x, y + 10.22, c["sublabel"], 2.28, 18)
            return True
        if c["type"] == "paddle_lever":
            text(x, y + 15.76, "HOLD", 2.1, 10)
            return True
    if d.id == "roland-dj-808":
        if k == "vt.mic_switch":
            for u in (-6.1, 0, 6.1):
                draw.ellipse(P(x + u - 0.29, y - 3.46, x + u + 0.29, y - 2.88), fill=white)
            return True
        if k.endswith((".slip", ".censor")):
            text(x, y - 9.45, c["label"], 2.32, 14.1)
            text(x, y + 8.05, c["sublabel"], 2.06, 12.5, c["sublabel_color"])
            return True
        if k.endswith((".deck1", ".deck2", ".deck3", ".deck4")):
            if c.get("label"):
                text(x, y - 9.28, c["label"], 2.7, 12.4, c["legend_color"])
            text(x, y + 9.14, c["sublabel"], 2.48, 12.4, c["sublabel_color"])
            return True
    return False


def wall(dev, face, mark, draw, xy, fg):
    pass


def panels(d, marks):
    if d.id == "reloop-mixon-8-pro":
        return [
            dict(a, text_color=a["color"])
            if a.get("kind") == "printed_text" and a.get("color")
            else a
            for a in marks
        ]
    if d.id == "reloop-buddy":
        out = []
        for a in marks:
            k = a.get("id", "")
            if k in ("mixer.browse_text", "mixer.enter_text", "mixer.back_text"):
                x, y, u, v = a["rect"]
                off = 2.2 if k == "mixer.back_text" else -2.35
                delta = {"mixer.enter_text": 1.1, "mixer.browse_text": -1.1}.get(k, 0)
                a = dict(a, rect=[x + delta, y + off, u + delta, v + off])
            out.append(a)
        return out
    return marks
