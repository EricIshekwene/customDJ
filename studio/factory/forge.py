"""Blender assemblies for the dossier library. All local construction is in mm."""

import sys, json, os, struct, traceback
from math import pi, sin, cos, tau
from datum import Device, OUT, HERE, ORDER, PRIMARY, v, size, slot
import ink, idle_screen, sc6m, sc5
import review_fit, turntable_review, mk3_review, mixer250

sys.path.insert(0, str(HERE.parent / "model"))
import bpy, numpy as np
import mechanics as M, controls as C, ports
import club, surfaces, flx_housing, dials, io_housing
import arms, housings, service_bays, four as r4
from ink import color


def holder(n, p=None, xyz=(0, 0, 0), mesh=None):
    o = bpy.data.objects.new(n, mesh)
    scene.collection.objects.link(o)
    o.location = xyz
    o.parent = p
    if mesh is None:
        o.empty_display_size = 2
    return o


def mat(n, color="ffffff", r=0.5, m=0.0, glow=0, image=None, grain=False):
    # Three inserts material names into a single-line shader directive.
    # Preserve intentional line breaks only in the drawn artwork.
    n = n.replace("\r", "_CR_").replace("\n", "_NL_")
    if n in bpy.data.materials:
        return bpy.data.materials[n]
    a = bpy.data.materials.new(n)
    a.use_nodes = True
    tree = a.node_tree
    p = tree.nodes.get("Principled BSDF")
    a.diffuse_color = M._linear(color.strip("#"))
    p.inputs["Base Color"].default_value = a.diffuse_color
    p.inputs["Metallic"].default_value = m
    p.inputs["Roughness"].default_value = r
    if image:
        tex = tree.nodes.new("ShaderNodeTexImage")
        tex.image = M._pack(n.replace("/", "_").replace("\\", "_").replace(":", "-")[:56], image())
        tex.extension = "EXTEND"
        tex.location = (-700, 370)
        tree.links.new(tex.outputs["Color"], p.inputs["Base Color"])
    if glow:
        if image:
            tree.links.new(tex.outputs["Color"], p.inputs["Emission Color"])
        else:
            p.inputs["Emission Color"].default_value = a.diffuse_color
        p.inputs["Emission Strength"].default_value = glow
    return a


def stock():
    global black, recess, shell, rubber, steel, nickel, brass, poly, ice, led
    black = mat("Anodized graphite", "191a1e", 0.48, 0.31)
    recess = mat("Shadow well", "06070a", 0.88)
    shell = mat("Cast end rails", "212228", 0.5, 0.18, grain=True)
    rubber = mat("Moulded TPE", "131419", 0.73)
    steel = mat("Satin steel", "d0d4dc", 0.26, 0.87)
    nickel = mat("Jack sleeve", "bcc1c5", 0.19, 0.92)
    brass = mat("Gold contact", "d1a65c", 0.25, 0.8)
    poly = mat("Black PBT", "111217", 0.38)
    ice = mat("Ivory", "eceef3", 0.4)
    led = mat("Cobalt", "357efa", 0.29, 0.07, 0.46)


def uvMap(mesh, func):
    uv = mesh.uv_layers.new(name="UVMap")
    pts = [func(v.co) for v in mesh.vertices]
    for l in mesh.loops:
        uv.data[l.index].uv = pts[l.vertex_index]


def flat(w, d):
    return lambda p: (p.x / w + 0.5, p.y / d + 0.5)


cache = {}


def make(n, p, loc, key, fn, uv=None):
    if key not in cache:
        mesh = fn().mesh(n)
        if uv:
            uvMap(mesh, uv)
        cache[key] = mesh
    return holder(n, p, loc, cache[key])


def shoulder(w, d, h, radius, bevel):
    r = min(w * 0.498, d * 0.498, radius)
    return r, min(bevel, h * 0.42, r * 0.85)


def box(p, x, y, z, w, d, h, a, r=0.55, b=0.18, n="Housing", uv=False):
    r, b = shoulder(w, d, h, r, b)

    def geom():
        g = M._Part()
        g.mould(
            [
                (w - 0.12, d - 0.12, 0),
                (w, d, h - b),
                (w - b * 0.48, d - b * 0.48, h - 0.32 * b),
                (w - 2 * b, d - 2 * b, h),
            ],
            a,
            r,
        )
        return g

    return make(
        n, p, (x, y, z), (w, d, h, a.name, r, b, uv), geom, flat(w - 2 * b, d - 2 * b) if uv else None
    )


def cyl(p, x, y, z, r, h, a, b=0.16, N=48, n="Ferrule"):
    b = min(b, h * 0.44, r * 0.36)

    def geom():
        g = M._Part()
        g.turn(
            [(r - b, 0), (r, b), (r, h - b), (r - 0.27 * b, h - 0.25 * b), (r - b, h)],
            a,
            n=N,
            seal=True,
        )
        return g

    return make(n, p, (x, y, z), ("c", r, h, a.name, b, N), geom)


def tube(p, x, y, z, ri, ro, h, a, N=52, n="Sleeve"):
    f = min((ro - ri) * 0.28, 0.2, h * 0.4)

    def geom():
        g = M._Part()
        g.turn(
            [(ro - f, 0), (ro, f), (ro, h - f), (ro - f, h), (ri + f, h), (ri, h - f), (ri, 0)],
            a,
            n=N,
            ring=True,
        )
        return g

    return make(n, p, (x, y, z), ("t", ri, ro, h, a.name, N), geom)


