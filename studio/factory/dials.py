"""Control profiles in panel millimetres. Dimensions from the individual instrument dossier."""

import os
from math import cos, tau

import mechanics as M
from datum import v

import __main__ as S


def _index(g, r, h, width=1.16):
    # White insert continues down the near edge of the crown.
    g.mould(
        [
            (width, r * 0.97, h - 0.47),
            (width, r * 0.97, h - 0.09),
            (width - 0.10, r * 0.94, h - 0.035),
            (width - 0.18, r * 0.91, h),
        ],
        S.ice,
        0.25,
        offset=(0, r * 0.48, 0),
    )


def _mixer_selector(g, r, foot, h):
    g.turn(
        [
            (foot - 0.38, 0.08),
            (foot, 0.27),
            (foot, 1.21),
            (foot - 0.28, 1.52),
            (r, 1.95),
            (r, 3.35),
            (r - 0.4, 3.71),
            (r * 0.81, 4.02),
        ],
        S.poly,
        72,
        seal=True,
    )
    g.mould(
        [
            (r * 1.13, r * 1.83, 3.42),
            (r * 1.16, r * 1.89, 4.3),
            (r * 1.09, r * 1.91, h - 2.0),
            (r * 1.05, r * 1.86, h - 0.76),
            (r * 0.987, r * 1.79, h - 0.33),
            (r * 0.91, r * 1.73, h - 0.14),
        ],
        S.black,
        1.8,
        7,
    )
    _index(g, r * 0.89, h, 1.25)
    g.mould(
        [(1.18, 0.31, h * 0.53), (1.22, 0.35, h - 0.77), (1.15, 0.28, h - 0.14)],
        S.ice,
        0.11,
        offset=(0, r * 0.932, 0),
    )


def _turned_cap():
    """Concentric lathe marks perturb the normal, independent of illumination."""
    import numpy as np
    from PIL import Image

    a = S.mat("Turned graphite", "2d2d31", 0.20, 0.85)
    tree = a.node_tree
    if tree.nodes.get("Tool path"):
        return a
    y, x = np.mgrid[-128:128, -128:128] + 0.5
    r = np.hypot(x, y)
    slope = 0.19 * np.cos(r * 1.35) + 0.052 * np.cos(r * 2.43) + 0.028 * np.sin(r * 0.39)
    normal = np.stack([x / r * slope, -y / r * slope, np.ones_like(r)], axis=2)
    normal /= np.linalg.norm(normal, axis=2, keepdims=True)
    tex = tree.nodes.new("ShaderNodeTexImage")
    tex.name = "Tool path"
    tex.extension = "EXTEND"
    tex.image = M._pack(
        "Circular cutting", Image.fromarray(np.uint8(np.rint((normal + 1) * 127.5))), True
    )
    node = tree.nodes.new("ShaderNodeNormalMap")
    node.inputs["Strength"].default_value = 0.21
    tree.links.new(tex.outputs["Color"], node.inputs["Color"])
    tree.links.new(node.outputs["Normal"], tree.nodes.get("Principled BSDF").inputs["Normal"])
    return a


