"""Dossier-specific cap optics, moving jog shells, and stationary inner lenses."""

from math import cos, sin, pi, tau, radians, asin, sqrt
import __main__ as S
import numpy as np
import mechanics as M
import ink, club, four
from datum import v
from PIL import Image, ImageDraw


def pad(p, q, w, d, h):
    style = q.get("style", "")
    r = min(v(q.get("corner_r"), 1.65), 0.3 * min(w, d))
    top = q.get("top") if isinstance(q.get("top"), dict) else {}
    clr = ink.color(q.get("photo_color"), ink.color(q.get("light"), "#35363b"))
    hole = q.get("hole") if isinstance(q.get("hole"), dict) else {}
    S.box(
        p,
        0,
        0,
        0.01,
        v(hole.get("w"), w + 0.86),
        v(hole.get("d"), d + 0.86),
        0.12,
        S.recess,
        r + 0.3,
        0.055,
        "Pad reveal",
    )
    if any(k in style for k in ("lit_edge", "edge_lit", "lit_rim", "ring_lit")):
        surface = ink.color(top.get("color"), "#414247" if "grey" in style else "#18191b")
        if S.dev.id in OTHER:
            surface = ink.color(q.get("cap_color"), surface)
            top = q.get("centre") or top
        tw = v(top.get("w"), w - 2.51)
        td = v(top.get("d"), d - 2.51)
        S.box(p, 0, 0, 0.085, w, d, h * 0.81, S.gel(clr), r, 0.31, "Pad light guide")
        elastomer = S.mat("Soft touch " + surface, surface, 0.61, 0.01)
        S.box(p, 0, 0, 0.34 * h, tw, td, h * 0.66, elastomer, r * 0.68, 0.35, "Soft pad insert")
    else:
        a = S.mat("Diffuser • pad " + clr, r=0.46, glow=0.6, image=lambda: four.diffuser(clr))
        S.box(p, 0, 0, 0.04, w, d, h - 0.04, a, r, 0.7, "Silicone pad", True)


def sector(p, c, h):
    s = c["sector"]
    a = S.gel(c["light"])
    g = M._Part()
    last = None
    for i in range(25):
        angle = radians(-s["mid_deg"] + (0.5 - i / 24) * s["span_deg"])
        x0, y0 = s["cx"] - c["x"], c["y"] - s["cy"]
        r0, r1 = s["r0"], s["r1"]
        loop = g.loop(
            [
                (x0 + cos(angle) * r, y0 + sin(angle) * r, z)
                for r, z in (
                    (r0, 0.075),
                    (r1, 0.075),
                    (r1, h - 0.3),
                    (r1 - 0.27, h),
                    (r0 + 0.28, h),
                    (r0, h - 0.31),
                )
            ]
        )
        if i:
            g.wall(last, loop, a)
        else:
            g.face(loop[::-1], a)
        last = loop
    g.face(last, a)
    S.holder("Part selection", p, mesh=g.mesh("Sector key"))

    def mark():
        im = Image.new("RGB", (164, 53), c["light"])
        ink.lettering(ImageDraw.Draw(im), (82, 25), c["cap_text"], "#101113", 42, 156)
        return im

    a = S.mat("FX " + c["cap_text"], r=0.44, glow=0.34, image=mark)
    S.box(p, 0, 0, h - 0.014, 8.63, 2.51, 0.042, a, 0.19, 0.014, "Select legend", True)