def screw(p, x, y, z, r=2.85):
    g = holder("Cross recess screw", p, (x, y, z))
    cyl(g, 0, 0, -1, r + 0.22, 1, recess)
    tube(g, 0, 0, -0.2, r - 0.45, r, 0.32, black)
    cyl(g, 0, 0, -0.2, r - 0.52, 0.43, poly)
    for t in [0, 1]:
        box(g, 0, 0, 0.234, r, 0.64, 0.035, recess, 0.13).rotation_euler.z = t * pi / 2 + 0.4


def turn(p, name, key, fn):
    return make(name, p, (0, 0, 0), key, fn)


def glass(p, c, w, d, z, round_=False, x=0, y=0):
    name = "Pixels:" + c["id"]
    a = mat("Display • " + c["id"], r=0.22, m=0.04, glow=0.49, image=lambda: idle_screen.draw(dev.id,c,w,d) or ink.idle(w, d, round_))
    if round_:
        g = M._Part()
        g.face(
            g.loop([(w / 2 * cos(tau * i / 96), d / 2 * sin(tau * i / 96), 0) for i in range(96)]), a
        )
        o = holder(name, p, (x, y, z), g.mesh(name, (w, d)))
    else:
        o = box(p, x, y, z, w, d, 0.08, a, 0.4, 0.02, name, True)
    o["screen"] = True


def gel(col):
    return mat("Diffuser " + col, col, 0.39, 0.03, 0.34)


def jog(p, c, w):
    # The outer grip and record share a rotor, while the center optics stay stationary.
    k = c.get("style", "")
    deck = dev.id
    # Published moving diameter. Keep the 216.4 mm photo footprint in the catalog.
    if deck == "rane-four":
        w = 215.9
    r = w / 2
    h = max(3, v(c.get("h"), 15))
    top = min(r - 0.65, v(c.get("top_dia"), w * 0.85) * 0.5)
    display = v(c.get("display_dia"), 0) / 2
    if deck == "ddj-rev7":
        display = 35
    hub = max(display + 2.8, v(c.get("hub_dia"), top * 0.36) * 0.5)
    hub = min(max(6.5, hub), top * 0.85)
    metal = mat("Satin record", "19191c", 0.29, 0.62)
    motor = "motor" in k or "platter" in k or c["type"] == "turntable_platter"
    four = deck == "rane-four"
    flx = deck in ("ddj-flx4", "ddj-400", "ddj-flx2")
    bronze = deck == "opus-quad"
    scallop = not four and not motor and not bronze
    accent = mat("Spun copper", "b68253", 0.36, 0.78) if bronze else nickel
    groove = mat("Groove lands", "191920", 0.31, 0.5)
    grip = mat("Scalloped grip", "1a1a20", 0.37, 0.32)
    if four:
        p["clearanceDiameterMm"] = c["dia"]
        p["wheelDiameterMm"] = w
        groove = mat("Concentric cut • face", "39393e", 0.232, 0.68)
        grip = mat("Grip • dimples", "17171a", 0.32, 0.43)
    rotor = holder("Rotor:" + c["id"], p)
    rings = int(v(c.get("ring_count"), 20 if motor else 14 if four else 6))

    def profile():
        g = M._Part()
        a = r - 0.52
        g.turn(
            [
                (r - 0.9, 0.05),
                (r - 0.18, 0.24),
                (r, 0.48),
                (r, 0.82),
                (r - 0.2, 1),
                (r - 1.5, 1.05),
                (r - 2.3, 0.05),
            ],
            recess,
            112,
            ring=True,
        )
        g.turn(
            [(a - 0.6, 0.81), (a, 0.98), (a, 1.35), (a - 0.27, 1.7), (a - 1.5, 1.73), (a - 1.6, 0.84)],
            accent if motor else black,
            144,
            ring=True,
        )
        n = 28 if flx else 36

        def warp(i, j):
            return (
                -min(2.1, (r - top) * 0.33)
                * (0.5 + 0.5 * cos(i * tau / 10)) ** 2
                * (0, 0.09, 0.7, 1, 1, 0.6, 0.04, 0, 0)[j]
            )

        def shoulder(t):
            return a - 1 + (top + 1.2 - a) * t

        def level(t):
            return 1.52 + t * (h - 2.21)

        g.turn(
            [(shoulder(t), level(t)) for t in (0, 0.055, 0.18, 0.27, 0.72, 0.85, 0.95, 1)]
            + [(hub, 0.91)],
            grip,
            n=n * 10 if scallop else 176,
            warp=warp if scallop else None,
            ring=True,
        )
        g.turn(
            [
                (hub + 0.09, 1),
                (top - 0.34, h - 1.01),
                (top + 0.22, h - 0.7),
                (top, h - 0.31),
                (top - 0.52, h - 0.12),
                (top - 1.21, h - 0.1),
                (top - 1.46, h - 0.24),
                (hub + 0.06, h - 0.38),
            ],
            accent if not four else metal,
            176,
            ring=True,
        )
        stations = [(top - 1.44, h - 0.39), (top - 1.44, h - 0.14), (top - 1.65, h - 0.03)]
        for i in range(rings):
            radius = top - 2 - (i + 0.5) * (top - hub - 3.5) / rings
            if four:
                stations.extend(
                    [
                        (radius + 0.79, h),
                        (radius + 0.35, h - 0.035),
                        (radius + 0.15, h - 0.103),
                        (radius, h - 0.117),
                        (radius - 0.19, h - 0.038),
                        (radius - 0.53, h),
                    ]
                )
            else:
                stations.extend([(radius + 0.2, h), (radius, h - 0.07), (radius - 0.19, h)])
        stations.extend([(hub + 0.51, h - 0.02), (hub + 0.27, h - 0.23), (hub + 0.27, h - 0.43)])
        g.turn(stations, groove if not flx else black, 156, ring=True)
        if four or motor:
            for j in range(4):
                t = (j + 1.15) * 0.19
                for i in range(166):
                    a1 = (i + 0.5 * j) * tau / 166
                    rr = shoulder(t) - 0.1
                    u, vv = cos(a1), sin(a1)
                    shellrings = g.turn(
                        [(1.04, -0.09), (1.03, 0.14), (0.88, 0.32)],
                        black if four else nickel,
                        8,
                        origin=(rr * u, rr * vv, level(t)),
                        axis=(0.63 * u, 0.63 * vv, 0.77),
                    )
                    g.face(shellrings[-1], black if four else nickel)
        return g

    turn(rotor, "Machined record", ("jog", r, top, hub, h, k), profile)
    if motor:
        box(rotor, 0, (top + hub) / 2, h, 0.85, (top - hub) * 0.68, 0.08, ice, 0.3, 0.016, "Cue mark")
    if four:
        lens = mat("Black acrylic • optical", "09090d", 0.14, 0.06)
        cyl(p, 0, 0, 0, hub, h - 0.49, poly, 0.45, 128, "Fixed hub")
        tube(p, 0, 0, h - 0.62, display, hub - 0.12, 0.53, lens, 144, "Annular glass")
        tube(p, 0, 0, h - 0.591, display - 0.11, display + 0.39, 0.36, recess, 112, "Window seal")
        glass(p, c, 2 * display, 2 * display, h - 0.327, True)
    elif display:
        cyl(p, 0, 0, 0, hub, h - 0.47, poly, 0.42, 112, "Fixed hub")
        tube(p, 0, 0, h - 0.61, display, hub - 0.15, 0.62, black, 128, "Lens bezel")
        tube(p, 0, 0, h - 0.41, display - 0.1, display + 0.31, 0.26, steel, 96, "Cover seal")
        glass(p, c, 2 * display, 2 * display, h - 0.23, True)
    else:
        cyl(rotor, 0, 0, 0, hub, h - 0.11, black, 0.35, 112, "Label center")
        tube(
            rotor,
            0,
            0,
            h - 0.19,
            hub * 0.88,
            hub * 0.9,
            0.13,
            steel if flx else rubber,
            96,
            "Index ring",
        )
        cyl(rotor, 0, 0, h - 0.13, hub * 0.865, 0.19, poly, 0.09, 84, "Label insert")


