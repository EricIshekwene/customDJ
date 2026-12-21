"""LC6000 expansion deck, User Guide 1.4 pp 6 and 8."""

from math import sin, cos, tau, radians, pi
from PIL import Image
import numpy as np
import __main__ as S
import sc6m, flx_housing as F
from xdj700 import artwork


def plate(d):
    im, p, dr, word, line, rect = artwork(d.W, d.D, "#1a1a1d", True)
    for x, y, w, h, r in [
        (26.26, 127.49, 33.4, 12.1, 2.74),
        (294.25, 143.48, 33, 12.58, 2.75),
        (26.25, 217.92, 40.45, 18.35, 9.06),
        (26.25, 249.89, 40.45, 18.35, 9.06),
        (294.25, 329.32, 33, 12.44, 2.74),
        (294.25, 115, 35.3, 22.9, 2.02),
    ]:
        rect(x, y, w, h, r, "#070709")
        rect(x, y, w - 1.54, h - 1.54, r - 0.65, "#363639" if h > 22 else "#242427")
    for x, y, t, w in [
        (26.26, 79.83, "AUTO LOOP", 22.31),
        (26.26, 136.19, "MANUAL LOOP", 25.83),
        (26.26, 205.92, "TRACK SKIP", 21.53),
        (26.26, 238.39, "BEAT JUMP", 20.36),
        (294.25, 320.48, "PITCH BEND", 23),
        (252.25, 79.5, "LIGHT  ·  ·  ·  HEAVY", 30.6),
        (252.25, 99.55, "WHEEL", 13.71),
        (252.25, 103.62, "ADJUST", 14.62),
    ]:
        word(x, y, t, 3.17, w)
    for x, y, t, w in [
        (26.26, 115.45, "LOOP MOVE", 22.81),
        (26.26, 180.46, "REVERSE", 17.08),
        (26.26, 263.51, "SEARCH", 16.87),
        (285.4, 153.16, "OFF", 8.71),
        (294.25, 175.39, "RESET", 13.52),
        (294.25, 338.72, "RANGE", 14.57),
        (257.27, 291.96, "DECK SELECT", 23.37),
    ]:
        rect(x, y, w, 3.68, 0.6, "#e3e3e7")
        word(x, y, t, 2.8, w - 1, "#14141a")
    rect(294.25, 246.89, 24.6, 127.12, 2.2, "#060609")
    rect(294.25, 246.89, 22.19, 124.78, 1.91, "#27272a")
    for i in range(-13, 14):
        x, y = 294.25, 246.89 + 3.836 * i
        line(x - 9.7, y, x + 9.7, y, 0.42 if abs(i) == 13 else 0.22)
    line(276.25, 199.2, 276.25, 294.58, 0.28)
    rect(276.25, 246.89, 5.41, 2.2, 0.4, "#feffff")
    word(271.27, 246.89, "0", 3, 3)
    for sign, t, u in [(-1, "−", "REV"), (1, "+", "FWD")]:
        word(276.25, 246.89 + sign * 57.2, t, 3.51, 4)
        y = 246.89 + sign * 52.86
        dr.polygon(
            [
                p(276.25, y + sign * 2.14),
                p(273.62, y - sign * 2.26),
                p(278.88, y - sign * 2.26),
            ],
            "#15e992",
        )
        pts = [
            p(
                159.75 + sign * 112.7 * cos(radians(16 + i * 0.77)),
                187.95 + 112.7 * sin(radians(16 + i * 0.77)),
            )
            for i in range(30)
        ]
        dr.line(pts, fill="white", width=5)
        x, y = pts[-1]
        dr.polygon([(x, y), (x + sign * 47, y - 24), (x + sign * 31, y - 34)], "white")
        word(159.75 + sign * 88.57, 259.27, t, 3, 4.21)
        word(159.75 + sign * 88.57, 263.5, u, 3.4, 9)
    return im


def hood(d):
    im, p, dr, word, line, rect = artwork(d.W, 63.58, "#161619", True)
    for x, y, t, w in [
        (159.75, 16.2, "NEEDLE DROP", 26.62),
        (279.4, 8.49, "BACK", 9.86),
        (293.1, 8.49, "FWD", 9.32),
        (286.24, 60.15, "SELECT / ZOOM", 26.23),
    ]:
        word(x, y, t, 3.15, w)
    for i, k in enumerate(("LOAD  •", "INST  ••", "DOUBLES", "GRID EDIT")):
        word(261.15, 38.96 + 2.99 * i, k, 2.53, 14.43)
    return S.mat("Brushed wing", r=0.421, m=0.28, image=lambda: im), lambda q: (
        0.5 + q.x / d.W,
        1 - (d.D / 2 - q.y) / 63.58,
    )


