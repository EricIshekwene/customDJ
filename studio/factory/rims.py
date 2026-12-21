"""Measured grip patterns, directional lighting and unbranded wheel trim."""

from math import cos, sin, tau, radians, pi
import numpy as np
from PIL import Image, ImageDraw
import __main__ as S
import mechanics as M
from datum import v
import ink


def center(p, q, r, z):
    data = q.get("centre_print") or q.get("hub") or {}
    data = data if isinstance(data, dict) else {}

    def face():
        im = Image.new("RGB", (640, 640), ink.color(q.get("hub_color"), "#0f1014"))
        dr = ImageDraw.Draw(im)
        if S.dev.id=="ddj-200":
            dr.arc((202,202,438,438),252,582,"#e6e6e8",21)
            dr.polygon([(192,232),(245,196),(254,257)],"#e6e6e8")
            dr.ellipse((275,275,365,365),"#e6e6e8")
            dr.ellipse((310,310,330,330),"#131315")
        scale = 320 / r
        tick = data.get("tick_ring") or data.get("ticks") or {}
        n = int(v(tick.get("count"), 0)) if isinstance(tick, dict) else 0
        if n:
            inner = v(tick.get("r0"), v(tick.get("r_mid"), r * 0.73) - 1.2)
            outer = v(tick.get("r1"), v(tick.get("r_mid"), r * 0.73) + 1.2)
            for i in range(n):
                a = tau * i / n
                xy = [(320 + scale * cos(a) * b, 320 + scale * sin(a) * b) for b in [inner, outer]]
                tick_color = ink.color(tick.get("color"), "#c9cacf")
                if "bright_deg" in tick:
                    weight = 0.69 + 0.49 * cos(a - radians(tick["bright_deg"]))
                    tick_color = tuple(
                        round(weight * int(tick_color[j : j + 2], 16)) for j in [1, 3, 5]
                    )
                dr.line(
                    xy,
                    tick_color,
                    max(1, round(scale * v(tick.get("tick_w_mm"), 0.31))),
                )
        if isinstance(data.get("ticks"), int) and "tick_r0" in data:
            n = data["ticks"]
            for j in range(n):
                u = tau * j / n
                pts = [
                    (320 + scale * b * cos(u), 320 + scale * b * sin(u))
                    for b in [data["tick_r0"], data["tick_r1"]]
                ]
                dr.line(pts, data["color"], max(1, round(scale * 0.59)))
            for key in ("outer_line_dia", "inner_line_dia"):
                rr = data[key] * scale * 0.5
                dr.ellipse(
                    (320 - rr, 320 - rr, 320 + rr, 320 + rr),
                    outline=data["color"],
                    width=round(scale * data["line_mm"]),
                )
        for ring in data.get("dash_rings") or []:
            if "gaps" in ring:
                radius = ring["r"] * scale
                step = 360 / ring["gaps"]
                for j in range(ring["gaps"]):
                    dr.arc(
                        (320 - radius, 320 - radius, 320 + radius, 320 + radius),
                        j * step + 5,
                        (j + 1) * step - 5,
                        ring["color"],
                        round(ring["w"] * scale),
                    )
                continue
            for j in range(ring["count"]):
                u = tau * j / ring["count"]
                pts = [
                    (320 + scale * b * cos(u), 320 + scale * b * sin(u))
                    for b in [ring["r0"], ring["r1"]]
                ]
                dr.line(
                    pts, data.get("dash_color", "#cdd0d3"), max(1, round(scale * ring.get("w", 0.78)))
                )
        if data.get("arc_ring_r"):
            rr = data["arc_ring_r"] * scale
            for j in range(8):
                dr.arc(
                    (320 - rr, 320 - rr, 320 + rr, 320 + rr),
                    45 * j,
                    45 * j + 39,
                    "#edefef",
                    round(0.44 * scale),
                )
        if data.get("marker") and n:
            marker = data["marker"]
            a = radians(marker.get("angle_deg", marker.get("deg", 0)))
            pts = [(320 + scale * cos(a) * b, 320 + scale * sin(a) * b) for b in [inner, outer]]
            dr.line(pts, marker["color"], round(scale * marker.get("width_mm", 1.8)))
        silver = data.get("silver_ring") or data.get("ring") or {}
        if isinstance(silver, dict) and silver:
            u = v(silver.get("inner_dia"), 2 * v(silver.get("r_in"), r * 0.68)) * 0.5
            b = v(silver.get("outer_dia"), 2 * v(silver.get("r_out"), u + 1)) * 0.5
            dr.ellipse(
                (320 - b * scale, 320 - b * scale, 320 + b * scale, 320 + b * scale),
                outline=ink.color(silver.get("color"), "#d8d8da"),
                width=max(1, int((b - u) * scale)),
            )
        return im

    a = S.mat("Black lacquer • hub " + q["id"], r=0.187, m=0.09, image=face)
    g = M._Part()
    g.turn([(r - 0.52, 1), (r - 0.07, z - 0.47), (r - 0.52, z - 0.15)], a, 124, seal=True)
    S.holder("Center insert", p, mesh=g.mesh("Center print", (r * 2, r * 2)))


