"""Short hands for writing a packet fast.
borrow(P, 'pioneer-dj-ddj-rz', 'DDJ-RZ', ['pad', ('knob_eq', 'knob_hi')], tag='RZ')   pieces of a measured sister unit with their sources
own(P, 'pad', T['F21'], T['F25'])            a key gets the opening (outer line) and the printed face (inner line) of this unit's own drawing
Words(json)                                  words of a drawing, numbered by num.py
ink(P, T, [ids], src)                        filled shapes of a drawing as printed marks, in their true outline
rings(P, T, cx, cy, r0, r1, src)             dots and dashes of the scale round a knob
tight(img, map, box)                         the real edges of a word on a picture, from a rough box in mm"""

import copy, json, math, os
from kit import *
from derive import untag

ROOT = os.environ.get("PACKETS") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")


def borrow(P, base, sister, parts, tag):
    q, src = (json.load(open(f"{ROOT}/{base}/{n}.json")) for n in ("parts", "sources"))
    have = {p["id"]: p for p in q["parts"]}
    key = lambda k: f"{tag}_{k}"
    for k, v in src["sources"].items():
        P.src[key(k)] = dict(v, title=f"Sister unit {sister}: {v.get('title', '')}")

    def turn(o):
        if isinstance(o, dict):
            o = {k: turn(v) for k, v in o.items()}
            if isinstance(o.get("src"), str):
                o["src"] = "+".join(key(k) if k in src["sources"] else k for k in o["src"].split("+"))
            return o
        return [turn(v) for v in o] if isinstance(o, list) else o

    for it in parts:
        a, b = it if isinstance(it, tuple) else (it, it)
        p = turn(copy.deepcopy(have[a]))
        r = {k: untag(v) for k, v in p.items() if k not in ("count", "used_for")}
        for k, e in (
            ("size", {}),
            ("dims", {}),
            ("look", {}),
            ("detail", []),
            ("references", []),
            ("build", []),
            ("unknown", []),
        ):
            r.setdefault(k, e)
        for k in (
            "profile",
            "material",
            "colour",
            "finish",
            "light",
            "printed",
            "motion",
            "mount",
            "standard_part",
            "maker_part_no",
            "same_as",
        ):
            r.setdefault(k, None)
        r["references"] = [dict(x) if isinstance(x, dict) else x for x in r["references"]]
        r["id"] = b
        P.parts[b] = r
    return P


def see(P, part, *refs):
    P.parts[part]["references"] += [P.ref(r) for r in refs]


def paint(
    P,
    part,
    colour=None,
    finish=None,
    material=None,
    light=None,
    where=None,
    name=None,
    detail=None,
    look=None,
    refs=(),
    cap=None,
    **size,
):
    p = P.parts[part]
    for k, v in dict(colour=colour, finish=finish, material=material, name=name).items():
        if v is not None:
            p[k] = v
    if light:
        p["light"] = dict(p.get("light") or {}, colour=light, **({"where": where} if where else {}))
        p["look"]["light"] = light
    if light is False:
        p["light"] = None
        p["look"].pop("light", None)
    if detail is not None:
        p["detail"] = list(detail)
    p["look"].update(look or {})
    p["size"].update(size)
    if cap:
        p["size"]["cap"].update(cap)
    see(P, part, *refs)


def own(P, part, outer, inner=None, key=None, well=None, floor=None, src=None):
    """outer = opening, inner = printed face; the key itself lies between both unless it is given"""
    p = P.parts[part]
    k = key or outer
    w, d = ((outer.w + inner.w) / 2, (outer.h + inner.h) / 2) if inner is not None and key is None else (k.w, k.h)
    if "dia" in p["size"]:
        p["size"]["dia"] = w
        p["dims"]["opening_dia"] = (well or outer).w
    else:
        p["size"].update(w=w, d=d)
        p["dims"].update(opening_w=(well or outer).w, opening_d=(well or outer).h)
        p["look"]["hole"] = dict(w=round(float((well or outer).w), 2), d=round(float((well or outer).h), 2))
        if inner is not None:
            p["dims"].update(print_w=inner.w, print_d=inner.h)
        if floor is not None:
            p["dims"].update(well_floor_w=floor.w, well_floor_d=floor.h, key_hole_w=outer.w, key_hole_d=outer.h)
        if well is None:
            for n in ("well_floor_w", "well_floor_d", "well_depth", "key_hole_w", "key_hole_d", "opening_corner_r"):
                p["dims"].pop(n, None)


