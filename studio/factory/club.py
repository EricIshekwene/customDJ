"""Separate, authored hardware for the CDJ-3000 and DJM-S11."""

from math import tau, sin, cos, radians
from functools import lru_cache
import json, subprocess
import numpy as np
from PIL import Image, ImageDraw
import __main__ as S
from datum import HERE
import mechanics as M
import ink
import four


@lru_cache(None)
def audio():
    tracks = json.loads(subprocess.check_output(["node", str(HERE / "standby.mjs")]))
    for t in tracks:
        t["peaks"] = np.array(t["peaks"]).reshape(-1, 4)
    return tracks


def idle(kind):
    left, right = audio()
    W, H = {"jog": (360, 360), "deck": (1280, 720), "mixer": (432, 768)}[kind]
    out = Image.new("RGB", (W, H), "#060910")
    dr = ImageDraw.Draw(out)
    white = "#f4f7ff"
    cyan = "#38befa"
    orange = "#ffae3d"

    def text(x, y, msg, sz, width, fill=white):
        ink.lettering(dr, (x, y), msg, fill, sz, width)

    def wave(track, x, y, n, h, vertical=False, detail=False):
        p = track["peaks"]
        if detail:
            p = p[: len(p) // 3]
        for i, a in enumerate(np.array_split(p, n)):
            peak = max(a[:, 0].max(), a[:, 1].max())
            v = 0.48 * h * min(1, peak * 1.14)
            c = orange if a[:, 3].mean() > 0.32 else "#449fff" if a[:, 2].mean() > 0.28 else "#2373d0"
            if vertical:
                dr.line((x - v, y + i, x + v, y + i), c)
                dr.line((x - 0.34 * v, y + i, x + 0.34 * v, y + i), white)
            else:
                dr.line((x + i, y - v, x + i, y + v), c)
                dr.line((x + i, y - v * 0.42, x + i, y + v * 0.42), white)

    if kind == "deck":
        dr.rectangle((0, 0, W, 125), "#161c24")
        dr.rounded_rectangle((22, 18, 114, 108), 8, fill="#144c85")
        text(68, 62, "01", 54, 86)
        text(329, 64, left["name"], 63, 380)
        text(897, 64, "BEAT GRID", 37, 220, cyan)
        text(1161, 64, "8A", 54, 133, orange)
        for i in range(17):
            x = 32 + i * 76
            dr.line((x, 154, x, 431), "#404955", 2 if i % 4 == 0 else 1)
        wave(left, 32, 296, 1216, 258, detail=True)
        dr.line((640, 147, 640, 447), white, 3)
        dr.rectangle((0, 451, W, 573), "#101722")
        for x, msg in ((93, "CUE"), (359, "00:00.0"), (770, "+0.00%"), (1114, "124.0")):
            text(
                x,
                510,
                msg,
                76 if x > 100 else 51,
                320 if x > 100 else 148,
                white if x != 1114 else orange,
            )
        wave(left, 32, 634, 1216, 78)
        dr.line((32, 685, W - 32, 685), "#738194", 3)
    elif kind == "mixer":
        text(108, 51, "124.0", 48, 143)
        text(324, 51, "126.0", 48, 143)
        for i, t in enumerate((left, right)):
            x = i * 212 + 110
            dr.rectangle((x - 98, 96, x + 98, 585), "#0d131e")
            text(x, 122, t["name"], 24, 182, cyan if i == 0 else orange)
            wave(t, x, 159, 401, 183, True, True)
        dr.line((4, 357, 427, 357), white, 3)
        text(216, 634, "ECHO", 53, 180)
        text(92, 715, "1/2 BEAT", 28, 157, cyan)
        text(318, 715, "FILTER", 28, 159, orange)
    else:
        dr.arc((12, 12, 348, 348), -91, 269, "#424c61", 19)
        dr.arc((12, 12, 348, 348), -91, -11, "#3cb0ff", 19)
        text(180, 110, "124.0", 66, 176)
        wave(left, 50, 181, 260, 67, detail=True)
        text(180, 245, "CUE", 38, 119, orange)
    return out


def pixels(p, q, w, d, loc, kind):
    n = "Pixels:" + q["id"]
    a = S.mat("Display • " + q["id"], r=0.21, m=0.02, glow=0.54, image=lambda: idle(kind))
    g = M._Part()
    xy = (
        [(w * 0.5 * cos(i * tau / 128), d * 0.5 * sin(i * tau / 128), 0) for i in range(128)]
        if kind == "jog"
        else [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0)]
    )
    g.face(g.loop(xy), a)
    o = S.holder(n, p, loc, g.mesh(n, (w, d)))
    o["screen"] = True