def face(p, q, top, hub, h, rows):
    tint = ink.color(q.get("top_color"), "#131417")
    a = S.mat("Touch laminate " + tint, tint, 0.297, 0.37)
    stations = [(top - 0.11, h - 1.03), (top - 0.28, h - 0.13), (top - 0.67, h), (top - 1, h)]
    if rows:
        for i in range(rows):
            rho = top - 1.31 - (i + 0.5) * (top - hub - 2.57) / rows
            stations.extend([(rho + 0.123, h), (rho, h - 0.031), (rho - 0.119, h)])
    stations.extend([(hub + 0.7, h), (hub + 0.32, h), (hub + 0.12, h - 0.29), (hub + 0.12, h - 1.03)])
    g = M._Part()
    g.turn(stations, a, 144, ring=True)
    S.holder("Capacitive face", p, mesh=g.mesh("Top laminate"))
    if S.dev.id=="ddj-200":
        S.tube(p,0,0,h-.082,42.12,44.29,.121,S.ice,192,"Silver ring")


def mask(p, q, r, h, d):
    # Printed annulus outside a separate round live display.
    from surfaces import deck_image

    def ring():
        im = Image.new("RGB", (548, 548), "#09090b")
        dr = ImageDraw.Draw(im)
        if S.dev.id.startswith("xdj"):
            for j, msg in enumerate(("SLIP", "MODE", "VINYL", "MASTER", "BEAT SYNC", "SYNC")):
                a = radians((-130, -90, -50, 50, 90, 130)[j])
                v0 = 274 * (r + d) / (2 * r)
                ink.lettering(dr, (274 + v0 * cos(a), 274 + v0 * sin(a)), msg, "#b4bccd", 16, 97)
            for a in (-22, 158):
                dr.arc((12, 12, 536, 536), a, a + 44, "#187ae8", 24)
        return im

    a = S.mat("Gloss window " + q["id"], r=0.187, m=0.059, image=ring)
    g = M._Part()
    g.turn(
        [
            (r - 0.33, 0.22),
            (r - 0.09, h - 0.64),
            (r - 0.4, h - 0.12),
            (r - 0.7, h - 0.04),
            (d + 0.52, h - 0.04),
            (d, h - 0.34),
            (d, 1.1),
        ],
        a,
        132,
        ring=True,
    )
    S.holder("Screen trim", p, mesh=g.mesh("Annular lens", (r * 2, r * 2)))
    name = "Pixels:" + q["id"]
    side = "R" if "right" in q["id"] else "L"

    def screen():
        if S.dev.id in ("mixtrack-platinum-fx", "ns4fx"):
            return red_display(side)
        if S.dev.id != "opus-quad":
            return deck_image(2 * d, 2 * d, side)
        im = Image.new("RGB", (448, 448), "#08090a")
        dr = ImageDraw.Draw(im)
        for i in range(64):
            u = tau * i / 64
            dr.line([(224 + b * cos(u), 224 + b * sin(u)) for b in [97, 193]], "#4d4e54", 4)
        dr.ellipse((172, 172, 276, 276), outline="#f4f4f6", width=8)
        dr.line((224, 114, 224, 154), "#ffa627", 7)
        return im

    a = S.mat("Display • " + q["id"], r=0.194, m=0.041, glow=0.6, image=screen)
    g = M._Part()
    g.face(g.loop([(d * cos(tau * i / 112), d * sin(tau * i / 112), 0) for i in range(112)]), a)
    obj = S.holder(name, p, (0, 0, h - 0.32), g.mesh(name, (2 * d, 2 * d)))
    obj["screen"] = True


