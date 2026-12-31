"""Measure from a straight-on picture, for devices that have no to-scale drawing.

  pic.py sheet <out.jpg> <picture> [<picture> ...] [--px 400]
        a contact sheet with names and sizes, to look at many pictures at once.
  pic.py straight <picture> <out.png> --corners x,y,x,y,x,y,x,y --size 482.6x267.3 [--ppmm 8] [--pad 6]
        lay one face flat. Corners in picture px: rear-left, rear-right, front-right, front-left as seen from above;
        for a front or rear face: top-left, top-right, bottom-right, bottom-left. Size: the face in mm.
        Clean straight-on render: camera.py box prints the box; its four corners are the corners. --pad: mm kept round it (more
        on a rear picture of a unit with tall parts, such as a tonearm).
  pic.py wall <packet folder> <picture> <cam.json> <out.png> --face front|rear|left|right|top|bottom [--level mm] [--draft deg] [--ppmm 8] [--pad 6]
        the same from an angled picture whose camera is solved: lays any side of the unit flat, so its printing, sockets, slots
        and screws can be read. --level: a plane that lies so many mm outside the wall (minus = inside). Then use grid, snap and
        show on it as usual; height and mirroring are set by themselves. --draft: a wall that leans inward by so many degrees on
        its way up; level then counts at its lower edge, and the heights you read are still true heights above the desk.
        A sloping top is laid out in plan, bend by bend.
  pic.py grid <flat.png> <out.jpg> [--at x,y --span mm] [--step 5] [--up H] [--mirror]
        a close-up with a mm ruler. Read a rough x, y, width and depth of every piece off it (1 mm is good enough).
  pic.py snap <flat.png> <guesses.json> <out.json> [--overlay out.jpg] [--search 1.6] [--up H] [--mirror]
        moves every guess onto the real edges, to a fraction of a pixel. guesses.json is a list:
          {"id":"play","kind":"circle","x":30.1,"y":210,"dia":18}
          {"id":"pad1","kind":"rect","x":52,"y":190,"w":21,"h":18,"group":"pad"}       same group = same size
        out.json is read by P.drawing(...) in packet.py: T['pad1'].x, T['pad1'].w and so on, tagged photo.
  pic.py show <flat.png> <packet folder> <out.jpg> [--face top|front|rear|left|right] [--at x,y --span mm] [--up H] [--mirror]
        draws the finished packet on the picture: pieces green, printing pink, slots yellow. Look at it part by part (span 120):
        everything that is on the picture and has no line round it is missing from the packet.

--up H: the picture is a front or rear face; y is counted up from its lower edge, and H is the height of that edge above the
desk. --mirror: rear face, x counted from its right edge, so x is the same as on the top.
A camera close to the unit shows tall pieces shifted outward: take the place of a knob from its base ring or its printed scale,
never from its cap, and check one against the other. Read-only on the picture."""

import sys, json, os, math
import numpy as np, cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from camera import read, opt
from slope import Top


def info(p):
    return json.load(open(p + ".json"))