def wall():
    im, p, dr, word, line, rect = artwork(198, 47.45, "#27282b")
    word(118.23, 23.78, "USB", 2.95, 10.2)
    line(115, 27.18, 121, 27.18)
    line(116, 27.18, 118, 26.36)
    line(119, 27.18, 120.42, 28.19)
    line(140.3, 23.14, 142.4, 23.14)
    line(147.23, 23.14, 149.35, 23.14)
    line(148.3, 22, 148.3, 24.18)
    dr.ellipse(p(143.87, 22.36, 145.67, 24.09), "white")
    word(144.82, 26.83, "12.0 V   2.0 A", 3.39, 23.28)
    return im


def shell(d, c, finish):
    w, D, H = d.W, d.D, d.H
    S.box(
        c, 0, -31.72, -32.4, w - 0.36, D - 63.47, 30.42, finish, 2.86, 0.88, "Unibody"
    )
    S.box(
        c, 0, -1.14, 15.34 - H, 199, D - 48.16, 50.1, finish, 7.36, 2.36, "Lower tray"
    )
    S.box(
        c, 0, 0, 28.47 - H, 290.37, D - 52.46, 37.12, finish, 15.26, 3.1, "Main return"
    )
    S.box(
        c,
        0,
        D / 2 - 23,
        39.13 - H,
        198,
        47.45,
        1.22,
        S.mat("Rear silk", r=0.52, m=0.18, image=wall),
        0.76,
        0.16,
        "Rear apron",
        True,
    ).rotation_euler = (pi / 2, 0, pi)
    # Recessed front screws and the small parting lines across the folded fascia.
    front = S.holder("Front trim", c, (0, -D / 2, 0))
    front.rotation_euler.x = pi / 2
    for x in [-135.3, 0, 135.3]:
        F.phillips(front, x, -27.21, -1.14, 2.47)
    for x in [-156.21, 156.21]:
        S.box(front, x, -16, -0.37, 0.45, 30, 0.35, S.recess, 0.14, 0.095, "Fold line")
    for q in d.body["feet"]["centres_mm"]:
        x = q["x"] - w / 2
        y = D / 2 - q["y"]
        g = S.M._Part()
        g.turn(
            [
                (30.17, 0),
                (33.08, 1.21),
                (34.08, 2.86),
                (34.08, 26.7),
                (32.92, 28.47),
                (31.42, 28.93),
            ],
            S.rubber,
            n=116,
            seal=True,
        )
        g.turn(
            [(31.15, 28.63), (32.37, 30.1), (32.16, 57.49), (30.51, 60.18)],
            finish,
            n=122,
            seal=True,
        )
        S.holder("Two piece foot", c, (x, y, -H), g.mesh("Foot"))
        for r in [20.13, 27.49]:
            S.tube(c, x, y, -H, r, r + 0.25, 0.33, S.black, 72, "Ring")
    for x, y in [
        (8, 78.95),
        (8, 167.38),
        (8, 265.76),
        (56.89, 130.5),
        (56.89, 244.97),
        (120.4, 78.95),
        (106, 294.05),
        (8, 56.95),
        (109, 56.95),
        (109, 10.71),
    ]:
        for u in [x, w - x]:
            q = S.holder(
                "Fastener",
                c,
                (
                    u - w / 2,
                    D / 2 - y,
                    0 if y >= 63.58 else 0.12 + (63.58 - y) * 0.34525,
                ),
            )
            if y < 63.58:
                q.rotation_euler.x = radians(19.05)
            F.phillips(q, 0, 0, -0.56, 2.84)