def spun(p, c, w, h):
    if S.dev.id == "xdj-az" and c.get("ring_h"):
        ring = c["ring_light"]
        r = ring["inner_dia"] / 2
        r1 = ring["outer_dia"] / 2
        z = c["ring_h"]
        S.cyl(p, 0, 0, 0.011, c["hole_dia"] / 2, 0.31, S.recess, 0.11, 84, "Transport reveal")
        S.tube(p, 0, 0, 0.018, r1, w * 0.5, z - 0.018, S.black, 104, "Retaining ring")
        S.tube(p, 0, 0, 0.092, r, r1, z - 0.092, S.gel(ring["color"]), 104, "Illuminated ring")

        def spun_metal():
            y, x = np.mgrid[-196:196, -196:196]
            radius = np.hypot(x, y)
            base = np.array([int(c["cap_color"][i : i + 2], 16) for i in (1, 3, 5)])
            rgb = base * (1 + 0.076 * np.cos(1.87 * radius))[:, :, None]
            art = Image.fromarray(np.clip(rgb, 0, 255).astype("uint8"))
            dr = ImageDraw.Draw(art)
            if c["id"].endswith("play"):
                dr.polygon([(132, 140), (132, 252), (205, 196)], "#16171b")
                for x in (223, 255):
                    dr.rectangle((x, 141, x + 13, 250), "#16171b")
            else:
                ink.lettering(dr, (196, 196), "CUE", "#101115", 85, 193)
            return art

        mat = S.mat("Domed " + c["id"].split(".")[-1], r=0.346, m=0.66, image=spun_metal)
        g = M._Part()
        g.turn(
            [
                (r - 0.15, 0.18),
                (r - 0.15, h - 0.64),
                (r - 0.26, h - 0.29),
                (r - 0.59, h - 0.056),
                (r - 1, h),
            ],
            mat,
            104,
            seal=True,
        )
        S.holder("Spun metal cap", p, mesh=g.mesh("Spun key", (r * 2, r * 2)))
        return
    sign = S.dev.id == "ddj-rev7"
    cap = c.get("cap") or c.get("face") or {}
    if not isinstance(cap, dict):
        cap = {}
    r1 = w / 2
    r0 = v(cap.get("dia"), w - 4.45) / 2
    S.cyl(p, 0, 0, 0.03, r1 + 0.71, 0.34, S.recess, 0.14, 76, "Transport reveal")
    S.tube(p, 0, 0, 0.15, r0 + 0.12, r1, max(0.62, h - 0.86), S.gel(c["light"]), 96, "Illuminated ring")
    if sign:
        S.tube(p, 0, 0, 0.12, r1 - 0.18, r1 + 0.51, 0.55, S.steel, 92, "Chrome bezel")
    a = S.mat("Turned key", "646669" if sign else "34353a", 0.29, 0.78)
    g = M._Part()
    edge = [(r0 - 0.35, 0.21), (r0, 0.51), (r0, h - 0.79), (r0 - 0.35, h - 0.31)]
    for j in range(1, 25):
        t = j / 24
        edge.extend(
            [
                (r0 * (1 - t) + 0.3, h - 0.22 * (1 - t) ** 2),
                (r0 * (1 - t) + 0.23, h - 0.22 * (1 - t) ** 2 - 0.032),
            ]
        )
    g.turn(edge, a, 80, seal=True)
    S.holder("Spun metal cap", p, mesh=g.mesh("Spun key"))
    if c["id"].endswith("play"):
        g = M._Part()
        g.face(g.loop([(-3.5, -2.07, h + 0.03), (-0.39, 0, h + 0.03), (-3.5, 2.07, h + 0.03)]), S.ice)
        S.holder("Play", p, mesh=g.mesh("Play"))
        for x in (0.65, 3.07):
            S.box(p, x, 0, h - 0.03, 0.9, 4.1, 0.07, S.ice, 0.18, 0.026, "Pause")
    elif c.get("cap_text") or c["id"].endswith("cue"):
        label = str(c.get("cap_text") or "CUE")

        def art():
            im = Image.new("RGB", (172, 52), "#34353a")
            ink.lettering(ImageDraw.Draw(im), (86, 26), label, "#d0d0d6", 45, 164)
            return im

        a = S.mat("Actuator " + label, r=0.37, m=0.45, image=art)
        S.box(p, 0, 0, h - 0.06, 12, 3.88, 0.089, a, 0.23, 0.028, "Label", True)


def segment(p, n, pts, material):
    g = M._Part()
    g.turn(pts, material, 168, ring=True)
    return S.holder(n, p, mesh=g.mesh(n))


def aperture(p, c, w, d, z, r, hub, kind):
    # Arc edges lie on the measured lens diameter. Straight edges use the
    # recorded display flats. The black surround stays still as the deck rotates.
    if kind == "portrait":
        a = asin((w * 0.5) / r)
        xy = [
            (r * cos(start + 2 * a * i / 64), r * sin(start + 2 * a * i / 64), 0)
            for start in (pi * 0.5 - a, pi * 1.5 - a)
            for i in range(65)
        ]
    else:
        a = asin((d * 0.5) / r)
        xy = [
            (r * cos(start + 2 * a * i / 64), r * sin(start + 2 * a * i / 64), 0)
            for start in (-a, pi - a)
            for i in range(65)
        ]
    a = S.mat("Smoked acrylic", "090a0b", 0.158, 0.1)
    S.cyl(p, 0, 0, 0.31, hub - 0.12, z - 0.72, a, 0.47, 144, "Fixed inner hub")
    # The black moulding is cut to the same outline as the surface, sunk by .42 mm.
    g = M._Part()
    lower = g.loop([(x, y, z - 0.58) for x, y, v0 in xy])
    edge = g.loop([(x * 1.006, y * 1.006, z - 0.15) for x, y, v0 in xy])
    rim = g.loop([(x * 1.02, y * 1.02, z - 0.04) for x, y, v0 in xy])
    outer = g.loop(
        [
            ((hub - 0.29) * x / sqrt(x * x + y * y), (hub - 0.29) * y / sqrt(x * x + y * y), z - 0.04)
            for x, y, v0 in xy
        ]
    )
    g.wall(edge, lower, S.recess)
    g.wall(rim, edge, a)
    g.wall(outer, rim, a, False)
    S.holder("Lens gasket", p, mesh=g.mesh("Display surround"))
    n = "Pixels:" + c["id"]
    side = "R" if "right" in c["id"] else "L"
    a = S.mat("Display • " + c["id"], r=0.186, m=0.03, glow=0.65, image=lambda: deck_image(w, d, side))
    g = M._Part()
    g.face(g.loop(xy), a)
    o = S.holder(n, p, (0, 0, z - 0.38), g.mesh(n, (w, d)))
    o["screen"] = True


