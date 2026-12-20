"""FLX10 I/O and enclosure. Dimensions are in mm in the factory coordinate frame.

Rear ports use the outside view, so their local +X runs toward the left deck.
Local +Y is up. The housing cutouts and all component roots share the same
survey, including the corrected USB centers in flx-measures.json.
"""

import __main__ as S
import bpy
import mechanics as M
from math import cos, sin, pi, tau
from PIL import Image, ImageDraw


def legends(dev, face):
    # Reconstruct the connector strip from the measured p58 frame outlines.
    # Coordinates for rear ink and mounting fasteners use the rear view.
    scale = 8
    bg = "#19191c"
    light = "#dddde0"
    ink = "#131317"
    image = Image.new("RGB", (round(dev.W * scale), round(dev.H * scale)), bg)
    draw = ImageDraw.Draw(image)

    def at(x, y):
        return round(x * scale), round((dev.H - y) * scale)

    def label(x, y, s, h=3.25, w=32, color=light):
        S.ink.lettering(draw, at(x, y), s, color, h * scale, w * scale)

    def line(pts):
        draw.line([at(*p) for p in pts], fill=light, width=3)

    def circle(x, y, r):
        draw.ellipse((*at(x - r, y + r), *at(x + r, y - r)), outline=light, width=3)

    if face == "front":
        label(309.3, 32.1, "PHONES", 3.5, 19)
        return image
    for a in dev.data["rear_panel"]["prints"]:
        kind = a["kind"]
        if kind not in ("recess", "printed_frame", "printed_box"):
            continue
        x, y, u, v = a["rect_xz_rear_view"]
        # p58 path 431 divides the booth at 207.4. The older print
        # setting of 197.5 crossed the master left RCA socket.
        if x == 197.5:
            x = 207.4
        if u == 197.5:
            u = 207.4
        rect = (*at(x, v), *at(u, y))
        edge = kind == "printed_frame"
        col = a["color"]
        draw.rounded_rectangle(
            rect, radius=a["r"] * scale, fill=None if edge else col, outline=col, width=3
        )
        if a.get("text"):
            center = {"DMX": 467.15, "MIC": 578.3}.get(a["text"], (x + u) / 2)
            label(center, (y + v) / 2, a["text"], 3.61, 9 if a["text"] == "DMX" else 27, ink)
    # Dot field under the latching XLR, line/ground symbols, power mark.
    for i in range(18):
        for j in range(19):
            x, y = 442.4 + i * 1.65 + (j % 2) * 0.65, 11.55 + j * 1.52
            draw.ellipse((*at(x - 0.2, y + 0.2), *at(x + 0.2, y - 0.2)), fill="#9c9ca0")
    label(86.5, 39.2, "K", 2.8, 6)
    line([(85, 37.6), (85, 40.6), (88, 40.6), (88, 37.6), (85, 37.6)])
    circle(86.5, 41.1, 0.8)
    for x, t in [(112, "R"), (164, "L"), (215, "R"), (238, "L")]:
        label(x, 34, t, 2.8)
    label(228, 37.6, "BALANCED", 3)
    label(268.4, 33.7, "SIGNAL", 3.45)
    label(268.4, 30.3, "GND", 3.45)
    line([(268.4, 17), (268.4, 12), (265.9, 12), (270.9, 12)])
    for i in [265.9, 268.4, 270.9]:
        line([(i, 12), (i - 0.85, 10.4)])
    for x, t in [
        (308.65, "LINE / PHONO"),
        (341.65, "LINE"),
        (374.69, "LINE"),
        (407.75, "LINE / PHONO"),
    ]:
        label(x, 37.7, t, 3.0)
        for u, v in [(-10, "R"), (10, "L")]:
            label(x + u, 34, v, 2.75)
    for x in (286.14, 430.51):
        label(x, 27.85, "LINE  PHONO", 2.45, 16)
        for y in (-1, 1):
            circle(x + y * 1.5, 26.1, 0.28)
    line([(171.1, 40.9), (171.1, 10.5)])
    label(179, 34, "R", 2.8)
    label(201.1, 34, "L", 2.8)
    draw.rectangle((*at(141.2, 11.5), *at(164, 9.3)), fill="#1f1f21")
    for x, t in [(167.2, "1"), (203.65, "2")]:
        draw.rounded_rectangle((*at(x - 2.1, 39.6), *at(x + 2.1, 35.4)), radius=4, fill=light)
        label(x, 37.5, t, 3.9, 4, ink)
    label(148.4, 13.6, "1 GND", 2.65, 10)
    label(152, 10.6, "3 COLD   2 HOT", 2.7, 19)
    for x, t in [(486.67, "B"), (506.54, "A")]:
        label(x, 34, t, 5.4)
    label(564, 37.8, "MIC 2", 3.15)
    label(564, 33.1, "BALANCED", 2.95)
    label(597, 13.8, "MIC 1      BALANCED", 2.95)
    circle(635.6, 35, 1.85)
    draw.rectangle((*at(634.75, 38), *at(636.45, 36.0)), fill=bg)
    line([(635.6, 37.35), (635.6, 35.2)])
    label(657.5, 41.6, "DC IN", 3.7)
    label(677.9, 35.4, "12 V", 3.2)
    for x, sign in [(658.9, "−"), (668.9, "+")]:
        circle(x, 35.4, 1.65)
        label(x, 35.4, sign, 2.3, 3)
    line([(660.55, 35.4), (662.9, 35.4)])
    circle(663.94, 35.4, 1.05)
    line([(663.94, 35.4), (667.25, 35.4)])
    return image