def scalloped(p, q):
    k = S.dev.id
    r = q["dia"] / 2
    top = q["top_dia"] / 2
    h = q["h"]
    disp = v(q.get("display_dia")) * 0.5
    hub = max(disp + 2.8, v(q.get("hub_dia"), 0.77 * top) / 2)
    if k == "ddj-flx6":
        hub = q["centre_print"]["disc_dia"] / 2
    if k == "ddj-flx2":
        hub = 21.85
    if k == "ddj-rev5":
        hub = 39
    if k in ("reloop-buddy", "reloop-ready"):
        hub = 19.5
    if k == "mixstream-pro-plus":
        hub = q["centre_cap_dia"] * 0.5
    if k == "mixtrack-pro-fx":
        hub = 27.78
    if k in ("inpulse-500", "djcontrol-inpulse-500-silver-edition"):
        hub = q["centre_cap_dia"] * 0.5
    spec = q.get("scallop") or q.get("pockets") or {}
    spec = spec if isinstance(spec, dict) else {}
    n = int(v(spec.get("count"), v(q.get("scallops"), 20)))
    phase = v(spec.get("phase_deg"), v(spec.get("first_deg"), v(q.get("scallop_first_deg"))))
    center_r = v(
        spec.get("r_mm"), v(q.get("scallop_ring_r"), v(q.get("scallop_r_mm"), (r + top) * 0.5))
    )
    w = v(spec.get("w_mm"), v(spec.get("tangential_mm"), v(q.get("scallop_len_mm"), r * 0.172)))
    depth = v(spec.get("d_mm"), v(spec.get("radial_mm"), v(q.get("scallop_w_mm"), (r - top) * 0.72)))
    recess = v(q.get("recess_dia"), q["dia"] + 3.6) * 0.5
    if recess > r + 0.5:
        S.tube(p, 0, 0, 0.014, r - 0.26, recess, 0.23, S.recess, 153, "Suspension")
    rotor = S.holder("Rotor:" + q["id"], p)
    grip = ink.color(q.get("rim_color"), "#252629")
    a = S.mat("Soft grip " + grip, grip, 0.435, 0.116)
    curve = q.get("profile_rz")
    if k == "ddj-flx4":
        curve = [(r, 0), (62.2, 10.47), (59.25, 14.25), (58.3, h)]
    if k == "xdj-az":
        curve = [(r, 0.024), (r - 0.12, 8.5), (88.8, 15), (top, h)]
    if k == "ddj-flx6":
        curve = list(reversed(q["profile_rh"]))
    if not curve:
        curve = [(r, 0), (r - 0.33, h * 0.19), (top + 1.46, h * 0.83), (top, h)]
    radii, heights = zip(*reversed(curve))
    # Sample around each measured oval and press into the local cone.
    radial = np.linspace(r, top, 45 if k=="ddj-flx4" else 21)
    stations = [(rho, max(0.1, np.interp(rho, radii, heights))) for rho in radial]
    if k == "xdj-az":
        stations.insert(1, (r - 0.12, 8.5))
    count = n * (38 if k=="ddj-flx4" else 19)

    def pocket(i, j):
        rho = stations[j][0]
        da = ((i * 360 / count - phase + 180 / n) % (360 / n)) - 180 / n
        u = radians(da) * rho / (w * 0.5)
        vv = (rho - center_r) / (depth * 0.5)
        if k=="ddj-flx4":
            # 18 moulded hollows, 14.93 x 6.29 in plan. Their major axis
            # follows the circumference. A tight fillet defines the lip.
            a=u*u+vv*vv
            if a>=1: return 0.
            t=min(1.,(1-a)/.25)
            return -2.16*(1-.56*a)*t*t*(3-2*t)
        power = 4 if k == "ddj-flx6" else 2
        fac = max(0, 1 - abs(u) ** power - abs(vv) ** power)
        return -min(2.03, 0.224 * (r - top)) * fac**1.4

    g = M._Part()
    g.turn(stations, a, n=count, warp=pocket)
    g.turn([(r - 0.72, 0.05), (r, 0.12), (r, 0.37), (r - 0.78, 0.51)], S.black, 168, ring=True)
    if k.startswith("xdj") or k in ("ddj-flx6", "ddj-rev5"):
        g.turn(
            [(top, h - 1.46), (top + 0.94, h - 0.68), (top, h - 0.02), (top - 0.41, h - 0.14)],
            S.steel,
            156,
            ring=True,
        )
    S.holder("Finger cups", rotor, mesh=g.mesh("Dished grip"))
    face(rotor, q, top, hub, h, int(v(q.get("ring_count"), 0)))
    from surfaces import OTHER

    if k in OTHER:
        trim(rotor, q, h)
        art = q.get("centre_print", {})
        if art.get("ring_dia"):
            rho = art["ring_dia"] / 2
            S.tube(rotor, 0, 0, h - 0.019, rho - 0.39, rho + 0.4, 0.046, S.steel, 116, "Centre line")
        if art.get("needle"):
            m = art["needle"]
            a = m["from_r"]
            b = m["to_r"]
            for sign in [-1, 1]:
                S.box(
                    rotor,
                    sign * (m["gap_mm"] + m["bar_mm"]) / 2,
                    (a + b) / 2,
                    h - 0.009,
                    m["bar_mm"],
                    b - a,
                    0.043,
                    S.ice,
                    0.047,
                    0.008,
                    "Index line",
                )
    if disp:
        mask(p, q, hub, v(q.get("hub_h"), h), disp)
    else:
        center(rotor, q, hub, h)