def deck_image(w, d, side):
    W, H = round(6 * w), round(6 * d)
    im = Image.new("RGB", (W, H), "#05080d")
    dr = ImageDraw.Draw(im)
    right = side == "R"
    track = club.audio()[int(right)]
    accent = "#24c5fa" if right else "#fa6238"
    white = "#f4f4f7"
    for i, a in enumerate(np.array_split(track["peaks"][:1600], int(W * 0.87))):
        x = i + round(0.065 * W)
        v = max(a[:, 0].max(), a[:, 1].max()) * 0.175 * H
        col = "#d99537" if a[:, 3].mean() > 0.32 else "#3b98ef"
        dr.line((x, 0.5 * H - v, x, 0.5 * H + v), col)
        dr.line((x, 0.5 * H - v * 0.36, x, 0.5 * H + v * 0.36), white)
    dr.line((W * 0.5, H * 0.33, W * 0.5, H * 0.67), accent, 2)
    ink.lettering(dr, (W * 0.5, H * 0.12), track["name"], accent, H * 0.106, W * 0.65)
    ink.lettering(dr, (W * 0.5, H * 0.274), str(track["bpm"]) + ".0", white, H * 0.179, W * 0.51)
    ink.lettering(dr, (W * 0.5, H * 0.75), "00:00.0", white, H * 0.172, W * 0.59)
    ink.lettering(dr, (W * 0.5, H * 0.893), "CUE", accent, H * 0.091, W * 0.41)
    return im


def finger_pads(g, q, lean=0):
    spec = q["grips"]
    # The raised rectangular grip bosses are bent around the circular frustum.
    # Their height follows the digitized radius-height profile at both edges.
    a = S.mat("Slope grip", spec["color"], 0.44)
    rp, zp = zip(*q["profile_rh"])
    assert all(a <= b for a, b in zip(rp, rp[1:]))
    r0 = spec["radius_mm"]
    for j in range(spec["count"]):
        ang = tau * j / spec["count"]
        rows = []
        for k, (scale, z) in enumerate(((0.98, -0.16), (1, 0.33), (0.97, 0.67), (0.9, 0.93), (0.8, 1))):
            pts = []
            for i in range(32):
                t = tau * i / 32
                rad = r0 + 0.5 * spec["radial_mm"] * scale * np.sign(cos(t)) * abs(cos(t)) ** 0.52
                u = 0.5 * spec["tangential_mm"] * scale * np.sign(sin(t)) * abs(sin(t)) ** 0.52
                angle = ang + (u + (rad - r0) * lean) / rad
                pts.append(
                    (rad * cos(angle), rad * sin(angle), np.interp(rad, rp, zp) + z * spec["raise_mm"])
                )
            row = g.loop(pts)
            if rows:
                g.wall(rows[-1], row, a)
            else:
                g.face(row[::-1], a)
            rows.append(row)
        mid = g.loop([(r0 * cos(ang), r0 * sin(ang), np.interp(r0, rp, zp) + spec["raise_mm"])])[0]
        for i in range(32):
            g.face((mid, rows[-1][i - 1], rows[-1][i]), a, True)


def flx10(p, q):
    rotor = S.holder("Rotor:" + q["id"], p)
    h = q["h"]
    r = q["dia"] / 2
    top = q["top_dia"] / 2
    hub = q["hub_dia"] / 2
    S.tube(p, 0, 0, 0.02, r - 0.43, q["recess_dia"] / 2, 0.24, S.recess, 156, "Deck clearance")
    g = M._Part()
    profile = list(reversed(q["profile_rh"][3:]))
    g.turn(profile + [(top, 0.32)], S.black, 176, ring=True)
    finger_pads(g, q, 0.39)
    S.holder("Rubber grip", rotor, mesh=g.mesh("Sloping grip bosses"))
    edge = q["edge_ring"]
    light = S.gel(edge["color"]) if edge["lit"] else S.steel
    segment(
        rotor,
        "Ring barrel",
        [(86.7, 12.78), (86.8, 13.06), (85.3, 16.2), (83.3, 16.2), (82.1, 13)],
        S.poly,
    )
    segment(rotor, "Ring lens", [(84.9, 15.51), (85.31, 16.18), (83.34, 17.2), (82.91, 17.1)], light)
    segment(
        rotor,
        "Touch surface",
        [
            (top, 16.87),
            (top, 17.24),
            (82.2, h),
            (81.91, h),
            (hub + 1.03, h),
            (hub + 0.63, h),
            (hub + 0.16, h - 0.57),
            (hub + 0.16, h - 1.2),
        ],
        S.mat("Satin touch", "131416", 0.29, 0.62),
    )
    shape = q["display_shape"]
    aperture(p, q, shape["w"], shape["d"], h - 0.17, q["display_dia"] / 2, hub, "landscape")


