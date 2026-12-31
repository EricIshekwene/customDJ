"""Solve a picture's camera from the outlines of the pieces, for a device with more than one level, and read heights from it.

  edges.py solve <packet folder> <raw folder> <setup.json> <name>            camera of one picture -> raw/work/cam-<name>.json, overlay -> raw/overlays/
  edges.py heights <packet folder> <raw folder> <setup.json> <name> <part,part> [--lo mm --hi mm --sign -1]   slide the top edges, camera held
  edges.py rectify <packet folder> <raw folder> <setup.json> <name> <out.jpg> --plane top:53.4|slope|left|right|front:375|rear:2.5 --region a0,b0,a1,b1
                                                                              one flat face seen straight on, with a mm ruler
  edges.py view  <packet folder> <raw folder> <setup.json> <name> <out.jpg> --at x,y[,z] --span mm [--sweep part=1.0,1.5,2.0] [--wall|--side]
                                                                              one spot at any zoom, or several heights side by side

Why not camera.py: it puts every control on one level and it matches a straight-on picture to an angled one. Here the straight-on
picture has perspective itself and the controls stand on two decks 14 mm apart (body.top_profile).
How: a few hand-marked points give a first camera. Then every outline (keys, pads, screen, strip, body, sockets) is projected, the
real edge is searched along the normal of the outline, and one camera is fitted to all of them. The height of each kind of piece
named in "free" is an unknown of the same fit, so it is a second reading of h that does not use the drawing. A fifth of the pieces
is left out of the fit and used as the test. Read-only on the packet."""

import sys, json, math, os, re
import numpy as np, cv2

TAU = 2 * math.pi


def opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def read(p):
    from PIL import Image

    im = Image.open(p)
    im.seek(0) if getattr(im, "n_frames", 1) > 1 else None
    im = im.convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    return cv2.cvtColor(np.array(Image.alpha_composite(bg, im).convert("RGB")), cv2.COLOR_RGB2BGR)