def jog(p, c):
    h = c["h"]
    n = 8 * c["grip_count"]
    S.cyl(p, 0, 0, 0.02, c["well_dia"] / 2, 0.64, S.recess, 0.18, 192, "Jog socket")
    S.tube(p, 0, 0, 0.12, 108.41, 109.37, 0.82, S.black, 192, "Rim")
    rotor = S.holder("Rotor:" + c["id"], p)
    g = S.M._Part()
    for r, z, f, u in [
        (107.41, 0.38, 0, 0),
        (108, 0.85, 0, 0),
        (107.93, 1.82, 0, 0.07),
        (106.97, 4.87, 0.1, 2.51),
        (100.88, 13.06, 0.53, 2.04),
        (99.56, 14.73, 0.54, 0.09),
        (98.75, 14.82, 0.54, 0),
        (95.83, 13.4, 0.54, 0),
        (95.83, 0.38, 0.54, 0),
    ]:
        ring = []
        for i in range(n):
            t = tau * (i + 8 * f) / n
            a = r - u * (0, 0.04, 0.17, 0.34, 0.67, 0.92, 0.97, 1)[i % 8]
            ring.append((a * cos(t), a * sin(t), z))
        row = g.loop(ring)
        if z == 0.38 and r > 100:
            first = row
        else:
            g.wall(last, row, S.black, False)
        last = row
    g.wall(last, first, S.black, False)
    S.holder("Faceted grip", rotor, mesh=g.mesh("Grip"))
    S.tube(
        rotor,
        0,
        0,
        h - 3.12,
        95.82,
        98.71,
        2.98,
        S.mat("Light pipe", "4c95fe", 0.29, 0.05, 0.51),
        192,
        "Deck ring",
    )
    S.tube(
        rotor,
        0,
        0,
        h - 0.36,
        96.34,
        97.68,
        0.31,
        S.mat("LED core", "cedfff", 0.28, 0.13, 0.61),
        192,
        "White core",
    )

    def spin():
        y, x = np.mgrid[-1:1:1536j, -1:1:1536j]
        r = (x * x + y * y) ** 0.5
        gray = 44 + 4 * np.cos(1140 * r) + 3 * np.cos(537 * r) + 2 * np.cos(334 * r)
        return Image.fromarray(
            np.stack([gray, gray + 1, gray + 3], axis=-1).astype("uint8")
        )

    g = S.M._Part()
    g.turn(
        [
            (95.71, h - 2.9),
            (96, h - 0.66),
            (95.62, h),
            (39.76, h),
            (39.46, h - 0.35),
            (39.46, h - 2.9),
        ],
        S.mat("Spun graphite", r=0.249, m=0.68, image=spin),
        216,
        ring=True,
    )
    S.holder("Capacitive touch surface", rotor, mesh=g.mesh("Touch ring", (192, 192)))
    S.cyl(p, 0, 0, 0.21, 39.41, h - 0.83, S.poly, 0.28, 144, "Display carrier")
    S.tube(
        p,
        0,
        0,
        h - 0.95,
        27.93,
        39.37,
        0.87,
        S.mat("Gloss black window", "0c0d11", 0.14, 0.29),
        144,
        "Window edge",
    )
    S.glass(p, c, 56, 56, h - 0.36, True)


def component(p, q, w, d, h):
    k = q["id"]
    if k == "deck.jog":
        jog(p, q)
    elif k == "screen_panel.needle":
        S.box(p, 0, 0, 0.02, w, d, 0.41, S.recess, 1.32, 0.18, "Strip pocket")
        S.box(p, 0, 0, 0.32, w - 4, d - 4, 0.18, S.poly, 0.72, 0.08, "Strip shoulder")
        S.box(
            p,
            0,
            0,
            0.49,
            w - 8,
            d - 8,
            0.12,
            S.mat("Capacitive strip", "292b31", 0.39, 0.21),
            0.38,
            0.05,
            "Sensor",
        )
        for j in range(-9, 10):
            S.box(
                p,
                j * 114 / 18,
                0,
                0.61,
                0.52 if j % 9 == 0 else 0.32,
                10.82 if j % 9 == 0 else 7.61,
                0.04,
                S.nickel,
                0.11,
                0.012,
                "Track marker",
            )
    elif k == "rear.power":
        S.cyl(p, 0, 0, 0, 8.31, 0.85, S.black, 0.34, 74, "Power pocket")
        S.cyl(p, 0, 0, 0.73, 7.31, 1.69, S.steel, 0.51, 74, "Machined switch")
        g = S.M._Part()
        row = g.turn(
            [(3.25, 2.41), (3.29, 2.48), (3.97, 2.48), (4.01, 2.41)],
            S.black,
            78,
            ring=True,
        )
        S.holder("Switch ink", p, mesh=g.mesh("Standby"))
        S.box(p, 0, 2.89, 2.46, 0.82, 5.16, 0.035, S.black, 0.21, 0.01, "Power mark")
    elif k == "rear.hook":
        S.box(p, 0, 0, -0.05, 6.08, 11.49, h, S.poly, 0.78, 0.49, "Cord keeper")
        S.box(p, 0, 2.72, h - 2.1, w, 4.84, 2.41, S.poly, 0.72, 0.33, "Keeper arms")
        F.phillips(p, 0, 0, h + 0.45, 2.98)
    elif q["surface"] != "top":
        return False
    elif q["type"] in ("encoder", "knob"):
        sc6m.dial(p, q, w, h)
    elif q["type"] in ("button", "performance_pad"):
        sc6m.key(p, q, w, d, h)
    else:
        return False
    return True