def rev7(p, q):
    rotor = S.holder("Rotor:" + q["id"], p)
    r = q["dia"] / 2
    h = q["h"]
    top = q["top_dia"] / 2
    hub = 41
    g = M._Part()
    profile = q["profile_rz"]
    g.turn(profile + [(hub + 0.18, h), (hub + 0.18, 1.02)], S.black, 186, ring=True)
    g.turn(
        [
            (r - 0.6, 0.18),
            (r + 0.02, 0.39),
            (r + 0.02, 1.69),
            (r - 0.51, 2.25),
            (99.18, 5.93),
            (98.62, 5.42),
        ],
        S.steel,
        186,
        ring=True,
    )
    spec = q["rings"]["dot_band"]
    rp, zp = zip(*reversed(profile))
    for j, (radius, count) in enumerate(zip(spec["rows_r"], spec["rows_count"])):
        z = np.interp(radius, rp, zp)
        for i in range(count):
            a = tau * (i + 0.5 * j) / count
            x, y = cos(a), sin(a)
            rows = []
            for scale, dz in ((1, -0.055), (0.974, 0.22), (0.83, 0.38)):
                pts = []
                for k in range(10):
                    b = tau * k / 10
                    rr = radius + cos(b) * scale * spec["dot_mm"][1] / 2
                    dt = sin(b) * scale * spec["dot_mm"][0] / 2
                    pts.append((rr * x - y * dt, rr * y + x * dt, z + dz - (rr - radius)))
                rim = g.loop(pts)
                if rows:
                    g.wall(rows[-1], rim, S.steel)
                rows.append(rim)
            g.face(rows[-1], S.nickel)
    g.turn([(88.1, 14.6), (89.64, 14.76), (88.24, 16.37), (87.95, 16.31)], S.steel, 154, ring=True)
    profile = [(top - 0.03, h - 0.34), (top - 0.24, h + 0.03)]
    for radius in range(84, 46, -2):
        profile.extend([(radius + 0.23, h + 0.09), (radius, h + 0.003), (radius - 0.23, h + 0.09)])
    profile.extend([(hub + 0.67, h + 0.09), (hub + 0.22, h - 0.24), (hub + 0.22, h - 0.39)])
    g.turn(profile, S.mat("Vinyl texture", "#101114", 0.31, 0.38), 166, ring=True)
    S.holder("Die-cast platter", rotor, mesh=g.mesh("Ovals and record"))
    S.box(p, 0, q["marker"]["r"], 0.012, 4, 5.32, 0.081, S.ice, 0.37, 0.032, "Panel index")
    disp = q["centre"]
    win = disp["window"]
    aperture(p, q, win["w"], win["d"], h - 0.09, win["d"] / 2, hub, "portrait")
    for i in range(4):
        S.tube(
            p, 0, 0, h - 0.14, 37.45 + i * 0.72, 37.88 + i * 0.72, 0.11, S.poly, 144, "Turned retainer"
        )


def led(p, q):
    spec = q["leds"]
    colors = spec["colors"]
    n = spec["count"]
    w = spec["w"]
    d = spec["d"]
    columns = spec.get("columns") or [q["x"]]
    if n == 1:
        S.box(p, 0, 0, 0.011, w, d, 0.16, S.gel(colors[0]), 0.2, 0.066, "Indicator")
        return
    bank = next((f"ch{i}_meter" for i in range(1, 5) if "ch" + str(i) in q["id"]), "main_meter")
    for col, x in enumerate(columns):
        x -= q["x"]
        mid = q["y"] - (spec["y0"] + (n - 1) * spec["pitch"] * 0.5)
        S.box(
            p,
            x,
            mid,
            0.01,
            w + 0.8,
            (n - 1) * spec["pitch"] + d + 1,
            0.16,
            S.recess,
            0.33,
            0.05,
            "Meter seat",
        )
        for i, color in enumerate(colors):
            y = q["y"] - spec["y0"] - i * spec["pitch"]
            a = (
                S.mat("Meter diode " + color, color, 0.26, 0, 0.42)
                if i >= n - v(spec.get("lit"), n)
                else S.mat("Diode shade " + color, color, 0.35, 0.28)
            )
            S.box(
                p,
                x,
                y,
                0.17,
                w,
                d,
                0.13,
                a,
                0.31,
                0.052,
                "LED.mixer." + bank + "." + str(col) + "." + str(n - 1 - i),
            )


def controls(p, q, w, d, h):
    k = S.dev.id
    if k not in ("ddj-flx10", "ddj-rev7"):
        return family(p, q, w, d, h)
    t = q["type"]
    if t == "jog_wheel":
        (flx10 if k == "ddj-flx10" else rev7)(p, q)
    elif t == "performance_pad":
        pad(p, q, w, d, h)
    elif t == "led_meter" and k == "ddj-flx10":
        led(p, q)
    elif t == "led_meter":
        club.meter(p, q, w, d)
    elif t == "paddle_lever":
        club.paddle(p, q, w, d, h, True)
    elif q.get("sector"):
        sector(p, q, h)
    elif "transport" in q.get("style", "") and w > 27:
        spun(p, q, w, h)
    else:
        return False
    return True


