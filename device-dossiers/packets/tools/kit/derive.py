"""Start a packet from the finished packet of a sister unit.

    from derive import Derived
    P = Derived('pioneer-dj-ddj-sz2', ID, raw=..., kit=KIT, sister='DDJ-SZ2')
Everything of the sister is there with its own sizes, tags and sources (titles then say whose manual or picture it is); change what differs:
    P.drop('deck_left.key_up', 'deck_right.key_up')    controls or placed pieces        P.drop_prints(lambda f: f.get('text') == 'DDJ-SZ2')
    P.move('mixer.x', x, y)   P.change('deck_left.cue', label='…')   P.swap('deck_left.cue', part='key_cue')   P.parts['x']['size']['h'] = …
then use P.source, P.part, P.put, P.text … as always and P.write(out). Prove on the unit's own pictures that the rest is the same.
"""

import copy, json, os
from kit import Packet, Num, Top, Plane, plain

KEEP = ("dossier", "parts", "assembly", "sources")


def untag(o):
    if isinstance(o, dict):
        if (
            "v" in o
            and "c" in o
            and set(o) <= {"v", "c", "src", "tol", "how", "shape", "ids", "from"}
            and isinstance(o["v"], (int, float))
        ):
            n = Num(o["v"], o["c"], o.get("src"), o.get("tol"), o.get("how"))
            return n
        return {k: untag(v) for k, v in o.items()}
    return [untag(v) for v in o] if isinstance(o, list) else o


PACKETS = os.environ.get("PACKETS") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "../.."
)  # the folder with the finished packets