def profile(x, y, w, d, r, z, n=6):
    for j, (a, b) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for k in range(n + 1):
            t = pi * 0.5 * (j + k / n)
            yield x + a * (w * 0.5 - r) + r * cos(t), y + b * (d * 0.5 - r) + r * sin(t), z


def frame(parent, name, sections, material):
    g = M._Part()
    loops = [g.loop(profile(0, 0, w, h, r, z)) for w, h, r, z in sections]
    for a, b in zip(loops, loops[1:] + loops[:1]):
        g.wall(a, b, material, False)
    return S.holder(name, parent, mesh=g.mesh(name))


def subtract(target, tool):
    bpy.context.view_layer.update()
    # A pair of female XLRs shares one uncut dielectric in the factory
    # mesh cache. Apply each socket’s drilling to its own isolated copy.
    if target.data.users > 1 or target.data in S.cache.values():
        target.data = target.data.copy()
    modifier = target.modifiers.new("Openings", "BOOLEAN")
    modifier.object = tool
    modifier.operation = "DIFFERENCE"
    modifier.solver = "EXACT"
    with bpy.context.temp_override(object=target, active_object=target):
        bpy.ops.object.modifier_apply(modifier=modifier.name)
    mesh = tool.data
    bpy.data.objects.remove(tool, do_unlink=True)
    bpy.data.meshes.remove(mesh)


