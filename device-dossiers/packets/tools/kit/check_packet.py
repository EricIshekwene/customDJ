"""Check a finished device packet.   python3 -I check_packet.py <device folder> [<device folder> ...]
ERROR = must be fixed. WARN = fix it or say why in the gaps. Exit code 1 when any folder has an error."""

import json, os, re, sys, collections

NEED = [
    "dossier.json",
    "parts.json",
    "assembly.json",
    "sources.json",
    "images.json",
    "references.json",
    "components.json",
    "layout-top.csv",
    "REPORT.md",
    "MODEL-BRIEF.md",
]
TAGS = {"pub", "3p", "drw", "photo", "est", "mem"}
VIEWS = ["top", "front", "rear", "left", "right", "bottom", "angle", "detail", "inside"]
KNOWN = set(
    "button performance_pad knob encoder rotary_switch switch joystick jog_wheel pitch_fader channel_fader crossfader paddle_lever display led_meter touch_strip socket terminal platter tonearm lamp led label grille wheel vent hinge "
    "turntable_platter spindle ep_adaptor headshell_stand power_switch_knob strobe_light target_light counterweight stylus_pressure_ring headshell locking_nut arm_height_ring tonearm_lock tonearm_dial cue_lever arm_lift arm_rest arm_clamp".split()
)
HERE = os.path.dirname(os.path.abspath(__file__))
SPARES = json.load(open(f"{HERE}/spares.json"))["devices"] if os.path.exists(f"{HERE}/spares.json") else {}
ARM = "turntable_platter spindle ep_adaptor headshell_stand strobe_light tonearm counterweight stylus_pressure_ring headshell locking_nut arm_height_ring tonearm_lock tonearm_dial cue_lever arm_lift arm_rest arm_clamp".split()