class Derived(Packet):
    def __init__(s, base, id, raw, kit=None, sister=None, where=PACKETS, planes=True):
        super().__init__(id, raw, kit)
        d, q, a, src = (json.load(open(f"{where}/{base}/{n}.json")) for n in KEEP)
        s.base, s.sister = base, sister
        for k, v in src["sources"].items():
            s.src[k] = dict(v, title=f"Sister unit {sister}: {v.get('title', '')}") if sister else dict(v)
        t = d["top_panel"]
        W, D = t["size_mm"]
        m = d["body"]["measured"]
        s.W, s.D, s.H = (
            untag(m[k]) if k in m else v
            for k, v in (("top_face_width_mm", W), ("top_face_depth_mm", D), ("top_face_above_desk_mm", 0))
        )
        s.bodyd = copy.deepcopy(d["body"])
        line = s.bodyd.get("top_profile")
        if line:
            s.slope([tuple(p[:2]) for p in line["points"]], line.get("src"), line.get("note"), line.get("tol", 0.3))
        s.top = s.top or Top(s.H, s.D)
        if not planes:
            s.bodyd.pop("planes", None)
        for n, v in (
            (s.bodyd.pop("planes", None) or {}).items() if planes else ()
        ):  # planes=False: leave them out, for a unit that has none
            raise SystemExit(f"derive.py: face {n} that leans by itself is not supported yet")
        s.identity, s.materials, s.specs, s.io = (
            untag(copy.deepcopy(d.get(k) or e)) for k, e in (("identity", {}), ("materials", []), ("specs", {}), ("io", []))
        )
        for p in q["parts"]:
            r = {k: untag(copy.deepcopy(v)) for k, v in p.items() if k not in ("count", "used_for")}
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
            s.parts[p["id"]] = r
        ready = {}
        for f in s.prints:
            z = t if f == "top" else d.get(f"{f}_panel") or {}
            s.prints[f] = copy.deepcopy(z.get("panels_and_prints" if f == "top" else "prints") or [])
            for c in z.get("controls", []):
                if "made_of" in c and "part" not in c:
                    s.groups.append(dict(face=f, control=copy.deepcopy(c)))
                else:
                    ready[c["id"]] = (f, copy.deepcopy(c))
        for i in a["instances"]:
            if i["id"] in ready:
                f, c = ready[i["id"]]
                kw = {}
                if f in ("front", "rear"):
                    kw["face_y"] = i["y"]
                elif f != "top":
                    kw["face_x"] = i["x"]
                s.items.append(
                    dict(
                        part=i["part"],
                        id=i["id"],
                        a=c.get("x", c.get("y")),
                        b=c.get("y") if f == "top" else c.get("z"),
                        section=c["section"],
                        name=c["name"],
                        face=f,
                        kw=kw,
                        ready=c,
                    )
                )
            else:
                n = lambda v: Num(v, i["c"], i.get("src"), i.get("tol"), i.get("note")) if i.get("c") else v
                s.items.append(
                    dict(
                        part=i["part"],
                        id=i["id"],
                        x=n(i["x"]),
                        y=n(i["y"]),
                        z=n(i["z"]),
                        rot=i.get("rot_deg"),
                        parent=i.get("parent"),
                        note=i.get("note"),
                        face=None,
                        points=i.get("face"),
                        axis=i.get("axis"),
                        shown=i.get("shown"),
                        mirror=i.get("mirror"),
                        on_top=False,
                        plane=dict(lean=i.get("tilt_deg")),
                    )
                )
        s.extra = {
            k: copy.deepcopy(v)
            for k, v in d.items()
            if k
            not in (
                "schema_version",
                "id",
                "generated",
                "identity",
                "coordinate_system",
                "confidence_tags",
                "body",
                "materials",
                "specs",
                "io",
                "top_panel",
                "front_panel",
                "rear_panel",
                "left_panel",
                "right_panel",
                "checks",
                "models_3d",
                "reference_files",
                "gaps",
            )
        }
        more = {k: copy.deepcopy(v) for k, v in t.items() if k not in ("size_mm", "controls", "panels_and_prints")}
        if more:
            s.extra["top_panel"] = more
        s.old_gaps = list(d.get("gaps") or [])

    def control(s, it):
        if "ready" not in it:
            return super().control(it)
        c, p = copy.deepcopy(it["ready"]), s.parts[it["part"]]
        size = {k: v for k, v in plain(p["size"]).items() if k in c and it.get("resize")}
        return dict(c, **size)

    def item(s, id):
        return next(i for i in s.items if i["id"] == id)

    def drop(s, *ids):
        for id in ids:
            n = len(s.items) + len(s.groups)
            s.items = [i for i in s.items if i["id"] != id]
            s.groups = [g for g in s.groups if g["control"]["id"] != id]
            if len(s.items) + len(s.groups) == n:
                raise SystemExit(f"drop: there is no {id}")
        used = {i["part"] for i in s.items}
        gone = [k for k in s.parts if k not in used]
        for k in gone:
            del s.parts[k]
        return gone

    def drop_prints(s, test, face=None):
        n = 0
        for f in [face] if face else s.prints:
            keep = [p for p in s.prints[f] if not test(p)]
            n += len(s.prints[f]) - len(keep)
            s.prints[f] = keep
        return n

    def change(s, id, **kw):
        g = next((g["control"] for g in s.groups if g["control"]["id"] == id), None)
        c = g if g is not None else s.item(id)["ready"]
        for k, v in kw.items():
            if v is None:
                c.pop(k, None)
            else:
                c[k] = plain(v)

    def move(s, id, x, y):
        i = s.item(id)
        if "ready" in i:
            i["a"], i["b"] = x, y
            f = i["face"]
            a, b = {"top": ("x", "y"), "front": ("x", "z"), "rear": ("x", "z")}.get(f, ("y", "z"))
            i["ready"].update({a: plain(x), b: plain(y)})
            if f == "rear":
                i["ready"]["x_rear_view"] = round(float(s.W) - float(x), 2)
            if isinstance(x, Num):
                i["ready"]["conf"]["pos"] = x.c
                i["ready"]["conf"].setdefault("tol_mm", {})["pos"] = x.tol
                i["ready"]["src"] = x.src
        else:
            i["x"], i["y"] = x, y

    def resize(s, part, **size):
        """a piece gets new sizes: its controls follow"""
        s.parts[part]["size"].update(size)
        for i in s.items:
            if i["part"] == part and "ready" in i:
                i["resize"] = True

    def relook(s, part, colour=None, finish=None, material=None, light=None, look=None, cap=None, see=(), **more):
        """a piece that only looks different: the piece and all its controls follow. light: one colour; cap: colour of a slider cap; see: (source, what it shows) pairs"""
        p = s.parts[part]
        for k, v in dict(colour=colour, finish=finish, material=material, **more).items():
            if v is not None:
                p[k] = v
        new = dict(look or {})
        if light:
            new["light"] = light
            p["light"] = dict(p.get("light") or {}, colour=light)
        p["look"].update(new)
        if cap:
            p["size"]["cap"].update(cap)
        for i in s.items:
            if i["part"] == part and "ready" in i:
                i["ready"].update(new)
                if cap:
                    i["ready"]["cap"].update(cap)
                if "photo_color" in i["ready"] and colour:
                    i["ready"]["photo_color"] = colour
        s.see(part, *see)

    def see(s, part, *refs):
        s.parts[part]["references"] += [s.ref(r) for r in refs]

    def split(s, part, new, name, ids):
        """some controls of a piece get a piece of their own: a copy under a new id, to be changed with relook or resize"""
        s.parts[new] = dict(copy.deepcopy(s.parts[part]), id=new, name=name)
        for i in s.items:
            if i["id"] in ids:
                i["part"] = new
                if "ready" in i:
                    i["ready"]["part"] = new

    def zone(s, boxes, face="top", dx=(0,), keep=None):
        """takes away every print that lies wholly inside one of the boxes [x0, y0, x1, y1] (and inside the same boxes dx mm further right)"""
        B = [[b[0] + d, b[1], b[2] + d, b[3]] for b in boxes for d in dx]
        r = lambda f: f.get("rect") or [1e9] * 4
        return s.drop_prints(
            lambda f: any(r(f)[0] >= b[0] and r(f)[1] >= b[1] and r(f)[2] <= b[2] and r(f)[3] <= b[3] for b in B)
            and not (keep and keep(f)),
            face,
        )

    def shift(s, box, dx, dy, face="top"):
        """moves every print inside the box"""

        def go(o, k=None):
            if k in ("rect", "title_gap", "line_rects") and isinstance(o[0], list):
                return [go(v, k) for v in o]
            if k in ("rect", "title_gap", "line_rects"):
                return [round(o[0] + dx, 2), round(o[1] + dy, 2), round(o[2] + dx, 2), round(o[3] + dy, 2)]
            return (
                [round(v + (dy if n % 2 else dx), 2) for n, v in enumerate(o)]
                if o and not isinstance(o[0], list)
                else [go(v) for v in o]
            )

        for f in s.prints[face]:
            q = f.get("rect")
            if q and q[0] >= box[0] and q[1] >= box[1] and q[2] <= box[2] and q[3] <= box[3]:
                for k in ("rect", "title_gap", "line_rects", "points", "outlines", "centre"):
                    if f.get(k):
                        f[k] = go(f[k], k)