def opus(p, q):
    r = q["dia"] / 2
    tip = q["cone_dia"] / 2
    top = q["top_dia"] / 2
    h = q["h"]
    hub = q["display_dia"] / 2
    l = q["led_ring"]
    S.tube(p, 0, 0, 0.016, r - 0.29, q["recess_dia"] / 2, 0.28, S.recess, 168, "Recess")
    S.tube(
        p,
        0,
        0,
        l["z"] - 0.18,
        l["inner_dia"] / 2,
        l["outer_dia"] / 2,
        0.18,
        S.gel(l["color"]),
        168,
        "Cue light",
    )
    rotor = S.holder("Rotor:" + q["id"], p)
    grooves = q["swirl_grooves"]
    g = M._Part()
    n = grooves * 12

    def flute(i, j):
        return -1.2 * (0.5 + 0.5 * cos(i * tau / 12 + j * 0.74)) ** 4 * sin(j * pi / 11)

    g.turn(
        [(r + (tip - r) * j / 11, 0.22 + (h - 1.41) * j / 11) for j in range(12)], S.poly, n, warp=flute
    )
    g.turn(
        [
            (tip, h - 1.24),
            (tip - 0.45, h - 0.45),
            (top, h - 0.04),
            (top - 1, h - 0.36),
            (tip - 0.96, h - 1.41),
        ],
        S.black,
        172,
        ring=True,
    )
    S.holder("Swirl grip", rotor, mesh=g.mesh("Fluted cone"))
    face(rotor, q, top, hub + 0.57, h, 0)
    mask(p, q, hub + 0.51, h, hub - 0.54)


def grv6(p, q):
    rotor = S.holder("Rotor:" + q["id"], p)
    r = q["dia"] / 2
    top = q["top_dia"] / 2
    hub = q["hub_dia"] / 2
    h = q["h"]
    S.tube(p, 0, 0, 0.01, r - 0.26, q["recess_dia"] / 2, 0.25, S.recess, 154, "Suspension")
    g = M._Part()
    g.turn(list(reversed(q["profile_rh"][1:])) + [(top, 1)], S.poly, 196, ring=True)
    gr = q["grips"]
    from surfaces import finger_pads

    finger_pads(g, q)
    rp, zp = zip(*q["profile_rh"])
    for i in range(gr["count"]):
        angle = tau * (i + 0.5) / gr["count"]
        for rad in (89, 94, 99):
            z = np.interp(rad, rp, zp)
            row = g.turn(
                [(0.92, -0.08), (0.89, 0.14), (0.79, 0.24)],
                S.poly,
                10,
                axis=(0.66 * cos(angle), 0.66 * sin(angle), 0.74),
                origin=(rad * cos(angle), rad * sin(angle), z),
            )
            g.face(row[-1], S.poly)
    S.holder("Conical rim", rotor, mesh=g.mesh("Rim"))
    face(rotor, q, top, hub, h, 0)
    center(rotor, q, hub, h)