def display(p, q, w, d, mixer):
    scr = q["screen"]
    lens = S.mat("Optical surround", "080a0d", 0.145, 0.12)
    S.box(
        p,
        0,
        0,
        -0.71 if mixer else -0.05,
        w,
        d,
        1.04 if mixer else 0.4,
        S.poly,
        2.05,
        0.16,
        "Display frame",
    )
    S.box(p, 0, 0, 0.3, w - 0.95, d - 0.95, 0.28, lens, 1.67, 0.11, "Cover lip")
    x = scr["x"] - q["x"]
    y = q["y"] - scr["y"]
    if not mixer:
        y = (q["y"] - (scr["plan_y0"] + scr["plan_y1"]) * 0.5) / cos(radians(q["tilt_deg"]))
    S.box(
        p, x, y, 0.45, scr["w"] + 1.88, scr["d"] + 1.88, 0.145, S.recess, 0.75, 0.055, "Display gasket"
    )
    pixels(p, q, scr["w"], scr["d"], (x, y, 0.61), "mixer" if mixer else "deck")


def jog(p, q):
    r = q["dia"] / 2
    h = q["h"]
    top = q["top_dia"] / 2
    seat = q["recess_dia"] / 2
    hub = q["display_window"]["dark_disc_dia"] / 2
    dis = q["display_dia"] / 2
    S.tube(p, 0, 0, 0.013, r - 0.32, seat, 0.36, S.steel, 176, "Jog recess")
    S.tube(p, 0, 0, 0.32, r - 0.52, r + 0.98, 0.22, S.recess, 176, "Suspension")
    rotor = S.holder("Rotor:" + q["id"], p)
    # Twenty-four ellipsoidal finger cups milled into the frustum.
    g = M._Part()
    scallop = q["scallop"]
    n = scallop["count"] * 18
    side = S.mat("Satin ABS • jog", "2d2d2f", 0.36, 0.31)

    def cup(i, j):
        rho = r + (top - r) * j / 17
        da = (i * 360 / n - scallop["first_deg"] + 7.5) % 15 - 7.5
        v0 = (rho - scallop["r_mm"]) / (scallop["wid_mm"] / 2)
        u0 = radians(da) * rho / (scallop["len_mm"] / 2)
        return -1.63 * max(0, 1 - u0 * u0 - v0 * v0) ** 1.5

    g.turn([(r + (top - r) * j / 17, 0.38 + 14.42 * j / 17) for j in range(18)], side, n=n, warp=cup)
    g.turn([(r - 0.7, 0.14), (r, 0.26), (r, 0.52), (r - 0.76, 0.6)], S.black, n=176, ring=True)
    for ring in q["bumps"]["rings"]:
        for i in range(24):
            a = radians(q["bumps"]["first_deg"] + ring["da"] + 15 * i)
            rho = ring["r"]
            z = 0.38 + 14.42 * (r - rho) / (r - top)
            dots = g.turn(
                [(1.36, -0.14), (1.31, 0.16), (1.07, 0.47), (0.66, 0.58)],
                S.poly,
                10,
                origin=(rho * cos(a), rho * sin(a), z),
                axis=(0.65 * cos(a), 0.65 * sin(a), 0.76),
            )
            g.face(dots[-1], S.poly)
    g.turn(
        [
            (top - 0.89, 14.34),
            (top + 0.12, 14.76),
            (top, 17.01),
            (top - 0.72, 17.67),
            (top - 1.18, 17.58),
            (top - 1.31, 14.55),
        ],
        S.steel,
        178,
        ring=True,
    )
    acrylic = S.mat("Piano acrylic", "151619", 0.23, 0.35)
    stations = [(top - 1.21, h - 1.7), (top - 1.15, h - 0.49), (top - 1.61, h - 0.06)]
    for i in range(60):
        a = top - 1.91 - (top - hub - 2.7) * i / 60
        stations.extend([(a, h), (a - 0.18, h - 0.016), (a - 0.37, h)])
    stations.extend([(hub + 0.43, h - 0.02), (hub + 0.18, h - 0.26), (hub + 0.18, h - 1.88)])
    g.turn(stations, acrylic, 176, ring=True)
    S.holder("Finger ring and disc", rotor, mesh=g.mesh("Scalloped platter"))

    def trim():
        im = Image.new("RGB", (600, 600), "#08090b")
        dr = ImageDraw.Draw(im)
        for a, b in [(153, 207), (-27, 27)]:
            dr.arc((19, 19, 581, 581), a, b, "#2494eb", 55)
        for legend in q["centre_print"]["legends"]:
            a = radians(legend["deg"])
            ink.lettering(
                dr, (300 + 245 * cos(a), 300 + 245 * sin(a)), legend["text"], legend["color"], 19, 90
            )
        return im

    bezel = S.mat("Jog status window", r=0.178, m=0.09, glow=0.25, image=trim)
    g = M._Part()
    g.turn(
        [
            (hub - 0.38, 0.05),
            (hub - 0.08, h - 0.81),
            (hub - 0.42, h - 0.21),
            (dis + 0.51, h - 0.24),
            (dis, h - 0.51),
            (dis, 0),
        ],
        bezel,
        148,
        ring=True,
    )
    S.holder("Fixed display housing", p, mesh=g.mesh("Annular lens", (hub * 2, hub * 2)))
    S.tube(p, 0, 0, h - 0.92, dis - 0.18, dis + 0.2, 0.41, S.recess, 112, "Glass seal")
    pixels(p, q, 2 * dis, 2 * dis, (0, 0, h - 0.59), "jog")