def dial(p, c, w, h):
    if dials.custom(dev, p, c, w, h):
        return
    style = str(c.get("style", ""))
    k = (
        "selector"
        if c["type"] == "rotary_switch"
        else ("browse" if w >= 18 else "encoder")
        if c["type"] == "encoder"
        else "eq"
        if "white" in style
        else "fx"
        if "blue" in style
        else "small"
        if w < 13
        else "gain"
    )
    if dev.id.startswith("rane-") or dev.id == "rane-four":
        if dev.id == "rane-four" and style == "fx_led_ring":
            k = "fx"
            r = c["ring_dia"] / 2
            tube(p, 0, 0, 0.019, r - 1.28, r, 0.28, gel(c["light"]), 80, "Channel FX light pipe")
        C.knob(p, k, max(w, 9), max(9, h))
        p.children[-1].scale = (min(1, w / 9), min(1, w / 9), min(1, h / 9))
        return
    brasscap = dev.id == "opus-quad" and ("fx" in c["id"] or "encoder" == c["type"])
    gray = "gray" in style or "grey" in style or "silver" in style
    trim = mat("Copper trim", "c28b51", 0.32, 0.85) if brasscap else nickel if gray else poly
    col = mat("Fluted dial", "26262a", 0.48, 0.03)
    r = w * 0.5

    def shape():
        g = M._Part()
        g.turn(
            [(r - 0.32, 0), (r, 0.32), (r, h * 0.093), (r - 0.19, h * 0.126), (r * 0.79, h * 0.15)],
            poly,
            48,
            seal=True,
        )
        g.turn(
            [
                (r * 0.78, h * 0.13),
                (r * 0.96, h * 0.15),
                (r * 0.96, h * 0.201),
                (r * 0.87, h * 0.224),
                (r * 0.72, h * 0.22),
            ],
            trim,
            64,
            ring=True,
        )

        def wave(i, j):
            return (
                -0.049
                * r
                * (0, 0.05, 0.92, 1, 0.76, 0.08, 0, 0)[j]
                * (0.5 + 0.5 * cos(i * tau / 6)) ** 2
            )

        g.turn(
            [
                (r * 0.85, h * 0.18),
                (r * 0.912, h * 0.23),
                (r * 0.91, h * 0.28),
                (r * 0.886, h * 0.86),
                (r * 0.861, h * 0.94),
                (r * 0.831, h * 0.972),
                (r * 0.803, h * 0.993),
                (r * 0.777, h),
            ],
            col,
            n=96,
            seal=True,
            warp=wave,
        )
        g.turn(
            [(r * 0.68, h - 0.06), (r * 0.68, h + 0.016), (r * 0.605, h + 0.031)], trim, 58, seal=True
        )
        if k not in ("browse", "encoder"):
            g.mould(
                [(1.1, r * 0.805, h - 0.42), (1.06, r * 0.746, h + 0.064)],
                ice,
                0.2,
                offset=(0, r * 0.5, 0),
            )
            g.mould(
                [(1.05, r * 0.14, h * 0.52), (1.05, r * 0.14, h * 0.96)],
                ice,
                0.2,
                offset=(0, r * 0.847, 0),
            )
        return g

    turn(p, "Dial " + k, ("dial", k, w, h, trim.name), shape)