def motor(p, q):
    # Motor, mat and control record are independent subassemblies on a
    # common spinning shaft. Dossier heights are measured above the deck.
    spec = q["platter"]
    rotor = S.holder("Rotor:" + q["id"], p)
    h = q["h"]
    r = q["dia"] / 2
    strobe = spec["strobe_band"]
    lo, hi = strobe["h0"], strobe["h1"]
    deck = v(spec.get("deck_h"), hi)
    edge, inner = strobe["r_bottom"], strobe["r_top"]
    spin = spec["spindle"]
    bearing = v(spin["dia"]) / 2
    sleeve = spec.get("puck")
    mat = spec["slipmat"]
    disc = spec.get("control_disc") or spec["record"]
    radius = v(disc["dia"]) / 2
    triangular = "tri_mm" in strobe["rows"][0]
    g = M._Part()
    if r - edge > 0.1:
        g.turn(
            [
                (r - 0.75, 0.03),
                (r, 0.49),
                (r, lo - 0.48),
                (r - 0.39, lo),
                (edge, lo),
                (edge - 0.3, 0.1),
            ],
            S.steel,
            184,
            ring=True,
        )
    surface = S.mat("Cast drum " + strobe["color"], strobe["color"], 0.41, 0.55 if triangular else 0.19)
    g.turn(
        [
            (edge, 0.045),
            (edge, lo),
            (inner, hi),
            (inner - 0.36, hi + 0.08),
            (inner - 0.86, deck),
            (bearing + 0.44, deck),
            (bearing + 0.44, 0.05),
        ],
        surface,
        196,
        ring=True,
    )
    g.turn(
        [
            (inner - 0.85, hi - 0.71),
            (inner + 0.39, hi - 0.48),
            (inner + 0.21, hi),
            (inner - 0.47, hi + 0.12),
            (inner - 1.16, hi + 0.06),
        ],
        S.steel,
        196,
        ring=True,
    )
    gradient = (hi - lo) / (edge - inner)
    for idx, row in enumerate(strobe["rows"]):
        rr = row["r"]
        height = hi - (rr - inner) * gradient
        dot = (row.get("dot_dia") or row.get("tri_mm")) / 2
        for j in range(row["count"]):
            a = tau * (j + row.get("phase", 0)) / row["count"]
            x = cos(a)
            y = sin(a)
            shape = S.poly if triangular else S.nickel
            studs = g.turn(
                [(dot, -0.052), (dot, 0.09), (dot - 0.091, 0.21)],
                shape,
                3 if triangular else 9,
                origin=(rr * x, rr * y, height),
                axis=(gradient * x, gradient * y, 1),
            )
            g.face(studs[-1], shape)
    S.holder("Direct drive drum", rotor, mesh=g.mesh("Stepped drum"))
    S.tube(rotor, 0, 0, deck, bearing + 0.2, v(mat["dia"]) / 2, mat["h"], S.rubber, 172, "Slip mat")
    top = deck + mat["h"] + disc["thickness"]
    if S.dev.id == "rane-twelve-mkii":
        # Here the given top datum includes the compressed mat offset.
        top = h
    a = S.mat("Control vinyl " + disc["color"], disc["color"], 0.284, 0.22)
    stations = [
        (radius - 0.48, top - disc["thickness"]),
        (radius, top - 0.48),
        (radius - 0.24, top - 0.091),
        (radius - 0.56, top),
    ]
    gmin, gmax = disc["groove_r0"], disc["groove_r1"]
    for rho in np.arange(gmax, gmin, -v(disc.get("groove_pitch"), 1.75)):
        stations.extend([(rho + 0.24, top), (rho, top - 0.061), (rho - 0.19, top)])
    stations.extend(
        [
            (gmin - 0.7, top),
            (gmin - 1.1, top - 0.07),
            (gmin - 1.5, top - 0.07),
            (bearing + 0.72, top - 0.07),
            (bearing + 0.29, top - 0.07),
            (bearing + 0.29, top - disc["thickness"]),
        ]
    )
    g = M._Part()
    g.turn(stations, a, 172, ring=True)
    S.holder("Control record", rotor, mesh=g.mesh("Cut grooves"))
    if disc.get("label"):
        label = disc["label"]
        S.tube(
            rotor,
            0,
            0,
            top - 0.08,
            bearing + 0.21,
            label["dia"] / 2,
            0.098,
            S.mat("Paper", label["color"], 0.64),
            125,
            "Label",
        )
        dots = label["dot_ring"]
        g = M._Part()
        paint = S.mat("Dot ink", dots["color"], 0.51)
        for j in range(dots["count"]):
            a = tau * j / dots["count"]
            rr = dots["dot_mm"] / 2
            xy = [
                (
                    dots["r"] * cos(a) + rr * cos(i * tau / 8),
                    dots["r"] * sin(a) + rr * sin(i * tau / 8),
                    top + 0.033,
                )
                for i in range(8)
            ]
            g.face(g.loop(xy), paint)
        S.holder("Label marks", rotor, mesh=g.mesh("Printed strobe"))
    if disc.get("cue_stripe") or disc.get("cue_line"):
        mark = disc.get("cue_stripe") or disc.get("cue_line")
        angle = -radians(mark["angle_deg"])
        mid = (mark["r0"] + mark["r1"]) / 2
        S.box(
            rotor,
            mid * cos(angle),
            mid * sin(angle),
            top - 0.04,
            mark["r1"] - mark["r0"],
            mark["w"],
            0.094,
            S.ice,
            mark["w"] * 0.49,
            0.027,
            "Cue stripe",
        ).rotation_euler.z = angle
    if sleeve:
        r0 = sleeve["dia"] / 2
        r1 = sleeve["top_dia"] / 2
        z = top + sleeve["h"]
        g = M._Part()
        g.turn(
            [
                (r0 - 0.7, top - 0.09),
                (r0, top + 0.34),
                (r0, z - 2.46),
                (r1 + 0.7, z - 0.37),
                (r1, z),
                (r1 - 0.57, z),
                (bearing + 1.23, z),
                (bearing + 0.63, z),
                (bearing + 0.25, z - 0.42),
                (bearing + 0.25, top),
            ],
            S.poly,
            122,
            ring=True,
        )
        S.holder("Quick release", rotor, mesh=g.mesh("Puck"))
        b = sleeve.get("button", {})
        if b.get("w", 0) > 1:
            a = -radians(b["angle_deg"])
            S.box(
                rotor,
                r0 * cos(a),
                r0 * sin(a),
                top + sleeve["h"] * 0.4,
                2,
                b["w"],
                b["d"],
                S.black,
                0.56,
                0.3,
                "Release",
            ).rotation_euler.z = a
    S.cyl(rotor, 0, 0, 0.02, bearing, spin["top_above_panel"] - 0.02, S.steel, 0.72, 72, "Spindle")