# ---- shapes ---------------------------------------------------------------------------------------------------------------
def rrect(w, d, r=0.0, n=5):
    w, d = w / 2, d / 2
    r = max(0.0, min(r or 0.0, w, d))
    if r < 0.05:
        return np.array([[-w, -d], [w, -d], [w, d], [-w, d]], float)
    P = []
    for cx, cy, a in ((w - r, -d + r, -90), (w - r, d - r, 0), (-w + r, d - r, 90), (-w + r, -d + r, 180)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            P.append([cx + r * math.cos(t), cy + r * math.sin(t)])
    return np.array(P)


def circle(r, n=48):
    t = np.linspace(0, TAU, n, endpoint=False)
    return np.c_[r * np.cos(t), r * np.sin(t)]


def inset(P, e):
    c = P.mean(0)
    s = np.abs(P - c).max(0)
    return c + (P - c) * (1 - e / np.maximum(s, 0.1))


class Device:
    """dossier -> stacks of rings in device coordinates [x, y, z]; ring 0 is at the base, the last one at the top"""

    def __init__(s, folder):
        d = s.d = json.load(open(f"{folder}/dossier.json"))
        s.W, s.D = d["top_panel"]["size_mm"]
        H = d["body"]["measured"]["top_face_above_desk_mm"]
        s.H = H["v"] if isinstance(H, dict) else H
        s.items = {}
        for face in ("top", "front", "rear"):
            for c in d.get(f"{face}_panel", {}).get("controls", []):
                s.items[c["id"]] = dict(c, face=face)
        s.prints = {
            f: d.get(f"{f}_panel", {}).get("prints" if f != "top" else "panels_and_prints", []) for f in ("top", "front", "rear")
        }
        s.side = d["body"]["engine"].get("profile_yz")
        s.line = (d["body"].get("top_profile") or {}).get("points") or [[0, s.H], [s.D, s.H]]  # the line of the top face
        s.panel = next((c.get("face_y", 0) for c in s.items.values() if c["face"] == "rear"), 0)  # y of the socket panel
        s.sides = d["body"]["engine"].get("side_fields") or []  # drawn, never used for the camera
        for f in ("left", "right"):
            s.prints[f] = d.get(f"{f}_panel", {}).get("prints", [])

    def deck(s, y):
        """height of the top at a depth y"""
        return float(np.interp(y, [p[0] for p in s.line], [p[1] for p in s.line]))

    def lean(s, y):
        """how far the top falls toward the player at a depth y, in radians"""
        a, b = next(((a, b) for a, b in zip(s.line, s.line[1:]) if a[0] <= y < b[0]), s.line[-2:])
        return math.atan2(a[1] - b[1], b[0] - a[0])

    def wall(s, face, z, behind=0.0):
        """x of a side wall at a height; the walls lean in by the draft angle"""
        m = s.d["body"]["measured"]
        lean = (
            math.tan(math.radians((m.get("wall_draft_deg") or {}).get("v", 0)))
            * np.maximum(0, np.asarray(z, float) - m["body_bottom_above_desk_mm"]["v"] - 1.5)
            + behind
        )
        return lean if face == "left" else s.W - lean

    def side_lines(s, c):
        """outline, bars and slots of a ventilation field in a side wall: (points, closed, colour)"""
        P, b, back = np.array(c["outline_yz"], float), c.get("bars") or {}, c.get("recess") or 0
        lay = lambda Q, d: np.c_[s.wall(c["face"], Q[:, 1], d), Q[:, 0], Q[:, 1]]
        out = [(lay(P, 0), True, (0, 230, 255)), (lay(P, back), True, (255, 0, 255))]
        if b:
            t = math.radians(b["angle_deg"])
            box = P.astype(np.float32).reshape(-1, 1, 2)
            for k in range(-4, 16):
                for off, dep in ((0, back), (0, back + b["ramp_mm"]), (-b["face_w"] / math.sin(t), back)):
                    y0 = b["step_edge_y_at_z25"] + b["repeat_y"] * k + off
                    L = np.array([[y0 + u * math.cos(t), 25 - u * math.sin(t)] for u in np.arange(-60, 60, 0.5)])
                    L = L[[cv2.pointPolygonTest(box, (float(u), float(v)), False) > 0 for u, v in L]]
                    if len(L) > 2:
                        out.append((lay(L[[0, -1]], dep), False, (80, 255, 80) if dep == back else (0, 140, 255)))
        t = math.radians(c.get("slot_turn_deg") or 0)
        cap = np.array(
            [
                [0.7 * math.cos(a), math.copysign(3.5, math.sin(a)) + 0.7 * math.sin(a)]
                for a in np.linspace(0.01, TAU, 16, endpoint=False)
            ]
        )
        turn = cap @ np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
        for y, z in c.get("slots_yz", []):
            out.append((lay(turn + [y, z], back + 0.4), True, (255, 120, 0)))
        return out

    def base(s, c):
        return s.deck(c["y"]) if c["face"] == "top" else 0

    def rings(s, c, h=None, full=True):
        """list of closed rings of one control; h replaces its height"""
        rot = math.radians(c.get("rot_deg") or 0)
        cr, sr = math.cos(rot), math.sin(rot)
        turn = lambda P: np.c_[P[:, 0] * cr - P[:, 1] * sr, P[:, 0] * sr + P[:, 1] * cr]
        cap = c["cap"] if isinstance(c.get("cap"), dict) else {}
        h0 = c.get("h") or c.get("protrude") or cap.get("h") or 0
        h = h0 if h is None else h
        k = h / h0 if h0 else 1
        out = []
        if c.get("profile_rz"):
            for r, z in c["profile_rz"]:
                if r > 0.05:
                    out.append((circle(r), z * k))
        elif c.get("outline_xy"):
            P = np.array(c["outline_xy"], float)
            P = P - (P.min(0) + P.max(0)) / 2
            for e, z in ((0, 0), (0, max(0, h - 0.2)), (0.2, h)):
                out.append((turn(inset(P, e)), z))
        elif cap:
            w, d_ = cap["w"], cap["d"]
            prof = [[x, z * k] for x, z in reversed(c.get("outline_xz") or []) if x > 0] or [
                [w / 2, 0.12 * h],
                [w / 2 * 0.7, 0.9 * h],
                [w / 2 * 0.35, h],
            ]
            for r, z in prof:
                out.append((rrect(2 * r, d_ - (0.6 if z > 0.95 * h else 0)), z))
        elif c.get("dia") and not c.get("w"):
            r = c["dia"] / 2
            rt = (c.get("top_dia") or c.get("face_dia") or c["dia"]) / 2
            out += [(circle(r), 0), (circle(r), h * (0.9 if rt < r else 1)), (circle(rt), h)]
        else:
            w, d_ = c.get("w", 1), c.get("d", c.get("hgt", 1))
            r = c.get("corner_r") or 0
            if h > 0.3:
                out += [
                    (turn(rrect(w, d_, r)), 0),
                    (turn(rrect(w, d_, r)), h - 0.2),
                    (turn(rrect(w - 0.4, d_ - 0.4, max(0, r - 0.2))), h),
                ]
            else:
                out += [(turn(rrect(w, d_, r)), h)]
        res = []
        for P, z in out:
            if c["face"] == "top":
                t = s.lean(c["y"]) + math.radians(c.get("tilt_deg") or 0)
                Q = np.c_[
                    c["x"] + P[:, 0],
                    c["y"] + P[:, 1] * math.cos(t) + z * math.sin(t),
                    s.base(c) + z * math.cos(t) - P[:, 1] * math.sin(t),
                ]
            elif c["face"] == "front":
                Q = np.c_[c["x"] + P[:, 0], np.full(len(P), c.get("face_y", s.D) + z), c["z"] - P[:, 1]]
            else:
                Q = np.c_[c["x"] + P[:, 0], np.full(len(P), c.get("face_y", 0) - z), c["z"] - P[:, 1]]
            res.append(Q)
        return res


# ---- camera ---------------------------------------------------------------------------------------------------------------
def project(q, X, W, D):
    """q = f, cx, cy, rotation vector, translation (mm / 1000), k1 (bend of the lens); X = device points"""
    B = np.ascontiguousarray(np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], X[:, 2]])
    Y = B @ cv2.Rodrigues(np.asarray(q[3:6], float))[0].T + np.asarray(q[6:9]) * 1000
    a, b = Y[:, 0] / Y[:, 2], Y[:, 1] / Y[:, 2]
    k = 1 + (q[9] if len(q) > 9 else 0) * (a * a + b * b)
    return np.c_[q[0] * a * k + q[1], q[0] * b * k + q[2]]


