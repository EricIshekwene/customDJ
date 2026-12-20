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


def quadrant(dev, p, c, w, d, h):
    return False