def red_display(side):
    import club

    right = int(side == "R")
    track = club.audio()[right]
    red, white = "#f8433e", "#efeff1"
    im = Image.new("RGB", (520, 520), "#0b0c0f")
    dr = ImageDraw.Draw(im)
    for i in range(88):
        a = tau * i / 88
        dr.line([(260 + r * cos(a), 260 + r * sin(a)) for r in (215, 236)], red, 8)
    dr.polygon([(246, 61), (274, 61), (260, 74)], white)
    ink.lettering(dr, (260, 105), "DECK    " + str(right + 1), red, 41, 184)
    ink.lettering(dr, (260, 149), "BPM", white, 29, 93)
    ink.lettering(dr, (260, 216), str(track["bpm"]) + ".0", white, 111, 317)
    ink.lettering(dr, (260, 291), "PITCH     +0.0 %", red, 42, 272)
    ink.lettering(dr, (260, 355), "−00:%04.1f" % track["duration"], white, 61, 259)
    dr.line((158, 406, 362, 406), red, 9)
    return im


def trim(p, q, z):
    gate = q.get("top_ring")
    if not isinstance(gate, dict):
        return
    a, b = v(gate.get("inner_dia")) * 0.5, v(gate.get("outer_dia")) * 0.5
    if b <= a or a < 1:
        return
    color = ink.color(gate.get("color"), "#cbced1")
    material = S.gel(color) if gate.get("lit") else S.mat("Reflector " + color, color, 0.29, 0.71)
    S.tube(p, 0, 0, z - 0.17, a, b, 0.224, material, 165, "Machined trim")


