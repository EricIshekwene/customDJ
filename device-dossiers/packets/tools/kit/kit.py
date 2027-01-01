"""Packet kit: one device script (tools/packet.py) declares sources, parts and placements; this file writes the packet and checks it.

    from kit import *
    P = Packet('pioneer-dj-ddj-sb3', raw='$RAW_ROOT/pioneer-dj-ddj-sb3')
    P.source('M6', 'manuals/x_manual.pdf', page=6, title='Operating instructions p.6, top view', tag='drw', tol=.3)
    T = P.drawing('work/top.json', 'M6')            # made by vec.py read; T['F12'].x .y .w .h .dia .r .x0 .x1 .y0 .y1 (and .z .z0 .z1)
    T.box(200, 26, 216, 31)                         # bounds of every shape that lies inside a region (a printed word, a group)
    P.slope([(0, 71.2), (214, 44.6)], 'SIDE')       # only for a top that slopes: [y, z] from the rear to the front, before P.body
    pub(482.6, 'Q10')  tp(..)  drw(..)  photo(..)  est(3.0, 'why')      # a number that is not on a converted drawing
    P.part(...); P.put(...); P.place(...); P.text(...); P.print(...); P.body(...); P.camera(...); P.check(...); P.write(OUT)

Every number is a Num: a float that remembers its tag, source, tolerance and how it was read. Arithmetic keeps the weaker tag.
All lengths are mm. Top view: origin at the rear-left corner, x right, y toward the player. z is up from the desk; h is up from
the top face."""

import json, math, os, re, sys, hashlib, datetime, collections, subprocess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slope import Top

RANK = {"pub": 0, "drw": 1, "3p": 2, "photo": 3, "est": 5, "mem": 6}
KINDS = "chassis plate panel foot screw knob encoder button pad fader_cap fader_slot jog platter tonearm switch lever display lens led socket terminal grille light label wheel strip hinge cable ring dial bezel lamp other".split()
MM = 2


class Num(float):
    def __new__(cls, v, c="est", src=None, tol=None, how=None):
        o = float.__new__(cls, v)
        o.c, o.src, o.tol, o.how = c, src, tol, how
        return o

    def _mix(self, v, other, op):
        o = other if isinstance(other, Num) else None
        w = self if o is None or RANK[self.c] >= RANK[o.c] else o
        tol = max([t for t in (self.tol, o.tol if o else None) if t is not None], default=None)
        srcs = [s for s in dict.fromkeys([self.src, o.src if o else None]) if s]
        return Num(
            v,
            w.c,
            "+".join(dict.fromkeys("+".join(srcs).split("+"))) if srcs else None,
            tol,
            " ".join(t for t in (self.how, op, (o.how if o else f"{float(other):g}") or "") if t) if self.how else None,
        )

    def __add__(s, o):
        return s._mix(float(s) + float(o), o, "+")

    def __radd__(s, o):
        return s._mix(float(o) + float(s), o, "+")

    def __sub__(s, o):
        return s._mix(float(s) - float(o), o, "-")

    def __rsub__(s, o):
        return Num(float(o) - float(s), s.c, s.src, s.tol, s.how)

    def __mul__(s, o):
        return s._mix(float(s) * float(o), o, "x")

    def __rmul__(s, o):
        return s._mix(float(o) * float(s), o, "x")

    def __truediv__(s, o):
        return s._mix(float(s) / float(o), o, "/")

    def __neg__(s):
        return Num(-float(s), s.c, s.src, s.tol, s.how)

    def __abs__(s):
        return Num(abs(float(s)), s.c, s.src, s.tol, s.how)

    def out(s):
        d = {"v": round(float(s), MM), "c": s.c, "src": s.src}
        if s.tol is not None:
            d["tol"] = round(s.tol, 2)
        if s.how:
            d["how"] = s.how
        return d


def pub(v, src, how=None, tol=None):
    return Num(v, "pub", src, tol, how)


def tp(v, src, how=None, tol=None):
    return Num(v, "3p", src, tol, how)


def drw(v, src, how=None, tol=0.3):
    return Num(v, "drw", src, tol, how)


def photo(v, src, how=None, tol=0.8):
    return Num(v, "photo", src, tol, how)