def start(pts, wh, W, D, centre=True, fs=None, hold=0.0):
    from scipy.optimize import least_squares

    P = np.array(pts, float)
    X, U = P[:, :3].copy(), P[:, 3:5].copy()
    B = np.ascontiguousarray(np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], X[:, 2]])
    best = None
    for f in fs or np.geomspace(0.5, 12, 16):
        K = np.array([[f * wh[0], 0, wh[0] / 2], [0, f * wh[0], wh[1] / 2], [0, 0, 1.0]])
        ok, rv, tv = cv2.solvePnP(B, U, K, None, flags=cv2.SOLVEPNP_SQPNP)
        if not ok or tv[2, 0] < 0:
            continue
        s = np.r_[f * wh[0], wh[0] / 2, wh[1] / 2, rv.ravel(), tv.ravel() / 1000]
        idx = np.arange(9) if centre else np.r_[0, 3:9]

        def res(v):
            q = s.copy()
            q[idx] = v * sc
            return np.r_[
                (project(q, X, W, D) - U).ravel(),
                0.02 * (q[1] - wh[0] / 2),
                0.02 * (q[2] - wh[1] / 2),
                hold * math.log(max(q[0], 1) / (f * wh[0])),
            ]

        sc = np.maximum(np.abs(s[idx]), 0.05)
        o = least_squares(res, s[idx] / sc, loss="soft_l1", f_scale=2, max_nfev=200)
        if best is None or o.cost < best[0]:
            q = s.copy()
            q[idx] = o.x * sc
            best = (o.cost, q)
    return best[1]


# ---- edge samples ---------------------------------------------------------------------------------------------------------
class Sample:
    """points on outlines: P (n,3), P2 (n,3) a neighbour along the outline, sign (n) of the edge, item (n), kind (n), out: a point on
    the outer side in the picture"""

    def __init__(s):
        s.P, s.P2, s.sign, s.item, s.kind, s.inner, s.pan = [], [], [], [], [], [], []

    def add(s, A, B, sign, item, kind, inner, step=2.5, pan=False):
        n = max(1, int(np.linalg.norm(B - A) / step))
        for i in range(n):
            t = (i + 0.5) / n
            p = A + (B - A) * t
            s.P.append(p)
            s.P2.append(p + (B - A) / max(1e-6, np.linalg.norm(B - A)) * 0.5)
            s.sign.append(sign)
            s.item.append(item)
            s.kind.append(kind)
            s.inner.append(inner)
            s.pan.append(pan)

    def done(s):
        s.P, s.P2, s.inner = np.array(s.P), np.array(s.P2), np.array(s.inner)
        s.sign, s.item, s.kind, s.pan = (
            np.array(s.sign, float),
            np.array(s.item, object),
            np.array(s.kind, object),
            np.array(s.pan, bool),
        )
        return s


def hull_edges(R, q, W, D):
    """edges of the outline of a stack of rings in the picture: (A, B, ring of A, ring of B)"""
    X = np.vstack(R)
    lev = np.repeat(np.arange(len(R)), [len(r) for r in R])
    U = project(q, X, W, D).astype(np.float32)
    h = cv2.convexHull(U, returnPoints=False).ravel()
    return [(X[a], X[b], lev[a], lev[b]) for a, b in zip(h, np.roll(h, -1))], X.mean(0)


def samples(dev, q, setup, heights):
    S = Sample()
    W, D = dev.W, dev.D
    skip = [re.compile(k) for k in setup.get("skip", [])]
    for g in setup["use"]:
        pat = re.compile(g["ids"])
        for i, c in dev.items.items():
            if not pat.fullmatch(i) or any(k.fullmatch(i) for k in skip):
                continue
            R = dev.rings(c, heights.get(c["part"]))
            E, mid = hull_edges(R, q, W, D)
            n = len(R)
            want = g.get("edges", "top")
            for A, B, a, b in E:
                if np.linalg.norm(B - A) < 1e-6:
                    continue
                if want == "top" and n > 1 and min(a, b) < max(1, n - 2):
                    continue
                if want == "bottom" and max(a, b) > 0:
                    continue
                S.add(A, B, g.get("sign", 0), i, c["part"], mid, g.get("step", 2.5), c["face"] == "rear")
    for g in setup.get("flat", []):
        P = np.array([[dev.panel if v == "panel" else v for v in t] for t in g["pts"]], float)
        mid = P.mean(0) if "inner" not in g else np.array(g["inner"], float)
        E = zip(P, np.roll(P, -1, 0)) if g.get("closed", True) else zip(P[:-1], P[1:])
        for A, B in E:
            S.add(
                A,
                B,
                g.get("sign", 0),
                g["id"],
                g.get("kind", "flat"),
                mid,
                g.get("step", 2.5),
                any("panel" in t for t in g["pts"]),
            )
    if setup.get("case", True) and dev.d["body"].get("engine", {}).get("case_edges"):
        C = np.array([W / 2, D / 2, 0]) + (-cv2.Rodrigues(np.asarray(q[3:6], float))[0].T @ q[6:9] * 1000) * [1, -1, 1]
        for g in dev.d["body"]["engine"]["case_edges"]:
            if g["id"] in setup.get("case_skip", []):
                continue
            A, B, n1, n2, r = (np.array(g[k], float) for k in ("a", "b", "n1", "n2", "r"))
            v = (A + B) / 2 - C
            t = math.atan2(-(n1 @ v), n2 @ v)  # the point of the rounding where the line of sight just touches it
            n = math.cos(t) * n1 + math.sin(t) * n2
            if n @ n1 < -1e-6 or n @ n2 < -1e-6:
                n = -n
            if n @ n1 < -1e-6 or n @ n2 < -1e-6:
                continue  # this edge is not an outline in this picture
            m = setup.get("case_split", 1)  # a long edge counts as several pieces
            for i in range(m):
                a, b = A + (B - A) * i / m + r * n, A + (B - A) * (i + 1) / m + r * n
                S.add(a, b, setup.get("case_sign", 1), g["id"] + (f" {i + 1}" if m > 1 else ""), "case", (a + b) / 2 - 20 * n, 4)
    return S.done()