def shaped_grip(rotor, q, r, t, h):
    # Profile stations follow the radial section. A helical index keeps
    # the tread smooth between stations without approximating it in a texture.
    k = S.dev.id
    tint = ink.color(q.get("rim_color"), "#242529")
    mold = S.mat("Tread " + tint, tint, 0.446, 0.127)
    a = q.get("knurl") or {}
    fins = q.get("side_fins") or q.get("side_profile") or q.get("side_grip") or q.get("cone")
    n = int(v(a.get("count"), v(a.get("teeth"), v(q.get("rim_ribs"), 0))))
    pocket = False
    g = M._Part()
    if q.get("facets"):
        faceted = q["facets"]
        n = faceted if isinstance(faceted, int) else faceted["count"]
        left = g.loop([(r * cos(i * tau / n), r * sin(i * tau / n), 0.08) for i in range(n)])
        right = g.loop(
            [(t * cos((i + 0.5) * tau / n), t * sin((i + 0.5) * tau / n), h - 0.11) for i in range(n)]
        )
        for i in range(n):
            g.face((left[i - 1], left[i], right[i - 1]), mold)
            g.face((right[i], right[i - 1], left[i]), mold)
        g.turn(
            [(t, h - 0.48), (t, h - 0.16), (t - 0.51, h - 0.08), (t - 1, h - 0.26), (t - 1, h - 1)],
            mold,
            124,
            ring=True,
        )
    elif k == "omnis-duo":
        # Alternating slanted cuts intersect to form diamond knurling.
        def knurl(i, j):
            slope = (i + j) % 8
            opposite = (i - j) % 8
            f = min(slope, 8 - slope, opposite, 8 - opposite)
            return -0.296 * (1 - min(1, f / 2)) if j and j < 28 else 0

        profile = [(r - (r - t) * (j / 28) ** 1.57, 0.2 + (h - 0.36) * j / 28) for j in range(29)]
        g.turn(profile, mold, 920, warp=knurl)
    else:
        u0 = 0.14
        u1 = h - 0.42
        r0 = r
        r1 = t
        teeth = 6
        skew = radians(v(a.get("angle_deg"), v(a.get("twist_deg"), 0)))
        if fins:
            u0 = v(fins.get("z0"), v(fins.get("collar_h"), h * 0.11))
            u1 = v(fins.get("z1"), v(fins.get("top_h"), h - v(fins.get("top_plate_t"), 1.27)))
            r0 = v(fins.get("fin_base_dia"), 2 * r) / 2
            r1 = v(fins.get("fin_top_dia"), v(fins.get("top_dia"), 2 * t + 1.3)) / 2
            n = int(v(fins.get("count"), v(fins.get("fins"), v(fins.get("teeth"), 24))))
            teeth = 9
            skew = v(fins.get("lean_rad"), 0.56)
            pocket = True
        if "shaped_profile" in q:
            rz = q["shaped_profile"]["rz"]
            r1, u1 = rz[1]
            g.turn(rz[1:], mold, 180)
        if k == "prime-go-plus":
            r1 = a["inner_dia"] / 2
        if not n:
            n = 130
        relief = min(0.72, r * tau / n * 0.207)
        patterns = (
            (0, 0.01, 0.07, 0.22, 1, 0.99, 0.96, 0.96, 0.78) if pocket else (0, 0, 0.14, 0.96, 1, 0.25)
        )
        groups = []
        height = u1 - u0
        tilt = height * np.tan(skew) / ((r0 + r1) / 2)
        fin_color = ink.color((fins or {}).get("fin_color"), tint)
        edge = S.mat("Fin " + fin_color, fin_color, 0.343, 0.45)
        for j in range(6):
            f = (0, 0.035, 0.28, 0.66, 0.963, 1)[j]
            rad = r0 + (r1 - r0) * f
            profile = []
            for i in range(n * teeth):
                phi = tau * i / (n * teeth) + tilt * f
                rr = rad - (1.82 if pocket else relief) * patterns[i % teeth] * (
                    0.21 if j in (0, 5) else 1
                )
                profile.append((rr * cos(phi), rr * sin(phi), u0 + height * f))
            current = g.loop(profile)
            if groups:
                old = groups[-1]
                for i in range(n * teeth):
                    g.face(
                        (old[i - 1], old[i], current[i], current[i - 1]),
                        edge if pocket and i % teeth < 3 else mold,
                        True,
                    )
            groups.append(current)
        g.turn(
            [
                (r - 0.57, 0.019),
                (r, 0.18),
                (r, max(0.22, u0)),
                (r0 - 0.16, u0 + 0.04),
                (r0 - 0.78, 0.08),
            ],
            mold,
            164,
            ring=True,
        )
        if "shaped_profile" not in q:
            g.turn(
                [
                    (r1 - 0.3, u1 - 0.44),
                    (r1, u1),
                    (r1 - 0.1, h - 0.31),
                    (r1 - 0.48, h - 0.124),
                    (t - 0.33, h - 0.12),
                    (t - 0.86, h - 0.51),
                ],
                mold,
                166,
            )
    S.holder("Side flutes", rotor, mesh=g.mesh("Shaped rim"))


def broken_ring(p, s):
    a, b = s["inner_dia"] / 2, s["outer_dia"] / 2
    S.tube(p, 0, 0, 0.04, a, b, 0.24, S.mat("Unlit lens", s["dim_color"], 0.287), 166, "Lens seat")
    if "from_deg" in s:
        angles = [(s["from_deg"], s["to_deg"])]
    else:
        angles = [(x - s["width_deg"] / 2, x + s["width_deg"] / 2) for x in s["centres_deg"]]
    g = M._Part()
    col = S.gel(s["color"])
    for start, end in angles:
        prev = None
        for alpha in np.linspace(-radians(end), -radians(start), 37):
            row = g.loop(
                [
                    (rho * cos(alpha), rho * sin(alpha), z)
                    for rho, z in (
                        (a, 0.16),
                        (a, 0.31),
                        (a + 0.19, 0.42),
                        (b - 0.17, 0.42),
                        (b, 0.31),
                        (b, 0.16),
                    )
                ]
            )
            if prev is not None:
                g.wall(prev, row, col)
            else:
                g.face(row[::-1], col)
            prev = row
        g.face(prev, col)
    S.holder("Deck arcs", p, mesh=g.mesh("Light pipe"))


def segment_dial(p, s):
    g = M._Part()
    tint = ink.color(s.get("color"), "#c9cbd0")
    m = S.gel(tint) if s.get("led_w") else S.mat("Dial ink", tint, 0.437)
    n = s["count"]
    radius = s["dia"] / 2
    dw = s["led_w"] / 2
    dh = s["led_d"] / 2
    for i in range(n):
        th = i * tau / n
        xy = [
            (cos(th) * (radius + u) - sin(th) * v, sin(th) * (radius + u) + cos(th) * v, s["z"])
            for u, v in [(-dh, -dw), (dh, -dw), (dh, dw), (-dh, dw)]
        ]
        g.face(g.loop(xy), m)
    S.holder("Position ring", p, mesh=g.mesh("Segmented display"))