def values(o, path=""):
    if isinstance(o, dict):
        if "v" in o and "c" in o:
            yield path, o
            return
        for k, v in o.items():
            yield from values(v, f"{path}.{k}" if path else str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from values(v, f"{path}[{i}]")


def half(c):
    s = c.get("slot")
    if c.get("w") and c.get("d"):
        return c["w"] / 2, c["d"] / 2
    if c.get("dia"):
        return c["dia"] / 2, c["dia"] / 2
    if isinstance(c.get("cap"), dict) and c["cap"].get("w"):
        return c["cap"]["w"] / 2, c["cap"].get("d", c["cap"]["w"]) / 2
    return 0, 0


def overlaps(cs, face):
    """two pieces on one wall can not share the same place; a piece round another (same centre) is fine"""

    def half(c):
        q = c.get("cap") or {}
        r = c.get("dia") or c.get("skirt_dia")
        w, h = c.get("w") or q.get("w"), c.get("hgt") or c.get("d") or q.get("d")
        return (r / 2, r / 2, True) if r else (w / 2, h / 2, False) if w and h else None

    out = []
    u = "x" if face in ("front", "rear") else "y"
    L = [(c, half(c)) for c in cs if c.get(u) is not None and c.get("z") is not None and c["type"] != "label"]
    L = [q for q in L if q[1]]
    for i, (a, p) in enumerate(L):
        for b, q in L[i + 1 :]:
            dx, dy = abs(a[u] - b[u]), abs(a["z"] - b["z"])
            gap = (dx * dx + dy * dy) ** 0.5 - p[0] - q[0] if p[2] and q[2] else max(dx - p[0] - q[0], dy - p[1] - q[1])
            if gap < 0.05 and max(dx, dy) > 0.6:
                out.append(
                    f'{a["id"]} and {b["id"]} touch or overlap on the {face} (the size of a socket is the socket itself, not the recess or ring round it)'
                )
    return out


def val(o):
    while isinstance(o, dict):
        o = o.get("v")
    return o if isinstance(o, (int, float)) else None


def outline_faults(p):
    """a side outline must really describe the piece: enough points, as wide and as high as the size says"""
    f = p.get("profile") or {}
    z = dict(p.get("size") or {})
    z.update(z["cap"] if isinstance(z.get("cap"), dict) else {})
    out = []
    sizes = [v for v in (val(z.get(k)) for k in ("dia", "skirt_dia", "top_dia", "recess_dia", "w", "d")) if v] + [
        v for v in (val(x) for k, x in (p.get("dims") or {}).items() if "dia" in k) if v
    ]
    h = val(z.get("h")) or val(z.get("protrude")) or val(z.get("hgt"))
    for k, L in f.items():
        if k in ("path", "xy", "holes", "solids", "dots"):
            continue
        if k == "inset":  # [how far the sides move in, height]
            if h and abs(max(q[1] for q in L) - h) > max(0.6, 0.06 * h):
                out.append(f'the outline "inset" ends at {max(q[1] for q in L):.1f} mm, the piece is {h:.1f} high')
            continue
        if not (isinstance(L, list) and L and all(isinstance(q, (list, tuple)) and len(q) >= 2 for q in L)):
            continue
        U = {(round(float(q[0]), 2), round(float(q[1]), 2)) for q in L}
        x = [q[0] for q in U]
        y = [q[1] for q in U]
        wide, high = (2 * max(map(abs, x)) if k == "rz" else max(x) - min(x)), max(y) - min(y)
        if len(U) < 3:
            out.append(f'the outline "{k}" has only {len(U)} different points')
            continue
        if sizes and not any(abs(wide - v) <= max(1.2, 0.15 * v) for v in sizes):
            out.append(f'the outline "{k}" is {wide:.1f} mm wide, the piece {max(sizes):.1f}')
        if h and high < 0.6 * h:
            out.append(f'the outline "{k}" covers only {high:.1f} of {h:.1f} mm height')
        elif h and p.get("kind") != "chassis" and abs(max(y) - h) > max(0.6, 0.06 * h):
            out.append(
                f'the outline "{k}" ends at {max(y):.1f} mm, the piece is {h:.1f} high: count heights from the level it stands on'
            )
    return out


def unplaced_labels(D):
    """words that are printed next to a control, but whose own place on the panel is not given"""
    tokens = lambda t: set(re.findall(r"[^\W_]+", str(t or "").lower()))
    for face in ("top", "front", "rear", "left", "right"):
        panel = D.get(face + "_panel") or {}
        words = set().union(*[tokens(f.get("text")) for f in panel.get("panels_and_prints") or panel.get("prints") or []])
        lost = {
            str(c[k])
            for c in panel.get("controls", [])
            for k in ("label", "sublabel", "group_label")
            if c.get(k) and not tokens(c[k]) <= words
        }
        if lost:
            yield f"{len(lost)} printed labels on the {face} have no place yet (P.text): " + ", ".join(sorted(lost)[:12]) + (
                " ..." if len(lost) > 12 else ""
            )


def run(d):
    E, W = [], []
    J = {}
    for n in NEED:
        if not os.path.exists(f"{d}/{n}"):
            E.append(f"{n} is missing")
            continue
        if n.endswith(".json"):
            try:
                J[n] = json.load(open(f"{d}/{n}"))
            except Exception as e:
                E.append(f"{n} does not parse: {e}")
    if len([n for n in NEED if n.endswith(".json")]) != len(J):
        return out(d, E, W, "")
    D, P, A, S, I, R = (
        J[n] for n in ("dossier.json", "parts.json", "assembly.json", "sources.json", "images.json", "references.json")
    )
    parts = {p["id"]: p for p in P["parts"]}
    src = S["sources"]
    # what the Blender factory reads
    b = D.get("body", {})
    tp = D.get("top_panel", {})
    for ok, what in (
        (isinstance(tp.get("size_mm"), list) and all(tp["size_mm"]), "top_panel.size_mm"),
        (b.get("measured", {}).get("top_face_above_desk_mm"), "body.measured.top_face_above_desk_mm"),
        (b.get("silhouette_top", {}).get("corner_radius_mm") is not None, "body.silhouette_top.corner_radius_mm"),
        (b.get("feet", {}).get("height_mm") is not None, "body.feet.height_mm"),
        (b.get("engine", {}).get("body_color"), "body.engine.body_color"),
    ):
        if not ok:
            E.append(f"dossier has no {what}")
    w, dep = tp.get("size_mm", [0, 0])
    ids = [c["id"] for f in ("top", "front", "rear", "left", "right") for c in (D.get(f + "_panel") or {}).get("controls", [])]
    for i, n in collections.Counter(ids).items():
        if n > 1:
            E.append(f"control id {i} is used {n} times")
    top = tp.get("controls", [])
    drift = [c for c in top if c["type"] not in KNOWN]
    if drift:
        W.append("types the engine does not know: " + ", ".join(sorted({c["type"] for c in drift})))
    for c in top:
        hx, hy = half(c)
        if not hx and not c.get("slot"):
            E.append(f"{c['id']} has no size")
        if c["x"] - hx < -3 or c["x"] + hx > w + 3 or c["y"] - hy < -3 or c["y"] + hy > dep + 3:
            W.append(f"{c['id']} reaches outside the top face")
        if (
            c.get("h") is None
            and not isinstance(c.get("cap"), dict)
            and c["type"] not in ("display", "led_meter", "lamp", "led", "label", "touch_strip")
        ):
            W.append(f"{c['id']} has no height")
    solid = [
        c
        for c in top
        if c["type"] not in ["display", "led_meter", "touch_strip", "label", "platter", "tonearm", "lamp", "led"] + ARM
        and not c.get("inside")
    ]
    for i, a in enumerate(solid):
        ax, ay = half(a)
        for c in solid[i + 1 :]:
            cx, cy = half(c)
            dx, dy = abs(a["x"] - c["x"]), abs(a["y"] - c["y"])
            hit = (
                (dx * dx + dy * dy) ** 0.5 < ax + cx - 0.6
                if a.get("dia") and c.get("dia")
                else (dx < ax + cx - 0.6 and dy < ay + cy - 0.6)
            )
            if hit and (a.get("dia") or 0) > 60 and not c.get("dia"):
                hit = max(0, dx - cx) ** 2 + max(0, dy - cy) ** 2 < (ax - 0.6) ** 2
            if hit and (c.get("dia") or 0) > 60 and not a.get("dia"):
                hit = max(0, dx - ax) ** 2 + max(0, dy - ay) ** 2 < (cx - 0.6) ** 2
            if hit:
                W.append(f"{a['id']} and {c['id']} overlap")
    for f in ("front", "rear", "left", "right"):
        W += overlaps((D.get(f + "_panel") or {}).get("controls", []), f)
    W += unplaced_labels(D)
    # pieces
    placed = collections.Counter(i["part"] for i in A["instances"])
    tally = collections.Counter()
    for i in A["instances"]:
        if i["part"] not in parts:
            E.append(f"{i['id']} uses unknown piece {i['part']}")
        if any(i.get(k) is None for k in "xyz"):
            E.append(f"{i['id']} has no full position")
    there = {q["id"] for q in A["instances"]}
    made = {
        c["id"]: c["made_of"]
        for f in ("top", "front", "rear", "left", "right")
        for c in (D.get(f + "_panel") or {}).get("controls", [])
        if c.get("made_of")
    }
    for i in ids:
        if i not in there and not made.get(i):
            E.append(f"{i} is not in assembly.json")
    for i, L in made.items():
        for q in L:
            if q not in there:
                E.append(f"{i} is made of {q}, which is not in assembly.json")
    for i in A["instances"]:
        if parts.get(i["part"], {}).get("kind") == "screw" and not i.get("face") and not i.get("axis"):
            W.append(f"{i['id']} does not say which side it points to (face= in P.place)")
    kinds = {p["kind"] for p in parts.values()}
    if "chassis" not in kinds:
        E.append("no chassis piece")
    if "foot" not in kinds:
        W.append("no foot piece")
    for p in parts.values():
        n = p["id"]
        dims = list(values({"size": p.get("size", {}), "dims": p.get("dims", {})}))
        if not placed[n]:
            E.append(f"piece {n} is never placed")
        if not dims:
            E.append(f"piece {n} has no sized numbers")
        plan = [v for k, v in dims if re.search(r"(^|\.)(w|d|dia|hgt|cap\.w|cap\.d)$", k)]
        if plan and all(v["c"] in ("est", "mem") for v in plan):
            W.append(f"piece {n}: width and depth are only estimates")
        for k, v in dims:
            tally[v["c"]] += 1
            if v["c"] not in TAGS:
                E.append(f"piece {n} {k}: unknown tag {v['c']}")
            if v["c"] in ("est", "mem") and not v.get("how"):
                E.append(f"piece {n} {k}: an estimate needs its reason")
            if v["c"] not in ("est", "mem"):
                for q in str(v.get("src") or "").split("+"):
                    if q not in src and not q.startswith("std:"):
                        E.append(f'piece {n} {k}: source {q or "(none)"} is not in sources.json')
        r = [x for x in p.get("references", []) if str(x.get("url", "")).startswith("http")]
        if not r:
            E.append(f"piece {n} has no online reference")
        elif len({(x["url"], x.get("pdf_page")) for x in r}) < 2:
            W.append(f"piece {n} has only one online reference")
        for k in ("material", "colour"):
            if not p.get(k):
                W.append(f"piece {n} has no {k}")
        for e in outline_faults(p):
            E.append(f"piece {n}: {e}")
        if not p.get("build") and not p.get("same_as"):
            W.append(f"piece {n} has no build steps")
    shops = [q["url"] for q in SPARES.get(P.get("id"), []) if "note" not in q]
    if (
        shops
        and not any(x.get("source") == "spare part" for p in parts.values() for x in p.get("references", []))
        and "spare" not in str(D.get("gaps")).lower()
    ):
        W.append(f"a parts shop shows single pieces of this unit: {shops[0]} (SPARES.md, P.spare)")
    # images, cameras, checks
    seen = collections.Counter(i.get("view") for i in I["images"])
    real = sum(i.get("real") == "yes" for i in I["images"])
    gaps = " ".join(map(str, D.get("gaps", []))).lower()
    for v in VIEWS:
        if not seen[v] and v not in gaps:
            W.append(f"no {v} picture, and the gaps do not say it was looked for")
    unl = sum(1 for i in I["images"] if not i.get("view") or not i.get("shows"))
    if unl:
        W.append(f'{unl} of {len(I["images"])} images have no view or no "shows" text')
    if len(I["images"]) < 10:
        W.append(f'only {len(I["images"])} images found')
    good = [c for c in R if c["solve_px"] <= (10 if "photo" in c["name"].lower() else 5) * max(1, c["frame"][0] / 1200)]
    if len(good) < 3:
        W.append(f"{len(good)} photo cameras within the limit (3 wanted)")
    if len(D.get("checks", [])) < 3:
        W.append("fewer than 3 checks against published sizes")
    for c in D.get("checks", []):
        if not c["ok"]:
            W.append(f"check '{c['what']}' is off by {c['off_pct']} %")
    # nothing private in the folder
    for r, _, fs in os.walk(d):
        for f in fs:
            if re.search(r"\.(jpe?g|png|webp|gif|pdf|zip|tiff?|heic)$", f, re.I):
                E.append(f"{os.path.relpath(os.path.join(r, f), d)}: pictures and manuals stay out of the packet")
            elif re.search(r"\.(json|md|py|csv)$", f):
                t = open(os.path.join(r, f), errors="ignore").read()
                if re.search(r"[\w.]+@[\w-]+\.(com|net|org|co)\b", t):
                    E.append(f"{f}: contains an e-mail address")
                if re.search(r"(token|secret|signature|X-Amz-[A-Za-z]+)=[A-Za-z0-9%/_-]{12,}", t):
                    E.append(f"{f}: contains a signed or secret link")
    for p in parts.values():
        for q in (p.get("profile") or {}).get("solids") or []:
            if not set(q) & {"box", "cyl", "rz", "xy", "pts", "path", "ball", "inset"}:
                E.append(f"piece {p['id']}: a solid without a shape: {str(q)[:80]}")
    h = [c["conf"].get("h") for c in top if c.get("conf", {}).get("h")]
    info = (
        f"{len(parts)} pieces, {len(A['instances'])} placements, {len(top)} top controls, {len(I['images'])} images ({real} real photos), {len(R)} cameras | numbers: "
        + ", ".join(f"{k} {v}" for k, v in tally.most_common())
        + (f" | heights measured: {sum(x not in ('est', 'mem') for x in h)}/{len(h)}" if h else "")
    )
    return out(d, E, W, info)


def out(d, E, W, info):
    print(f'== {os.path.basename(os.path.abspath(d))}: {"NOT READY" if E else "OK"}  {info}')
    for t, L in (("ERROR", E), ("WARN", W)):
        for x in L[:60]:
            print(f"  {t} {x}")
        if len(L) > 60:
            print(f"  {t} ... and {len(L) - 60} more")
    return not E


if __name__ == "__main__":
    sys.exit(0 if all([run(d) for d in sys.argv[1:]]) else 1)