def wall_body(d, c, finish):
    # Molded horizontal reveals step around the front mixer and go across
    # the rear above/below the connector fields. All four walls share radii.
    g = M._Part()
    prior = None
    last = 0
    stations = [(z, a, 0) for z, a in reversed(d.m["base_chamfer_mm"]["profile_z_inset"])]
    for h, j in [(20.15, 1), (44.05, 2)]:
        stations.extend(
            (h + v, s, j)
            for v, s in [
                (-0.85, 0),
                (-0.69, 0.11),
                (-0.5, 0.79),
                (-0.32, 0.96),
                (0.37, 0.96),
                (0.53, 0.75),
                (0.7, 0.13),
                (0.85, 0),
            ]
        )
    stations.extend([(d.H - d.t - 0.62, 0, 0), (d.H - d.t - 0.21, 0.17, 0), (d.H - d.t, 0.51, 0)])
    groove = S.mat("Shell reveal", "0d0d10", 0.62)
    for z, inset, section in stations:
        pts = []
        for idx, (x, y, h) in enumerate(
            profile(0, 0, d.W - 2 * inset, d.D - 2 * inset, d.radius, z - d.H, n=12)
        ):
            pts.append((x, y, h))
            if idx == 12:
                for a in (349, 347, 339, 336, -336, -339, -347, -349):
                    mix = max(0, min(1, (347 - abs(a)) / 8))
                    if section:
                        level = h + mix * (-12.37 if section == 1 else 2.58)
                    else:
                        level = h - mix * (z - 2) * 0.54 if z < 11 else h
                    pts.append((a * (1 - inset / 350), y, level))
            if idx == 38:
                for a in (-112.27, -103.4, 103.4, 112.27):
                    level = (
                        h + (3.95 if section == 1 else -2.05 if section == 2 else 0)
                        if abs(a) < 110
                        else h
                    )
                    pts.append((a, y, level))
        ring = g.loop(pts)
        if prior:
            g.wall(prior, ring, groove if inset + last >= 1.3 and section else finish, False)
        else:
            g.face(ring[::-1], finish)
        prior, last = ring, inset
    g.face(prior, finish)
    return S.holder("Moulded lower housing", c, mesh=g.mesh("Profiled pan"))


def housing_cutouts(d, c, pan):
    cutters = M._Part()
    # Vertical handholds on both ends. The transition is a 7 mm ramp
    # from the shoe line into the grip roof, as seen in both end views.
    for sign in (-1, 1):
        cutters.mould(
            [(43, 123, -2), (43, 123, 10.5), (43, 111, 16.45), (43, 109, 17)],
            S.black,
            2.5,
            6,
            (sign * (d.W / 2 - 9), -0.66, -d.H),
        )
    for face, q in d.ctrls:
        if face == "top":
            continue
        n = q["id"]
        if q["type"] != "socket":
            continue
        x = q["x"] - d.W / 2
        y = (-1 if face == "front" else 1) * d.D / 2
        z = q["z"] - d.H
        if q["style"] == "usb_c":
            cutters.mould(
                [(17.34, 11.75, -2), (17.34, 11.75, 6.35)], S.poly, 0.61, 6, (x, y, z), pi / 2
            )
        elif q.get("dia"):
            rad = q["dia"] * 0.44
            if n == "rear.dmx_out":
                rad = 8.42
            cutters.turn(
                [(rad, -1.7), (rad, 6.7)],
                S.poly,
                n=48,
                seal=True,
                origin=(x, y, z),
                axis=(0, 1 if face == "front" else -1, 0),
            )
    # Small bores in the underside, registered from the oblique base photograph.
    holes = [
        (75, 50),
        (329, 51),
        (484, 53),
        (655, 55),
        (845, 53),
        (52, 141),
        (335, 163),
        (825, 161),
        (587, 203),
        (444, 239),
        (278, 314),
        (588, 325),
        (63, 349),
        (800, 378),
        (124, 445),
        (201, 446),
        (684, 450),
        (761, 450),
        (60, 475),
        (304, 463),
        (581, 464),
        (824, 473),
    ]
    for u, v in holes:
        x = (445 - u) * 0.851
        y = min(180, d.D / 2 - (v - 37) * 0.861)
        cutters.turn(
            [(4.25, -1), (4.25, 2.06), (3.73, 2.74), (3.73, 8.5)],
            S.black,
            n=24,
            seal=True,
            origin=(x, y, -d.H),
        )
        head = S.holder("Base screw well", c, (x, y, 7.8 - d.H))
        head.rotation_euler.x = pi
        S.screw(head, 0, 0, 0, 3.24)
    subtract(pan, S.holder("Bare housing negatives", c, mesh=cutters.mesh("Wall and base negatives")))
    # Per-loop UVs prevent front and rear graphics bleeding onto the bore walls.
    mesh = pan.data
    old = len(mesh.materials)
    for face in ["front", "rear"]:
        mesh.materials.append(
            S.mat("Silkscreen • " + face.title(), r=0.56, m=0.08, image=lambda: legends(d, face))
        )
    uv = mesh.uv_layers.new(name="Face print")
    for f in mesh.polygons:
        if abs(f.center.y) < d.D * 0.5 - 0.12 or abs(f.normal.y) < 0.97:
            continue
        sign = 1 if f.center.y < 0 else -1
        f.material_index = old + int(sign == -1)
        for i in f.loop_indices:
            x, y, z = mesh.vertices[mesh.loops[i].vertex_index].co
            uv.data[i].uv = (0.5 + sign * x / d.W, 1 + z / d.H)
    for sign in (-1, 1):
        for u in (12.8, 18, 23.2):
            S.box(
                c,
                sign * (d.W / 2 - u),
                -0.66,
                15.36 - d.H,
                2.15,
                87.3,
                1.68,
                S.rubber,
                0.76,
                0.29,
                "Hand grip rib",
            )
    # An unbranded rating patch tracks the size and position on the base.
    S.box(c, -15, 98, 1.93 - d.H, 192, 90, 0.07, S.poly, 1.4, 0.015, "Identification patch")