def _flx(dev, p, c, w, h):
    r = w / 2
    style = c["type"]
    foot = v(c.get("skirt_dia"), w) / 2
    knurl = v(c.get("knurl_dia"), w) / 2
    ring = v(c.get("ring_dia"), 0) / 2
    encoder = style == "encoder"
    cut = encoder or c["id"].endswith("jog_feel") or ".color_" in c["id"]

    def generate():
        g = M._Part()
        if style == "rotary_switch":
            _mixer_selector(g, r, foot, h)
            return g
        if ring > knurl:
            g.turn(
                [(r - 0.2, 0.03), (ring, 0.03), (ring, 0.20), (ring - 0.18, 0.34), (r - 0.2, 0.34)],
                S.recess,
                96,
                ring=True,
            )
        # Lower shoulder runs out to the measured skirt. The large encoder
        # instead drops inside a stationary socket and has no projecting foot.
        shoulder = knurl if encoder else foot
        neck = min(2.23, 0.139 * h)
        g.turn(
            [
                (shoulder - 0.53, 0.08),
                (shoulder - 0.12, 0.16),
                (shoulder, 0.31),
                (shoulder, neck - 0.31),
                (shoulder - 0.19, neck - 0.11),
                (knurl * 0.988, neck + 0.13),
                (knurl * 0.912, neck + 0.21),
            ],
            S.poly,
            80,
            seal=True,
        )
        # Rounded longitudinal valleys. Count and relief are visual estimates.
        count = 16 if encoder else 12
        stations = [
            (knurl * 0.948, neck - 0.04),
            (knurl, neck + 0.37),
            (knurl, neck + 0.8),
            (knurl * 0.992, neck + 1.1),
            (r * 0.99, h - 1.22),
            (r * 0.984, h - 0.82),
            (r * 0.974, h - 0.62),
            (r * 0.942, h - 0.37),
            (r * 0.875, h - 0.18),
        ]
        if knurl == r:
            stations[-5:] = [
                (r * 0.913, h - 1.22),
                (r * 0.907, h - 0.82),
                (r * 0.897, h - 0.62),
                (r * 0.862, h - 0.37),
                (r * 0.811, h - 0.18),
            ]

        def groove(i, j):
            cut = (0.5 + 0.5 * cos(tau * i / 8)) ** 2
            return -cut * min(0.58, r * 0.075) * (0, 0.07, 0.58, 0.97, 1, 0.95, 0.8, 0.5, 0.05)[j]

        g.turn(
            stations, S.mat("Tactile flutes", "19191c", 0.48, 0.01), count * 8, seal=True, warp=groove
        )
        topR = stations[-1][0]
        if cut:
            al = _turned_cap()
            g.turn(
                [
                    (topR * 0.98, h - 0.26),
                    (topR * 0.972, h - 0.125),
                    (topR * 0.93, h - 0.07),
                    (topR * 0.41, h - 0.065),
                    (topR * 0.135, h - 0.061),
                ],
                al,
                84,
                seal=True,
            )
            if encoder:
                g.turn(
                    [
                        (topR * 0.984, h - 0.19),
                        (topR * 0.989, h - 0.085),
                        (topR * 0.956, h),
                        (topR * 0.937, h),
                        (topR * 0.933, h - 0.085),
                    ],
                    al,
                    84,
                    ring=True,
                )
        if not encoder:
            _index(g, topR, h)
        return g

    S.make(
        "FX selector" if style == "rotary_switch" else "Rotary " + style,
        p,
        (0, 0, 0),
        ("FLX10 profile", style, r, foot, knurl, ring, h, cut),
        generate,
        S.flat(w, w) if cut else None,
    )


_QUADRANTS = {
    "prime-2": "mixer.browse",
    "denon-dj-prime-4": "mixer.browse",
    "prime-4-plus": "mixer.browse",
    "prime-go-plus": "browse.encoder",
    "sc-live-2": "screen_pod.browse",
    "sc-live-4": "screen_pod.browse",
    "sc6000-prime": "screen_panel.browse",
}