def hotcue(p, q, w, d, h):
    S.box(p, 0, 0, 0.01, w + 0.71, d + 0.71, 0.21, S.recess, 1.22, 0.08, "Switch seat")
    S.box(p, 0, 0, 0.14, w, d, h - 0.16, S.poly, 1.1, 0.51, "Hot cue")
    a = S.gel(q["light"])
    bar = q["bar"]
    S.box(
        p,
        (bar["x0"] + bar["x1"]) / 2 - q["x"],
        q["y"] - (bar["y0"] + bar["y1"]) / 2,
        h - 0.04,
        bar["x1"] - bar["x0"],
        bar["y1"] - bar["y0"],
        0.08,
        a,
        0.2,
        0.021,
        "Cue color",
    )
    letter = q["letter"]

    def stamp():
        im = Image.new("RGB", (60, 60), "#111217")
        ink.lettering(ImageDraw.Draw(im), (30, 29), letter["text"], q["light"], 52, 50)
        return im

    printmat = S.mat("Cue " + letter["text"], r=0.43, glow=0.18, image=stamp)
    S.box(
        p,
        letter["x"] - q["x"],
        q["y"] - letter["y"],
        h - 0.02,
        3.3,
        3.3,
        0.066,
        printmat,
        0.22,
        0.018,
        "Cue letter",
        True,
    )