def shell(dev, c, finish):
    if dev.id != "ddj-flx10":
        return False
    pan = wall_body(dev, c, finish)
    housing_cutouts(dev, c, pan)
    panel = S.holder("Panel fasteners", c, (dev.W / 2, dev.D / 2, -dev.H))
    panel.rotation_euler = (pi / 2, 0, pi)
    for x, z, r in [
        (103.26, 21, 3.24),
        (253.65, 21, 3.24),
        (527.25, 20.89, 3.1),
        (486.67, 24.27, 2.36),
        (506.54, 24.27, 2.36),
    ]:
        phillips(panel, x, z, 0.12, r)
    for x in [189.3, 308.71, 341.77, 374.83, 407.88]:
        S.box(panel, x, 25.48, -0.09, 4.61, 11.19, 0.41, S.poly, 1.62, 0.1, "RCA pair clamp")
        phillips(panel, x, 29.45, 0.23, 2.78)
    return True


def phillips(p, x, y, z, r=2.65, bright=False):
    head = S.holder("Recessed machine screw", p, (x, y, z))
    S.cyl(head, 0, 0, -0.34, r + 0.12, 0.49, S.recess, 0.14, 32, "Washer")
    S.cyl(head, 0, 0, 0.12, r, 0.88, S.steel if bright else S.poly, 0.36, 44, "Screw crown")
    for j in range(2):
        S.box(
            head, 0, 0, 1, r * 1.14, 0.54, 0.036, S.recess, 0.1, 0.012, "Cross socket"
        ).rotation_euler.z = (j * pi / 2)


def socket_gold():
    return S.mat("Plated brass", "ecc269", 0.19, 0.84)


def phone(p, q):
    size = q["dia"] / 2
    bore = 1.75 if "3_5" in q["style"] else 3.175
    front = q["surface"] == "front"
    gold = "gold" in q["style"]
    S.cyl(p, 0, 0, -6.1, size * 0.8, 0.32, S.recess, n="Open well shadow")
    S.tube(p, 0, 0, -5.85, bore, bore + 0.62, 6.0, S.poly, 56, "Insulating enamel")
    S.tube(p, 0, 0, -0.12, bore + 0.09, size, 0.71, S.recess, 64, "Recessed socket face")
    S.tube(
        p,
        0,
        0,
        0.29,
        bore,
        size * 0.86 if front else 4.42,
        0.49,
        socket_gold() if gold else S.black,
        72,
        "Jack lip",
    )
    if not front:
        S.tube(p, 0, 0, 0.41, 4.65, 5.77, 0.3, S.black, 6, "Locking nut")
    S.tube(p, 0, 0, -2.47, bore - 0.14, bore + 0.25, 0.83, S.brass, 48, "Sleeve contact")