def _skirt(dev, p, c, w, h):
    # Additional low shoulder only. The stock grip stays intact. The stepped
    # section below the projected cap is an estimate, never an extra cap lift.
    if c["id"] == _QUADRANTS.get(dev.id):
        return
    if c.get("conf", {}).get("size") not in ("drw", "photo"):
        return
    diameter = v(c.get("skirt_dia"))
    if diameter <= w + 0.45 or w < 4:
        return
    inner, outer = w / 2, diameter / 2
    style = c.get("style") or ""
    accent = c.get("skirt_color")
    luminous = "lit_ring" in style and c.get("light")
    material = S.poly
    if luminous:
        material = S.gel(c["light"])
    elif accent:
        material = S.mat("Dial shoulder " + accent, accent, 0.32, 0.64)
    elif "copper" in style:
        material = S.mat("Copper trim", "c28b51", 0.32, 0.85)
    elif "metal_skirt" in style:
        material = S.nickel
    span = outer - inner
    z = min(1.55, max(0.52, h * 0.073))
    if "ring" in style or luminous:
        z = min(z, 0.65)

    def generate():
        g = M._Part()
        lip = min(0.23, span * 0.27, z * 0.22)
        # The grip covers the mounting return at the inner radius.
        g.turn(
            [
                (inner - 0.20, 0.032),
                (outer - lip, 0.032),
                (outer - 0.03, lip * 0.60),
                (outer, lip),
                (outer, z - lip),
                (outer - lip * 0.36, z - lip * 0.4),
                (outer - lip, z),
                (inner + span * 0.25, z),
                (inner - 0.10, z - 0.09),
                (inner - 0.20, z - 0.15),
            ],
            material,
            64,
            ring=True,
        )
        return g

    S.turn(
        p,
        "Optical collar" if luminous else "Dial shoulder",
        ("Dial shoulder", inner, outer, z, material.name),
        generate,
    )


def custom(dev, p, c, w, h):
    if p.get("surface") != "top":
        return False
    if os.environ.get("DIAL_SURVEY") == "stock":
        return False
    if dev.id == "ddj-flx10":
        _flx(dev, p, c, w, h)
        return True
    if dev.id != "rane-performer":
        _skirt(dev, p, c, w, h)
    return False


# Four keys around the desktop encoders and two pairs on the sloping
# display wings. Desktop notch radii come from the individual dossiers.
# The pod notches are estimated from the top photograph, with the shoulder
# diameter serving as a hard clearance limit.
_CUT_RADIUS = {
    "prime-2": 14.2,
    "denon-dj-prime-4": 16.6,
    "prime-4-plus": 16.6,
    "prime-go-plus": 17.5,
    "sc-live-2": 16.1,
    "sc-live-4": 16.4,
    "sc6000-prime": 16.1,
}


def _browse(dev, p, c, h):
    # On Prime GO the 19.6 dimension belongs to the ribbed skirt. The
    # white light pipe and black lip continue past it. Prime 2 lists its
    # 27.4 mm outer bezel separately from the 24.97 mm inner section.
    go = dev.id == "prime-go-plus"
    chrome = dev.id in ("prime-2","denon-dj-prime-4")
    outer = 13.05 if go else 13.7 if chrome else c["skirt_dia"] * 0.5
    band = c.get("lit_band") or c.get("lit_ring") or {}
    dial = (c["skirt_dia"] if go else c["dia"]) * 0.5
    top = c.get("top_dia", 14.0) * 0.5
    white = S.gel(c.get("light") or "#eeeef2")
    cap = S.nickel if chrome else S.mat("Browse satin", "222328", 0.33, 0.14)
    rim = S.mat("Encoder knurl", "393940", 0.4)

    def generate():
        g = M._Part()
        low = band.get("inner_dia", dial * 2) * 0.5
        high = band.get("outer_dia", outer * 2 - 0.26) * 0.5
        g.turn(
            [
                (dial - 0.3, 0.04),
                (outer, 0.04),
                (outer, 0.48),
                (outer - 0.17, 0.61),
                (dial - 0.22, 0.61),
            ],
            S.poly,
            80,
            ring=True,
        )
        g.turn(
            [
                (low, 0.59),
                (high, 0.59),
                (high, 0.68),
                (high - 0.1, 0.83),
                (low + 0.12, 0.83),
                (low, 0.73),
            ],
            white,
            80,
            ring=True,
        )

        def tooth(i, j):
            return -0.74 * (0.5 + 0.5 * cos(tau * i / 7)) ** 2 * (0, 0.3, 1, 1, 0.84, 0.18, 0)[j]

        g.turn(
            [
                (dial - 0.75, 0.46),
                (dial - 0.13, 1.03),
                (dial, 1.4),
                (dial - 0.32, h * 0.59),
                (max(dial - 0.44, top + 0.07), h - 2.3),
                (top + 0.25, h - 1.25),
                (top - 0.1, h - 1.0),
            ],
            rim,
            112,
            seal=True,
            warp=tooth,
        )
        g.turn(
            [
                (top - 0.25, h - 1.6),
                (top, h - 1.45),
                (top, h - 0.94),
                (top - 0.26, h - 0.57),
                (top - 0.61, h - 0.32),
                (top * 0.75, h - 0.19),
                (top * 0.4, h - 0.054),
                (top * 0.11, h),
            ],
            cap,
            80,
            seal=True,
        )
        return g

    S.turn(p, "Browse with guide", ("Browse", dev.id), generate)