class Words(list):
    def __init__(s, path):
        super().__init__(json.load(open(path)))


def shifted(pts, dx, dy=0.0):
    return [[round(x + dx, 2), round(y + dy, 2)] for x, y in pts]


def ink(P, T, ids, src, color="#f2f2f2", icon="line", dx=0.0, face="top", each=True, **kw):
    for i in ids:
        f = T.F[i] if isinstance(i, str) else i
        pts = shifted(f["pts"], dx)
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        P.print(
            "printed_icon", [min(xs), min(ys), max(xs), max(ys)], src, face=face, icon=icon, outlines=[pts], color=color, **kw
        )


def rings(P, T, cx, cy, r0, r1, src, color="#f2f2f2", dx=0.0, face="top", to=None, grow=1.0, **kw):
    """to = the middle of the knob on this unit when the drawing is a little off; grow = how much bigger the scale really is"""
    X, Y = to or (cx + dx, cy)
    dots, seen, marks = [], set(), []
    for f in T.F.values():
        a, b = f["x"] - cx, f["y"] - cy
        r = math.hypot(a, b)
        if not (r0 < r < r1) or not f.get("closed") or max(f["w"], f["h"]) > 5 or not f.get("pts"):
            continue
        k = (round(f["x"], 1), round(f["y"], 1))
        if k in seen:
            continue
        seen.add(k)
        if abs(f["w"] - f["h"]) < 0.15 and f["w"] < 1.4:
            dots.append(f)
        else:
            P0 = f["pts"]
            u = (a / r, b / r)
            s = [(x - cx) * u[0] + (y - cy) * u[1] for x, y in P0]
            t = [-(x - cx) * u[1] + (y - cy) * u[0] for x, y in P0]
            if max(t) - min(t) < 1.0 and max(s) - min(s) > 1.0:
                marks.append((min(s), max(s), max(t) - min(t), u))
    if dots:
        xs, ys = [X + (f["x"] - cx) * grow for f in dots], [Y + (f["y"] - cy) * grow for f in dots]
        P.print(
            "printed_dots",
            [round(min(xs) - 0.5, 2), round(min(ys) - 0.5, 2), round(max(xs) + 0.5, 2), round(max(ys) + 0.5, 2)],
            src,
            face=face,
            points=[[round(x, 2), round(y, 2)] for x, y in zip(xs, ys)],
            dot_mm=round(sum(f["w"] for f in dots) / len(dots), 2),
            color=color,
            **kw,
        )
    if marks:
        L = [
            [
                round(X + grow * a * u[0], 2),
                round(Y + grow * a * u[1], 2),
                round(X + grow * b * u[0], 2),
                round(Y + grow * b * u[1], 2),
            ]
            for a, b, w, u in marks
        ]
        xs, ys = [v for l in L for v in l[::2]], [v for l in L for v in l[1::2]]
        P.print(
            "printed_lines",
            [min(xs) - 0.2, min(ys) - 0.2, max(xs) + 0.2, max(ys) + 0.2],
            src,
            face=face,
            points=L,
            line_mm=round(sum(m[2] for m in marks) / len(marks), 2),
            color=color,
            **kw,
        )
    return len(dots), len(marks)


def tight(im, to_px, box, dark=None):
    """im: grey or colour picture; to_px(x, y) -> pixel; box: rough box in mm. Gives the box of everything that differs from the ground, at half contrast"""
    import cv2, numpy as np

    (a, b), (c, d) = to_px(box[0], box[1]), to_px(box[2], box[3])
    x0, y0, x1, y1 = int(min(a, c)), int(min(b, d)), int(round(max(a, c))) + 1, int(round(max(b, d))) + 1
    g = im[y0:y1, x0:x1].astype(float)
    g = g.max(2) if g.ndim == 3 else g
    edge = np.concatenate([g[0], g[-1], g[:, 0], g[:, -1]])
    base = np.median(edge)
    v = np.abs(g - base)
    t = np.percentile(v, 98) * 0.5
    m = v > max(t, 12)
    ys, xs = np.where(m)
    if not len(xs):
        return box
    sx, sy = (box[2] - box[0]) / (c - a), (box[3] - box[1]) / (d - b)
    return [
        round(float(v), 2)
        for v in (
            box[0] + (x0 + xs.min() - a) * sx,
            box[1] + (y0 + ys.min() - b) * sy,
            box[0] + (x0 + xs.max() + 1 - a) * sx,
            box[1] + (y0 + ys.max() + 1 - b) * sy,
        )
    ]