def search(img, S, q, W, D, win, sig):
    """offset in px of the real edge from the projected outline along the outward normal, and its strength"""
    U, U2, M = project(q, S.P, W, D), project(q, S.P2, W, D), project(q, S.inner, W, D)
    t = U2 - U
    t /= np.maximum(np.linalg.norm(t, axis=1), 1e-9)[:, None]
    N = np.c_[t[:, 1], -t[:, 0]]
    N *= np.where(((U - M) * N).sum(1) < 0, -1, 1)[:, None]
    st = np.arange(-win - 1.5, win + 1.51, 0.25)
    XY = U[:, None, :] + st[None, :, None] * N[:, None, :]
    I = cv2.remap(
        img, XY[..., 0].astype(np.float32), XY[..., 1].astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE
    )
    k = 4  # 1 px to each side
    G = (I[:, 2 * k :] - I[:, : -2 * k]) / 2
    lum = G.mean(2)
    mag = np.linalg.norm(G, axis=2) / math.sqrt(3)
    c = st[k:-k]
    sg = S.sign[:, None]
    s = np.where(sg == 0, mag, np.maximum(0, lum * sg))
    s = np.where(np.abs(c)[None] <= win, s, 0) * np.exp(-0.5 * (c / (0.6 * win + 0.2)) ** 2)[None]
    j = s.argmax(1)
    pk = s[np.arange(len(s)), j]
    jj = np.clip(j, 1, s.shape[1] - 2)
    a, b, e = (s[np.arange(len(s)), jj + o] for o in (-1, 0, 1))
    den = a - 2 * b + e
    d = c[jj] + np.where(np.abs(den) > 1e-6, 0.25 * 0.5 * (a - e) / np.where(np.abs(den) > 1e-6, den, 1), 0)
    ok = (U[:, 0] > 2) & (U[:, 1] > 2) & (U[:, 0] < img.shape[1] - 3) & (U[:, 1] < img.shape[0] - 3) & (np.abs(d) < win * 0.98)
    return U, N, d, np.where(ok, pk, 0)


def marked(dev, p):
    """a hand mark: [x, y, z, u, v], or [control id, u, v] for the middle of its top face"""
    if not isinstance(p[0], str):
        return p
    X = dev.rings(dev.items[p[0]])[-1].mean(0)
    return [float(v) for v in X] + list(p[1:3])


def named(raw, dev, g):
    """an outline by its name in a drawing of a wall: feature = 'front:F3043'"""
    if "feature" not in g:
        return g
    page, _, key = g["feature"].partition(":")
    f = next(f for f in json.load(open(f"{raw}/work/{page}.json"))["features"] if f["id"] == key)
    pts = f.get("pts") or [[f["x0"], f["y0"]], [f["x1"], f["y0"]], [f["x1"], f["y1"]], [f["x0"], f["y1"]]]
    pts = pts[:-1] if pts[0] == pts[-1] else pts
    y = dev.D if page == "front" else dev.panel
    return dict(g, id=g.get("id", key), pts=[[x, y, z] for x, z in pts])


def shift(N, d, w):
    """one 2D shift for a piece from the offsets along its normals; falls back to the mean offset when all normals point one way"""
    A = (N * w[:, None]).T @ N
    ev = np.linalg.eigvalsh(A)
    if ev[0] < 0.08 * ev[1]:
        return abs(float(np.average(d, weights=w)))
    return float(np.linalg.norm(np.linalg.solve(A, (N * w[:, None]).T @ d)))