def fader(p, c, w, h):
    x, y, hor, width, length = slot(c)
    sw, sd = (length, width) if hor else (width, length)
    box(p, 0, 0, 0.01, sw + 0.8, sd + 0.8, 0.084, black, 0.7, 0.04, "Slot shroud")
    box(p, 0, 0, 0.084, sw, sd, 0.029, recess, 0.4, 0.01, "Slot opening")
    q = c.get("cap") or {}
    cap = holder("Cap:" + c["id"], p, (c["x"] - x, y - c["y"], 0))
    which = "pitch" if "pitch" in c["type"] else "channel"
    cw, cd = (16.455, 20.066) if which == "pitch" else (20.059, 11.789)
    ch = 12.35 if which == "pitch" else 14.55
    a = v(q.get("w"), cd if hor else cw)
    b = v(q.get("d"), cw if hor else cd)
    C.fader(cap, which)
    child = cap.children[0]
    if which == "pitch" and "black" in q.get("finish", "").lower():
        for sl in child.material_slots:
            if "Brushed nickel" in sl.material.name:
                sl.link = "OBJECT"
                sl.material = black
            elif "Pitch index" in sl.material.name:
                sl.link = "OBJECT"
                sl.material = ice
    if dev.id in ("djm-s11", "ddj-rev7", "rane-twelve-mkii", "djm-s7") and q.get("finish") == "chrome":
        for sl in child.material_slots:
            material = steel if "Fader mould" in sl.material.name else black
            sl.link = "OBJECT"
            sl.material = material
    if hor:
        child.rotation_euler.z = pi / 2
    child.scale = ((b if hor else a) / cw, (a if hor else b) / cd, max(1, v(q.get("h"), h)) / ch)


def keys(p, c, w, d, h):
    import cap_print
    if cap_print.compact(p, c, w, d, h):
        return
    style = c.get("style", "")
    key = c["id"].split(".")[-1]
    rnd = c.get("shape") == "round" or "round" in style or bool(c.get("dia"))
    pad = c["type"] == "performance_pad"
    clr = color(c.get("photo_color"), color(c.get("light"), "#2c2c31"))
    framed = "framed" in style or "transport" in style
    if dev.id == "rane-four" and key in ("play", "cue", "sync"):
        return r4.transport(p, c, w, d, h)
    glow = gel(clr) if clr != "#2c2c31" else black
    txt = ink.marks.label(c)
    if not txt and key in ("play", "play_pause", "start_stop"):
        txt = ">||"
    if not txt and key == "cue":
        txt = "CUE"
    f = 1 if framed else 0.13
    dark = framed or "dark" in style or "text" in style or "transport" in style
    textcol = clr if clr != "#2c2c31" and dark else "#e3e4e8" if dark else "#16171b"
    base = "#15161b" if dark else clr
    a = glow
    if txt:
        textcol, base = ink.cap_colors(dev.id, c, textcol, base)
        if txt.startswith(ink.marks.PREFIX) and (not dark and clr == "#2c2c31" or "smoke" in style or c.get("cap_color")):
            base = color(c.get("cap_color"), "#202127")
            textcol = color(c.get("light"), "#e3e4e8")
        if rnd:
            tw = td = 2 * max(0.45, w / 2 - f)
        else:
            radius = min(v(c.get("corner_r"), 1.23), 0.37 * min(w, d))
            if framed and min(w, d) > 2 * f + 1:
                _, bevel = shoulder(w-2*f, d-2*f, .605*h, max(.24, radius-f*.5), .16)
                border = 2 * (f + bevel)
            else:
                _, bevel = shoulder(w, d, h-.04, radius, min(.47, .22*h))
                border = 2 * bevel
            tw, td = w-border, d-border
        a = mat(
            f"Cap • {tw:.3f}x{td:.3f} {textcol} {base} {txt}",
            r=0.47,
            glow=0.16,
            image=lambda: ink.cap(txt, textcol, base, tw, td),
        )
    if rnd:
        r = w / 2
        ro = max(r + 0.28, min(r + 2.6, v(c.get("bezel_ring_dia"), 0) / 2))
        if dev.id=="ddj-grv6" and c.get("lit_ring"):
            ro=c["lit_ring"]["inner_dia"]*.5-.01
        tube(
            p,
            0,
            0,
            0.04,
            r - 0.34,
            ro,
            0.36,
            nickel if "metal" in style else poly,
            52,
            "Transport seat",
        )
        cyl(p, 0, 0, 0.05, r, h - 0.05, glow, 0.37, 52, "Round actuator")
        if txt or framed:
            rr = max(0.45, r - f)
            if txt:
                g = M._Part()
                g.turn(
                    [(rr, 0.5 * h), (rr, h - 0.18), (rr - 0.12, h), (rr - 0.25, h + 0.05)],
                    a,
                    56,
                    seal=True,
                )
                holder("Key insert", p, mesh=g.mesh("Printed cap", (rr * 2, rr * 2)))
            else:
                cyl(p, 0, 0, 0.34 * h, rr, 0.68 * h, poly, 0.31, 52, "Key insert")
        return
    r = min(v(c.get("corner_r"), 1.23), 0.37 * min(w, d))
    box(p, 0, 0, 0, w + 0.72, d + 0.72, 0.11, recess, r + 0.28, 0.04, "Cap reveal")
    if dev.id == "rane-four" and pad:
        return r4.pad(p, c, w, d, h, r)
    if pad:

        def dome():
            g = M._Part()
            g.mould(
                [
                    (w - 0.05, d - 0.05, 0.05),
                    (w, d, 0.22 * h),
                    (w - 0.1, d - 0.1, h * 0.65),
                    (w - 0.22, d - 0.22, h * 0.84),
                    (w - 0.69, d - 0.69, h * 0.95),
                    (w - 1.1, d - 1.1, h * 0.985),
                    (w - 1.85, d - 1.85, h),
                ],
                glow,
                r,
                6,
            )
            return g

        turn(p, "Silicone pad", ("pad", w, d, h, clr), dome)
    else:
        box(
            p,
            0,
            0,
            0.04,
            w,
            d,
            h - 0.04,
            glow if framed or not txt else a,
            r,
            min(0.47, 0.22 * h),
            "Key lens",
            bool(txt and not framed),
        )
        if framed and w > 2 * f + 1 and d > 2 * f + 1:
            box(
                p,
                0,
                0,
                0.4 * h,
                w - 2 * f,
                d - 2 * f,
                0.605 * h,
                poly if not txt else a,
                max(0.24, r - f * 0.5),
                0.16,
                "Actuator insert",
                bool(txt),
            )

    if c.get("light_bar"):
        import __main__ as scene
        ink.marks.light_bar(scene, p, c, h)