def _quad_profile(w, d, corner, x, y, cut, bevel, z):
    # Build an exact split along vertical slices. At a concave edge the
    # inward limit is a circular arc around the spindle in panel coordinates.
    from math import pi, sqrt

    r = corner - bevel
    low = []
    high = []
    for i in range(65):
        u = (w * 0.5 - bevel) * -cos(i * pi / 64)
        v = max(0.0, abs(u) - (w * 0.5 - corner))
        dy = d * 0.5 - corner + sqrt(max(0.0, r * r - v * v))
        near = max(-dy, sqrt(max(0.0, (cut + bevel) ** 2 - (abs(x) + u) ** 2)) - abs(y))
        if near >= dy:
            raise ValueError("Browse cut leaves no material")
        xx = u if x > 0 else -u
        low.append((xx, near if y > 0 else -dy, z))
        high.append((xx, dy if y > 0 else -near, z))
    if x < 0:
        low.reverse()
        high.reverse()
    return low + high[::-1]


def _face(g, loop, mat, reverse=False):
    # Avoid triangulating a concave cap via a fan through its removed corner.
    for i in range(len(loop) // 2 - 1):
        q = (loop[i], loop[i + 1], loop[-2 - i], loop[-1 - i])
        g.face(q[::-1] if reverse else q, mat)


def _key(dev, p, c, w, d, h, center, key):
    from PIL import Image, ImageDraw

    # World Z projection of cap heights was already handled by the housing.
    # Convert only the base displacement back into the inclined face plane.
    x = c["x"] - center["x"]
    y = (center["y"] - c["y"]) / cos(p.rotation_euler.x)
    corner = c.get("corner_r", 1.35)
    cut = _CUT_RADIUS[dev.id]
    base = c.get("cap_color") or "#1b1c21"
    dark = S.mat("Browse key " + base, base, 0.49)
    cap = dark
    if dev.id.startswith(("prime-", "denon-dj-prime-")):

        def graphic():
            import ink

            W, H = round(w * 15), round(d * 15)
            im = Image.new("RGB", (W, H), base)
            dr = ImageDraw.Draw(im)
            u = W * (0.31 if x < 0 else 0.69)
            color = c.get("light") or "#f4f4f6"
            if y > 0:
                ink.lettering(
                    dr, (u, 0.255 * H), "BACK" if key == "back" else "FWD", color, 0.17 * H, 0.47 * W
                )
            else:
                s = -1 if x < 0 else 1
                ink.lettering(dr, (u, 0.796 * H), "LOAD", color, 0.17 * H, 0.47 * W)
                dr.polygon(
                    [(u - s * 22, 0.476 * H), (u - s * 22, 0.634 * H), (u + s * 22, 0.555 * H)], color
                )
            return im

        cap = S.mat("Browse label " + key, r=0.46, image=graphic, glow=0.14)
    g = M._Part()
    levels = [
        (0.105, 0.032),
        (0.0, 0.18),
        (0.0, h - 0.28),
        (0.085, h - 0.13),
        (0.22, h - 0.04),
        (0.31, h),
    ]
    last = None
    for bevel, z in levels:
        loop = g.loop(_quad_profile(w, d, corner, x, y, cut, bevel, z))
        if last is not None:
            g.wall(last, loop, dark, False)
        else:
            _face(g, loop, dark, True)
        last = loop
    if dev.id == "prime-2":
        inset = g.loop(_quad_profile(w, d, corner, x, y, cut, 0.88, h))
        g.wall(last, inset, S.ice, False)
        last = inset
    _face(g, last, cap)
    obj=S.holder("Curved key", p, mesh=g.mesh("Key " + key, (w, d)))
    if dev.id.startswith(("prime-", "denon-dj-prime-")):
        obj["printSurface"]="integral"


def _legend(p, text, delta, length, size=2.17):
    """Fixed silk on the wing. Keep the writing out of moving key subtrees."""
    import bpy
    from mathutils import Vector

    label = bpy.data.curves.new("Wing silk", "FONT")
    label.body = text
    label.size = size * 1.4
    label.align_x = "CENTER"
    label.align_y = "CENTER"
    label.resolution_u = 3
    label.extrude = 0.008
    src = bpy.data.objects.new("Ink master", label)
    S.scene.collection.objects.link(src)
    bpy.context.view_layer.update()
    factor = min(1.0, length / max(src.dimensions.x, 0.01))
    mesh = bpy.data.meshes.new_from_object(src.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(src, do_unlink=True)
    bpy.data.curves.remove(label)
    mesh.materials.append(S.ice)
    pos = p.location + p.rotation_euler.to_matrix() @ Vector((0, delta, 0.023))
    obj = S.holder("Wing print " + text, bpy.data.objects.get("Chassis") or S.root, pos, mesh)
    obj.rotation_euler = p.rotation_euler.copy()
    obj.scale.x = factor


def quadrant(dev, p, c, w, d, h):
    if dev.id == "rane-seventy":
        import seventy

        if seventy.control(dev, p, c, w, d, h):
            return True
    if os.environ.get("DIAL_SURVEY") == "stock" or p.get("surface") != "top":
        return False
    if (dev.id, c["id"]) in {("rane-four", "mixer.fx_joystick"), ("rane-seventy", "fx.beat")}:
        import small_stick

        small_stick.build(p, w, h)
        return True
    # Bespoke chrome grips bypass dial() later in the factory. Keep their
    # stock profiles and add the same low mounting return used elsewhere.
    if (dev.id, c["id"]) in {
        ("cdj-3000", "right.vinyl_speed"),
        ("cdj-3000", "right.jog_adjust"),
        ("djm-s11", "mixer.filter_1"),
        ("djm-s11", "mixer.filter_2"),
    }:
        _skirt(dev, p, c, w, h)
        return False
    center = _QUADRANTS.get(dev.id)
    if not center:
        return False
    if c["id"] == center:
        _browse(dev, p, c, h)
        if dev.id == "sc6000-prime":
            _legend(p, "SELECT / ZOOM", -18, 27.0)
            _legend(p, "•  LOAD", -23, 17.0, 1.62)
            _legend(p, "••  INST. DOUBLES", -26.6, 23.0, 1.62)
        return True
    section, _, key = c["id"].rpartition(".")
    if section != center.split(".")[0] or key not in ("back", "fwd", "load_left", "load_right"):
        return False
    pivot = next(v for v in dev.deck if v["id"] == center)
    _key(dev, p, c, w, d, h, pivot, key)
    if not dev.id.startswith(("prime-", "denon-dj-prime-")):
        if key in ("back", "fwd"):
            _legend(p, key.upper(), d * 0.5 + 3.26, w - 0.85)
        else:
            _legend(p, "< LOAD" if key == "load_left" else "LOAD >", -d * 0.5 - 3.23, w - 0.4, 1.8)
    return True