def paddle(p, q, w, d, h, s11):
    if s11:
        rect = q["housing"]["rect"]
        W, D = rect[2] - rect[0], rect[3] - rect[1]
        y = q["y"] - (rect[1] + rect[3]) / 2
        S.box(p, 0, y, 0.018, W, D, 2.05, S.steel, 4, 0.52, "Paddle bezel")
        S.box(p, 0, y, 1.3, W - 2.21, D - 2.21, 0.81, S.recess, 3.03, 0.28, "Pocket lining")
        for sign in (-1, 1):
            S.box(p, 0, y + sign * 7.8, 2.01, W - 5.1, 2.24, 0.84, S.poly, 0.84, 0.26, "Bump stop")
    else:
        S.box(p, 0, 0, 0.016, 14.4, 22.8, 0.6, S.recess, 0.8, 0.26, "Direction seat")
    arm = S.holder("FX rocker " + q["id"], p, (0, 0, 1.9 if s11 else 0.41))
    z = h - arm.location.z
    S.box(arm, 0, 0, -0.44, w - 0.42, d + 1.93, z * 0.81, S.poly, 0.86, 0.43, "Toggle")
    S.box(arm, 0, 0, z * 0.64, w, d, z * 0.36, S.black, 1.02, 0.62, "Handle")
    if s11:
        S.box(
            arm,
            0,
            0,
            z - 0.13,
            w - 2.46,
            1.45,
            0.17,
            S.gel(q["light"]) if q.get("light") else S.poly,
            0.46,
            0.07,
            "Latch light",
        )
    else:
        for j in range(5):
            S.box(arm, 0, (j - 2) * 1.82, z - 0.04, w - 1.95, 0.62, 0.31, S.poly, 0.25, 0.12, "Grip")


def meter(p, q, w, d):
    led = q["leds"]

    def face():
        im = Image.new("RGB", (310, 620), "#09090c")
        dr = ImageDraw.Draw(im)
        ink.lettering(dr, (155, 44), "MASTER", "#dddee1", 21, 109)
        for j, label in enumerate(led["scale_db"]):
            y = 10 * (led["y0"] - q["y"] + d / 2 + j * led["pitch"])
            for x in (95, 215):
                ink.lettering(dr, (x, y), str(label), "#dbdddf", 18, 32)
        for x, label in [(53, "1"), (137, "L"), (173, "R"), (257, "2")]:
            ink.lettering(dr, (x, 593), label, "#d9d9df", 24, 29)
        return im

    a = S.mat("Meter • glass", r=0.216, m=0.06, image=face)
    S.box(p, 0, 0, 0.01, w + 0.84, d + 0.93, 0.32, S.poly, 1.03, 0.12, "Meter frame")
    S.box(p, 0, 0, 0.16, w, d, 0.24, a, 0.89, 0.1, "Meter window", True)
    for col, (x, name) in enumerate(
        zip(led["columns"], ("ch1_meter.0", "main_meter.0", "main_meter.1", "ch2_meter.0"))
    ):
        for idx, clr in enumerate(led["colors"]):
            y = q["y"] - led["y0"] - idx * led["pitch"]
            a = S.mat("Meter diode " + clr, clr, 0.26, 0, 0.51)
            S.box(
                p,
                x - q["x"],
                y,
                0.404,
                led["w"],
                led["d"],
                0.09,
                a,
                0.19,
                0.035,
                "LED.mixer." + name + "." + str(led["count"] - idx - 1),
            )