def metal(p, q, r, h):
    # Fine concentric grinding left by machining, indexed to the rotating hub.
    color = ink.color(q.get("top_color"), "#a6a7a9")

    def grain():
        base = np.array([int(color[i : i + 2], 16) for i in (1, 3, 5)])
        y, x = np.mgrid[-448:448, -448:448]
        rho = np.sqrt(x * x + y * y)
        noise = np.random.default_rng(43)
        bands = noise.normal(size=1500)[np.rint(rho * 2).astype(int)]
        raw = base * (1 + 0.048 * bands + 0.013 * noise.normal(size=rho.shape))[:, :, None]
        return Image.fromarray(np.clip(raw, 0, 255).astype("uint8"))

    mat = S.mat("Spun plate " + color, r=0.315, m=0.678, image=grain)
    g = M._Part()
    g.turn(
        [(r - 0.1, h - 0.9), (r - 0.18, h - 0.29), (r - 0.29, h - 0.09), (r - 0.61, h), (r - 1.1, h)],
        mat,
        156,
        seal=True,
    )
    S.holder("Metal touch surface", p, mesh=g.mesh("Machined platter", (2 * r, 2 * r)))


def raised(p, q):
    k = S.dev.id
    r = q["dia"] / 2
    t = q["top_dia"] / 2
    h = q["h"]
    recess = (
        v(q.get("recess_dia"), v(q.get("ring_outer_dia"), v(q.get("panel_ring_dia"), r * 2 + 1.8))) / 2
    )
    if recess > r + 0.24:
        S.tube(p, 0, 0, 0.032, r - 0.27, recess, 0.24, S.recess, 168, "Bearing reveal")
    rotor = S.holder("Rotor:" + q["id"], p)
    shaped_grip(rotor, q, r, t, h)
    disp = v(q.get("display_dia")) / 2
    hub = v(q.get("hub_dia")) / 2
    n = int(v(q.get("ring_count")))
    if disp:
        face(rotor, q, t, hub, h, n)
        mask(p, q, hub, h, disp)
    elif k.startswith("traktor") or k == "prime-go-plus":
        metal(rotor, q, t, h)
        mark = q.get("marker")
        if mark:
            S.box(
                rotor,
                0,
                0.5 * (mark["r0"] + mark["r1"]),
                h - 0.019,
                mark["w_mm"],
                mark["r1"] - mark["r0"],
                0.049,
                S.ice,
                0.17,
                0.014,
                "Cue line",
            )
    elif k == "omnis-duo":
        a = S.mat("Navy laminate", q["top_color"], 0.426, 0.124)
        S.cyl(rotor, 0, 0, h - 1.42, t, 1.42, a, 0.51, 162, "Touch plate")
    else:
        art = q.get("centre_graphics") or q.get("centre_print") or {}
        if art.get("ring_dia"):
            hub = art["ring_dia"] / 2
        grooves = q.get("grooves")
        if grooves:
            hub = grooves["inner_dia"] * 0.5
            n = round(0.5 * (grooves["outer_dia"] - grooves["inner_dia"]) / grooves["pitch_mm"])
        face(rotor, q, t, hub, h, n)
        center(rotor, q, hub, h)
        if art.get("ring_dia"):
            S.tube(
                rotor,
                0,
                0,
                h - 0.14,
                hub - 0.34,
                hub + 0.34,
                0.191,
                S.mat("Hub ink", art["ring_color"], 0.36),
                125,
                "Center line",
            )
        if art.get("segments"):
            m = art["segments"]
            segment_dial(
                rotor,
                dict(
                    count=m["count"],
                    color=m["color"],
                    dia=0.5 * (m["inner_dia"] + m["outer_dia"]),
                    led_w=1.96,
                    led_d=(m["outer_dia"] - m["inner_dia"]) / 2,
                    z=h - 0.08,
                ),
            )
    trim(rotor, q, h)
    for title in ["light_ring", "centre_marker", "led_ring"]:
        s = q.get(title)
        if not s:
            continue
        if s.get("count"):
            segment_dial(p, s)
        else:
            z = v(s.get("z"), h + 0.06)
            S.tube(
                rotor,
                0,
                0,
                z - 0.18,
                s["inner_dia"] / 2,
                s["outer_dia"] / 2,
                0.18,
                S.gel(s["color"]),
                156,
                "Lighting ring",
            )
    arc = q.get("led_ring_arc") or q.get("led_ring_arcs")
    if arc:
        broken_ring(p, arc)