def solve(folder, raw, setup, name):
    from scipy.optimize import least_squares

    dev = Device(folder)
    W, D = dev.W, dev.D
    im = read(f"{raw}/{setup['picture']}")
    wh = im.shape[1::-1]
    img = cv2.GaussianBlur(im, (0, 0), setup.get("blur", 0.6)).astype(np.float32)
    setup["start"] = [marked(dev, p) for p in setup["start"]]
    setup["flat"] = [named(raw, dev, g) for g in setup.get("flat", [])]
    q = start(setup["start"], wh, W, D, setup.get("centre", True), setup.get("f"), setup.get("hold_f", 0.0))
    if setup.get("begin"):  # a camera known from a smaller copy of the same picture
        g = setup["begin"]
        R0 = np.array(g["rotation"])
        q = np.r_[g["focal_px"], g["centre_px"], cv2.Rodrigues(R0)[0].ravel(), -R0 @ np.array(g["camera_position_mm"]) / 1000]
    q = np.r_[q, 0.0]
    n0, lens = len(q), bool(setup.get("lens"))  # lens: let k1 free (straight edges look bent in phone photos)
    f0 = q[0]  # hold_f keeps the focal length near the start value: for close-ups with little perspective
    e = np.hypot(*(project(q, np.array(setup["start"], float)[:, :3], W, D) - np.array(setup["start"], float)[:, 3:5]).T)
    print(
        "start: mean",
        round(float(e.mean()), 2),
        "px, worst",
        round(float(e.max()), 2),
        "f",
        round(q[0]),
        "centre",
        q[1:3].round(1),
    )
    free = list(setup.get("free", []))
    h0 = {
        p: next(
            (
                (c.get("h") or (c.get("cap") or {}).get("h") or c.get("protrude") or 0)
                for c in dev.items.values()
                if c["part"] == p
            ),
            0,
        )
        for p in free
    }
    sink = {p: 0.0 for p in free if not h0[p]}  # flat things (a display under its glass): the whole outline moves up or down
    h = dict(h0)
    rng = np.random.default_rng(3)
    for win in setup.get("windows", [6, 5, 4, 3, 2.5, 2, 2, 2]):
        S = samples(dev, q, setup, h)
        for p in sink:
            S.P[S.kind == p, 2] += h[p]
            S.P2[S.kind == p, 2] += h[p]
        U, N, d, s = search(img, S, q, W, D, win, 0.6)
        med = {k: np.median(s[(S.kind == k) & (s > 0)]) if ((S.kind == k) & (s > 0)).any() else 1 for k in set(S.kind)}
        good = np.array([v > max(setup.get("weak", 2.0), 0.35 * med[k]) for v, k in zip(s, S.kind)])
        items = sorted(set(S.item[good]))
        tested = [i for i in items if i in dev.items]
        test = set(rng.permutation(tested)[: int(0.2 * len(tested))]) if tested else set()
        rng = np.random.default_rng(3)
        fit = good & ~np.isin(S.item, list(test))
        O = U + d[:, None] * N
        kid = np.array([free.index(k) if k in free else -1 for k in S.kind])
        top = np.array([dev.base(dev.items[i]) if i in dev.items else 0 for i in S.item])
        frac = np.array(
            [
                0.0 if k < 0 else 1.0 if free[k] in sink else min(1.02, max(0.0, (z - t) / h[free[k]]))
                for k, z, t in zip(kid, S.P[:, 2], top)
            ]
        )
        cnt = {i: int((S.item[fit] == i).sum()) for i in items}
        w = np.array([1 / math.sqrt(max(4, cnt.get(i, 4))) for i in S.item[fit]])
        P, Nf, Of, kf, ff, pf = S.P[fit], N[fit], O[fit], kid[fit], frac[fit], S.pan[fit]
        fp = bool(setup.get("free_panel")) and pf.any()
        sc = np.r_[1000, 100, 100, 1, 1, 1, 1, 1, 1, 0.01, np.ones(len(free)), np.ones(int(fp))]
        pp = setup.get("centre", True)

        def res(v):
            v = v * sc
            X = P.copy()
            if len(free):
                X[:, 2] += np.where(kf >= 0, v[n0:][np.maximum(kf, 0)], 0) * ff
            if fp:
                X[:, 1] += v[-1] * pf
            r = ((project(v[:n0], X, W, D) - Of) * Nf).sum(1) * w
            return np.r_[
                r,
                (1 if lens else 1e4) * v[9],
                (1e-4 if pp else 10) * (v[1:3] - np.array(wh) / 2),
                setup.get("hold_f", 0.0) * math.log(max(v[0], 1) / f0),
            ]

        o = least_squares(
            res, np.r_[q, np.zeros(len(free) + int(fp))] / sc, loss="soft_l1", f_scale=setup.get("f_scale", 0.15), max_nfev=80
        )
        v = o.x * sc
        q = v[:n0]
        h = {p: h[p] + float(v[n0 + i]) for i, p in enumerate(free)}
        if fp:
            dev.panel += float(v[-1])
            for c in dev.items.values():
                if c["face"] == "rear":
                    c["face_y"] = c.get("face_y", 0) + float(v[-1])
    # errors
    S = samples(dev, q, setup, h)
    for p in sink:
        S.P[S.kind == p, 2] += h[p]
        S.P2[S.kind == p, 2] += h[p]
    U, N, d, s = search(img, S, q, W, D, setup.get("last", 3), 0.6)
    good = np.array([v > max(setup.get("weak", 2.0), 0.35 * med[k]) for v, k in zip(s, S.kind)])
    err = {i: shift(N[m], d[m], s[m]) for i in sorted(set(S.item)) for m in [(S.item == i) & good] if m.sum() >= 3}
    if setup.get("debug"):
        for k in sorted(set(S.kind)):
            m = (S.kind == k) & good
            out = []
            for nm, sel in (("up", N[:, 1] < -0.7), ("down", N[:, 1] > 0.7), ("left", N[:, 0] < -0.7), ("right", N[:, 0] > 0.7)):
                if (m & sel).sum() > 3:
                    out.append(f"{nm} {np.median(d[m & sel]):+.2f} ({int((m & sel).sum())})")
            print("   ", k, "; ".join(out))
    J = o.jac
    try:
        cov = np.linalg.inv(J.T @ J) * 2 * o.cost / max(1, len(P) - len(o.x))
        sd = np.sqrt(np.diag(cov)) * sc
    except np.linalg.LinAlgError:
        sd = np.full(len(o.x), np.nan)
    R = cv2.Rodrigues(q[3:6])[0]
    pos = -R.T @ q[6:9] * 1000
    mid = np.array([0, 0, dev.H])
    mmpx = float(np.linalg.norm(pos - mid) / q[0])
    a = [err[i] for i in err if i not in test]
    b = [err[i] for i in err if i in test]
    rep = dict(
        picture=os.path.basename(setup["picture"]),
        how=setup.get("how", "outlines of the pieces matched to the edges in the picture, two decks"),
        frame=[int(v) for v in wh],
        focal_px=round(float(q[0]), 1),
        centre_px=[round(float(v), 1) for v in q[1:3]],
        camera_position_mm=[round(float(v), 1) for v in pos],
        rotation=[[round(float(v), 6) for v in r] for r in R],
        mm_per_px=round(mmpx, 3),
        marks=len(err),
        solve_px=round(float(np.mean(a)), 2) if a else None,
        test_marks=len(b),
        test_px=round(float(np.mean(b)), 2) if b else None,
        test_mm=round(float(np.mean(b)) * mmpx, 2) if b else None,
        heights={
            p: dict(
                h_packet=round(h0[p], 2),
                h_picture=round(h[p], 2),
                off=round(h[p] - h0[p], 2),
                sd=round(float(sd[n0 + i]), 3),
                pieces=len({x for x in S.item[S.kind == p]}),
            )
            for i, p in enumerate(free)
        },
        worst=sorted(((round(v, 2), i) for i, v in err.items()), reverse=True)[:8],
        by_kind={
            k: round(float(np.median([err[i] for i in err if (dev.items[i]["part"] if i in dev.items else i) == k])), 2)
            for k in sorted({dev.items[i]["part"] if i in dev.items else i for i in err})
        },
    )
    if lens:
        rep["k1"] = round(float(q[9]), 5)
        print(
            "  lens bend k1",
            rep["k1"],
            "=",
            round(float(q[9]) * (math.hypot(*wh) / 2 / q[0]) ** 2 * math.hypot(*wh) / 2, 1),
            "px in the corner",
        )
    if fp:
        rep["panel_y"] = dict(y=round(float(dev.panel), 2), sd=round(float(sd[-1]), 3))
        print("  socket panel lies at y", rep["panel_y"])
    json.dump(rep, open(f"{raw}/work/cam-{name}.json", "w"), indent=1)
    print(
        f"{name}: {len(a)} pieces {rep['solve_px']} px, {len(b)} left out {rep['test_px']} px = {rep['test_mm']} mm; {mmpx:.3f} mm per px; camera {rep['camera_position_mm']}"
    )
    for p, r in rep["heights"].items():
        print(f"  {p}: drawing {r['h_packet']}, picture {r['h_picture']} ({r['off']:+.2f}, sd {r['sd']}, {r['pieces']} pieces)")
    print("  worst", rep["worst"], "\n  by kind", rep["by_kind"])
    return rep