def rca(p, q):
    # DRI1822D p58 paths 734–741, outside diameter 11.12, contact ID 4.03.
    red = "red" in q["style"]
    material = S.mat("Insulating red", "b20a1d", 0.49) if red else S.ice
    S.cyl(p, 0, 0, -5.84, 3.84, 0.17, S.recess, n="Line well")
    S.tube(p, 0, 0, -0.16, 3.91, 5.55, 0.88, S.poly, 44, "Clamping collar")
    S.tube(p, 0, 0, 0.37, 3.26, 4.99, 0.62, S.black, 44, "Socket face")
    S.tube(p, 0, 0, -2.02, 3.21, 4.06, 8.86, socket_gold(), 64, "RCA plated barrel")
    S.tube(p, 0, 0, -4.81, 2.015, 3.234, 11.49, material, 48, "Insulation")
    S.tube(p, 0, 0, -4.55, 1.69, 2.02, 10.4, S.brass, 40, "Signal contact")


def xlr(p, q):
    # The stereo outputs use exposed three-pin sockets with diagonal ears.
    S.tube(p, 0, 0, -0.24, 8.32, 11.01, 1.38, S.poly, 80, "XLR flange")
    S.tube(p, 0, 0, -6.18, 7.465, 8.98, 7.87, S.black, 88, "XLR shield")
    S.tube(p, 0, 0, 1.05, 8.6, 10.44, 0.46, S.black, 80, "Output barrel")
    S.cyl(p, 0, 0, -6.29, 8.2, 0.49, S.poly, n="Insulator")
    for x, y in [(-9.8, 9.8), (9.86, -9.86)]:
        S.cyl(p, x, y, -0.18, 3, 1.22, S.poly, n="Diagonal mounting ear")
        phillips(p, x, y, 1, 2.45)
    for x, y in [(-4.04, 0.03), (4.04, 0.03), (0, -3.91)]:
        S.cyl(p, x, y, -5.8, 1.29, 1.49, S.black, n="Pin collet")
        S.cyl(p, x, y, -4.8, 0.92, 6.28, socket_gold(), 0.27, 32, "Balanced contact")


def dmx(p):
    S.tube(p, 0, 0, -0.19, 8.12, 10.95, 1.65, S.poly, 72, "DMX body")
    S.tube(p, 0, 0, -4.18, 7.97, 9.42, 6.95, S.black, 88, "DMX shell")
    S.tube(p, 0, 0, 1.24, 9.35, 10.12, 0.59, S.black, 76, "Retaining collar")
    for x, y in [(-9.86, 10.01), (9.94, -9.79)]:
        S.cyl(p, x, y, -0.17, 3, 1.48, S.poly, n="Mounting ear")
        phillips(p, x, y, 1.19, 2.51)
    # Drill all three contact passages in the insert. A blind moulded
    # contact sleeve and its dark floor are separate from the shared face.
    insert = S.cyl(
        p, 0, 0, -5.86, 7.04, 7.79, S.mat("DMX dielectric", "292a2c", 0.54), 0.26, 72, "DMX insulator"
    )
    holes = M._Part()
    for x, y in [(-4.1, 0.15), (4.08, 0.15), (0, -3.87)]:
        holes.turn(
            [(1.62, -6.1), (1.62, 1.67), (1.85, 1.91), (1.85, 3)],
            S.poly,
            n=32,
            seal=True,
            origin=(x, y, 0),
        )
        S.tube(p, x, y, -5.66, 1.29, 1.625, 5.9, S.black, 32, "DMX female terminal")
        S.tube(p, x, y, -4.14, 1.25, 1.37, 1.03, S.brass, 24, "Contact spring")
    subtract(insert, S.holder("Core pins", p, mesh=holes.mesh("DMX bores")))
    S.cyl(p, 0, 0, -6.24, 8, 0.39, S.recess, n="Insulator back")
    S.box(p, 0.09, 11.6, -0.12, 7.55, 5.87, 1.91, S.poly, 1.61, 0.3, "Latch housing")
    S.box(p, 0.09, 13, 1.52, 6, 3.81, 2.37, S.steel, 0.91, 0.19, "Latch spring")
    S.box(
        p,
        0.09,
        13.63,
        3.37,
        9.95,
        4.94,
        1.19,
        S.mat("Cast release", "d0d1ce", 0.47, 0.53),
        2.36,
        0.31,
        "Latch release",
    )
    for u in range(-3, 4):
        S.box(p, u, 13.6, 4.52, 0.31, 2.01, 0.2, S.steel, 0.13, 0.08, "Latch grip")