class Photo:
    """Words and boxes measured on a straight picture that pic.py straight has laid flat. view = (mm per pixel, x0, y0) of the smaller picture the
    places were read on. word(text, cx, cy, cap) and box(...) return [x0, y0, x1, y1] in mm, at half contrast."""

    def __init__(s, flat, src, view=(1.0, 0.0, 0.0), scale=1.0, centre=(0, 0), tol=0.25):
        import cv2

        s.im = cv2.imread(flat).astype(float).max(2)
        d = json.load(open(flat + ".json"))
        s.k, s.pad, s.src, s.view, s.scale, s.centre, s.tol = d["px_per_mm"], d["pad_mm"], src, view, scale, centre, tol

    def raw(s, x, y):
        return s.view[0] * x + s.view[1], s.view[0] * y + s.view[2]

    def true(s, x, y):
        return (x - s.centre[0]) / s.scale + s.centre[0], (y - s.centre[1]) / s.scale + s.centre[1]

    def cut(s, x0, y0, x1, y1):
        k, q = s.k, s.pad
        a = [max(0, int(round((v + q) * k))) for v in (x0, y0, x1, y1)]
        return s.im[a[1] : a[3], a[0] : a[2]], a

    def give(s, a, l, t, r, b):
        f = lambda px, py: s.true(px / s.k - s.pad, py / s.k - s.pad)
        (x0, y0), (x1, y1) = f(a[0] + l, a[1] + t), f(a[0] + r, a[1] + b)
        return [round(float(v), 2) for v in (x0, y0, x1, y1)]

    def word(s, text, cx, cy, cap=2.7, wide=None, gap=1.0, mm=False):
        import numpy as np

        x, y = (cx, cy) if mm else s.raw(cx, cy)
        w = wide or max(len(text) * cap * 0.95, cap * 1.6)
        g, a = s.cut(x - w / 2 - 1, y - cap * 0.85, x + w / 2 + 1, y + cap * 0.85)
        v = abs(g - np.median(g))
        c = v.shape[0] // 2
        m = v > max(np.percentile(v, 97) * 0.5, 14)

        def run(q, mid, hole):
            on = np.where(q)[0]
            if not len(on):
                return None
            cuts = np.where(np.diff(on) > hole)[0]
            A, B = np.r_[on[0], on[cuts + 1]], np.r_[on[cuts], on[-1]] + 1
            i = int(np.argmin(np.maximum(0, np.maximum(A - mid, mid - B))))
            return A[i], B[i]

        h = int(cap * s.k * 0.4)
        r = run(m[max(0, c - h) : c + h].sum(0) > 0, m.shape[1] / 2, gap * cap * s.k)
        q = run(m[:, r[0] : r[1]].sum(1) > 0, c, 0.3 * cap * s.k)
        return s.give(a, r[0], q[0], r[1], q[1])

    def field(s, cx, cy, w, h, mm=False, level=None):
        """the filled light box round a dark word; w, h roughly in mm"""
        import numpy as np

        x, y = (cx, cy) if mm else s.raw(cx, cy)
        g, a = s.cut(x - w / 2 - 1.2, y - h / 2 - 1.2, x + w / 2 + 1.2, y + h / 2 + 1.2)
        rows, cols = np.percentile(g, 80, axis=1), np.percentile(g, 80, axis=0)
        t = level or (np.percentile(g, 75) + np.percentile(g, 4)) / 2
        R, C = np.where(rows > t)[0], np.where(cols > t)[0]
        return s.give(a, C[0], R[0], C[-1] + 1, R[-1] + 1)


