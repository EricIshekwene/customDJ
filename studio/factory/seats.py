"""Shallow liner at measured circular panel openings. Heights are estimates.
A dark reveal shows where a cap passes through the deck. It travels with
its part when reused, leaving existing dedicated bezel profiles in place.
"""

import __main__ as S
from datum import v


def reveal(dev, parent, c):
    if c["type"] not in ("button", "encoder", "rotary_switch", "knob"):
        return
    dia = v(c.get("dia"))
    ring = v(c.get("ring_dia"))
    hole = v(c.get("hole_dia"))
    target = max(hole, ring)
    if dev.id == "ddj-grv6" and c.get("lit_ring"):
        guide = c["lit_ring"]
        inner, outer = guide["inner_dia"] / 2, guide["outer_dia"] / 2
        # The matte surround is below the shoulder, and the optical ring
        # sits on the surround. Neither is a luminous sidewall on the cap.
        S.tube(
            parent,
            0,
            0,
            0.004,
            dia / 2 - 0.05,
            hole / 2,
            0.075,
            S.recess,
            84,
            "Opening liner",
        )
        S.tube(
            parent,
            0,
            0,
            0.082,
            inner,
            outer,
            0.17,
            S.gel(guide["color"]),
            96,
            "Lit surround",
        )
        return
    if dia < 1 or target <= dia + 0.45 or c.get("sector") or c.get("lit_ring"):
        return
    # Only add material beyond the existing outer molding. This also
    # preserves units with an independently modeled lit ring or shroud.
    extent = dia / 2
    for child in parent.children:
        if child.type == "MESH":
            for corner in child.bound_box:
                extent = max(
                    extent,
                    abs(child.location.x + corner[0]),
                    abs(child.location.y + corner[1]),
                )
    if ring / 2 > extent + 0.14:
        metallic = "metal" in c.get("style", "")
        S.tube(
            parent,
            0,
            0,
            0.009,
            extent - 0.05,
            ring / 2,
            0.355 if metallic else 0.118,
            S.nickel if metallic else S.poly,
            84,
            "Circular collar",
        )
        extent = ring / 2
    if hole / 2 > extent + 0.12:
        S.tube(
            parent,
            0,
            0,
            0.004,
            extent - 0.07,
            hole / 2,
            0.075,
            S.recess,
            84,
            "Opening liner",
        )