def usb(p):
    # Lip, aperture and contact tongue are three concentric obrounds.
    frame(
        p,
        "USB cable recess",
        [
            (17.44, 11.92, 0.58, -4.96),
            (17.44, 11.92, 0.58, 0.19),
            (17.12, 11.61, 0.52, 0.29),
            (13.47, 8.01, 0.53, -1.29),
            (9.21, 3.35, 1.46, -1.32),
            (9.21, 3.35, 1.46, -4.95),
        ],
        S.black,
    )
    frame(
        p,
        "USB-C shield",
        [
            (9.38, 3.51, 1.6, -5.77),
            (9.38, 3.51, 1.6, -0.68),
            (9.2, 3.31, 1.56, -0.56),
            (8.19, 2.32, 1.13, -0.56),
            (8.19, 2.32, 1.13, -5.77),
        ],
        S.steel,
    )
    S.box(p, 0, 0, -6.15, 10, 4.91, 0.46, S.recess, 0.85, 0.08, "USB body")
    S.box(p, 0, 0, -5.76, 6.52, 0.95, 4.3, S.poly, 0.32, 0.12, "Reversible tongue")
    for j in range(12):
        for sign in [-1, 1]:
            S.box(
                p,
                (j - 5.5) * 0.5,
                sign * 0.477,
                -3.68,
                0.18,
                0.063,
                1.98,
                S.brass,
                0.03,
                0.02,
                "Reversible contact",
            )


def power(p, q):
    S.box(p, 0, 0, -0.26, 16.1, 11.79, 0.66, S.recess, 1.35, 0.16, "Power bezel")
    for sign in [-1, 1]:
        S.box(p, sign * 7.19, 0, 0.14, 1.6, 12.85, 1.45, S.poly, 0.63, 0.31, "Side stop")
    S.box(p, 0, 0, 0.25, 12, 8.52, 1.47, S.black, 0.84, 0.28, "Switch carrier")
    S.box(p, 0, 0, 1.23, 11, 7.6, q["protrude"] - 1.23, S.rubber, 0.72, 0.17, "Rubber actuator")


def cord_hook(p):
    # The cable passes under the top jaw. Do not fill the channel.
    S.box(p, 0, 0, -0.16, 17.1, 18.41, 1.2, S.black, 1.8, 0.39, "Hook base")
    S.box(p, 0, -5.2, 0.83, 15.89, 7.53, 7.12, S.poly, 0.96, 0.42, "Cord post")
    g = M._Part()
    for k, (y, w, z) in enumerate(
        [
            (-2.4, 16.8, 7.24),
            (-1.55, 16.8, 9.15),
            (2.4, 16.65, 9.15),
            (8.3, 12.38, 9.04),
            (8.91, 11.3, 8.63),
        ]
    ):
        loop = g.loop([(-w / 2, y, 5.97), (-w / 2, y, z), (w / 2, y, z), (w / 2, y, 5.97)])
        if k:
            g.wall(prev, loop, S.black, False)
        else:
            g.face(loop[::-1], S.black)
        prev = loop
    g.face(loop, S.black)
    S.holder("Keeper", p, mesh=g.mesh("Cable retainer"))
    S.box(p, 0, -6.26, 6.53, 15.13, 4.84, 1.6, S.black, 1.09, 0.25, "Screw seat")
    phillips(p, 0, -5.71, 8.124, 2.87)