def top_edges(dev, c, h, C, far=True, eps=0.12):
    """segments of the top outline whose wall is hidden (far) or seen (near) from the camera"""
    R = dev.rings(c, h)
    T = R[-1] if not far or len(R) < 3 else R[-2] + [0, 0, 0.1]
    m = T.mean(0)
    out = []
    for A, B in zip(T, np.roll(T, -1, 0)):
        t = B - A
        L = np.linalg.norm(t)
        if L < 1.2:
            continue
        n = np.array([t[1], -t[0], 0]) / L
        n = n if n @ ((A + B) / 2 - m) > 0 else -n
        v = C - (A + B) / 2
        e = n @ v / np.linalg.norm(v)
        if (e < -eps) if far else (e > eps):
            out.append((A, B))
    return out, m


def sweep_heights(folder, raw, setup, name, parts, lo=0.0, hi=4.0, sign=-1, step=0.05):
    """slide the top outline of one kind of piece up and down with the camera held still: the height where the real edge is strongest"""
    dev = Device(folder)
    rep = json.load(open(f"{raw}/work/cam-{name}.json"))
    R = np.array(rep["rotation"])
    q = np.r_[rep["focal_px"], rep["centre_px"], cv2.Rodrigues(R)[0].ravel(), -R @ np.array(rep["camera_position_mm"]) / 1000]
    C = np.array([dev.W / 2, dev.D / 2, 0]) + np.array(rep["camera_position_mm"]) * [1, -1, 1]
    img = cv2.GaussianBlur(read(f"{raw}/{setup['picture']}"), (0, 0), setup.get("blur", 0.6)).astype(np.float32)
    res = {}
    for part in parts:
        ids = [
            i for i, c in dev.items.items() if re.fullmatch(part, c["part"]) and not re.fullmatch(setup.get("no_height", "-"), i)
        ]
        for far in (True, False):
            Z = np.arange(lo, hi + 1e-6, step)
            G = []
            for h in Z:
                S = Sample()
                for i in ids:
                    E, m = top_edges(dev, dev.items[i], max(h, 0.01), C, far)
                    for A, B in E:
                        S.add(A, B, sign, i, part, m, 1.0)
                if not S.P:
                    break
                S.done()
                U, N, d, s = search(img, S, q, dev.W, dev.D, 0.3, 0.6)
                G.append([s[S.item == i].mean() if (S.item == i).any() else np.nan for i in ids])
            if not G:
                continue
            G = np.array(G)
            g = np.nanmean(G, 1)
            k = int(np.argmax(g))
            each = Z[np.nanargmax(np.nan_to_num(G), 0)]
            loc = [
                round(float(Z[j]), 2) for j in range(1, len(Z) - 1) if g[j] >= g[j - 1] and g[j] > g[j + 1] and g[j] > 0.5 * g[k]
            ]
            res[(part, "far" if far else "near")] = (
                round(float(Z[k]), 2),
                round(float(np.median(each)), 2),
                round(float(np.percentile(each, 75) - np.percentile(each, 25)), 2),
                len(ids),
                loc,
                round(float(g[k]), 1),
            )
    for (p, w), r in res.items():
        print(
            f"{name} {p} {w} edge of the top: strongest at h {r[0]}, one by one {r[1]} (middle half within {r[2]}), {r[3]} pieces, peaks {r[4]}, strength {r[5]}"
        )
    return res