def socket(p, c, w, d, h):
    k = c.get("style", "").lower()
    if k.startswith("rca"):
        depth = max(1.7, v(c.get("protrude"), 7.8))
        rr = max(3.83, min(w * 0.48, 5.63))
        tube(p, 0, 0, 0.025, rr * 0.68, rr, 0.89, poly, 44, "RCA gasket")
        tube(
            p,
            0,
            0,
            0.46,
            rr * 0.53,
            rr * 0.786,
            depth - 0.46,
            brass if dev.id.startswith(("djm", "rane")) else nickel,
            48,
            "Barrel",
        )
        tube(
            p,
            0,
            0,
            0.31,
            1.55,
            rr * 0.59,
            depth - 0.45,
            ice if "white" in k else mat("Red RCA", "ae1933"),
            44,
            "Collar",
        )
        cyl(p, 0, 0, 0.08, 1.71, 0.33, recess, 0.03, 24, "Bore")
        return
    if k.startswith(("xlr", "combo", "iec", "fan", "ground", "rca", "usb_b")) and "xlr_female" not in k:
        alias = (
            "iec_c14"
            if k.startswith("iec")
            else "fan_grille"
            if k.startswith("fan")
            else "ground"
            if k.startswith("ground")
            else k
        )
        seat = holder("Connector", p)
        ports.rear({"style": alias}, seat)
        if alias == "ground" and c.get("protrude"):
            seat.scale.z = c["protrude"] / 11
        return
    if k.startswith(("jack", "trs", "din", "dc", "mini")):
        r = w * 0.5
        # Shallow flush sockets and standard proud-rim barrels.
        flush = dev.id in (
            "rane-four",
            "ddj-flx10",
            "djm-a9",
            "opus-quad",
            "djcontrol-inpulse-500-silver-edition",
            "mixstream-pro-plus",
            "ns4fx",
            "sc-live-2",
            "sc-live-4",
        )
        tube(
            p,
            0,
            0,
            0.01,
            0.42 * r,
            0.98 * r,
            max(0.24 if flush else 0.55, h - 0.4),
            nickel if "metal" in k or "hex" in k else black,
            6 if "hex" in k else 48,
            "Jack nut",
        )
        tube(
            p,
            0,
            0,
            0.04 if flush else 0.1,
            0.41 * r,
            0.63 * r,
            max(0.32, h - 0.04) if flush else max(0.6, h),
            steel,
            48,
            "Jack lip",
        )
        cyl(p, 0, 0, 0, 0.46 * r, 0.19, recess, 0.03, 32, "Bore")
        return
    rim = min(0.74, min(w, d) / 7)
    box(
        p,
        0,
        0,
        0.02,
        w,
        d,
        0.61,
        steel if k.startswith("usb") else black,
        min(w, d) * 0.15,
        0.12,
        "Socket surround",
    )
    box(p, 0, 0, 0.54, w - 2 * rim, d - 2 * rim, 0.12, recess, rim, 0.04, "Contact opening")
    if k.startswith(("usb", "rj45")):
        box(p, 0, 0, 0.65, w * 0.73, d * 0.16, 0.28, ice if d > 5 else nickel, 0.18, 0.06, "Key")
        for i in range(5):
            box(p, (i - 2) * w * 0.13, -d * 0.19, 0.65, 0.29, 0.51, 0.09, brass, 0.08, 0.03, "Pin")