def control(dev, p, c, w, d, h):
    if dev.id != "ddj-flx10" or p["surface"] == "top":
        return False
    key = c.get("style", "")
    if key.startswith("jack"):
        phone(p, c)
    elif key.startswith("rca"):
        rca(p, c)
    elif key == "usb_c":
        usb(p)
    elif key == "xlr_male":
        xlr(p, c)
    elif key == "xlr_female":
        dmx(p)
    elif key == "combo":
        # The mixer insert from the Performer study is mechanically shared.
        S.ports._combo_insert(p)
        S.tube(p, 0, 0, -0.22, 9.64, 12.09, 1.49, S.poly, 80, "Combo flange")
        S.tube(p, 0, 0, -5.4, 8.07, 10.51, 9.04, S.black, 80, "Combo shell")
        S.cyl(p, 0, 0, -6.05, 9.11, 0.67, S.recess, n="Contact well")
        for x, y in [(-10.05, 11.49), (10.18, -11.44)]:
            S.cyl(p, x, y, -0.16, 3.57, 1.41, S.poly, n="Mounting ear")
            phillips(p, x, y, 1.18, 2.86)
    elif key == "ground":
        S.tube(p, 0, 0, 0, 2.11, 4.35, 1.14, S.black, 48, "Earth mount")
        S.cyl(p, 0, 0, 0.39, 2.27, 4.41, S.steel, n="Binding post")
        for j in range(7):
            S.tube(p, 0, 0, 1.08 + j * 0.43, 2.13, 2.54, 0.27, S.nickel, 32, "Thread")
        S.cyl(p, 0, 0, 4.33, 4.34, 1.66, S.steel, 0.57, 64, "Earth screw")
        for t in (0, pi * 0.5):
            S.box(
                p, 0, 0, 5.96, 3.4, 0.55, 0.04, S.recess, 0.16, 0.01, "Cross drive"
            ).rotation_euler.z = t
    elif key == "dc":
        S.tube(p, 0, 0, -0.26, 5.6, 7.19, 0.84, S.poly, 56, "Adapter relief")
        S.tube(p, 0, 0, -5.93, 3.51, 5.85, 6.91, S.black, 56, "Barrel insulator")
        S.tube(p, 0, 0, 0.57, 3.49, 4.47, 0.65, S.nickel, 56, "DC collar")
        S.cyl(p, 0, 0, -6, 5, 0.78, S.recess, n="Adapter back")
        S.cyl(p, 0, 0, -5.38, 1.01, 5.92, S.steel, 0.28, 36, "DC center pin")
    elif key == "slide":
        S.box(p, 0, 0, -0.17, w, d, 0.52, S.recess, 0.53, 0.1, "Slide slot")
        S.box(p, 1.29, 0, 0.24, 2.87, 3.57, 1.47, S.black, 0.18, 0.09, "Input selector")
        for i in range(-2, 3):
            S.box(p, 1.29 + 0.48 * i, 0, 1.59, 0.28, 3.06, 0.41, S.poly, 0.13, 0.08, "Slide grip")
    elif key == "kensington":
        S.box(p, 0, 0, -0.11, w, d, 0.18, S.recess, 0.38, 0.036, "Security slot")
        frame(
            p,
            "Slot edging",
            [
                (w, d, 0.38, 0.04),
                (w, d, 0.38, 0.21),
                (w - 0.47, d - 0.47, 0.25, 0.21),
                (w - 0.47, d - 0.47, 0.25, 0.04),
            ],
            S.poly,
        )
    elif c["type"] == "cord_hook":
        cord_hook(p)
    elif c["id"] == "rear.power":
        power(p, c)
    else:
        return False
    return True