def est(v, why, tol=1.5):
    return Num(v, "est", None, tol, why)


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def plain(o):
    """the value with every Num turned into a rounded float"""
    if isinstance(o, bool) or o is None or isinstance(o, str):
        return o
    if isinstance(o, Num):
        return round(float(o), MM)
    if isinstance(o, float):
        return round(o, 3)
    if isinstance(o, dict):
        return {k: plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [plain(v) for v in o]
    if hasattr(o, "item"):
        return plain(o.item())
    return o


def tagged(o):
    """the value with every Num written out as {v, c, src, tol, how}"""
    if isinstance(o, Num):
        return o.out()
    if isinstance(o, dict):
        return {k: tagged(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [tagged(v) for v in o]
    return plain(o)


def nums(o):
    if isinstance(o, Num):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from nums(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from nums(v)


class Shape:
    """one shape of a converted drawing, or the bounds of several"""

    def __init__(s, d, src, tag, tol, name):
        s.d, s.src, s.tag, s.tol, s.name = d, src, tag, tol, name

    def n(s, key):
        k = {"z": "y", "z0": "y0", "z1": "y1", "r": "corner_r", "hgt": "h"}.get(key, key)
        if k == "dia" and "dia" not in s.d:
            v = (s.d["w"] + s.d["h"]) / 2
        else:
            v = s.d[k]
        return Num(v, s.tag, s.src, s.tol, f"{s.name}.{key}")

    def __getattr__(s, k):
        if k in ("d", "src", "tag", "tol", "name") or k.startswith("_"):
            raise AttributeError(k)
        if k == "pts":
            return s.d["pts"]
        return s.n(k)

    @property
    def rect(s):
        return [s.x0, s.y0, s.x1, s.y1]

    def edge(s, which):
        return s.n(which)


class Drawing:
    def __init__(s, path, src, tag, tol, along=None):
        """along: the Top of a sloping unit whose picture was drawn square to its panel; places are then turned into plan, sizes stay"""
        s.data = json.load(open(path))
        for f in s.data["features"] if along else []:
            for k in ("y", "y0", "y1"):
                if k in f:
                    f[k] = along.plan(f[k])
            if f.get("pts"):
                f["pts"] = [[q[0], along.plan(q[1])] for q in f["pts"]]
        s.F = {f["id"]: f for f in s.data["features"]}
        s.src, s.tag, s.tol = src, tag, tol
        s.path = path

    def __getitem__(s, i):
        i = i if i in s.F else f"F{i}"
        return Shape(s.F[i], s.src, s.tag, s.tol, i)

    def inside(s, x0, y0, x1, y1, skip=(), kinds=None):
        sk = {i if str(i).startswith("F") else f"F{i}" for i in skip}
        return [
            f
            for f in s.F.values()
            if f["x0"] >= x0
            and f["x1"] <= x1
            and f["y0"] >= y0
            and f["y1"] <= y1
            and f["id"] not in sk
            and (not kinds or f["kind"] in kinds)
        ]

    def box(s, x0, y0, x1, y1, skip=(), kinds=None):
        L = s.inside(x0, y0, x1, y1, skip, kinds)
        if not L:
            raise SystemExit(f"no shape inside {x0},{y0},{x1},{y1} of {s.path}")
        a, b, c, d = min(f["x0"] for f in L), min(f["y0"] for f in L), max(f["x1"] for f in L), max(f["y1"] for f in L)
        return Shape(
            dict(x0=a, y0=b, x1=c, y1=d, x=(a + c) / 2, y=(b + d) / 2, w=c - a, h=d - b),
            s.src,
            s.tag,
            s.tol,
            f"box({x0:g},{y0:g},{x1:g},{y1:g})",
        )

    def revolve(s, i, axis, base, side=None, eps=0.04, cut=False):
        """outer outline of a round part seen from the side: [[radius, height above base], ...] from the bottom up, flat steps kept;
        the bottom and the top close flat to the axis. Averages both sides unless side is 'left' or 'right'. cut: start at the base,
        leave out what lies below it (a jog drawn down into its recess)."""
        P = [(p[0] - float(axis), p[1] - float(base)) for p in s[i].pts]
        P = P if P[0] == P[-1] else P + [P[0]]
        Z = []
        for z in sorted(p[1] for p in P):
            if not Z or z - Z[-1] > 0.004:
                Z.append(z)
        if cut:
            Z = [0.0] + [z for z in Z if z > 0.01]

        def width(sign, z):
            hits = [a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(P, P[1:]) if (a[1] - z) * (b[1] - z) < 0]
            hits = [sign * h for h in hits if sign * h > 0]
            return max(hits, default=None)

        def radius(z):
            v = [w for w in ((width(-1, z), width(1, z)) if side is None else (width(-1 if side == "left" else 1, z),)) if w]
            return sum(v) / len(v) if v else None

        R = []
        for z in Z:  # just below and just above every corner, so that a flat step keeps both radii
            for r in (radius(z - 0.002), radius(z + 0.002)):
                if r is not None and (not R or abs(R[-1][0] - r) > 0.01 or abs(R[-1][1] - z) > 0.01):
                    R.append([r, z])
        if len(R) < 2:
            raise SystemExit(
                f"{s.path} {i}: no side outline round axis {float(axis):g}; is this the right shape and the right axis?"
            )
        return simplify(R, eps)


def simplify(P, eps):
    """fewer points, never further than eps from the outline; a closed outline (first point = last point) stays closed"""
    P = [list(p) for p in P]
    if len(P) > 3 and math.hypot(P[0][0] - P[-1][0], P[0][1] - P[-1][1]) < 0.02:
        k = max(range(len(P)), key=lambda i: math.hypot(P[i][0] - P[0][0], P[i][1] - P[0][1]))
        return simplify(P[: k + 1], eps)[:-1] + simplify(P[k:-1] + [P[0]], eps)
    if len(P) < 3:
        return [[round(a, 2), round(b, 2)] for a, b in P]
    (x0, y0), (x1, y1) = P[0], P[-1]
    L = math.hypot(x1 - x0, y1 - y0)
    k, m = 0, 0
    for i in range(1, len(P) - 1):
        d = (
            abs((x1 - x0) * (y0 - P[i][1]) - (x0 - P[i][0]) * (y1 - y0)) / L
            if L > 1e-6
            else math.hypot(P[i][0] - x0, P[i][1] - y0)
        )
        if d > m:
            k, m = i, d
    if m <= eps:
        return [[round(P[0][0], 2), round(P[0][1], 2)], [round(P[-1][0], 2), round(P[-1][1], 2)]]
    return simplify(P[: k + 1], eps)[:-1] + simplify(P[k:], eps)


def squash(t):
    return "".join(str(t).casefold().split())


def is_bent(points):
    """does this stroke leave its straight line along x or y? (the studio fills the whole rectangle of a printed_line)"""
    P = [p for p in points or [] if len(p) == 2]
    return len(P) > 1 and min(max(p[i] for p in P) - min(p[i] for p in P) for i in (0, 1)) > 0.15


FACES = "faces of the case that lean by themselves, in the unit frame (x right, y toward the player, z up from the desk): a point on a face = origin_mm + u * u_axis + v * v_axis + h * normal. A piece or a print with on = <name> lies on that face at uv; x, y, z and rect say the same place in the unit (seen from straight above)"


class Plane:
    """a flat face of the case that leans by itself (a raised screen, a module bay). u runs right from its left edge, v down the
    face toward the player, h square to it"""

    def __init__(s, at, lean, size, what):
        (s.x, s.y, s.z), s.lean, s.size, s.what = at, float(lean), size, what
        s.c, s.s = math.cos(math.radians(s.lean)), math.sin(math.radians(s.lean))

    def spot(s, u, v, h=0.0):
        """a point on the face, h above it -> x, y in plan and z above the desk"""
        return s.x + u, s.y + v * s.c + h * s.s, s.z - v * s.s + h * s.c

    def uv(s, x, y, h=0.0):
        """a point seen from straight above (in plan), h above the face -> its place on the face"""
        return x - s.x, (y - s.y - h * s.s) / s.c

    def frame(s):
        return dict(
            what=s.what,
            origin_mm=[round(float(v), 2) for v in (s.x, s.y, s.z)],
            u_axis=[1, 0, 0],
            v_axis=[0, round(s.c, 5), round(-s.s, 5)],
            normal=[0, round(s.s, 5), round(s.c, 5)],
            tilt_deg=round(s.lean, 2),
            size_uv_mm=[round(float(v), 2) for v in s.size],
        )


def stacked(controls, prints):
    """The studio wants a label that is printed on two or more lines as one record with a list of lines; otherwise it prints the
    label a second time. Joins the lines that together give a control's label, one right below the other."""
    left, out = list(prints), []
    line = lambda p: p.get("kind") == "printed_text" and isinstance(p.get("text"), str) and not p.get("rot") and p["text"].strip()
    for c in controls:
        for want in (squash(c.get(k) or "") for k in ("label", "sublabel")):
            rows = [p for p in left if line(p) and want.startswith(squash(p["text"])) and squash(p["text"]) != want]
            near = lambda p: math.hypot((p["rect"][0] + p["rect"][2]) / 2 - c["x"], (p["rect"][1] + p["rect"][3]) / 2 - c["y"])
            for first in sorted(rows, key=near)[:4]:
                if near(first) > 40:
                    break
                stack, text = [first], squash(first["text"])
                while text != want:
                    a = stack[-1]["rect"]
                    high = a[3] - a[1]
                    below = lambda p: 0 < p["rect"][1] - a[1] and p["rect"][1] - a[3] < 1.3 * high
                    aside = lambda p: min(a[2], p["rect"][2]) - max(a[0], p["rect"][0]) > 0
                    go = [
                        p
                        for p in left
                        if line(p) and p not in stack and below(p) and aside(p) and want.startswith(text + squash(p["text"]))
                    ]
                    if not go:
                        break
                    stack.append(min(go, key=lambda p: p["rect"][1]))
                    text += squash(stack[-1]["text"])
                if text != want:
                    continue
                R = [p["rect"] for p in stack]
                one = dict(stack[0], text=[p["text"] for p in stack], line_rects=R)
                one["rect"] = [min(r[0] for r in R), min(r[1] for r in R), max(r[2] for r in R), max(r[3] for r in R)]
                left[left.index(first)] = one
                left = [p for p in left if not any(p is q for q in stack[1:])]
                break
    return left


class Packet:
    def __init__(s, id, raw, kit=None):
        s.id, s.raw = id, raw.rstrip("/")
        s.src, s.parts, s.items, s.prints, s.checks, s.cams, s.imgs = (
            {},
            {},
            [],
            {k: [] for k in ("top", "front", "rear", "left", "right")},
            [],
            [],
            [],
        )
        s.identity, s.bodyd, s.materials, s.specs, s.io, s.gaps, s.brief, s.extra, s.play = {}, {}, [], {}, [], [], {}, {}, []
        s.groups, s.spares, s.planes, s.leans = [], [], {}, {}
        s.W = s.D = s.H = s.flat = s.top = s.line = None
        s.saved = load(f"{s.raw}/sources.json", [])
        s.blocked = load(f"{s.raw}/blocked.json", [])
        s.found = load(f"{s.raw}/images-found.json", [])
        s.kit = kit or os.path.dirname(os.path.abspath(__file__))

    # ---- sources -------------------------------------------------------------------------------------------------------
    def source(s, key, file=None, url=None, page=None, title=None, kind=None, tag=None, tol=None, note=None):
        rec = next((r for r in s.saved if (file and (r.get("file") or "").endswith(file)) or (url and r["url"] == url)), None)
        if file and not rec:
            raise SystemExit(f"source {key}: {file} is not in {s.raw}/sources.json (download it with fetch.py)")
        s.src[key] = {
            k: v
            for k, v in dict(
                url=url or rec["url"],
                found_on=rec.get("page") if rec else None,
                title=title,
                kind=kind or (rec or {}).get("kind"),
                pdf_page=page,
                sha256=(rec or {}).get("sha256"),
                px=(rec or {}).get("px"),
                date=(rec or {}).get("date"),
                private_file=(rec or {}).get("file"),
                tag=tag,
                tol=tol,
                note=note,
            ).items()
            if v is not None
        }
        return key

    def drawing(s, path, src, along=False):
        """along=True: the drawing looks square onto the sloping panel, not straight down on the desk (call P.slope first)"""
        q = s.src[src]
        if along and not s.top:
            raise SystemExit("P.drawing(along=True) needs P.slope(...) before it")
        return Drawing(f"{s.raw}/{path}", src, q.get("tag", "drw"), q.get("tol", 0.3), s.top if along else None)

    def slope(s, points, src, note=None, tol=0.3):
        """a top face that is not level: [(y, z), ...] from the rear to the front, y in plan (seen from straight above), z above the
        desk; more than two points for a top with several slopes or a curve. Every control then stands on that line and leans with
        it. The first point's z is H of P.body. Heights h of the pieces count square to the surface."""
        flat = [(float(y), float(z)) for y, z in points]
        s.top = Top(flat[0][1], flat[-1][0], flat)
        s.line = dict(
            points=[[round(y, 2), round(z, 2)] for y, z in flat],
            lean_deg=[round(math.degrees(math.atan2(a[1] - b[1], b[0] - a[0])), 2) for a, b in s.top.runs],
            c=max((q.c for q in nums(points)), key=lambda c: RANK[c], default="drw"),
            src=src,
            tol=max((q.tol for q in nums(points) if q.tol is not None), default=tol),
            note=note
            or "side view of the face the controls stand on: [y, z], y in plan from the rear edge, z above the desk; lean = degrees down toward the player",
        )

    def plane(s, name, at, lean, size, src, what=None, tol=0.3):
        """a flat face that leans more (or less) than the top face round it: a raised screen, a module bay. at = its rear left corner
        (x, y, z above the desk); lean = degrees down toward the player; size = (width, length measured down the face).
        Then give on=name to put, place, print, text and brand. Their x and y stay what a picture from straight above shows
        (in plan); the kit works out the height, the lean and the place on the face itself (uv). A place that was measured on
        the face itself is given as uv=(u, v) in stead: u from its left edge, v down the face."""
        known = max((q for q in nums([list(at), lean, list(size)])), key=lambda n: RANK[n.c], default=Num(0, "photo", src, tol))
        s.planes[name] = Plane(at, lean, size, what or name)
        s.leans[name] = dict(s.planes[name].frame(), c=known.c, src=src, tol=known.tol if known.tol is not None else tol)

    def spot(s, name, x=None, y=None, h=0.0, uv=None):
        """[x, y, z] of a point on a plane, for the marks of a camera: from its place in plan, or from uv on the plane itself"""
        q = s.planes[name]
        return [round(float(v), 2) for v in q.spot(*(uv or q.uv(x, y, h)), h)]

    def lay(s, f):
        """a print on a leaning plane gets both places: rect in plan and uv on the plane itself"""
        q = s.planes.get(f.get("on"))
        if not q:
            return f
        down = lambda p: [round(float(v), 2) for v in q.uv(*p)]
        plan = lambda p: [round(float(v), 2) for v in q.spot(*p)[:2]]
        twice = lambda r, turn: turn(r[:2]) + turn(r[2:4])
        many = lambda P, turn: [twice(p, turn) if len(p) == 4 else turn(p) for p in P]
        ways = dict(rect=twice, points=many, centre=lambda p, turn: turn(p), outline=many, line_rects=many, inner=twice)
        ways["outlines"] = lambda P, turn: [many(p, turn) for p in P]
        for key, way in ways.items():
            other = "uv" if key == "rect" else key + "_uv"
            if f.get(key):
                f[other] = f.get(other) or way(f[key], down)
            elif f.get(other):
                f[key] = way(f[other], plan)
        return f

    def ref(s, r):
        """('M6', 'what it shows'[, crop]) -> an online reference; crop is [x0,y0,x1,y1] in pt (pdf) or px (image)"""
        if isinstance(r, dict):
            return r
        key, shows, crop = (list(r) + [None, None])[:3]
        q = s.src.get(key)
        if q is None:
            raise SystemExit(f"reference to unknown source {key}")
        d = dict(source=key, url=q["url"], shows=shows)
        for k in ("found_on", "pdf_page"):
            if q.get(k):
                d[k] = q[k]
        if crop:
            d["crop_pt" if q.get("pdf_page") else "crop_px"] = [round(float(v), 1) for v in crop]
        return d

    # ---- parts and placement -------------------------------------------------------------------------------------------
    def part(
        s,
        id,
        name,
        kind,
        size,
        look=None,
        dims=None,
        profile=None,
        material=None,
        colour=None,
        finish=None,
        detail=(),
        light=None,
        printed=None,
        motion=None,
        mount=None,
        refs=(),
        build=(),
        unknown=(),
        standard=None,
        maker_part=None,
        same_as=None,
    ):
        if id in s.parts:
            raise SystemExit(f"part {id} is declared twice")
        if kind not in KINDS:
            raise SystemExit(f"part {id}: kind {kind} is not one of {KINDS}")
        s.parts[id] = dict(
            id=id,
            name=name,
            kind=kind,
            size=size,
            dims=dims or {},
            profile=profile,
            look=look or {},
            material=material,
            colour=colour,
            finish=finish,
            detail=list(detail),
            light=light,
            printed=printed,
            motion=motion,
            mount=mount,
            references=[s.ref(r) for r in refs],
            build=list(build),
            unknown=list(unknown),
            standard_part=standard,
            maker_part_no=maker_part,
            same_as=same_as,
        )
        return id

    def spare(s, parts, number, picture, page, shows, of=None):
        """A spare part shop shows a piece on its own. parts: the piece or a list of pieces, number: the maker's part number ('DAC2684 + DNK6009'
        for a set), picture and page: the links, shows: what the picture shows. of: the sister unit the spare belongs to, when it is not this
        one; the picture is then only a hint and the number is not kept."""
        shows = f"spare part {number}{f' of the {of}' if of else ''}: {shows}"
        for id in [parts] if isinstance(parts, str) else parts:
            if id not in s.parts:
                raise SystemExit(f"spare part {number}: there is no piece {id}")
            q = s.parts[id]
            q["references"].append(dict(source="spare part", url=picture, found_on=page, shows=shows))
            if not of:
                have = [n for n in (q["maker_part_no"] or "").split(", ") if n]
                q["maker_part_no"] = ", ".join(have + [n for n in number.split(" + ") if n not in have])
        s.spares.append(
            dict(
                url=picture,
                page=page,
                view="detail",
                real="yes",
                shows=shows,
                reached=False,
                why="link of a parts shop, not opened",
            )
        )

    def put(s, part, id, at, section, name, face="top", **kw):
        """place a control. at: a drawing Shape, or (x, y) on the top, (x, z) on the front and rear, (y, z) on the ends.
        on="<name of a plane>": it stands on that leaning face (P.plane), h_seat mm above it; without on, h_seat counts from the top face (minus = sunk). at stays the place in plan, or
        give at=None and uv=(u, v) on the face itself"""
        if part not in s.parts:
            raise SystemExit(f"{id}: unknown part {part}")
        if isinstance(at, Shape):
            a, b = at.x, at.y
        else:
            a, b = at or (None, None)
        if kw.get("on") in s.planes:
            q, h = s.planes[kw["on"]], kw.get("h_seat") or 0.0
            kw["uv"] = kw.get("uv") or q.uv(a, b, h)
            a, b, kw["z_base"] = q.spot(*kw["uv"], h)
            kw["tilt_deg"] = q.lean
        s.items.append(dict(part=part, id=id, a=a, b=b, section=section, name=name, face=face, kw=kw))
        return id

    def place(
        s,
        part,
        id,
        x,
        y,
        z=0.0,
        rot=None,
        parent=None,
        note=None,
        face=None,
        axis=None,
        shown=None,
        mirror=None,
        on_top=False,
        on=None,
        uv=None,
    ):
        """place a piece that is not a control (chassis, plate, foot, screw). face: the side it points to when that is not the top.
        axis=(dx, dy, dz): for a piece that points anywhere else (a tonearm weight, a tilted post): the direction its own height
        runs in, x right, y toward the player, z up. rot: then turned round that direction, degrees, clockwise seen against it.
        shown=False: supplied with the unit but left off in the normal view (a dust cover).
        mirror=True: the same piece as its mirror image, left and right swapped as you look at it (the other end cheek).
        on_top=True: the piece stands on the top face like a control: z then counts from that face, and on a sloping top it leans with it.
        on="<name of a plane>": the piece stands on that leaning face (P.plane) and z counts square to it; x, y in plan, or
        x=None, y=None and uv=(u, v) on the face itself.
        """
        if part not in s.parts:
            raise SystemExit(f"{id}: unknown part {part}")
        more = {}
        if on in s.planes:
            q, h = s.planes[on], z
            uv = uv or q.uv(x, y, h)
            x, y, z = q.spot(*uv, h)
            more = dict(on=on, uv=plain(list(uv)), h_seat=plain(h) or None, lean=q.lean)
        if axis is not None:
            size = math.sqrt(sum(float(v) ** 2 for v in axis))
            axis = [round(float(v) / size, 5) + 0.0 for v in axis]
        s.items.append(
            dict(
                part=part,
                id=id,
                x=x,
                y=y,
                z=z,
                rot=rot,
                parent=parent,
                note=note,
                face=None,
                points=face,
                axis=axis,
                shown=shown,
                mirror=mirror,
                on_top=on_top,
                plane=more,
            )
        )

    def control_of(s, pieces, id, at, section, name, type, face="top", c="drw", src=None, tol=0.3, **kw):
        """a control the studio knows as one thing but that is made of several placed pieces (a tonearm, a weight on its shaft):
        it goes into the dossier with made_of, the pieces themselves are placed with place()"""
        x, y = (at.x, at.y) if isinstance(at, Shape) else at
        known = max((q for q in (x, y) if isinstance(q, Num)), key=lambda n: RANK[n.c], default=Num(0, c, src, tol))
        s.groups.append(
            dict(
                face=face,
                control={
                    **dict(id=id, section=section, type=type, name=name, x=plain(x), y=plain(y)),
                    **plain(kw),
                    **dict(
                        made_of=list(pieces),
                        conf=dict(pos=known.c, size=c, h=c, tol_mm=dict(pos=known.tol if known.tol is not None else tol)),
                        src=src or known.src,
                        surface=face,
                    ),
                },
            )
        )
        return id

    def print(s, kind, rect, src, face="top", **kw):
        """rect: [x0, y0, x1, y1] in plan. on="<name of a plane>": printed on that leaning face; rect in plan as always, or
        rect=None and uv=[u0, v0, u1, v1] measured on the face itself (points_uv, centre_uv, outline_uv in the same way)"""
        s.prints[face].append(s.lay(dict(kind=kind, rect=plain(list(rect)) if rect else None, src=src, **plain(kw))))

    def text(s, text, at=None, src=None, face="top", **kw):
        """a printed word: at is Drawing.box(...) round its letters, or [x0, y0, x1, y1]; the letter height is measured, not guessed.
        on="<name of a plane>": printed on that leaning face (then also at=None and uv=[u0, v0, u1, v1])"""
        shape = isinstance(at, Shape)
        f = s.lay(dict(rect=plain(at.rect if shape else list(at) if at else None), **plain(kw)))
        flat = f["uv"] if f.get("on") in s.planes else None if shape else f["rect"]
        tall = abs(flat[3] - flat[1]) if flat else float(at.h)
        size = dict(size_mm=plain(tall if flat else at.h), text_size=round(tall / 0.716, 2))
        size = {} if isinstance(text, list) and not shape else size
        # the studio counts in font size: capitals are 0.716 of it
        first = dict(kind="printed_text", text=text, rect=f.pop("rect"), **size, src=src or (at.src if shape else None))
        s.prints[face].append({**first, **f})

    def brand(s, rect, src, what, face="top", **kw):
        f = dict(
            kind="brand_mark", rect=plain(list(rect)) if rect else None, what=what, note="leave blank: never draw a maker logo"
        )
        s.prints[face].append(s.lay(dict(f, src=src, **plain(kw))))

    # ---- body, checks, cameras -----------------------------------------------------------------------------------------
    def body(s, W, D, H, foot, corner_r, published, measured=None, feet=None, engine=None, **kw):
        s.W, s.D, s.H = W, D, H
        s.top = s.top or Top(H, D)
        if s.line and abs(s.top.H - float(H)) > 0.02:
            raise SystemExit(f"P.slope starts at z {s.top.H:g}, but P.body was given H {float(H):g}: give the same height")
        if s.line:
            kw = dict(kw, top_profile=s.line)
            engine = dict(engine or {})
            engine.setdefault("top_tilt", dict(rear_z=round(s.top.z(0), 2), front_z=round(s.top.z(float(D)), 2)))
        s.bodyd = dict(
            published=tagged(published),
            measured=dict(
                top_face_width_mm=tagged(W),
                top_face_depth_mm=tagged(D),
                top_face_above_desk_mm=tagged(H),
                **tagged(measured or {}),
            ),
            silhouette_top=dict(shape="rounded_rect", corner_radius_mm=tagged(corner_r)),
            feet=dict(height_mm=tagged(foot), **plain(feet or {})),
            engine=plain(engine or {}),
            **tagged(kw),
        )

    def check(s, what, measured, published, src, tol_pct=1.0):
        off = 100 * (float(measured) / float(published) - 1)
        s.checks.append(
            dict(
                what=what,
                measured=round(float(measured), 2),
                published=round(float(published), 2),
                off_pct=round(off, 2),
                ok=bool(abs(off) <= tol_pct),
                src=src,
            )
        )

    def camera(s, src, points, test=(), at="cap", name=None, note=None, overlay=True):
        """points: {control id or (x, y, z): (px, py)}; solves the photo's camera from them. test: ids kept out of the solve."""
        s.cams.append(dict(src=src, points=points, test=set(test), at=at, name=name or src, note=note, overlay=overlay))

    def camera_file(s, src, path, name=None, note=None):
        """a camera solved by camera.py solve"""
        s.cams.append(dict(file=f"{s.raw}/{path}", src=src, name=name or s.src[src].get("title", src), note=note))

    def flat_file(s, src, path, note=""):
        """the result of camera.py flat: the layout laid over a straight-on picture"""
        s.flat = dict(src=src, note=note, **load(f"{s.raw}/{path}", {}))

    # ---- writing -------------------------------------------------------------------------------------------------------
    def control(s, it):
        p = s.parts[it["part"]]
        size = dict(p["size"])
        kw = dict(it["kw"])
        size.update({k: kw.pop(k) for k in list(kw) if k in size})
        face = it["face"]
        c = dict(
            id=it["id"],
            part=it["part"],
            section=it["section"],
            surface=face,
            type=p["look"].get("type", p["kind"]),
            name=it["name"],
        )
        ax, ay = {"top": ("x", "y"), "front": ("x", "z"), "rear": ("x", "z"), "left": ("y", "z"), "right": ("y", "z")}[face]
        c[ax], c[ay] = plain(it["a"]), plain(it["b"])
        if face == "rear":
            c["x_rear_view"] = round(float(s.W) - c["x"], 2)
        if face != "top" and "dia" not in size and "hgt" not in size:  # on a wall the studio reads the height as hgt, not as d
            size = {{"d": "hgt"}.get(k, "protrude" if k == "h" and "protrude" not in size else k): v for k, v in size.items()}
        c.update(plain(size))
        c.update({k: v for k, v in plain(p["look"]).items() if k != "type"})
        c.update(plain(kw))
        if c.get("on") in s.planes:
            c["base_z"] = round(c["z_base"] - float(s.H), 2)  # the studio counts from the top face
        elif face == "top" and c.get("h_seat") and c.get("z_base") is None:  # no leaning face: h_seat counts from the top face
            c["z_base"], c["base_z"] = round(float(s.H) + c["h_seat"], 2), c["h_seat"]
        if p["profile"] and p["profile"].get("kind") == "revolve":
            c["profile_rz"] = plain(p["profile"]["rz"])
        if p["motion"]:
            c["motion"] = plain(p["motion"])
        own = next(
            (q for q in (c.get("cap_color"), p.get("colour")) if isinstance(q, str) and re.fullmatch("#[0-9a-fA-F]{6}", q)), None
        )
        if c["type"] in ("button", "performance_pad") and "photo_color" not in c and own and max(bytes.fromhex(own[1:])) > 0x58:
            c["photo_color"] = own  # the studio colours a key by this word, else it is black
        N = lambda v: v if isinstance(v, Num) else Num(v, "est", None, 1.5)
        pos = max((N(it["a"]), N(it["b"])), key=lambda n: RANK[n.c])
        plan = (
            [N(v) for k, v in size.items() if k in ("w", "d", "dia", "hgt") and num(v)] or [N(v) for v in nums(size)] or [Num(0)]
        )
        sz = max(plan, key=lambda n: RANK[n.c])
        h = size.get("h", size.get("protrude"))
        cap = size.get("cap")
        if h is None and isinstance(cap, dict):
            h = cap.get("h")
        conf = dict(pos=pos.c, size=sz.c)
        tol = dict(pos=pos.tol, size=sz.tol)
        if h is not None:
            conf["h"] = N(h).c
            tol["h"] = N(h).tol
        c["conf"] = dict(conf, tol_mm={k: v for k, v in tol.items() if v is not None})
        c["src"] = pos.src or sz.src
        return c

    def write(s, out):
        os.makedirs(out, exist_ok=True)
        W, D = plain(s.W), plain(s.D)
        H = float(s.H)
        today = datetime.date.today().isoformat()
        faces = {f: [] for f in s.prints}
        for it in s.items:
            if it["face"]:
                faces[it["face"]].append(s.control(it))
        for g in s.groups:
            faces[g["face"]].append(g["control"])
        rise = {c["id"]: plain(c.get("h") or (c.get("cap") or {}).get("h") or 0) for c in faces["top"]}
        for f in s.prints["top"]:  # on="<id>": the print lies on that key, so it stands as high as its top
            tall = rise.get(f.get("on"))
            tall = tall.get("v") if isinstance(tall, dict) else tall
            if tall and tall > 0.05 and f.get("level") is None:
                f["level"] = round(tall, 2)
        for f in (
            f for face in s.prints.values() for f in face
        ):  # a studio "printed_line" is a filled bar: a bent stroke is a path
            if f.get("kind") == "printed_line" and is_bent(f.get("points")):
                f["kind"] = "printed_path"
        fit = [s.solve(c, faces) if "points" in c else s.from_file(c) for c in s.cams]
        fit = [f for f in fit if f]
        dossier = dict(
            schema_version="1.2",
            id=s.id,
            generated=today,
            identity=tagged(s.identity),
            coordinate_system=dict(
                units="mm",
                top="origin at the rear-left corner of the top face seen from above; x right, y toward the player",
                heights=(
                    "h is above the top face; z is above the desk"
                    if s.top.level
                    else "the top face slopes: body.top_profile gives its height above the desk at every y. x and y of a control are its foot on that face in plan (seen from straight above); it leans with the face, and h counts square to it. z is above the desk"
                ),
                front="x as on the top, z up from the desk",
                rear="x as on the top (x_rear_view counts from the viewer's left)",
                ends="y as on the top, z up from the desk",
            ),
            confidence_tags=dict(
                pub="stated by the maker",
                drw="measured on the maker's to-scale vector drawing",
                **{"3p": "stated by a third party"},
                photo="measured on a photo or render scaled by a published size",
                est="estimate",
                mem="not checked",
            ),
            body=dict(s.bodyd, **(dict(planes=s.leans) if s.leans else {})),
            materials=tagged(s.materials),
            specs=tagged(s.specs),
            io=tagged(s.io),
            top_panel=dict(
                size_mm=[W, D],
                controls=faces["top"],
                panels_and_prints=stacked(faces["top"], s.prints["top"]),
                **plain(s.extra.get("top_panel", {})),
            ),
            **{
                f"{f}_panel": dict(controls=faces[f], prints=s.prints[f])
                for f in ("front", "rear", "left", "right")
                if faces[f] or s.prints[f]
            },
            checks=s.checks,
            models_3d=dict(exact=None, note="not used: every shape is built from the measurements"),
            reference_files=[
                dict(key=k, **{a: b for a, b in v.items() if a in ("url", "title", "kind", "pdf_page")}) for k, v in s.src.items()
            ],
            gaps=s.gaps,
            **plain({k: v for k, v in s.extra.items() if k != "top_panel"}),
        )
        count = collections.Counter(i["part"] for i in s.items)
        P = []
        for p in s.parts.values():
            q = {k: tagged(v) for k, v in p.items() if v not in (None, [], {}, ())}
            q["count"] = count[p["id"]]
            q["used_for"] = [i["id"] for i in s.items if i["part"] == p["id"]]
            P.append(
                {k: q[k] for k in ["id", "name", "kind", "count"] + [k for k in q if k not in ("id", "name", "kind", "count")]}
            )
        A = []
        for it in s.items:
            op = {k[8:]: plain(v) for k, v in s.parts[it["part"]]["dims"].items() if k.startswith("opening_")}
            if it["face"] is None:
                spot, lean = (it["x"], it["y"], it["z"]), it["plane"].get("lean")
                if it.get("on_top"):
                    spot = [round(v, 2) for v in s.top.up(float(it["x"]), float(it["y"]), float(it["z"]))]
                    lean = s.top.lean(float(it["y"])) or None
                q = max((n for n in (it["x"], it["y"], it["z"]) if isinstance(n, Num)), key=lambda n: RANK[n.c], default=None)
                A.append(
                    {
                        k: v
                        for k, v in dict(
                            id=it["id"],
                            part=it["part"],
                            face=it.get("points"),
                            axis=it.get("axis"),
                            x=plain(spot[0]),
                            y=plain(spot[1]),
                            z=plain(spot[2]),
                            tilt_deg=round(lean, 2) if lean else None,
                            rot_deg=plain(it["rot"]),
                            parent=it["parent"],
                            shown=it.get("shown"),
                            mirror=it.get("mirror") or None,
                            opening=op or None,
                            on=it["plane"].get("on"),
                            uv=it["plane"].get("uv"),
                            h_seat=it["plane"].get("h_seat"),
                            c=q.c if q is not None else None,
                            tol=q.tol if q is not None else None,
                            src=q.src if q is not None else None,
                            note=it["note"] or (q.how if q is not None and q.c == "est" else None),
                        ).items()
                        if v is not None
                    }
                )
                continue
            c = next(c for c in faces[it["face"]] if c["id"] == it["id"])
            f = it["face"]
            base = dict(id=it["id"], part=it["part"], face=f)
            if f == "top":
                spot = s.foot(c)
                base.update(x=round(spot[0], 2), y=round(spot[1], 2), z=round(spot[2], 2))
            elif f in ("front", "rear"):
                base.update(x=c["x"], y=round(float(it["kw"].get("face_y", D if f == "front" else 0)), 2), z=c["z"])
            else:
                base.update(x=round(float(it["kw"].get("face_x", 0 if f == "left" else W)), 2), y=c["y"], z=c["z"])
            if c.get("rot_deg"):
                base["rot_deg"] = c["rot_deg"]
            lean = c.get("tilt_deg") or 0
            if c.get("on") in s.planes:
                base.update({k: c[k] for k in ("on", "uv", "h_seat") if c.get(k)})
            elif f == "top":
                lean += s.top.lean(c["y"])
            if lean:
                base["tilt_deg"] = round(lean, 2)
            base.update(c=c["conf"]["pos"], tol=c["conf"]["tol_mm"].get("pos"))
            base.update({k: v for k, v in (("slot", c.get("slot")), ("opening", op)) if v})
            A.append({k: v for k, v in base.items() if v is not None})
        write = lambda n, v: open(f"{out}/{n}", "w").write(compact(v) + "\n")
        write("dossier.json", dossier)
        write(
            "parts.json",
            dict(
                schema="parts/2.0",
                id=s.id,
                units="mm",
                generated=today,
                how_to_read="one entry per distinct physical piece; size and dims carry value, tag, source key (sources.json), tolerance and the drawing shape it was read from; the profile says how the shape is made, all in the piece's own mm, x right, y toward the player, z up from its own base: rz = turned outline [radius, height]; inset = a rounded box w x d whose sides move in by [inset, height]; xy = outline seen from above, pulled up by h, holes cut through; pts = outline [x, height] pulled along the depth; wide + narrow = seen from the front and from the side; path + dia = a round tube along [x, y, z]; side = a case seen from its end [y, height], pulled along the width, with pts the body both outlines share; solids = several of these put together, cut = taken away; dots = rows of raised dots",
                parts=P,
            ),
        )
        write(
            "assembly.json",
            dict(
                schema="assembly/2.0",
                id=s.id,
                units="mm",
                origin="rear-left corner of the top face in plan, desk level in height",
                axes="x right, y toward the player, z up. Blender: X = x - W/2, Y = D/2 - y, Z = z",
                direction="face = the wall a piece points out of (none: up). axis = the direction the piece's own height runs in, x right, y toward the player, z up; rot_deg turns it round that direction, clockwise seen against it. shown = false: supplied with the unit, left off in the normal view",
                anchor="pieces on the top: x and y are the centre seen from above, z is the level they stand on. Pieces on the front, rear and ends: the point is their centre on that wall. Case pieces: x and y are the centre seen from above, z is their lowest point, or the point the note names",
                openings="slot and opening are cut through the top cover at that place",
                tags="c = how the place is known (drw drawing, photo, pub, est estimate), tol = +- mm",
                size_mm=[W, D],
                top_face_z=round(H, 2),
                **(
                    {}
                    if s.top.level
                    else dict(
                        top_profile=s.line["points"],
                        tilt="the top face slopes: top_profile = its side view [y, z] from the rear to the front, z above the desk (top_face_z is the rear end). tilt_deg = the piece leans toward the player by so many degrees, turned round its own point; its height then runs along the leaning direction. Slots and openings are given in plan",
                    )
                ),
                **(dict(faces=dict(note=FACES, **s.leans)) if s.leans else {}),
                instances=A,
            ),
        )
        write(
            "sources.json",
            dict(
                schema="sources/2.0",
                id=s.id,
                note="private_file is the name in the private raw folder; none of these files are in the repo",
                sources=s.src,
            ),
        )
        img = s.images()
        write(
            "images.json",
            dict(
                schema="images/2.0",
                id=s.id,
                note="every online reference image found; reached = we opened the file, otherwise only the link was found",
                count=len(img),
                images=img,
            ),
        )
        write("references.json", fit)
        for script, args in (
            ("build_components.py", ["dossier.json", "components.json"]),
            ("tools/layout_csv.py", ["dossier.json", "layout-top.csv"]),
        ):
            f = next(
                (
                    q
                    for q in (
                        f"{b}/{script}"
                        for b in (
                            os.path.dirname(os.path.abspath(out)),
                            os.path.join(s.kit, "../../.."),  # the kit's place in the repository
                        )
                    )
                    if os.path.exists(q)
                ),
                None,
            )
            if f:
                r = subprocess.run([sys.executable, "-I", f] + [f"{out}/{a}" for a in args], capture_output=True, text=True)
                if r.returncode:
                    print("PROBLEM", script, r.stderr.strip()[-400:])
        s.report(out, P, A, img, fit)
        sys.path.insert(0, s.kit)
        import check_packet

        return check_packet.run(out)

    def images(s):
        L = []
        seen = set()
        for r in s.saved:
            if r["kind"] in ("photo", "drawing") and r["url"] not in seen:
                seen.add(r["url"])
                L.append(
                    {
                        k: v
                        for k, v in dict(
                            url=r["url"],
                            page=r.get("page"),
                            view=r.get("view"),
                            real=r.get("real"),
                            shows=r.get("shows"),
                            px=r.get("px"),
                            sha256=r.get("sha256"),
                            reached=True,
                            same_as=r.get("same_as"),
                        ).items()
                        if v is not None
                    }
                )
        for k, q in s.src.items():
            if q.get("pdf_page") and (q["url"], q["pdf_page"]) not in seen:
                seen.add((q["url"], q["pdf_page"]))
                L.append(
                    {
                        a: b
                        for a, b in dict(
                            url=q["url"],
                            pdf_page=q["pdf_page"],
                            view=q.get("view", "drawing"),
                            real="no",
                            shows=q.get("title"),
                            reached=True,
                        ).items()
                        if b is not None
                    }
                )
        for r in s.blocked + s.found:
            if (
                r.get("url")
                and r["url"] not in seen
                and r.get("kind", "photo") in ("photo", "drawing")
                and not str(r.get("why", "")).startswith("http 404")
            ):
                seen.add(r["url"])
                L.append(
                    {
                        k: v
                        for k, v in dict(
                            url=r["url"],
                            page=r.get("page"),
                            view=r.get("view"),
                            real=r.get("real"),
                            shows=r.get("shows"),
                            px=r.get("px"),
                            reached=False,
                            why=r.get("why"),
                        ).items()
                        if v is not None
                    }
                )
        for r in s.spares:
            if r["url"] not in seen:
                seen.add(r["url"])
                L.append(r)
        return L

    def from_file(s, cam):
        c = load(cam["file"], None)
        if not c:
            print("no camera file yet:", cam["file"])
            return None
        q = s.src[cam["src"]]
        return {
            k: v
            for k, v in dict(
                name=cam["name"],
                source=cam["src"],
                url=q["url"],
                sha256=q.get("sha256"),
                how=c.get("how") or "marks matched between a straight-on and an angled picture",
                frame=c["frame"],
                focal_px=c["focal_px"],
                centre_px=c["centre_px"],
                camera_position_mm=c["camera_position_mm"],
                rotation=c["rotation"],
                mm_per_px=c["mm_per_px"],
                marks=c["marks"],
                solve_px=c["solve_px"],
                solve_mm=round(c["solve_px"] * c["mm_per_px"], 2),
                test_marks=c["test_marks"],
                test_px=c["test_px"],
                test_mm=c["test_mm"],
                note=cam["note"],
            ).items()
            if v is not None
        }

    # ---- photo cameras -------------------------------------------------------------------------------------------------
    def height(s, c, at):
        return 0.0 if at == "panel" else float(c.get("h") or (c.get("cap") or {}).get("h") or c.get("raise_mm") or 0)

    def foot(s, c, h=0.0, du=0.0, dv=0.0):
        """where a control on the top stands (h = so far above that, du and dv = beside it on its own face): x, y, z above the desk"""
        if c.get("on") in s.planes:
            return s.planes[c["on"]].spot(c["uv"][0] + du, c["uv"][1] + dv, (c.get("h_seat") or 0.0) + h)
        return s.top.up(c["x"], c["y"], float(c.get("z_base", s.H)) - float(s.H) + h, du, dv)

    def solve(s, cam, faces):
        import numpy as np, cv2

        C = {c["id"]: c for c in faces["top"]}
        obj, img, names = [], [], []
        for k, px in cam["points"].items():
            if isinstance(k, str):
                c = C[k]
                obj.append(s.foot(c, s.height(c, cam["at"])))
            elif len(k) == 2:
                obj.append(s.top.up(float(k[0]), float(k[1]), 0.0))
            else:
                obj.append([float(v) for v in k])
            img.append(px)
            names.append(k if isinstance(k, str) else " ".join(f"{n}{float(v):g}" for n, v in zip("xyz", k)))
        q = s.src[cam["src"]]
        w, h = q["px"]
        W, D = float(s.W), float(s.D)
        O = np.array(obj, float)
        U = np.array(img, float)
        keep = np.array([n not in cam["test"] for n in names])
        B = np.c_[O[:, 0] - W / 2, D / 2 - O[:, 1], O[:, 2]]
        best = None
        if keep.sum() < 6:
            raise SystemExit(f"camera {cam['name']}: give at least 6 solve points")
        for f in np.geomspace(0.5 * w, 40 * w, 240):
            K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]])
            for flag in (cv2.SOLVEPNP_SQPNP, cv2.SOLVEPNP_ITERATIVE):
                try:
                    ok, rv, tv = cv2.solvePnP(B[keep], U[keep], K, None, flags=flag)
                except cv2.error:
                    continue
                if not ok:
                    continue
                rv, tv = cv2.solvePnPRefineLM(B[keep], U[keep], K, None, rv, tv)
                pr = cv2.projectPoints(B, rv, tv, K, None)[0].reshape(-1, 2)
                e = np.hypot(*(pr - U).T)
                m = float(e[keep].mean())
                if (best is None or m < best[0]) and tv[2] > 0:
                    best = (m, f, rv, tv, e, pr)
        m, f, rv, tv, e, pr = best
        R = cv2.Rodrigues(rv)[0]
        pos = (-R.T @ tv).ravel()
        mmpx = float(np.linalg.norm(pos - B.mean(0)) / f)
        rep = dict(
            name=cam["name"],
            source=cam["src"],
            url=q["url"],
            sha256=q.get("sha256"),
            frame=[w, h],
            focal_px=round(float(f), 1),
            camera_position_mm=[round(float(v), 1) for v in pos],
            rotation=[[round(float(v), 6) for v in r] for r in R],
            mm_per_px=round(mmpx, 3),
            solve_px=round(m, 2),
            solve_mm=round(m * mmpx, 2),
            points={n: [round(float(a), 1), round(float(b), 1)] for n, (a, b) in zip(names, U)},
            error_px={n: round(float(v), 2) for n, v in zip(names, e)},
        )
        if cam["test"]:
            rep["test"] = sorted(map(str, cam["test"]))
            rep["test_px"] = round(float(e[~keep].mean()), 2)
            rep["test_mm"] = round(rep["test_px"] * mmpx, 2)
        if cam["note"]:
            rep["note"] = cam["note"]
        if cam["overlay"] and q.get("private_file"):
            s.draw(cam, rep, faces, R, tv, f)
        return rep

    def draw(s, cam, rep, faces, R, tv, f):
        import numpy as np, cv2

        im = cv2.imread(f"{s.raw}/{s.src[cam['src']]['private_file']}")
        hh, ww = im.shape[:2]
        z = max(1, min(4, round(1800 / ww)))
        im = cv2.resize(im, (ww * z, hh * z), interpolation=cv2.INTER_CUBIC)
        W, D, H = float(s.W), float(s.D), float(s.H)

        def px(P):
            B = np.array([[p[0] - W / 2, D / 2 - p[1], p[2]] for p in P], float)
            q = (R @ B.T + tv).T
            return [(int(round((f * a / c + ww / 2) * z)), int(round((f * b / c + hh / 2) * z))) for a, b, c in q]

        def line(P, col, t=1, close=True):
            cv2.polylines(im, [np.array(px(P), np.int32)], close, col, t, cv2.LINE_AA)

        side = [(y, z) for y, z in s.top.line]
        line([(0, y, z) for y, z in side] + [(W, y, z) for y, z in side[::-1]], (0, 220, 255), 2)
        for c in faces["top"]:
            top = H + s.height(c, "cap")
            up = lambda dx, dy, zz: s.foot(c, zz - H, dx, dy)
            cy = (0, 255, 255) if c["type"] in ("knob", "encoder", "jog_wheel") else (255, 255, 0)
            if c.get("dia"):
                ring = lambda r, zz: [up(r * math.cos(t), r * math.sin(t), zz) for t in np.linspace(0, 2 * math.pi, 49)]
                line(ring(c["dia"] / 2, H), cy)
                line(ring((c.get("top_dia") or c["dia"]) / 2, top), (255, 0, 255))
            else:
                cp = c.get("cap") if isinstance(c.get("cap"), dict) else {}
                w, d = cp.get("w", c.get("w", 4)), cp.get("d", c.get("d", 4))
                a = math.radians(c.get("rot_deg") or 0)
                box = lambda zz: [
                    up(u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a), zz)
                    for u, v in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))
                ]
                line(box(H), cy)
                line(box(top), (255, 0, 255))
        for n, u in rep["points"].items():
            cv2.circle(im, (int(u[0] * z), int(u[1] * z)), 4, (0, 0, 255), -1)
        os.makedirs(f"{s.raw}/overlays", exist_ok=True)
        cv2.imwrite(f"{s.raw}/overlays/{re.sub('[^A-Za-z0-9]+', '-', cam['name'])}.jpg", im, [1, 88])

    # ---- text files ----------------------------------------------------------------------------------------------------
    def slope_words(s):
        words = "".join(
            f". {q['what'][:1].upper() + q['what'][1:]} (`faces.{n}` in `assembly.json`) leans {q['tilt_deg']:g} degrees toward the player; pieces and prints with `on: {n}` lie on it at `uv`"
            for n, q in s.leans.items()
        )
        if s.top.level:
            return words
        runs = "; ".join(
            f"from y {a[0]:g} to {b[0]:g} it goes from {a[1]:g} to {b[1]:g} mm above the desk ({math.degrees(math.atan2(a[1] - b[1], b[0] - a[0])):.1f} degrees)"
            for a, b in s.top.runs
        )
        return f" at the rear. The top slopes toward the player: {runs}. Every piece on it leans with it (`tilt_deg` in `assembly.json`), and its height counts square to the slope{words}"

    def report(s, out, P, A, img, fit):
        T = collections.Counter()
        Hc = collections.Counter()
        for p in s.parts.values():
            for n in nums([p["size"], p["dims"]]):
                T[n.c] += 1
            h = p["size"].get("h", p["size"].get("protrude"))
            h = p["size"]["cap"].get("h") if h is None and isinstance(p["size"].get("cap"), dict) else h
            if isinstance(h, Num):
                Hc[h.c] += 1
        nice = lambda n: f"{n['v']:g} {n['c']}" + (f" ±{n['tol']:g}" if n.get("tol") else "")
        name = s.identity.get("model", s.id)
        L = [
            f"# {name}: measurement report",
            "",
            f"{len(P)} distinct pieces, {len(A)} placements, {len(img)} online images, {len(s.src)} sources. Made {datetime.date.today().isoformat()} by `tools/packet.py`; do not edit this file by hand.",
            "",
        ]
        L += (
            ["## How good the numbers are", "", "| tag | piece numbers |", "| --- | --- |"]
            + [f"| {k} | {v} |" for k, v in sorted(T.items(), key=lambda kv: RANK[kv[0]])]
            + [
                "",
                "Heights by tag: " + (", ".join(f"{k} {v}" for k, v in Hc.items()) or "none") + ".",
                "",
                "## Checks against published sizes",
                "",
                "| what | measured | published | off |",
                "| --- | --- | --- | --- |",
            ]
            + [
                f"| {c['what']} | {c['measured']:g} | {c['published']:g} | {c['off_pct']:+.2f} %{'' if c['ok'] else ' (too far)'} |"
                for c in s.checks
            ]
        )
        if s.flat:
            L += [
                "",
                f"Laid over the straight-on picture ([{s.flat['src']}]({s.src[s.flat['src']]['url']})): {s.flat['within_half_mm']} of {s.flat['compared']} pieces lie within 0.5 mm of the drawn place by the automatic edge search. {s.flat['note']}".rstrip(),
            ]
        if fit:
            L += ["", "## Photo cameras", "", "| picture | solve error | on points left out |", "| --- | --- | --- |"] + [
                f"| [{c['name']}]({c['url']}) | {c['solve_px']} px ({c['solve_mm']} mm) | {str(c.get('test_px', '')) + ' px (' + str(c['test_mm']) + ' mm)' if 'test_px' in c else 'none left out'} |"
                for c in fit
            ]
        L += (
            ["", "## Not found", ""]
            + [f"- {g}" for g in s.gaps]
            + [f"- {p['name']}: {'; '.join(p['unknown'])}" for p in P if p.get("unknown")]
        )
        open(f"{out}/REPORT.md", "w").write("\n".join(L) + "\n")
        b = s.brief
        M = (
            [
                f"# {name}: build brief",
                "",
                b.get("summary", ""),
                "",
                f"Body {plain(s.W):g} x {plain(s.D):g} mm, top face {plain(s.H):g} mm above the desk{s.slope_words()}. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.",
                "",
                "## Start from",
                "",
                b.get("start_from", ""),
                "",
                "## New shapes",
                "",
            ]
            + [f"- {x}" for x in b.get("new_shapes", [])]
            + [
                "",
                "## Pieces",
                "",
                "| piece | count | size (mm) | height | colour and finish | look at |",
                "| --- | --- | --- | --- | --- | --- |",
            ]
        )
        for p in P:
            z = p.get("size", {})
            wd = (
                nice(z["dia"]) + " dia"
                if "dia" in z and isinstance(z["dia"], dict)
                else " x ".join(nice(z[k]) for k in ("w", "d", "hgt") if isinstance(z.get(k), dict))
            )
            cap = z.get("cap") if isinstance(z.get("cap"), dict) else {}
            wd = wd or ("cap " + " x ".join(nice(cap[k]) for k in ("w", "d") if isinstance(cap.get(k), dict)) if cap else "")
            h = z.get("h") or z.get("protrude") or cap.get("h")
            r = p.get("references", [])
            M.append(
                f"| {p['name']} (`{p['id']}`) | {p['count']} | {wd} | {nice(h) if isinstance(h, dict) else ''} | {'; '.join(str(plain(x)) for x in (p.get('colour'), p.get('finish')) if x)} | {', '.join('[%s](%s)' % (x['source'] if 'source' in x else 'link', x['url'] + (f'#page={x[chr(112)+chr(100)+chr(102)+chr(95)+chr(112)+chr(97)+chr(103)+chr(101)]}' if x.get('pdf_page') else '')) for x in r[:3])} |"
            )
        M += (
            ["", "## How each piece is built", ""]
            + [f"- **{p['name']}**: {' '.join(p.get('build', []))}" for p in P if p.get("build")]
            + ["", "## What each control does", ""]
            + ([f"- {x}" for x in s.play] or ["- not listed"])
            + ["", "## Leave blank", "", "- Maker and partner logos (`brand_mark` zones).", ""]
        )
        open(f"{out}/MODEL-BRIEF.md", "w").write("\n".join(M))