# ---- looking --------------------------------------------------------------------------------------------------------------
def camera(rep, scale=1.0):
    R = np.array(rep["rotation"])
    C = np.array(rep["camera_position_mm"])
    f, (cx, cy), k1 = rep["focal_px"], rep["centre_px"], rep.get("k1", 0)

    def px(X, W, D):
        X = np.asarray(X, float)
        B = np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], X[:, 2]] - C
        Y = B @ R.T
        a, b = Y[:, 0] / Y[:, 2], Y[:, 1] / Y[:, 2]
        k = 1 + k1 * (a * a + b * b)
        return np.c_[f * a * k + cx, f * b * k + cy]

    return px


def visible(X, rep, dev, normal):
    C = np.array(rep["camera_position_mm"]) + [dev.W / 2, 0, 0]
    C[1] = dev.D / 2 - rep["camera_position_mm"][1]
    return float(np.dot(C - np.asarray(X).mean(0), normal)) > 0


def draw(im, rep, dev, lo=(0, 0), hi=None, z=1.0, sweep=None, prints=True, flat=(), skip=None):
    hi = im.shape[1::-1] if hi is None else hi
    lo = np.array(lo, float)
    o = cv2.resize(im[int(lo[1]) : int(hi[1]), int(lo[0]) : int(hi[0])], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
    px = camera(rep)

    def ln(P, col, closed=True, t=1):
        U = (px(P, dev.W, dev.D) + 0.5 - np.floor(lo)) * z - 0.5
        if np.abs(U).max() < 60000:
            cv2.polylines(o, [np.round(U * 16).astype(np.int32)], closed, col, t, cv2.LINE_AA, 4)

    nrm = dict(top=(0, 0, 1), front=(0, 1, 0), rear=(0, -1, 0), left=(-1, 0, 0), right=(1, 0, 0))
    for c in dev.sides:
        L = dev.side_lines(c)
        if visible(L[0][0], rep, dev, nrm[c["face"]]):
            for P, closed, col in L:
                ln(P, col, closed)
    for i, c in dev.items.items():
        if skip and re.fullmatch(skip, i):
            continue
        h = sweep[1] if sweep and sweep[0] == c["part"] else None
        R = dev.rings(c, h)
        if not visible(R[0], rep, dev, nrm[c["face"]]):
            continue
        ln(R[0], (0, 230, 255))
        if len(R) > 1:
            if c.get("profile_rz"):
                E, _ = hull_edges(R, None, dev.W, dev.D) if False else (None, None)
                U = np.vstack(R)
                V = px(U, dev.W, dev.D).astype(np.float32)
                k = cv2.convexHull(V, returnPoints=False).ravel()
                ln(U[k], (255, 0, 255))
            ln(R[-1], (255, 0, 255))
    if prints:
        for f, L in dev.prints.items():
            for p in L:
                x0, y0, x1, y1 = p["rect"]
                if f == "top":
                    P = [[x, y, dev.deck(y) + (p.get("level") or 0)] for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
                elif f in ("left", "right"):
                    P = [[float(dev.wall(f, z, 1.2)), y, z] for y, z in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
                else:
                    y = (
                        dev.D
                        if f == "front"
                        else next((c.get("face_y", 0) for c in dev.items.values() if c["face"] == "rear"), 0)
                    )
                    P = [[x0, y, y0], [x1, y, y0], [x1, y, y1], [x0, y, y1]]
                if visible(P, rep, dev, nrm[f]):
                    ln(P, (0, 220, 0))
    for g in flat:
        ln(
            np.array([[dev.panel if v == "panel" else v for v in t] for t in g["pts"]], float),
            (255, 200, 0),
            g.get("closed", True),
        )
    return o


def view(folder, raw, setup, name, out, a):
    dev = Device(folder)
    rep = json.load(open(f"{raw}/work/cam-{name}.json"))
    im = read(f"{raw}/{setup['picture']}")
    at = [float(v) for v in opt(a, "--at").split(",")]
    r = float(opt(a, "--span", 60)) / 2
    x, y = at[:2]
    z0 = at[2] if len(at) > 2 else dev.deck(y)
    X = np.array([[x + u, y + v, z0] for u in (-r, r) for v in (-r, r)])
    if "--wall" in a:
        X = np.array([[x + u, y, z0 + v] for u in (-r, r) for v in (-r / 2, r / 2)])
    if "--side" in a:
        X = np.array([[x, y + u, z0 + v] for u in (-r, r) for v in (-r / 2, r / 2)])
    q = camera(rep)(X, dev.W, dev.D)
    lo, hi = np.maximum(np.floor(q.min(0)), 0), np.minimum(np.ceil(q.max(0)), im.shape[1::-1])
    part, _, vs = opt(a, "--sweep", "").partition("=")
    vs = [float(v) for v in vs.split(",")] if vs else [None]
    cols = min(len(vs), 3)
    z = max(0.5, float(opt(a, "--width", 1500)) / cols / (hi - lo).max())
    T = []
    for v in vs:
        o = draw(
            im,
            rep,
            dev,
            lo,
            hi,
            z,
            (part, v) if v is not None else None,
            "--noprint" not in a,
            setup.get("flat", []) if "--flat" in a else [],
            opt(a, "--skip"),
        )
        if v is not None:
            cv2.rectangle(o, (0, 0), (110, 22), (255, 255, 255), -1)
            cv2.putText(o, f"h = {v:g}", (5, 16), 0, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        T.append(cv2.copyMakeBorder(o, 0, 6, 0, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255)))
    T += [np.full_like(T[0], 255)] * (-len(T) % cols)
    cv2.imwrite(out, np.vstack([np.hstack(T[i : i + cols]) for i in range(0, len(T), cols)]), [1, 92])


def rectify(folder, raw, setup, name, out, a):
    """one flat face seen straight on, with a mm ruler: plane is top:z, slope, left, right, front:y, rear:y; region a0,b0,a1,b1 in mm"""
    dev = Device(folder)
    rep = json.load(open(f"{raw}/work/cam-{name}.json"))
    im = read(f"{raw}/{setup['picture']}")
    plane, _, v = opt(a, "--plane").partition(":")
    a0, b0, a1, b1 = map(float, opt(a, "--region").split(","))
    k = float(opt(a, "--ppmm", 20))
    n, m = int((a1 - a0) * k), int((b1 - b0) * k)
    A, B = np.meshgrid(a0 + (np.arange(n) + 0.5) / k, b0 + (np.arange(m) + 0.5) / k)
    A, B = A.ravel(), B.ravel()
    c = np.full_like(A, float(v) if v else 0)
    up = plane in ("left", "right", "front", "rear")
    if up:
        B = b0 + b1 - B  # z grows upward in the output
    X = dict(
        top=lambda: np.c_[A, B, c],
        slope=lambda: np.c_[A, B, np.array([dev.deck(v) for v in B]) + c],
        left=lambda: np.c_[A, c, B][:, [1, 0, 2]],
        right=lambda: np.c_[A, c + dev.W, B][:, [1, 0, 2]],
        front=lambda: np.c_[A, c, B],
        rear=lambda: np.c_[A, c, B],
    )[plane]()
    U = camera(rep)(X, dev.W, dev.D).astype(np.float32).reshape(m, n, 2)
    o = cv2.remap(im, U[..., 0], U[..., 1], cv2.INTER_CUBIC, borderValue=(255, 255, 255))
    flip = plane in ("rear", "left") and "--mirror" in a
    if flip:
        o = o[:, ::-1]
    g = float(opt(a, "--grid", 5))
    if "--clean" not in a:
        o = o.copy()
        X0 = math.ceil(a0 / g) * g
        for i in range(int((a1 - X0) / g) + 1):
            x = X0 + i * g
            u = int((x - a0) * k)
            u = n - 1 - u if flip else u
            big = abs(x / (2 * g) - round(x / (2 * g))) < 1e-6
            cv2.line(o, (u, 0), (u, m if big else 6), (0, 200, 200) if big else (0, 255, 255), 1)
            if big:
                cv2.putText(o, f"{x:g}", (u + 2, 11), 0, 0.4, (0, 255, 255), 1, cv2.LINE_AA)
        Y0 = math.ceil(b0 / g) * g
        for i in range(int((b1 - Y0) / g) + 1):
            y = Y0 + i * g
            w = int((b1 - y) * k) if up else int((y - b0) * k)
            big = abs(y / (2 * g) - round(y / (2 * g))) < 1e-6
            cv2.line(o, (0, w), (n if big else 6, w), (0, 200, 200) if big else (0, 255, 255), 1)
            if big:
                cv2.putText(o, f"{y:g}", (2, w - 2), 0, 0.4, (0, 255, 255), 1, cv2.LINE_AA)
    cv2.imwrite(out, o, [1, 94])
    return o


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 5 or a[0] not in ("solve", "view", "heights", "rectify"):
        raise SystemExit(__doc__)
    mode, folder, raw, setf, name = a[:5]
    setup = json.load(open(setf))[name]
    if mode == "solve":
        rep = solve(folder, raw, setup, name)
        dev = Device(folder)
        im = read(f"{raw}/{setup['picture']}")
        z = max(1, min(4, round(3000 / im.shape[1])))
        os.makedirs(f"{raw}/overlays", exist_ok=True)
        cv2.imwrite(f"{raw}/overlays/{name}.jpg", draw(im, rep, dev, z=z), [1, 88])
    elif mode == "rectify":
        rectify(folder, raw, setup, name, a[5], a[6:])
    elif mode == "heights":
        sweep_heights(
            folder,
            raw,
            setup,
            name,
            a[5].split(","),
            float(opt(a, "--lo", 0)),
            float(opt(a, "--hi", 4)),
            int(opt(a, "--sign", -1)),
        )
    else:
        view(folder, raw, setup, name, a[5], a[6:])