def component(face, c):
    t, n = c["type"], c["id"]
    w, d = size(c)
    style = c.get("style", "")
    if face == "top":
        x, y = c["x"], c["y"]
        if t.endswith("fader"):
            x, y = slot(c)[:2]
        z, tilt = housings.plane(dev, c)
        pos = (x - W / 2, D / 2 - y, z)
        angles = (tilt, 0, 0)
        h = max(
            0.31,
            v(
                c.get("h"),
                15 if t in ("knob", "encoder", "rotary_switch") else 13 if t.endswith("fader") else 2.1,
            ),
        )
    else:
        x, y = c.get("x", 0), c.get("y", 0)
        h = max(0.6, v(c.get("protrude"), 12 if t == "knob" else 2.5))
        if (
            t == "socket"
            and face == "front"
            and c.get("protrude") is None
            and dev.id in ("djm-a9", "ddj-flx10", "opus-quad")
        ):
            h = 0.4
        if face in ("rear", "front"):
            pos = (x - W / 2, D / 2 - v(c.get("face_y"), 0 if face == "rear" else D), c["z"] - H)
        else:
            pos = (W / 2 * (1 if face == "right" else -1), D / 2 - y, c["z"] - H)
        angles = (pi / 2, 0, {"front": 0, "rear": pi, "right": pi / 2, "left": -pi / 2}[face])
    if face == "front" and dev.id == "opus-quad" and x < 340:
        angles = (pi / 2, 0, -0.0735)
    p = holder(n, root, pos)
    p.rotation_euler = angles
    p["role"] = t
    p["surface"] = face
    p["section"] = c.get("section") or face
    if (
        (dev.id=="djs-1000" and __import__("djs").control(p,c,w,d,h))
        or (dev.id=="numark-ndx500" and __import__("ndx").part(p,c,w,d,h))
        or (dev.id == "numark-dj2go2-touch" and __import__("dj2go").component(p,c,w,d,h))
        or (dev.id == "denon-dj-lc6000-prime" and __import__("lc6000").component(p, c, w, d, h))
        or (dev.id == "denon-dj-prime-4" and __import__("prime4").component(p,c,w,d,h))
        or (dev.id == "sc5000-prime" and sc5.component(p, c, w, d, h))
        or (dev.id == "sc6000m-prime" and sc6m.component(p, c, w, d, h))
        or mixer250.component(dev, p, c, w, d, h)
        or mk3_review.component(dev, p, c, w, d, h)
        or turntable_review.component(dev, p, c, w, d, h)
        or review_fit.component(dev, p, c, w, d, h)
    ):
        pass
    elif dev.id == "traktor-mx2" and (c.get("ring_light") or c.get("style") == "legend"):
        import mx2
        mx2.key(p, c, w, d, h)
    elif (
        dials.quadrant(dev, p, c, w, d, h)
        or flx_housing.control(dev, p, c, w, d, h)
        or io_housing.control(dev, p, c, w, d, h)
        or (dev.id == 'ddj-flx4' and ink.flx4.control(p, c, w, d, h))
        or surfaces.controls(p, c, w, d, h)
        or club.controls(p, c, w, d, h)
        or arms.mechanism(p, c, w, d, h)
    ):
        pass
    elif t in ("jog", "jog_wheel", "turntable_platter"):
        jog(p, c, w)
    elif t in ("knob", "encoder", "rotary_switch"):
        dial(p, c, w, h)
    elif t.endswith("fader"):
        fader(p, c, w, h)
    elif dev.id == "rane-four" and t == "display" and c.get("oleds"):
        r4.oleds(p, c, w, d)
    elif t == "display":
        if dev.id == "prime-4-plus":
            d *= 0.84
        box(p, 0, 0, 0.01, w, d, 0.48, poly, 1.5, 0.17, "Bezel")
        scr = c.get("screen") if isinstance(c.get("screen"), dict) else {}
        x0 = 0
        y0 = 0
        if dev.id in ("ddj-flx10", "ddj-rev7", "reloop-rp-8000-mk2"):
            x0 = scr.get("x", x) - x
            y0 = y - scr.get("y", y)
        elif dev.id == "plx-crss12":
            scr = {"w": w - 2*c["bezel_mm"], "d": d - 2*c["bezel_mm"]}
        elif dev.id == "cdj-3000":
            y0 = -12.56
        elif "plan_y0" in scr and "plan_y1" in scr:
            y0 = (y - (scr["plan_y0"] + scr["plan_y1"]) / 2) / cos(tilt)
        glass(p, c, v(scr.get("w"), w * 0.94), v(scr.get("d"), d * 0.85), 0.50, False, x0, y0)
    elif t in ("performance_pad", "button"):
        if style == "round_push_metal_bezel":
            ports.rear(c, p)
        else:
            keys(p, c, w, d, h)
    elif t in ("socket", "terminal"):
        socket(p, c, w, d, h)
    elif t == "led_meter":
        leds = c.get("leds") if isinstance(c.get("leds"), dict) else {}
        nled = int(max(1, min(v(leds.get("count"), round(d / 5)), 36)))
        columns = leds.get("columns")
        columns = (
            [i for i in columns if isinstance(i, (float, int))] if isinstance(columns, list) else []
        )
        if not columns:
            columns = [x]
        pitch = v(leds.get("pitch"), d / nled)
        ww = max(0.44, v(leds.get("w"), v(leds.get("dia"), w / len(columns) * 0.78)))
        dd = max(0.28, v(leds.get("d"), v(leds.get("dia"), pitch * 0.7)))
        if not c.get("w"):
            w = ww + max(columns) - min(columns) + 0.7
        if not c.get("d"):
            d = pitch * (nled - 1) + dd + 0.7
        box(p, 0, 0, 0.01, w, d, 0.16, poly, 0.29, 0.05, "Light well")
        name = next(
            (
                f"ch{i}_meter"
                for i in range(1, 5)
                if any(x in n for x in (f"ch{i}", f"ch_{i}", f"channel_{i}"))
            ),
            "main_meter",
        )
        for j, xx in enumerate(columns):
            for i in range(nled):
                a = mat("LED cell", "323337", 0.32)
                if dev.id == "rane-four":
                    # Separate colored lenses remain visible at rest, before
                    # the meter callback drives their emitted intensity.
                    a = mat("Diode " + str(i), leds["colors"][nled - i - 1], 0.29, 0.01, 0.12)
                box(
                    p,
                    xx - x,
                    (i - (nled - 1) / 2) * pitch,
                    0.16,
                    ww,
                    dd,
                    0.12,
                    a,
                    0.24,
                    0.045,
                    f"LED.mixer.{name}.{j}.{i}",
                )
    elif t == "paddle_lever" and dev.id == "ddj-grv6":
        import cap_print
        cap_print.release(p, c, w, d, h)
    elif t == "paddle_lever" and w > 15:
        box(p, 0, 0, 0.01, 32, 32, 0.17, recess, 1.62, 0.06, "Pocket")
        C.paddle(p)
        if dev.id == "rane-four":
            rocker = next(child for child in p.children if child.name.startswith("FX rocker"))
            rocker.scale.z = h / 11.08
            for m in rocker.material_slots:
                if m.material.name == "Paddle diffuser":
                    m.link = "OBJECT"
                    m.material = gel("#34e897")
            for sign in (-1, 1):
                box(p, 0, sign * 12, 0.17, 12, 0.96, 0.18, gel("#135945"), 0.34, 0.08, "FX light")
    elif t == "cord_hook":
        box(p, 0, 0, 0.02, w, d, 0.85, black, 1.2, 0.16, "Hook base")
        box(p, -w * 0.31, 0, 0.65, w * 0.26, d * 0.42, h - 0.66, black, 0.41, 0.31, "Hook post")
        box(p, 0, 0, h - 1, w * 0.87, d * 0.42, 1, black, 0.6, 0.24, "Hook")
    elif t in ("switch", "paddle_lever", "joystick"):
        box(p, 0, 0, 0.01, w, d, 0.32, recess, 0.58, 0.13, "Pivot")
        if "toggle" in style or "bat" in style or t == "joystick":
            cyl(p, 0, 0, 0.1, w * 0.48, h * 0.32, steel, 0.13, 6)
            cyl(p, 0, 0, 0.31 * h, w * 0.22, h * 0.68, nickel, 0.19, 36)
        else:
            box(p, 0, 0, 0.22, w * 0.57, d * 0.70, h, black, 0.34, 0.11, "Slide")
            for i in range(5):
                box(p, 0, (i - 2) * d * 0.10, h + 0.19, w * 0.49, 0.23, 0.29, poly, 0.1, 0.07, "Rib")
    elif dev.id == "ddj-rev5" and t == "indicator" and style == "lit_numerals":
        import cap_print
        cap_print.transition(p, c, w, d)
    elif t in ("led", "indicator"):
        cyl(p, 0, 0, 0, w * 0.5, 0.25, gel(color(c.get("light"), "#eb8967")))
    else:
        box(p, 0, 0, 0, w, d, h, poly, 0.9, 0.22, "Housing")
    if face == "top":
        import seats

        seats.reveal(dev, p, c)
    return {
        "id": n,
        "type": t,
        "surface": face,
        "section": p["section"],
        "position": [pos[0], pos[2], -pos[1]],
    }