def sockets(P, sheet=None, barrel=8.5):
    """Gives the plain sockets of a borrowed packet their real form (holes, pins, shells), from the sizes they already have.
    One 'rca' part is split into a red and a white one: ids that end in r (or right) are red. What no drawing shows
    (length of a phono barrel, pins) is the usual standard part and says so. sheet: y of the rear sheet, for every rear control.
    """
    import copy

    num = lambda p, k, d=None: next(
        (float(getattr(v, "v", v)) for v in ((p.get("size") or {}).get(k), (p.get("dims") or {}).get(k)) if v is not None), d
    )
    usual = lambda solids, how: dict(kind="solids", solids=solids, base="panel", c="est", tol=0.6, how=how)
    tube = lambda a, b, h, **k: dict(
        rz=[[a / 2, 0], [b / 2, 0], [b / 2, h - 0.15], [b / 2 - 0.15, h], [a / 2, h], [a / 2, 0]], **k
    )
    disc = lambda a, h, **k: dict(cyl=[a, h], **k)
    made = []
    for key in list(P.parts):
        p = P.parts[key]
        style = str((p.get("look") or {}).get("style") or "")
        if p.get("profile") or p.get("kind") not in ("socket", "terminal", "switch", "button"):
            continue
        if key in ("rca", "rca_red", "rca_white"):
            b, base = num(p, "dia", 8.3), num(p, "base_dia", 11)
            if abs(num(p, "protrude", 0) - barrel) > 0.3:
                from kit import est

                p["size"]["protrude"] = est(barrel, "usual phono socket, counted from the sheet it stands on", 1)
            hue = "#c41522" if "red" in style else "#ece9e0"
            form = lambda c: [
                disc(base, 0.3, colour="#141416"),
                tube(b, b + 1.0, 1.0, colour="#8a8c90"),
                tube(b - 0.9, b, barrel, metal=True),
                tube(3.4, b - 0.9, barrel - 0.9, colour=c),
                disc(3.4, 4.0, colour="#0a0a0a"),
            ]
            p["profile"] = usual(form(hue), "rings from the drawing, length of the barrel as usual")
            if key == "rca" and "white" not in style and not any(q in P.parts for q in ("rca_red", "rca_white")):
                red = P.parts["rca_red"] = copy.deepcopy(p)
                red.update(
                    id="rca_red",
                    name=f"{p['name']}, red",
                    look=dict(p["look"], style="rca_red"),
                    profile=usual(form("#c41522"), "rings from the drawing, length of the barrel as usual"),
                )
                p.update(
                    name=f"{p['name']}, white",
                    look=dict(p["look"], style="rca_white"),
                    profile=usual(form("#ece9e0"), "rings from the drawing, length of the barrel as usual"),
                )
                for it in P.items:
                    if it["part"] == "rca" and (it["id"].endswith(("_r", ".r", "right")) or "right" in it["name"].lower()):
                        it["part"] = "rca_red"
        elif key.startswith("jack_6") or key == "jack_phones":
            a, hole, bush = num(p, "dia", 13), num(p, "hole_dia", 6.4), num(p, "bush_dia")
            h = max(0.8, num(p, "protrude", 1.5))
            ring = dict(colour="#c8a24a", metal=True) if "gold" in str(p.get("colour")) else {}
            p["profile"] = usual(
                ([tube(hole, a, h * 0.6), tube(hole, bush, h)] if bush else [tube(hole, a, h, **ring)])
                + [disc(hole, 0.15, colour="#030303")],
                "circles from the drawing",
            )
        elif key.startswith("usb_b"):
            w, d = num(p, "w", 12), num(p, "hgt", 11)
            cut = lambda a, b, e: [
                [-a / 2, b / 2],
                [-a / 2, -b / 2 + e],
                [-a / 2 + e, -b / 2],
                [a / 2 - e, -b / 2],
                [a / 2, -b / 2 + e],
                [a / 2, b / 2],
            ]
            pins = [
                dict(box=[1.1, 0.7, 0.55], at=[x, y, 0], colour="#c9b25a", metal=True) for x in (-1.3, 1.3) for y in (-1.3, 0.8)
            ]
            p["profile"] = usual(
                [
                    dict(box=[w, d, 0.4], metal=True),
                    dict(xy=cut(8.45, 7.78, 1.9), h=0.45, colour="#060607"),
                    dict(box=[5.6, 3.2, 0.5], at=[0, -0.25, 0], colour="#d8d6cf"),
                ]
                + pins,
                "shell from the drawing, opening as in the USB standard",
            )
        elif key == "gnd_post":
            a, b, h = num(p, "dia", 14), num(p, "screw_dia", 6.5), max(2.5, num(p, "protrude", 3.5))
            p["profile"] = usual(
                [
                    disc(a, 0.5, metal=True),
                    tube(b - 0.6, a * 0.68, h * 0.75, metal=True),
                    disc(b + 0.4, h, metal=True),
                    dict(box=[b, 0.9, 0.05], at=[0, 0, h], colour="#3a3a3c"),
                    dict(box=[0.9, b, 0.05], at=[0, 0, h], colour="#3a3a3c"),
                ],
                "circles from the drawing, steps read on photos",
            )
        elif key == "combo":
            a, r, core, j = num(p, "dia", 26), num(p, "ring_dia", 21.4), num(p, "core_dia", 15.8), num(p, "jack_dia", 6.5)
            holes = [disc(2.6, 0.75, at=[x, y, 0], colour="#020202") for x, y in ((-5.2, -2.6), (5.2, -2.6), (0, 5.8))]
            p["profile"] = usual(
                [
                    tube(r, a, 0.8),
                    tube(core, r, 0.25, colour="#050506"),
                    disc(core, 0.7, colour="#1a1a1b"),
                    disc(j, 0.74, colour="#020202"),
                ]
                + holes,
                "circles from the drawing, three holes as in an XLR plug",
            )
        elif key == "xlr_out":
            a, r = num(p, "dia", 22), num(p, "inner_dia", 15)
            p["profile"] = usual(
                [tube(r, a, 0.6), disc(r, 0.1, colour="#050506")]
                + [disc(2.4, 0.9, at=[x, y, 0], colour="#c9cacd", metal=True) for x, y in ((-3.9, 0), (3.9, 0), (0, 3.9))],
                "circles from the drawing, three pins as in an XLR plug",
            )
        elif key == "iec":
            w, d, a, b = num(p, "w", 32.8), num(p, "hgt", 26.3), num(p, "opening_inner_w", 26), num(p, "opening_inner_h", 18)
            hole = lambda e: [
                [-a / 2, b / 2],
                [-a / 2, -b / 2 + e],
                [-a / 2 + e, -b / 2],
                [a / 2 - e, -b / 2],
                [a / 2, -b / 2 + e],
                [a / 2, b / 2],
            ]
            p["profile"] = usual(
                [dict(box=[w, d, 1.0], r=2.5), dict(xy=hole(4.5), h=1.05, colour="#020203")]
                + [
                    dict(box=[2.0, 4.2, 0.2], at=[x, y, 1.0], colour="#b9babc", metal=True)
                    for x, y in ((-7, 1.8), (7, 1.8), (0, -2.2))
                ],
                "outline from the drawing, three blades as in a C14 inlet",
            )
        elif key == "power_switch":
            w, d, fw, fh, h = (
                num(p, "w", 16),
                num(p, "hgt", 12),
                num(p, "frame_w"),
                num(p, "frame_h"),
                max(1.5, num(p, "protrude", 2)),
            )
            p["profile"] = usual(
                ([dict(box=[fw, fh, h * 0.45], r=0.8)] if fw and fh else []) + [dict(box=[w, d, h], r=0.5, colour="#1b1b1c")],
                "outlines from the drawing",
            )
        elif key in ("kensington", "lock_slot"):
            w, d, e = num(p, "w", 3), num(p, "hgt", 7), num(p, "disc_dia")
            p["profile"] = usual(
                ([disc(e, 0.3, colour="#1a1a1b")] if e else []) + [dict(box=[w, d, 0.35], r=0.4, colour="#010101")],
                "outline from the drawing",
            )
        else:
            continue
        made.append(key)
    if sheet is not None:
        for it in P.items:
            if it["face"] == "rear":
                it["kw"].setdefault("face_y", sheet)
    return made