def calibrated_meter(p, q):
    import re

    s = q.get("leds") or {}
    mandatory = ["colors", "count", "pitch"]
    if not isinstance(s, dict) or not all(k in s for k in mandatory):
        return False
    colors = s["colors"]
    n = s["count"]
    if len(colors) == 1 and n > 1:
        colors = colors * n
    if q["id"] == "fx.beat_indicators":
        w, d = q["window"]["w"], q["window"]["d"]

        def indicators():
            im = Image.new("RGB", (round(w * 14), round(d * 14)), "#090c0e")
            dr = ImageDraw.Draw(im)
            for col, x in enumerate(s["columns"]):
                for i in range(n):
                    y = s["y0"] + s["pitch"] * i
                    ink.lettering(
                        dr,
                        ((x - q["x"] + w / 2) * 14, (y - q["y"] + d / 2) * 14),
                        s["legends"][col * n + i],
                        colors[i],
                        39,
                        s["w"] * 14,
                    )
            return im

        a = S.mat("Beat indicator bank", r=0.271, glow=0.58, image=indicators)
        S.box(p, 0, 0, 0.012, w, d, 0.34, a, 0.83, 0.152, "Beat window", True)
        return True
    if not isinstance(colors, list) or not isinstance(n, int) or len(colors) != n:
        return False
    if not all(isinstance(c, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", c) for c in colors):
        return False
    w = v(s.get("w"), v(s.get("dia"), 1.7))
    d = v(s.get("d"), v(s.get("dia"), 1.7))
    if min(w, d) <= 0:
        return False
    horizontal = q.get("orientation") == "horizontal" or q["id"].endswith("search_leds")
    if n == 1:
        for x in s.get("columns") or [q["x"]]:
            S.box(p, x - q["x"], 0, 0.019, w, d, 0.14, S.gel(colors[0]), 0.23, 0.047, "Indicator lens")
        return True
    pitch = v(s.get("pitch"))
    if not pitch:
        return False
    xs = s.get("columns") or [q["x"]]
    if not isinstance(xs, list) or not all(isinstance(x, (float, int)) for x in xs):
        return False
    name = q["id"]
    channel = re.search(r"(?:ch(?:annel)?|meter|vu|deck)_?([1-4])(?:[._]|$)", name)
    names = None
    if len(xs) == 4 and "master" in q["name"].lower():
        names = ["ch1_meter.0", "main_meter.0", "main_meter.1", "ch2_meter.0"]
    if len(xs) == 2 and "channel" in q["name"].lower() and "master" not in q["name"].lower():
        names = ["ch1_meter.0", "ch2_meter.0"]
    if len(xs) == 1 and channel:
        names = ["ch" + channel.group(1) + "_meter.0"]
    prefix = "LED.mixer."
    if S.dev.id in OTHER:
        by_letter = re.search(r"(?:ch|meter)_([a-d])(?:[._]|$)", name)
        if by_letter and S.dev.id.startswith("traktor"):
            names = ["ch" + str(ord(by_letter.group(1)) - 96) + "_meter.0"]
        if name in ["channel_left.vu", "channel_right.vu"]:
            names = ["ch" + ("1" if "left" in name else "2") + "_meter.0"]
        if len(xs) == 2 and name in ["mixer.vu", "mixer.level_meter_ch"]:
            names = ["ch1_meter.0", "ch2_meter.0"]
        if name.startswith(("mic1.", "sampler.", "ch_a.", "ch_b.")) or horizontal:
            prefix = "Signal." + name + "."
    if not names:
        names = [
            "main_meter." + str(i + int(name.endswith(("meter_r", "master_r", "master_vu_r"))))
            for i in range(len(xs))
        ]
    for x, key in zip(xs, names):
        dx = x - q["x"]
        if horizontal:
            S.box(
                p,
                0,
                0,
                0.014,
                w + pitch * (n - 1) + 0.8,
                d + 1,
                0.16,
                S.recess,
                0.33,
                0.055,
                "Horizontal meter bed",
            )
        else:
            ymid = q["y"] - v(s.get("y0"), q["y"] - pitch * (n - 1) / 2) - (n - 1) * pitch * 0.5
            S.box(
                p,
                dx,
                ymid,
                0.016,
                w + 0.76,
                pitch * (n - 1) + d + 0.8,
                0.16,
                S.recess,
                0.33,
                0.055,
                "Meter bed",
            )
        for i, color in enumerate(colors):
            idx = i if horizontal else n - 1 - i
            if name in ("mixer.level_meter_master_a", "mixer.level_meter_master_b"):
                idx = 2 * idx + int(name.endswith("_a"))
            pos = (i - (n - 1) / 2) * pitch
            xx, yy = (pos, 0) if horizontal else (dx, ymid - pos)
            lit = (i if horizontal else n - 1 - i) < v(s.get("lit"), n)
            a = (
                S.mat("Meter diode " + color, color, 0.26, 0, 0.49)
                if lit
                else S.mat("Frosted shade " + color, "342426", 0.47)
            )
            S.box(p, xx, yy, 0.177, w, d, 0.094, a, 0.23, 0.03, prefix + key + "." + str(idx))
    return True


def screen(p, q, w, d):
    s = q.get("screen")
    if not isinstance(s, dict) or not all(v(s.get(k)) > 0 for k in ("w", "d")):
        return False
    if s["w"] < 80 and s["d"] < 80 and S.dev.id != "traktor-s4-mk3":
        return False
    x = v(s.get("x"), q["x"]) - q["x"]
    y = q["y"] - v(s.get("y"), q["y"])
    if "plan_y0" in s and "plan_y1" in s:
        y = (q["y"] - 0.5 * (s["plan_y0"] + s["plan_y1"])) / cos(p.rotation_euler.x)
    if abs(x) + s["w"] / 2 > w / 2 + 0.5 or abs(y) + s["d"] / 2 > d / 2 + 1:
        return False
    glass = S.mat("Black ceramic trim", "0a0b0e", 0.136, 0.11)
    S.box(p, 0, 0, 0.016, w, d, 0.52, glass, 1.77, 0.18, "Cover glass")
    S.box(p, x, y, 0.516, s["w"] + 1, s["d"] + 1, 0.15, S.recess, 0.52, 0.055, "Optical mask")
    club.pixels(p, q, s["w"], s["d"], (x, y, 0.688), "deck" if s["w"] >= s["d"] else "mixer")
    return True


def family(p, q, w, d, h):
    from rims import scalloped, opus, grv6

    t, n, k = q["type"], q["id"], S.dev.id
    style = q.get("style", "")
    if k not in DDJS:
        return other(p, q, w, d, h)
    if t == "jog_wheel":
        if k == "opus-quad":
            opus(p, q)
        elif k == "ddj-grv6":
            grv6(p, q)
        else:
            scalloped(p, q)
    elif t == "performance_pad" and "pad_unlit" not in style:
        pad(p, q, w, d, h)
    elif t == "led_meter":
        if k == "ddj-rev5" and n == "mixer.level_meter":
            club.meter(p, q, w, d)
        else:
            return calibrated_meter(p, q)
    elif t == "paddle_lever" and k == "ddj-rev5" and q.get("housing", {}).get("rect"):
        club.paddle(p, q, w, d, h, True)
    elif t == "display":
        return screen(p, q, w, d)
    elif (
        t == "button"
        and q.get("dia")
        and w > 16
        and q.get("light")
        and (n.endswith(("play", "cue", "play_pause")) or "transport" in style)
    ):
        spun(p, q, w, h)
    elif n.endswith("merge_fx") and q.get("ring_dia"):
        r = q["ring_dia"] / 2
        S.tube(p, 0, 0, 0.01, r - 2.36, r, 0.71, S.gel("#2976ec"), 84, "Combine ring")
        S.C.knob(p, "browse", w, h)
    else:
        return False
    return True


DDJS = "ddj-flx4 ddj-flx2 ddj-400 ddj-rev1 ddj-rev5 ddj-grv6 ddj-flx6 xdj-az xdj-rx3 xdj-xz opus-quad".split()

OTHER = "djm-a9 djcontrol-inpulse-200-mk2 djcontrol-inpulse-300-mk2 djcontrol-inpulse-500-silver-edition djcontrol-inpulse-t7 djm-900nxs2 djm-s5 djm-s7 inpulse-500 mixstream-pro-plus mixtrack-platinum-fx mixtrack-pro-fx ns4fx numark-scratch omnis-duo prime-2 prime-4-plus prime-go-plus rane-one rane-one-mkii rane-seventy rane-seventy-two-mkii rane-system-one rane-twelve-mkii reloop-buddy reloop-elite reloop-mixon-8-pro reloop-mixtour-pro reloop-ready roland-dj-808 sc-live-2 sc-live-4 sc6000-prime traktor-kontrol-s2-mk3 traktor-kontrol-s3 traktor-mx2 traktor-s4-mk3 x1850-prime xone-96".split()


def effect(p, q, w, d):
    s = q.get("screen") or {}
    parts = q.get("oleds") or [s]
    if not all(isinstance(z, dict) and z.get("w") and z.get("d") for z in parts):
        return False
    S.box(
        p, 0, 0, 0.018, w, d, 0.47, S.mat("FX cover", "0c0d11", 0.181, 0.06), 1.22, 0.16, "Smoked lens"
    )

    def art():
        # The UV atlas keeps independently mounted FX modules on a single material.
        im = Image.new("RGB", (448 * len(parts), 217), "#090b0f")
        dr = ImageDraw.Draw(im)
        for j, rect in enumerate(parts):
            x = j * 448 + 224
            accent = "#41c3ff" if S.dev.id in ("djm-a9", "x1850-prime") else "#dee2e5"
            if q["id"] == "strip.oled":
                ink.lettering(dr, (x, 108), "DVS    33.3    +0.0 %", accent, 133, 389)
            elif q["id"] == "trs.display":
                ink.lettering(dr, (x, 108), "124.0", "#ff6236", 152, 383)
            else:
                ink.lettering(
                    dr, (x, 52), ["ECHO", "FILTER", "REVERB", "FLANGER"][j % 4], accent, 81, 339
                )
                dr.line((x - 191, 100, x + 191, 100), "#515459", 4)
                ink.lettering(dr, (x, 154), "1/2     BEAT     124.0", "#dfe8ed", 53, 388)
        return im

    g = M._Part()
    a = S.mat("Effect • " + q["id"], r=0.204, glow=0.47, image=art)
    for rect in parts:
        x = v(rect.get("x"), q["x"]) - q["x"]
        y = q["y"] - v(rect.get("y"), q["y"])
        u, b = rect["w"] / 2, rect["d"] / 2
        g.face(
            g.loop(
                [
                    (x - u, y - b, 0.501),
                    (x + u, y - b, 0.501),
                    (x + u, y + b, 0.501),
                    (x - u, y + b, 0.501),
                ]
            ),
            a,
        )
    n = "Pixels:" + q["id"]
    mesh = g.mesh(n)
    uv = mesh.uv_layers.new(name="FX atlas")
    for l in mesh.loops:
        i, j = divmod(l.vertex_index, 4)
        uv.data[l.index].uv = ((i + int(j in (1, 2))) / len(parts), int(j > 1))
    o = S.holder(n, p, mesh=mesh)
    o["screen"] = True
    o["modules"] = len(parts)
    return True


def other(p, q, w, d, h):
    import rims

    t, n, k = q["type"], q["id"], S.dev.id
    style = q.get("style") or ""
    if k not in OTHER:
        return False
    if (
        k == "omnis-duo"
        and q.get("surface") == "top"
        and t in ("knob", "encoder", "performance_pad", "button")
    ):
        navy(p, q, w, d, h)
        return True
    if (
        t == "button"
        and style in ("legend_lit", "silver_cap")
        and k in ("mixtrack-platinum-fx", "mixtrack-pro-fx", "mixstream-pro-plus", "ns4fx")
    ):
        cap = ink.color(q.get("cap_color"), "#17181a")
        light = ink.color(q.get("light"), "#dadbdd")
        silver = style == "silver_cap"
        label = (
            ">||"
            if q.get("cap_icon") == "play_pause"
            else q.get("cap_text") or ("CUE" if n.endswith(".cue") else "")
        )
        hole = q.get("hole") or {}
        S.box(
            p,
            0,
            0,
            0.009,
            v(hole.get("w"), w + 0.9),
            v(hole.get("d"), d + 0.9),
            0.18,
            S.recess,
            1.02,
            0.079,
            "Key opening",
        )
        a = S.mat(
            "Transport " + cap + light + str(label),
            r=0.32,
            m=0.34 if silver else 0.03,
            glow=0.15,
            image=lambda: ink.cap(str(label), light, cap),
        )
        S.box(p, 0, 0, 0.042, w, d, h - 0.042, a, 0.97, 0.44, "Backlit insert", True)
        return True
    if t == "jog_wheel" and q.get("platter", {}).get("strobe_band"):
        rims.motor(p, q)
    elif t == "jog_wheel" and v(q.get("scallops")):
        rims.scalloped(p, q)
    elif t == "jog_wheel" and q.get("dimples"):
        dim = q["dimples"]
        count = dim["count"]
        c = {
            **q,
            "scallop": {
                "count": count,
                "r_mm": dim["r_mm"],
                "w_mm": dim["size_mm"][0],
                "d_mm": dim["size_mm"][1],
                "phase_deg": dim["first_deg"],
            },
        }
        rims.scalloped(p, c)
    elif t in ("jog", "jog_wheel"):
        rims.raised(p, q)
    elif n.endswith("start_stop") and t == "button" and style == "framed" and k.startswith("rane-"):
        body = q.get("bezel") or {}
        top = q.get("face") or {}
        S.box(
            p,
            0,
            0,
            0.008,
            v(body.get("w"), w + 1.3),
            v(body.get("d"), d + 1.3),
            0.35,
            S.poly,
            1.66,
            0.103,
            "Reveal",
        )
        S.box(p, 0, 0, 0.22, w, d, h - 0.22, S.gel(q["light"]), 1.14, 0.39, "Perimeter light")

        def art():
            im = Image.new("RGB", (312, 312), q.get("cap_color", "#131417"))
            ink.lettering(ImageDraw.Draw(im), (156, 156), "START • STOP", "#eef0ed", 31, 239)
            return im

        a = S.mat("Start actuator", r=0.38, image=art)
        S.box(
            p,
            0,
            0,
            0.49,
            v(top.get("w"), w - 1.44),
            v(top.get("d"), d - 1.44),
            h - 0.37,
            a,
            0.93,
            0.3,
            "Plunger",
            True,
        )
    elif t == "performance_pad" and "pad_unlit" not in style:
        pad(p, q, w, d, h)
    elif t == "led_meter":
        if k == "djm-s7" and n == "mixer.level_meter":
            club.meter(p, q, w, d)
        else:
            return calibrated_meter(p, q)
    elif (
        t == "paddle_lever"
        and q.get("well")
        and k
        in (
            "reloop-buddy",
            "reloop-mixon-8-pro",
            "mixstream-pro-plus",
            "mixtrack-pro-fx",
            "mixtrack-platinum-fx",
            "ns4fx",
        )
    ):
        well = q["well"]
        rect = well.get("rect")
        width = rect[2] - rect[0] if rect else well["w"]
        depth = rect[3] - rect[1] if rect else well["d"]
        S.box(p, 0, 0, 0.01, width, depth, 0.46, S.poly, 1.8, 0.17, "FX lever bezel")
        S.box(p, 0, 0, 0.42, width - 1.76, depth - 1.76, 0.2, S.recess, 1.24, 0.074, "Light well")
        for sign in (-1, 1):
            S.box(
                p,
                0,
                sign * depth * 0.337,
                0.58,
                width - 5.2,
                1.35,
                0.74,
                S.black,
                0.48,
                0.25,
                "Bump stop",
            )
        rocker = S.holder("FX rocker " + n, p, (0, 0, 0.66))
        top = h - 0.66
        S.box(rocker, 0, 0, -0.47, w * 0.65, d, top * 0.75, S.poly, 0.66, 0.39, "Rocker shaft")
        cap = q.get("cap") or {}
        shade = ink.color(cap.get("color"), "#141417")
        a = S.mat("Lever " + shade, shade, 0.259, 0.21 if k.startswith("reloop") else 0.63)
        g = M._Part()
        g.mould(
            [
                (w - 1, d - 0.23, top * 0.54),
                (w, d, top * 0.66),
                (w, d, top - 0.48),
                (w - 0.6, d - 0.6, top - 0.11),
                (w - 1, d - 1, top),
            ],
            a,
            0.66,
            6,
        )
        S.holder("Lever grip", rocker, mesh=g.mesh("Lever cap"))
        if ink.color(q.get("light"), None):
            S.box(
                rocker,
                0,
                0,
                top - 0.094,
                w * 0.81,
                1.2,
                0.14,
                S.gel(q["light"]),
                0.31,
                0.052,
                "Light guide",
            )
    elif t == "paddle_lever" and q.get("housing", {}).get("rect") and h > 4:
        club.paddle(p, q, w, d, h, True)
    elif t == "display":
        if n.endswith("pad_displays"):
            four.oleds(p, q, w, d)
        elif not screen(p, q, w, d):
            return effect(p, q, w, d)
    elif (
        t == "button"
        and q.get("dia")
        and w > 16
        and ink.color(q.get("light"), None)
        and (n.endswith(("play", "cue", "play_pause")) or "transport" in style)
    ):
        spun(p, q, w, h)
    else:
        return False
    return True


def navy(p, q, w, d, h):
    # Circular caps, single-ended beat keys and printed unlit cue pads.
    shape = q.get("shape")
    if q["type"] in ("knob", "encoder"):
        u = w / 2
        top = v(q.get("top_face_dia"), v(q.get("top_dia"), w - 2.1)) / 2
        a = S.mat("Marine dial", q.get("body_color", "#14273d"), 0.492, 0.11)

        def tread(i, j):
            return (0, -0.11, -0.22, -0.08)[i % 4] * (1 if j in (2, 3) else 0)

        g = M._Part()
        g.turn(
            [
                (u - 0.32, 0.12),
                (u, 0.61),
                (u - 0.12, 1.3),
                (top + 0.72, h - 1.17),
                (top + 0.46, h - 0.5),
                (top, h - 0.086),
            ],
            a,
            184,
            seal=True,
            warp=tread,
        )
        S.holder("Knurled dial", p, mesh=g.mesh("Dial"))
        dot = q.get("pointer")
        if dot and dot.get("kind") == "dot":
            S.cyl(p, 0, dot["r_mm"], h - 0.11, dot["dia"] / 2, 0.11, S.ice, 0.035, 36, "Index dot")
        return
    color = ink.color(q.get("cap_color"), "#1b3048")
    fg = ink.color(q.get("light"), "#dfe4ea")
    icon = q.get("cap_icon")
    txt = q.get("cap_text")
    letter = q.get("pad_letter")

    def draw():
        im = Image.new("RGB", (224, 224), color)
        g = ImageDraw.Draw(im)
        if letter:
            x, y = letter["offset_mm"]
            size = letter["size_mm"] * 224 / w
            ink.lettering(g, (x * 224 / w, y * 224 / d), letter["text"], letter["color"], size, 48)
        elif icon == "play_pause":
            g.polygon([(68, 76), (68, 148), (117, 112)], fg)
            for x in [129, 152]:
                g.rectangle((x, 78, x + 10, 145), fg)
        elif icon in ("arrow_left", "arrow_right", "skip_back", "skip_fwd"):
            sign = 1 if icon in ("arrow_right", "skip_fwd") else -1
            g.polygon([(112 - sign * 28, 67), (112 + sign * 36, 112), (112 - sign * 28, 157)], fg)
            if icon.startswith("skip"):
                g.line((112 + sign * 43, 67, 112 + sign * 43, 157), fg, 8)
        elif icon == "power":
            g.arc((56, 56, 168, 168), -62, 242, fg, 9)
            g.line((112, 43, 112, 100), fg, 9)
        elif icon == "dot":
            g.ellipse((91, 91, 133, 133), fg)
        elif icon == "headphones":
            g.arc((58, 58, 166, 166), 180, 360, fg, 9)
            for x in (58, 149):
                g.rounded_rectangle((x, 107, x + 18, 150), 6, fg)
        elif icon == "bluetooth":
            g.line([(77, 76), (146, 146), (112, 176), (112, 48), (146, 78), (77, 148)], fg, 10)
        elif txt:
            ink.lettering(g, (112, 112), txt, fg, 63, 148)
            if shape == "pill":
                g.rounded_rectangle((12, 27, 212, 197), 79, outline=fg, width=4)
        return im

    a = S.mat("Inset " + q["id"], r=0.49, glow=0.14, image=draw)
    if q.get("dia"):
        radius = v(q.get("top_dia"), w) * 0.5
        S.cyl(
            p,
            0,
            0,
            0.019,
            v(q.get("hole_dia"), w + 0.77) * 0.5,
            0.084,
            S.recess,
            0.039,
            62,
            "Button well",
        )
        g = M._Part()
        g.turn(
            [(w / 2, 0.16), (w / 2, h - 0.21), (radius, h - 0.053), (radius - 0.16, h)],
            a,
            70,
            seal=True,
        )
        S.holder("Round key", p, mesh=g.mesh("Navy button", (2 * radius, 2 * radius)))
        if q.get("ring"):
            s = q["ring"]
            S.tube(
                p, 0, 0, 0.008, s["inner_dia"] * 0.5, s["outer_dia"] * 0.5, 0.18, S.black, 68, "Ring"
            )
    else:
        hole = q.get("hole") or {}
        W, D = v(hole.get("w"), w + 0.8), v(hole.get("d"), d + 0.8)
        if shape == "d_key":
            sign = -1 if q["round_end"] == "left" else 1

            def shell(ww, dd, z0, z1, tint, name):
                def ring(z, b):
                    x, y = ww / 2 - b, dd / 2 - b
                    points = [
                        ((x - y + y * cos(u)) * sign, y * sin(u) * sign, z)
                        for u in np.linspace(-pi / 2, pi / 2, 23)
                    ]
                    points.extend([(-x * sign, sign * y, z), (-x * sign, -sign * y, z)])
                    return g.loop(points)

                g = M._Part()
                bottom = ring(z0, 0)
                mid = ring(z1 - 0.052, 0)
                top = ring(z1, 0.1)
                g.wall(bottom, mid, tint)
                g.wall(mid, top, tint)
                g.face(top, tint)
                S.holder(name, p, mesh=g.mesh(name, (ww, dd)))

            shell(W, D, 0.01, 0.11, S.recess, "D recess")
            shell(w, d, 0.055, h, a, "Beat step")
        else:
            r = v(q.get("corner_r"), 1.3)
            S.box(p, 0, 0, 0.018, W, D, 0.104, S.recess, r + 0.4, 0.039, "Aperture")
            S.box(p, 0, 0, 0.046, w, d, h - 0.046, a, r, min(0.36, 0.23 * h), "Navy pad", True)