def sheet(a):
    px, files = int(opt(a, "--px", 400)), [f for i, f in enumerate(a[1:], 1) if f != "--px" and a[i - 1] != "--px"]
    tiles = []
    for f in files:
        im = read(f)
        k = min(px / im.shape[1], px / im.shape[0])
        t = np.full((px + 18, px, 3), 255, np.uint8)
        small = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)[:px, :px]
        t[18 : 18 + small.shape[0], : small.shape[1]] = small
        words = f"{os.path.basename(f)[-int(px / 11) :]} {im.shape[1]}x{im.shape[0]}"
        cv2.putText(t, words, (2, 13), 0, 0.42, (0, 0, 220), 1, cv2.LINE_AA)
        tiles.append(t)
    n = max(1, 1600 // px)
    tiles += [np.full_like(tiles[0], 255)] * (-len(tiles) % n)
    o = np.vstack([np.hstack(tiles[i : i + n]) for i in range(0, len(tiles), n)])
    cv2.imwrite(a[0], o, [1, 88])
    print(f"{a[0]}: {len(files)} pictures, {o.shape[1]} x {o.shape[0]}")


def straight(a):
    im = read(a[0])
    C = np.array(list(map(float, opt(a, "--corners").split(","))), np.float32).reshape(4, 2)
    W, D = map(float, opt(a, "--size").lower().split("x"))
    pad = float(opt(a, "--pad", 6))
    side = float(max(np.linalg.norm(C[1] - C[0]), np.linalg.norm(C[2] - C[3])))
    k = float(opt(a, "--ppmm", 0)) or min(12, max(4, 1.6 * side / W))
    T = np.array([[0, 0], [W, 0], [W, D], [0, D]], np.float32) * k + pad * k
    M = cv2.getPerspectiveTransform(C, T)
    o = cv2.warpPerspective(
        im, M, (round((W + 2 * pad) * k), round((D + 2 * pad) * k)), flags=cv2.INTER_CUBIC, borderValue=(255, 255, 255)
    )
    cv2.imwrite(a[1], o)
    top, bot = np.linalg.norm(C[1] - C[0]), np.linalg.norm(C[2] - C[3])
    lf, rt = np.linalg.norm(C[3] - C[0]), np.linalg.norm(C[2] - C[1])
    json.dump(
        dict(
            picture=os.path.basename(a[0]),
            size_mm=[W, D],
            px_per_mm=k,
            pad_mm=pad,
            source_px_per_mm=round(float(side / W), 3),
            to_flat=M.tolist(),
        ),
        open(a[1] + ".json", "w"),
        indent=1,
    )
    print(
        f"{a[1]}: {o.shape[1]} x {o.shape[0]}, {k:.2f} px/mm; the picture itself has {side / W:.2f} px/mm. Opposite sides differ by {100 * abs(top - bot) / max(top, bot):.1f} % and {100 * abs(lf - rt) / max(lf, rt):.1f} % (0 = straight on)"
    )


def wall(a):
    """A side of the unit laid flat from an angled picture, through the solved camera."""
    dossier, cam, im = json.load(open(os.path.join(a[0], "dossier.json"))), json.load(open(a[2])), read(a[1])
    face, level = opt(a, "--face", "front"), float(opt(a, "--level", 0))
    W, D = dossier["top_panel"]["size_mm"]
    shell = dossier["body"]["measured"]
    plain = lambda q: float((q.get("v") if isinstance(q, dict) else q) or 0)
    foot, H = (plain(shell.get(n)) for n in ("body_bottom_above_desk_mm", "top_face_above_desk_mm"))
    surface, lean = Top.of(dossier), math.tan(math.radians(float(opt(a, "--draft", 0))))
    H = dict(front=surface.z(D), rear=surface.z(0)).get(face, max(z for _, z in surface.line))
    out = lambda v: level - (H - v - foot) * lean  # how far outside the nominal wall, at v mm below its upper edge
    s = im.shape[1] / cam["frame"][0]
    R, C = np.array(cam["rotation"]), np.array(cam["camera_position_mm"])

    def px(x, y, z):
        q = R @ (np.array([x - W / 2, D / 2 - y, z]) - C)
        return [s * (cam["focal_px"] * q[i] / q[2] + cam["centre_px"][i]) for i in (0, 1)]

    seen = dict(front=C[1] < -D / 2, rear=C[1] > D / 2, left=C[0] < -W / 2, right=C[0] > W / 2, top=C[2] > H, bottom=C[2] < 0)[
        face
    ]
    if not seen:
        raise SystemExit(f"this camera does not see the {face}")
    across, tall = (D if face in ("left", "right") else W), (D if face in ("top", "bottom") else H - foot)
    at = dict(
        front=lambda u, v: (u, D + out(v), H - v),
        rear=lambda u, v: (W - u, -out(v), H - v),
        left=lambda u, v: (-out(v), u, H - v),
        right=lambda u, v: (W + out(v), D - u, H - v),
        top=lambda u, v: surface.up(u, v, level),
        bottom=lambda u, v: (W - u, v, foot - level),  # turned over with the rear edge still away from you
    )[face]
    pad = float(opt(a, "--pad", 6))
    corners = [(-pad, -pad), (across + pad, -pad), (across + pad, tall + pad), (-pad, tall + pad)]
    there = np.array([px(*at(u, v)) for u, v in corners], np.float32)
    side = max(np.linalg.norm(there[1] - there[0]), np.linalg.norm(there[2] - there[3])) / (across + 2 * pad)
    rise = max(np.linalg.norm(there[3] - there[0]), np.linalg.norm(there[2] - there[1])) / (tall + 2 * pad)
    k = float(opt(a, "--ppmm", 0)) or min(12, max(4, 1.6 * float(max(side, rise))))
    here = np.array([[(u + pad) * k, (v + pad) * k] for u, v in corners], np.float32)
    M = cv2.getPerspectiveTransform(there, here)
    if im.ndim == 3 and im.shape[2] == 4:
        im = im[..., :3]
    wide, high = round((across + 2 * pad) * k), round((tall + 2 * pad) * k)
    if face == "top" and not surface.level:  # not one plane: follow the bends, place by place
        nu, nv = int(wide / k / 4) + 2, int(high / k / 0.5) + 2
        U, V = np.linspace(-pad, wide / k - pad, nu), np.linspace(-pad, high / k - pad, nv)
        there = np.array([[px(*at(u, v)) for u in U] for v in V], np.float32)
        gx = ((np.arange(wide) + 0.0) / k * (nu - 1) / (wide / k)).astype(np.float32)
        gy = ((np.arange(high) + 0.0) / k * (nv - 1) / (high / k)).astype(np.float32)
        gx, gy = np.meshgrid(gx, gy)
        o = cv2.remap(
            im,
            cv2.remap(there[..., 0], gx, gy, cv2.INTER_LINEAR),
            cv2.remap(there[..., 1], gx, gy, cv2.INTER_LINEAR),
            cv2.INTER_CUBIC,
            borderValue=(255, 255, 255),
        )
    else:
        o = cv2.warpPerspective(im, M, (wide, high), flags=cv2.INTER_CUBIC, borderValue=(255, 255, 255))
    cv2.imwrite(a[3], o)
    facts = dict(picture=os.path.basename(a[1]), face=face, size_mm=[across, tall], px_per_mm=k, pad_mm=pad, to_flat=M.tolist())
    if face not in ("top", "bottom"):
        facts.update(up=foot)
    facts.update(mirror=face in ("rear", "right", "bottom"))
    json.dump(facts, open(a[3] + ".json", "w"), indent=1)
    print(
        f"{a[3]}: the {face} laid flat, {o.shape[1]} x {o.shape[0]}, {k:.1f} px/mm; the picture itself has {side:.2f} px/mm across and {rise:.2f} up"
    )


def frame(a, d):
    k, pad, (W, D) = d["px_per_mm"], d["pad_mm"], d["size_mm"]
    up = float(opt(a, "--up")) if "--up" in a else d.get("up")
    mir = "--mirror" in a or bool(d.get("mirror"))
    X = lambda x: ((W - x if mir else x) + pad) * k
    Y = lambda y: ((D - (y - up) if up is not None else y) + pad) * k
    return k, W, D, up, mir, X, Y


def grid(a):
    im = read(a[0])
    d = info(a[0])
    k, W, D, up, mir, X, Y = frame(a, d)
    lo = up or 0
    if "--at" in a:
        cx, cy = map(float, opt(a, "--at").split(","))
        s = float(opt(a, "--span", 60))
        b = [cx - s / 2, cy - s / 3, cx + s / 2, cy + s / 3]
    else:
        b = [-4, lo - 4, W + 4, lo + D + 4]
    m = d["pad_mm"] - 1
    b = [max(-m, b[0]), max(lo - m, b[1]), min(W + m, b[2]), min(lo + D + m, b[3])]
    step = float(opt(a, "--step", 5 if b[2] - b[0] <= 130 else 10 if b[2] - b[0] <= 300 else 20))
    xs, ys = sorted((X(b[0]), X(b[2]))), sorted((Y(b[1]), Y(b[3])))
    c = im[max(0, int(ys[0])) : int(ys[1]), max(0, int(xs[0])) : int(xs[1])]
    z = min(4, 1500 / c.shape[1])
    c = cv2.resize(c, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA)
    m = 26
    o = np.full((c.shape[0] + m, c.shape[1] + 34, 3), 255, np.uint8)
    o[m:, 34:] = c
    ox, oy = max(0, int(xs[0])), max(0, int(ys[0]))
    ov = o.copy()
    for v in np.arange(math.ceil(b[0] / step) * step, b[2] + 1e-6, step):
        u = int((X(v) - ox) * z) + 34
        cv2.line(ov, (u, m), (u, o.shape[0]), (255, 160, 0), 1)
        cv2.putText(ov, f"{v:g}", (u - 10, 16), 0, 0.42, (160, 60, 0), 1, cv2.LINE_AA)
    for v in np.arange(math.ceil(b[1] / step) * step, b[3] + 1e-6, step):
        u = int((Y(v) - oy) * z) + m
        cv2.line(ov, (34, u), (o.shape[1], u), (255, 160, 0), 1)
        cv2.putText(ov, f"{v:g}", (1, u + 4), 0, 0.42, (160, 60, 0), 1, cv2.LINE_AA)
    cv2.imwrite(a[1], cv2.addWeighted(ov, 0.55, o, 0.45, 0), [1, 88])
    print(a[1], o.shape[1], "x", o.shape[0], f"x {b[0]:g} to {b[2]:g}, y {b[1]:g} to {b[3]:g} mm, a line every {step:g} mm")


def show(a):
    im = read(a[0])
    d = info(a[0])
    k, W, D, up, mir, X, Y = frame(a, d)
    P = json.load(open(os.path.join(a[1], "dossier.json"))).get(opt(a, "--face", d.get("face") or "top") + "_panel") or {}
    z = 2 if max(im.shape) < 5000 else 1
    im = cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
    pt = lambda x, y: (int(round(X(x) * z)), int(round(Y(y) * z)))
    up_ = up is not None

    def box(r, col, t=1):
        cv2.rectangle(im, pt(r[0], r[1]), pt(r[2], r[3]), col, t, cv2.LINE_AA)

    def arc(c, r, a0, a1, col):
        cv2.polylines(
            im,
            [
                np.array(
                    [
                        pt(c[0] + r * math.sin(math.radians(q)), c[1] + (r if up_ else -r) * math.cos(math.radians(q)))
                        for q in np.linspace(a0, a1, 40)
                    ],
                    np.int32,
                )
            ],
            False,
            col,
            1,
            cv2.LINE_AA,
        )

    pink, green, yellow = (200, 60, 255), (60, 230, 60), (0, 215, 255)
    n = [0, 0]
    for f in P.get("panels_and_prints") or P.get("prints") or []:
        n[1] += 1
        t = f.get("kind")
        if t == "printed_dots":
            for q in f.get("angles_deg") or []:
                r = math.radians(q)
                cv2.circle(
                    im,
                    pt(f["centre"][0] + f["r_mm"] * math.sin(r), f["centre"][1] + (1 if up_ else -1) * f["r_mm"] * math.cos(r)),
                    int(f["dot_mm"] / 2 * k * z) + 1,
                    pink,
                    1,
                    cv2.LINE_AA,
                )
            for q in (f.get("end_dashes") or {}).get("angles_deg", []):
                e = f["end_dashes"]
                r = math.radians(q)
                cv2.line(
                    im,
                    *[
                        pt(f["centre"][0] + R * math.sin(r), f["centre"][1] + (1 if up_ else -1) * R * math.cos(r))
                        for R in (e["r0"], e["r1"])
                    ],
                    pink,
                    1,
                    cv2.LINE_AA,
                )
            for q in f.get("points") or []:
                cv2.circle(im, pt(*q), int(f["dot_mm"] / 2 * k * z) + 1, pink, 1, cv2.LINE_AA)
        elif t == "printed_arc" and f.get("centre"):
            [arc(f["centre"], f.get("r_outer") or f["r_inner"], q["a0"], q["a1"], pink) for q in f["arcs"]]
        elif t in ("printed_lines", "printed_line", "printed_path") and f.get("points"):
            P4 = [[q[:2], q[2:]] for q in f["points"] if len(q) == 4] or [f["points"]]  # strokes of 4 numbers, or one long stroke
            for stroke in P4:
                cv2.polylines(im, [np.array([pt(*q) for q in stroke], np.int32)], False, pink, 1, cv2.LINE_AA)
        elif f.get("dia"):
            r = f["rect"]
            cv2.circle(im, pt((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), int(f["dia"] / 2 * k * z), pink, 1, cv2.LINE_AA)
        elif f.get("rect"):
            box(f["rect"], pink)
    for c in P.get("controls") or []:
        n[0] += 1
        x = c.get("x")
        y = c.get("z") if up_ and c.get("z") is not None else c.get("y")
        q = c.get("cap") or {}
        D1 = c.get("skirt_dia") or c.get("dia") or c.get("platter_dia")
        w, h = c.get("w") or q.get("w"), c.get("hgt") or c.get("d") or q.get("d")
        if x is None or y is None:
            continue
        if D1:
            cv2.circle(im, pt(x, y), int(D1 / 2 * k * z), green, 1, cv2.LINE_AA)
        elif w and h:
            box([x - w / 2, y - h / 2, x + w / 2, y + h / 2], green)
        L = c.get("leds") or {}
        [
            box(
                [u - L["w"] / 2, L["y0"] + i * L["pitch"] - L["d"] / 2, u + L["w"] / 2, L["y0"] + i * L["pitch"] + L["d"] / 2],
                green,
            )
            for u in L.get("columns", [])
            for i in range(L.get("count", 0))
            if L.get("w") and L.get("d") and L.get("pitch")
        ]
        S, g = c.get("slot") or {}, c.get("scale") or {}
        if "y0" in S and "x" in S:
            box([S["x"] - S["w"] / 2, S["y0"], S["x"] + S["w"] / 2, S["y1"]], yellow)
        elif "x0" in S and "y" in S:
            box([S["x0"], S["y"] - S["w"] / 2, S["x1"], S["y"] + S["w"] / 2], yellow)
        if g.get("ticks") and "x0" in g:
            for i in range(g["ticks"]):
                u = i / max(1, g["ticks"] - 1)
                cv2.line(
                    im,
                    *(
                        [pt(g["x0"] + u * (g["x1"] - g["x0"]), g["y0"]), pt(g["x0"] + u * (g["x1"] - g["x0"]), g["y1"])]
                        if "y" in S
                        else [pt(g["x0"], g["y0"] + u * (g["y1"] - g["y0"])), pt(g["x1"], g["y0"] + u * (g["y1"] - g["y0"]))]
                    ),
                    yellow,
                    1,
                    cv2.LINE_AA,
                )
    if "--at" in a:
        cx, cy = map(float, opt(a, "--at").split(","))
        s_ = float(opt(a, "--span", 120))
        p, q = pt(cx - s_ / 2, cy - s_ / 3), pt(cx + s_ / 2, cy + s_ / 3)
        im = im[max(0, min(p[1], q[1])) : max(p[1], q[1]), max(0, min(p[0], q[0])) : max(p[0], q[0])]
        f = min(3, 1500 / im.shape[1])
        im = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC)
    cv2.imwrite(a[2], im, [1, 88])
    print(a[2], im.shape[1], "x", im.shape[0], f"{n[0]} controls, {n[1]} prints")


def tops(v, axis_, n=4):
    """local maxima of a curve: [(position, height), ...], strongest first, to a fraction of a step"""
    P = []
    for i in range(1, len(v) - 1):
        if v[i] >= v[i - 1] and v[i] > v[i + 1]:
            q = v[i - 1] - 2 * v[i] + v[i + 1]
            P.append((axis_[i] + (0.5 * (v[i - 1] - v[i + 1]) / q if q else 0) * (axis_[1] - axis_[0]), float(v[i])))
    return sorted(P, key=lambda p: -p[1])[:n] or [(float(axis_[int(np.argmax(v))]), float(v.max()))]


def snap(a):
    im = read(a[0])
    d = info(a[0])
    k, W, D, up, mir, X, Y = frame(a, d)
    S = float(opt(a, "--search", 1.6))
    G = json.load(open(a[1]))
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    sig = max(0.8, 0.5 * k / d["source_px_per_mm"])
    B = [cv2.GaussianBlur(lab[:, :, i], (0, 0), sig) for i in range(3)]
    gx = [cv2.Sobel(b, cv2.CV_32F, 1, 0) / 8 for b in B]
    gy = [cv2.Sobel(b, cv2.CV_32F, 0, 1) / 8 for b in B]
    st = 0.5 / k
    m = int(round(1.6 * S / st))
    off = np.arange(-m, m + 1) * st
    h1 = int(round(S / st))
    sh = np.arange(-h1, h1 + 1)

    def along(P, N):  # colour step along the outward direction: channel x outline point x shift
        U = (P[:, None] + off[None, :, None] * k * N[:, None]).astype(np.float32)
        u, v = U[..., 0], U[..., 1]
        return np.stack([cv2.remap(gx[i], u, v, 1) * N[:, :1] + cv2.remap(gy[i], u, v, 1) * N[:, 1:] for i in range(3)])

    prior = lambda t, s: np.exp(-0.5 * (t / s) ** 2)
    at = lambda M, i: np.where((i >= 0) & (i < M.shape[-1]), M[..., np.clip(i, 0, M.shape[-1] - 1)], 0)

    def pair(
        p, q
    ):  # two opposite sides: strength for every growth (rows, per side) and shift (columns); same colour step on both
        g, s = np.meshgrid(sh, sh, indexing="ij")
        return at(p.mean(1), m + g - s) + at(q.mean(1), m + g + s)

    F = []
    for g in G:
        rnd = g.get("kind") == "circle" or "dia" in g
        w, h = (g["dia"],) * 2 if rnd else (g["w"], g.get("h", g.get("d")))
        F.append(dict(g=g, x=X(g["x"]), y=Y(g["y"]), w=w * k, h=h * k, rnd=rnd, n=g.get("group") or g["id"]))
    names = list(dict.fromkeys(f["n"] for f in F))
    mm = off[m + sh]
    report = []
    for n in names:
        L = [f for f in F if f["n"] == n]
        rnd = L[0]["rnd"]
        for f in L:
            f["w"], f["h"] = np.median([q["w"] for q in L]), np.median([q["h"] for q in L])
        if rnd:
            t = np.linspace(0, 2 * np.pi, 120, endpoint=False)
            N = np.c_[np.cos(t), np.sin(t)]
            c2 = sh[::2]
            tot = np.zeros(len(sh))
            E = []
            for f in L:
                T = along(np.array([f["x"], f["y"]]) + N * f["w"] / 2, N)
                q = []
                for dy in c2:
                    j = np.round(sh[:, None, None] + c2[None, :, None] * np.cos(t) + dy * np.sin(t)).astype(int) + m
                    ok = (j >= 0) & (j < len(off))
                    v = np.sqrt(
                        sum((np.where(ok, T[c][np.arange(120), np.clip(j, 0, len(off) - 1)], 0).mean(-1)) ** 2 for c in range(3))
                    )
                    q.append(v * prior(np.hypot(c2, dy) * st, 0.8 * S))
                E.append((T, np.stack(q, 1)))
                tot += E[-1][1].max((1, 2))  # E: growth x dy x dx
            C = tops(tot * prior(mm, 0.7 * S), mm)
            r = C[0][0]
            gi = int(np.argmin(np.abs(mm - r)))
            for f, (T, q) in zip(L, E):
                iy, ix = np.unravel_index(q[gi].argmax(), q[gi].shape)
                from scipy.optimize import minimize

                def cost(v):
                    j = (v[0] + v[1] * np.cos(t) + v[2] * np.sin(t)) / st + m
                    i = np.clip(np.floor(j).astype(int), 0, len(off) - 2)
                    z = j - i
                    return -np.sqrt(
                        sum(((T[c][np.arange(120), i] * (1 - z) + T[c][np.arange(120), i + 1] * z).mean()) ** 2 for c in range(3))
                    )

                o = minimize(
                    cost,
                    [r, c2[ix] * st, c2[iy] * st],
                    method="Nelder-Mead",
                    options=dict(
                        initial_simplex=[
                            [r, c2[ix] * st, c2[iy] * st],
                            [r + st, c2[ix] * st, c2[iy] * st],
                            [r, (c2[ix] + 1) * st, c2[iy] * st],
                            [r, c2[ix] * st, (c2[iy] + 1) * st],
                        ],
                        xatol=0.004,
                    ),
                )
                r1, dx, dy = o.x
                j = np.clip(np.round((r1 + dx * np.cos(t) + dy * np.sin(t)) / st + m).astype(int), 0, len(off) - 1)
                v = T[:, np.arange(120), j]
                c = v.mean(1)
                f.update(x=f["x"] + dx * k, y=f["y"] + dy * k, r=r1, seen=float((c @ v / (c @ c + 1e-6) > 0.35).mean()))
            rr = np.array([f["r"] for f in L])
            r = float(np.median(rr))
            spread = float(np.std(rr) * 2)
            for f in L:
                f["w"] = f["h"] = f["w"] + 2 * r * k
            size = f"dia {L[0]['w'] / k:.2f}"
            other = [f"{(L[0]['w'] / k - 2 * r + 2 * c[0]):.2f} ({c[1] / C[0][1]:.0%})" for c in C[1:]]
        else:
            u = np.linspace(-0.38, 0.38, 60)
            o, i = 0 * u, 0 * u + 1
            TX = TY = 0
            E = []
            for f in L:
                x, y, w, h = f["x"], f["y"], f["w"], f["h"]
                s = [
                    along(np.c_[x + o - w / 2, y + u * h], np.c_[-i, o]),
                    along(np.c_[x + o + w / 2, y + u * h], np.c_[i, o]),
                    along(np.c_[x + u * w, y + o - h / 2], np.c_[o, -i]),
                    along(np.c_[x + u * w, y + o + h / 2], np.c_[o, i]),
                ]
                E.append((s, pair(s[0], s[1]), pair(s[2], s[3])))
            pr = prior(mm, 0.8 * S)[None, None]
            nx = [np.sqrt((e[1] ** 2).sum(0)) * pr[0] for e in E]
            ny = [np.sqrt((e[2] ** 2).sum(0)) * pr[0] for e in E]
            gp = prior(mm, 0.7 * S)
            CX, CY = tops(sum(v.max(1) for v in nx) * gp, mm), tops(sum(v.max(1) for v in ny) * gp, mm)
            best = None
            for cx in CX:  # the same kind of edge has to run round all four sides
                for cy in CY:
                    a1, b1 = int(np.argmin(np.abs(mm - cx[0]))), int(np.argmin(np.abs(mm - cy[0])))
                    z = 0
                    P = []
                    for e, p, q in zip(E, nx, ny):
                        i1, j1 = int(p[a1].argmax()), int(q[b1].argmax())
                        z += np.linalg.norm(e[1][:, a1, i1] + e[2][:, b1, j1]) * gp[a1] * gp[b1]
                        P.append((i1, j1))
                    if best is None or z > best[0]:
                        best = (z, cx, cy, P, a1, b1)
            z, cx, cy, P, a1, b1 = best
            rx, ry = [], []
            for f, e, (i1, j1) in zip(L, E, P):
                c = e[1][:, a1, i1] + e[2][:, b1, j1]
                c = c / (np.linalg.norm(c) + 1e-6)
                ed = []
                seen = []
                for s, j in zip(e[0], (sh[a1] - sh[i1], sh[a1] + sh[i1], sh[b1] - sh[j1], sh[b1] + sh[j1])):
                    p = np.tensordot(c, s, (0, 0))
                    v = p.mean(0)
                    j = int(np.clip(j + m, 2, len(off) - 3))
                    j = j - 2 + int(np.argmax(v[j - 2 : j + 3]))
                    j = int(np.clip(j, 1, len(off) - 2))
                    q = v[j - 1] - 2 * v[j] + v[j + 1]
                    ed.append(off[j] + (0.5 * (v[j - 1] - v[j + 1]) / q * st if q < 0 else 0))
                    seen.append(float((p[:, max(0, j - 2) : j + 3].max(1) > 0.35 * v[j]).mean()))
                f.update(x=f["x"] + (ed[1] - ed[0]) / 2 * k, y=f["y"] + (ed[3] - ed[2]) / 2 * k, seen=min(seen))
                rx.append(ed[0] + ed[1])
                ry.append(ed[2] + ed[3])
            spread = float(max(np.std(rx), np.std(ry)))
            w0, h0 = L[0]["w"] / k, L[0]["h"] / k
            for f in L:
                f["w"] += np.median(rx) * k
                f["h"] += np.median(ry) * k
            size = f"{L[0]['w'] / k:.2f} x {L[0]['h'] / k:.2f}"
            other = [f"w {w0 + 2 * c[0]:.2f} ({c[1] / CX[0][1]:.0%})" for c in CX if abs(c[0] - cx[0]) > 0.1] + [
                f"h {h0 + 2 * c[0]:.2f} ({c[1] / CY[0][1]:.0%})" for c in CY if abs(c[0] - cy[0]) > 0.1
            ]
        for f in L:
            f["spread"] = spread
        report.append(
            f"  {n}: {len(L)} x {size} mm"
            + (f", alike within {spread:.2f}" if len(L) > 1 else "")
            + (f"; other edges at {', '.join(other)}" if other else "")
        )
    out, weak = [], []
    for f in F:
        g = f["g"]
        cx, cy = f["x"] / k - d["pad_mm"], f["y"] / k - d["pad_mm"]
        cx = W - cx if mir else cx
        cy = D - cy + up if up is not None else cy
        w, h = f["w"] / k, f["h"] / k
        mv = math.hypot(cx - g["x"], cy - g["y"])
        r = dict(
            id=g["id"],
            kind="circle" if f["rnd"] else "rect",
            x=cx,
            y=cy,
            w=w,
            h=h,
            x0=cx - w / 2,
            x1=cx + w / 2,
            y0=cy - h / 2,
            y1=cy + h / 2,
            **({"dia": w} if f["rnd"] else {"corner_r": g.get("r", g.get("corner_r"))}),
            edge_seen=f["seen"],
            moved_mm=mv,
            spread_mm=f["spread"],
        )
        if f["seen"] < 0.6 or f["spread"] > 0.35:
            weak.append(g["id"])
        out.append({a: round(float(b), 3) if isinstance(b, (float, np.floating)) else b for a, b in r.items() if b is not None})
    json.dump(
        dict(
            picture=d["picture"],
            face="rear" if mir else "front" if up is not None else "top",
            px_per_mm=d["source_px_per_mm"],
            origin_bottom=up is not None,
            mirror=mir,
            z0=up or 0,
            body_mm=[W, D],
            features=out,
            weak=weak,
            text=[],
        ),
        open(a[2], "w"),
        indent=1,
    )
    print("\n".join(report))
    print(f'{len(out)} pieces placed; edge not clear, check these on the overlay: {", ".join(weak) or "none"}')
    if "--overlay" in a:
        z = max(1, min(3, round(2600 / im.shape[1])))
        o = cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
        for f in F:
            c, p = ((0, 0, 255) if f["g"]["id"] in weak else (255, 0, 255)), lambda u, v: (
                int(round((u + 0.5) * z)),
                int(round((v + 0.5) * z)),
            )
            if f["rnd"]:
                cv2.circle(o, p(f["x"], f["y"]), int(round(f["w"] / 2 * z)), c, 1, cv2.LINE_AA)
            else:
                cv2.rectangle(
                    o, p(f["x"] - f["w"] / 2, f["y"] - f["h"] / 2), p(f["x"] + f["w"] / 2, f["y"] + f["h"] / 2), c, 1, cv2.LINE_AA
                )
        cv2.imwrite(opt(a, "--overlay"), o, [1, 88])


if __name__ == "__main__":
    a = sys.argv[1:]
    f = dict(sheet=sheet, straight=straight, wall=wall, grid=grid, snap=snap, show=show).get(a[0] if a else "")
    if not f or len(a) < 3:
        raise SystemExit(__doc__)
    f(a[1:])