def load(p, d):
    try:
        return json.load(open(p))
    except FileNotFoundError:
        return d


def compact(v, ind=0, wide=170):
    """json that a person can read: small objects stay on one line"""
    one = json.dumps(v, ensure_ascii=False)
    if len(one) + ind <= wide or not isinstance(v, (dict, list)) or not v:
        return one
    pad = " " * (ind + 1)
    if isinstance(v, dict):
        return (
            "{\n"
            + ",\n".join(f"{pad}{json.dumps(str(k), ensure_ascii=False)}: {compact(x, ind + 1, wide)}" for k, x in v.items())
            + "\n"
            + " " * ind
            + "}"
        )
    if all(num(x) or (isinstance(x, list) and len(x) <= 3 and all(num(y) for y in x)) for x in v):
        rows = []
        cur = ""
        for x in v:
            t = json.dumps(x)
            if cur and len(cur) + len(t) + ind > wide:
                rows.append(cur)
                cur = ""
            cur += (", " if cur else "") + t
        return "[\n" + ",\n".join(pad + r for r in rows + [cur]) + "\n" + " " * ind + "]"
    return "[\n" + ",\n".join(pad + compact(x, ind + 1, wide) for x in v) + "\n" + " " * ind + "]"


__all__ = ["Packet", "Num", "pub", "tp", "drw", "photo", "est", "plain", "simplify", "math", "json"]