def controls(p, q, w, d, h):
    t, n, style = q["type"], q["id"], q.get("style", "")
    s11 = S.dev.id == "djm-s11"
    if S.dev.id not in ("djm-s11", "cdj-3000"):
        return False
    if t == "display":
        display(p, q, w, d, s11)
    elif n == "jog.wheel":
        jog(p, q)
    elif t == "paddle_lever":
        paddle(p, q, w, d, h, s11)
    elif n == "mixer.level_meter":
        meter(p, q, w, d)
    elif style == "hot_cue":
        hotcue(p, q, w, d, h)
    elif t == "performance_pad":
        col = ("#f83b35", "#eb731e", "#2473fd", "#fdb21e", "#01df5b", "#c435fc", "#08c3e4", "#7255fb")[
            int(n[-1]) - 1
        ]
        a = S.mat("Diffuser • pad " + col, r=0.44, glow=0.68, image=lambda: four.diffuser(col))
        S.box(p, 0, 0, 0.02, w + 0.95, d + 0.95, 0.12, S.recess, 1.6, 0.042, "Pad reveal")
        S.box(p, 0, 0, 0.05, w, d, h - 0.05, a, 1.54, 0.66, "Silicone pad", True)
    elif t == "encoder":
        ring = q["ring_dia"] / 2
        if n == "wing.rotary_selector":
            S.cyl(p, 0, 0, -0.62, ring, 1.25, S.recess, 0.36, 86, "Selector dish")
            S.tube(p, 0, 0, 0.04, ring - 1.9, ring, 1.28, S.poly, 92, "Housing")
            S.tube(p, 0, 0, 0.32, 12.505, 15.5, 1.42, S.steel, 84, "Selector trim")
        else:
            S.tube(p, 0, 0, 0.02, q["bezel"]["inner_dia"] / 2, ring, 1.8, S.steel, 76, "Browse collar")
        S.C.knob(p, "browse", w, h)
    elif style == "transport_metal_cap":
        r = q["cap_dia"] * 0.5
        a = S.gel(q["light"])
        S.cyl(p, 0, 0, 0.01, w / 2 + 0.48, 0.27, S.recess, 0.12, 92, "Switch well")
        S.tube(p, 0, 0, 0.14, r + 0.4, w / 2, 0.85, a, 96, "Transport lens")
        S.cyl(p, 0, 0, 0.11, r, h - 0.11, S.steel, 0.47, 96, "Turned actuator")
        if q.get("cap_icon") == "play_pause":
            g = M._Part()
            g.face(g.loop([(-4, -2.3, h + 0.03), (-0.51, 0, h + 0.03), (-4, 2.3, h + 0.03)]), S.poly)
            S.holder("Play", p, mesh=g.mesh("Triangle"))
            for x in [1.0, 3.64]:
                S.box(p, x, 0, h - 0.03, 1.02, 4.58, 0.09, S.poly, 0.18, 0.04, "Pause")
        else:
            # Small silk-screen CUE glyphs on the metal actuator.
            for i, ch in enumerate("CUE"):
                for row, bits in enumerate(
                    {"C": [7, 4, 4, 4, 7], "U": [5, 5, 5, 5, 7], "E": [7, 4, 7, 4, 7]}[ch]
                ):
                    for j in range(3):
                        if bits & (4 >> j):
                            S.box(
                                p,
                                (i - 1) * 2.33 + (j - 1) * 0.55,
                                (2 - row) * 0.55,
                                h - 0.018,
                                0.55,
                                0.55,
                                0.052,
                                S.poly,
                                0.049,
                                0.018,
                                "CUE",
                            )
    elif n == "media.usb_port":
        S.box(p, 0, 0.51, 0.012, w, d, 0.28, S.poly, 1.61, 0.12, "USB surround")
        S.box(p, 0, 0.51, 0.19, 17.91, 12.99, 0.76, S.black, 0.77, 0.31, "Socket")
        S.box(p, 0, 0, 0.95, 15.61, 8.42, 0.29, S.steel, 0.32, 0.135, "Shell")
        S.box(p, 0, 0, 1.23, 14.81, 7.65, 0.19, S.recess, 0.22, 0.07, "Opening")
        S.box(p, 0, 1.72, 1.414, 11.97, 1.95, 0.35, S.poly, 0.36, 0.063, "USB key")
        for i in range(4):
            S.box(p, (i - 1.5) * 2.47, 0.63, 1.54, 0.82, 0.46, 0.11, S.brass, 0.16, 0.046, "USB pin")
    elif n == "media.sd_slot":
        S.box(p, 0, -1.6, 0.02, 37.62, 22.81, 0.43, S.poly, 0.99, 0.21, "SD frame")
        S.box(p, 0, -1.6, 0.27, 35.01, 20.21, 0.27, S.black, 0.72, 0.12, "SD recess")
        S.box(p, 0, 0, 0.54, w, 4, 0.11, S.recess, 0.47, 0.03, "SD slot")
    elif t == "led_meter":
        a = S.gel(q.get("light", "#00ace4"))
        if style == "indicator_frame":
            frame = q["frame_mm"]
            for sign in (-1, 1):
                S.box(p, 0, sign * (d - frame) / 2, 0.27, w, frame, 0.19, a, 0.51, 0.067, "Signal")
                S.box(
                    p, sign * (w - frame) / 2, 0, 0.27, frame, d - frame, 0.19, a, 0.47, 0.063, "Signal"
                )
        elif style == "indicator_words":
            for word in q["words"]:
                a = S.mat(
                    "Status " + word["text"],
                    r=0.4,
                    glow=0.47,
                    image=lambda: ink.cap(word["text"], word["color"], "#16161a",15.872,5.512),
                )
                S.box(p, 0, q["y"] - word["y"], 0.01, 16, 5.64, 0.2, a, 0.21, 0.064, "Mode", True)
        else:
            S.box(
                p,
                0,
                0,
                0.58 if n in ("media.sd_indicator", "hood.source_indicator") else 0.014,
                w,
                d,
                0.2,
                a,
                0.28,
                0.08,
                "Signal lens",
            )
    elif style in ("chrome_cap", "lit_dome"):
        r = w / 2
        S.cyl(p, 0, 0, 0.01, q.get("bezel_dia", w + 1.9) / 2, 0.42, S.poly, 0.18, 64, "Seat")
        a = S.gel(q["light"]) if style == "lit_dome" else S.black
        S.cyl(p, 0, 0, 0.21, r, h - 0.21, a, 0.71, 64, "Switch")
        if q.get("light") and style == "chrome_cap":
            S.cyl(p, 0, 0, h - 0.016, r * 0.26, 0.074, S.gel(q["light"]), 0.02, 36, "Status")
        if q.get("cap_icon"):
            sign = -1 if q["cap_icon"] in ("prev", "rew", "arrow_left") else 1
            count = 2 if q["cap_icon"] in ("ffw", "rew") else 1
            for x in [0] if count == 1 else [-0.18 * r, 0.18 * r]:
                col = S.gel(q.get("icon_color", "#efa817"))
                g = M._Part()
                g.face(
                    g.loop(
                        [
                            (x - sign * 0.13 * r, -sign * 0.17 * r, h + 0.02),
                            (x + sign * 0.16 * r, 0, h + 0.02),
                            (x - sign * 0.13 * r, sign * 0.17 * r, h + 0.02),
                        ]
                    ),
                    col,
                )
                S.holder("Index", p, mesh=g.mesh("Arrow"))
    elif q.get("cap_icon") in ("arrow_left", "arrow_right"):
        a = S.gel(q.get("light", "#ececec"))
        S.box(p, 0, 0, 0.01, w, d, h - 0.01, a if style == "framed" else S.poly, 0.59, 0.24, "Guide")
        S.box(p, 0, 0, h - 0.44, w - 1.3, d - 1.3, 0.47, S.black, 0.47, 0.12, "Key")
        sign = -1 if q["cap_icon"] == "arrow_left" else 1
        g = M._Part()
        g.face(
            g.loop(
                [
                    (-sign * 1.79, -sign * 1.4, h + 0.08),
                    (sign * 1.82, 0, h + 0.08),
                    (-sign * 1.79, sign * 1.4, h + 0.08),
                ]
            ),
            a,
        )
        S.holder("Arrow", p, mesh=g.mesh("Arrow"))
    elif t == "knob" and "chrome" in style:
        r = w / 2
        g = M._Part()
        g.turn(
            [
                (r, 0.12),
                (r, 0.76),
                (r * 0.89, 1.22),
                (r * 0.93, 1.91),
                (r * 0.89, h - 0.71),
                (r * 0.8, h - 0.28),
            ],
            S.steel if s11 else S.black,
            112,
            seal=True,
            warp=lambda i, j: 0.22 * cos(tau * i / 4) if j in (3, 4) else 0,
        )
        S.holder("Knurled skirt", p, mesh=g.mesh("Knurl"))
        S.cyl(p, 0, 0, h - 1.3, r * 0.79, 1.22, S.steel, 0.47, 72, "Trim cap")
        S.box(p, 0, r * 0.4, h - 0.11, 1.08, r * 0.79, 0.12, S.poly, 0.28, 0.055, "Pointer")
    else:
        return False
    return True