def body():
    c = holder("Chassis", root)
    stock = np.load(dev.home / "plate.npz")
    mesh = bpy.data.meshes.new("Plate")
    mesh.from_pydata(stock["v"].tolist(), [], stock["f"].tolist())
    mesh.update()
    uvMap(mesh, lambda p: (p.x / W + 0.5, p.y * cos(dev.tilt) / D + 0.5))
    gloss = dev.id in ("numark-ndx500", "ddj-flx10", "ddj-rev7")
    mesh.materials.append(
        mat(
            "Silkscreen • Plate",
            r=0.31 if gloss else 0.52,
            m=0.11 if gloss else 0.14,
            image=lambda: ink.plate(dev),
        )
    )
    plate = holder("Plate", c, (0, 0, dev.height(D / 2)), mesh)
    plate.rotation_euler.x = dev.tilt
    if dev.id == "ddj-grv6":
        import cap_print
        cap_print.strip_support(c, dev, mesh.materials[0])
    f = dev.foot
    a = mat("Enclosure", color((dev.body.get("engine") or {}).get("body_color"), "#191a1f"), 0.58, 0.22)
    if not flx_housing.shell(dev, c, a):
        housings.shell(dev, c, a)
    housings.pod(dev, c)
    feet = dev.body.get("feet", {})
    for foot in feet.get("centres_mm", []) or []:
        if dev.id in ("xdj-700","denon-dj-lc6000-prime"):
            break
        if isinstance(foot, dict):
            x, y = foot["x"], foot["y"]
        else:
            x, y = foot[:2]
        if dev.id in service_bays.STEPPED and service_bays.foot(dev, c, x, y):
            continue
        if dev.id == "djs-1000":
            import djs
            djs.foot(dev,c,x,y)
            continue
        if dev.id == "xdj-1000mk2":
            import xdj1000
            xdj1000.foot(dev,c,x,y)
            continue
        if dev.id == "cdj-2000nxs2":
            import nxs
            nxs.foot(dev,c,x,y)
            continue
        rr = v(feet.get("diameter_mm"))
        if rr:
            r1 = rr / 2
            cyl(c, x - W / 2, D / 2 - y, -H, r1, f, rubber, 0.4, 52, "Rubber pad")
            if f > 8:
                tube(
                    c,
                    x - W / 2,
                    D / 2 - y,
                    -H + 0.76 * f,
                    0.93 * r1,
                    1.01 * r1,
                    0.23 * f,
                    steel if dev.id in ("cdj-3000", "sc5000-prime") else black,
                    72,
                    "Damper",
                )
                for rr in (0.35, 0.56, 0.81):
                    tube(
                        c,
                        x - W / 2,
                        D / 2 - y,
                        -H - 0.035,
                        r1 * rr,
                        r1 * rr + 0.34,
                        0.12,
                        poly,
                        48,
                        "Grip",
                    )
        else:
            dim = feet.get("size_mm", {})
            if isinstance(dim, dict):
                dim = dim.get("v")
            if not isinstance(dim, list) or len(dim) < 2:
                dim = [16, 14]
            box(c, x - W / 2, D / 2 - y, -H, dim[0], dim[1], f, rubber, 2, 0.22, "Pad")
    if dev.id in ("rane-performer", "djm-s11"):
        for s in (-1, 1):
            box(
                c,
                s * (W / 2 - 12),
                -D / 2 - (2.7 if dev.id == "djm-s11" else 6),
                -H + f + 1,
                16,
                16 if dev.id == "djm-s11" else 19.8,
                H - f - 2,
                black,
                1.91,
                0.89,
                "Front bumper",
            )
    if dev.id == "rane-four":
        r4.shell(dev, c)
    mixer250.deck(dev, c)


def export(path):
    bpy.ops.export_scene.gltf(
        filepath=str(path),
        export_format="GLB",
        export_yup=True,
        export_extras=True,
        export_cameras=False,
        export_lights=False,
        export_image_format="AUTO",
    )
    b = path.read_bytes()
    length = struct.unpack_from("<I", b, 12)[0]
    spec = json.loads(b[20 : 20 + length])
    for i in spec["scenes"][0]["nodes"]:
        spec["nodes"][i]["scale"] = [0.001] * 3
    spec["asset"]["extras"] = {"physicalUnit": "metre", "partCoordinates": "mm"}
    head = json.dumps(spec, separators=(",", ":")).encode()
    head += b" " * (-len(head) % 4)
    tail = b[20 + length :]
    path.write_bytes(
        b[:8] + struct.pack("<II", 20 + len(head) + len(tail), len(head)) + b"JSON" + head + tail
    )


def build(id):
    global root, dev, W, D, H, scene
    dev = Device(id)
    W, D, H = dev.W, dev.D, dev.H
    cache.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = "MILLIMETERS"
    stock()
    root = holder("Instrument")
    body()
    parts = [component(face, c) for face, c in dev.ctrls]
    io_housing.mill(dev, bpy.data.objects["Chassis"])
    if id == "numark-dj2go2-touch":
        # Do not interpolate a machined cheek into its round socket walls.
        for name in ("Left", "Right"):
            for face in bpy.data.objects[name].data.polygons:
                if abs(face.normal.x) > 0.999:
                    face.use_smooth = False
    bpy.context.view_layer.update()
    for part in parts:
        assert bpy.data.objects[part["id"]].parent == root, part
    out = OUT / "dist"
    out.mkdir(exist_ok=True, parents=True)
    path = dev.home / (id + ".glb")
    export(path)
    path.replace(out / path.name)
    (out / (id + ".json")).write_text(
        json.dumps(
            dict(id=id, width=W, depth=D, height=H, partCount=len(parts), parts=parts),
            separators=(",", ":"),
        )
    )
    print("DONE", id, len(parts), flush=True)
    if id in PRIMARY or os.environ.get("BLENDS"):
        bpy.ops.file.pack_all()
        bpy.ops.wm.save_as_mainfile(filepath=str(dev.home / (id + ".blend")), compress=True)


if __name__ == "__main__":
    failed = False
    for id in sys.argv[1:] or ORDER:
        try:
            build(id)
        except Exception:
            failed = True
            traceback.print_exc()
            print("FAIL", id, flush=True)
    if failed:
        sys.exit(1)
