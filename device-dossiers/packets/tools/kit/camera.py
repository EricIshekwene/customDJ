"""Solve a picture's camera by itself and measure heights from it.

  camera.py box   <straight-on picture>                         find the body box in px (check it against the picture)
  camera.py flat  <packet folder> <straight-on picture> <x0,y0,x1,y1> <out.json> [--overlay out.jpg]
                                                                lay the measured layout on the picture: is every control where we say?
  camera.py solve <packet folder> <straight-on picture> <x0,y0,x1,y1> <angled picture> <out.json> [--overlay out.jpg]
                                                                match the two pictures, solve the camera, check every height
  camera.py points <packet folder> <picture> <points.json> <out.json>
                                                                solve from marks read by hand: a list of [[x, y, z], [px, py]],
                                                                x and y as on the top face, z above the desk; 6 or more, not all
                                                                at one height; good to about 0.5 mm
  camera.py dots <packet folder> <picture> <points.json> <out.json>
                                                                turntables: starts from the same hand marks, then finds the
                                                                strobe dots of the platter by itself and solves on hundreds of
                                                                them; good to about 0.05 mm. Works on any angled picture.
  camera.py look <packet folder> <camera.json> <picture> <x,y,z | x,y,+h | x,y> <out.jpg> [--span 120] [--zoom 8] [--bright 2]
                                                                one place of the device enlarged, with the picture's own pixel
                                                                numbers on a grid: to read marks from by eye
  camera.py meet <packet folder> <marks.json>                   the same mark in two solved pictures gives its x, y and z, also
                                                                for pieces no drawing shows; 0.05 mm on printed letters and dots,
                                                                0.1 to 0.2 mm on corners read by eye. marks.json:
                                                                {"pictures": {"A": ["cam-a.json", "a.png"], "B": [...]},
                                                                 "marks": [{"name": "tip of the lever", "A": [2540, 1010], "B": [2480, 512]},
                                                                           {"name": "edge of the plate", "A": [2811, 1144], "z": 87.0}]}
                                                                One picture is enough where one number is known: "x", "y" or "z",
                                                                or "round": [x, y, radius] for a mark on an upright round side.
                                                                "spot": 7 moves a mark to the middle of the bright spot within
                                                                7 px (-7: dark spot): use it for letters and dots.

Sloping tops (P.slope in the packet): places on the straight-on picture count in plan. flat and solve take --seen above (the picture
looks straight down on the desk) or --seen panel (it looks square onto the slope); without it the depth of the box decides, and
the choice is printed. In points and marks a place on the top face can be given as [x, y], and one h mm above it as [x, y, "+h"].

How: a straight-on picture gives x and y in mm for every mark on it. The same marks are found in the angled picture (SIFT), each
one gets the height of the control it lies on (from dossier.json), and one camera is fitted to all of them. A fifth of the marks is
kept out and used as the test. Then each control's height is fitted again from its own marks: that is a second, independent
reading of h. Works best when both pictures are the maker's renders. Read-only on the packet."""

import sys, json, math, os
import numpy as np, cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slope import Top


def opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def read(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if im is None:
        raise SystemExit(f"cannot open {p}")
    if im.ndim == 2:
        im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if im.shape[2] == 4:
        a = im[:, :, 3:4].astype(np.uint16)
        im = ((im[:, :, :3].astype(np.uint16) * a + 255 * (255 - a)) // 255).astype(np.uint8)
    return im


def box(p):
    im, raw = read(p), cv2.imread(p, cv2.IMREAD_UNCHANGED)
    g = im.astype(int)
    bg = np.median(np.r_[g[:4].reshape(-1, 3), g[-4:].reshape(-1, 3)], 0)
    d = np.abs(g - bg).sum(2) > 40
    if raw.ndim == 3 and raw.shape[2] == 4 and (raw[..., 3] < 250).mean() > 0.01:
        d = raw[..., 3] > 250  # cut out by the maker: a half see-through shadow does not count
    h, w = d.shape
    c = np.where(d.mean(0) > 0.3 * d.mean(0).max())[0]
    r = np.where(d.mean(1) > 0.5 * d.mean(1).max())[0]
    print(f"{c[0]},{r[0]},{c[-1] + 1},{r[-1] + 1}  of {w} x {h}   width/depth {(c[-1] - c[0] + 1) / (r[-1] - r[0] + 1):.4f}")


def heights(d):
    H = d["body"]["measured"]["top_face_above_desk_mm"]
    H = H["v"] if isinstance(H, dict) else H
    out = []
    for c in d["top_panel"]["controls"]:
        h = c.get("h") or (c.get("cap") or {}).get("h") or 0
        if c["type"] in ("display", "led_meter"):
            h = c.get("raise_mm") or c.get("h") or 0
        r = (c.get("top_dia") or c.get("dia") or 0) / 2
        cap = c["cap"] if isinstance(c.get("cap"), dict) else {}
        w, e = (r, r) if r else (cap.get("w", c.get("w", 0)) / 2, cap.get("d", c.get("d", 0)) / 2)
        if c.get("orientation") == "horizontal" and not r and cap:  # the piece of such a cap is turned by 90 degrees
            w, e = e, w
        out.append(
            (
                c["id"],
                c.get("part", c["type"]),
                c["x"],
                c["y"],
                w,
                e,
                bool(r),
                h,
                max(w, (c.get("dia") or c.get("skirt_dia") or 0) / 2),
            )
        )
    return H, out


def zmap(P, top, L, seen="above"):
    """the point of the unit behind every place of the straight-on picture, its owner, and the way it moves when the piece is higher: inside
    the flat top of a control, on the panel, or on the side of a piece (dropped)"""
    X = np.c_[P, [top.z(y) for y in P[:, 1]]].astype(float)
    way = np.tile([0.0, 0.0, 1.0], (len(P), 1))
    own = np.array([""] * len(P), dtype=object)
    bad = np.zeros(len(P), bool)
    for i, part, x, y, w, e, rnd, h, full in L:
        c, s = math.cos(top.angle(y)), math.sin(top.angle(y))
        mid = y + (h * s if seen == "above" else 0.0)  # where its flat top shows on the picture
        dx, dy = np.abs(P[:, 0] - x), np.abs(P[:, 1] - mid) / c
        foot = np.abs(P[:, 1] - y) / c
        r = np.hypot(dx, dy)
        inn = r < 0.9 * w if rnd else (dx < 0.85 * w) & (dy < 0.85 * e)
        near = (
            (r < max(full, w) + 0.5) | (np.hypot(dx, foot) < max(full, w) + 0.5)
            if rnd
            else (dx < w + 0.4) & ((dy < e + 0.4) | (foot < e + 0.4))
        )
        v = (P[inn, 1] - mid) / c
        X[inn, 1], X[inn, 2] = y + v * c + h * s, top.z(y) - v * s + h * c
        way[inn] = (0.0, 0.0, 1.0 / c) if seen == "above" else (0.0, s, c)
        own[inn] = i
        bad |= near & ~inn
    return X, own, bad, way


def seen_from(a, top, W, D, bx):
    """does the straight-on picture of a sloping unit look straight down (above) or square onto the panel? -> name, height / width scale"""
    if top.level:
        return "above", 1.0
    lean = max(top.runs, key=lambda r: r[1][0] - r[0][0])
    square = 1 / math.cos(top.angle((lean[0][0] + lean[1][0]) / 2))
    found = ((bx[3] - bx[1]) / D) / ((bx[2] - bx[0]) / W)
    pick = opt(a, "--seen") or ("above" if abs(found - 1) <= abs(found - square) else "panel")
    print(
        f"sloping top: the box is {100 * (found - 1):+.2f} % deeper than the plan; straight from above would be +0.00 %, square onto the panel {100 * (square - 1):+.2f} %: taken as seen from {'above' if pick == 'above' else 'square on'}"
    )
    return pick, 1.0 if pick == "above" else square


def project(q, X, wh):
    f, cx, cy = q[0] * wh[0], wh[0] / 2 + q[1] * wh[0], wh[1] / 2 + q[2] * wh[0]
    R = cv2.Rodrigues(q[3:6])[0]
    Y = X @ R.T + q[6:9] * 1000
    return np.c_[f * Y[:, 0] / Y[:, 2] + cx, f * Y[:, 1] / Y[:, 2] + cy]


def fit(X, U, wh, pp, q0=None, loss="soft_l1"):
    from scipy.optimize import least_squares

    best = None
    for f in ([q0[0]] if q0 is not None else np.geomspace(0.6, 25, 14)):
        if q0 is None:
            K = np.array([[f * wh[0], 0, wh[0] / 2], [0, f * wh[0], wh[1] / 2], [0, 0, 1]])
            ok, rv, tv = cv2.solvePnP(X, U, K, None, flags=cv2.SOLVEPNP_SQPNP)
            if not ok or tv[2] < 0:
                continue
            s = np.r_[f, 0, 0, rv.ravel(), tv.ravel() / 1000]
        else:
            s = q0
        idx = np.r_[0, 1, 2, 3:9] if pp else np.r_[0, 3:9]

        def res(v):
            q = s.copy()
            q[idx] = v
            r = (project(q, X, wh) - U).ravel()
            return np.r_[r, 40 * q[1:3]] if pp else r

        try:
            o = least_squares(res, s[idx], loss=loss, f_scale=1.5, x_scale=np.maximum(np.abs(s[idx]), 0.05), max_nfev=60)
        except ValueError:
            continue
        if best is None or o.cost < best[0]:
            q = s.copy()
            q[idx] = o.x
            best = (o.cost, q)
    return best[1]


def outline(q, n=64, full=True, top=None):
    """points along a piece's outline seen from above, and the outward direction at each"""
    if top and not top.level:
        P, N = outline(q, n, full)
        return np.c_[P[:, 0], q[3] + (P[:, 1] - q[3]) * math.cos(top.angle(q[3]))], N
    _, _, x, y, w, e, rnd, h, r = q
    if rnd:
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        N = np.c_[np.cos(t), np.sin(t)]
        return np.array([x, y]) + (r if full else w) * N, N
    m = max(3, n // 4)
    u = np.linspace(-0.85, 0.85, m)
    o, i = 0 * u, 0 * u + 1
    return (
        np.r_[np.c_[x + u * w, o + y - e], np.c_[o + x + w, y + u * e], np.c_[x - u * w, o + y + e], np.c_[o + x - w, y - u * e]],
        np.r_[np.c_[o, -i], np.c_[i, o], np.c_[o, i], np.c_[-i, o]],
    )


def flatfit(im, L, W, D, bx, verbose=True, top=None, deep=1.0):
    """fit the straight-on picture to the measured layout with one scale: px = origin + s * mm; then see how far each control is off"""
    from scipy.optimize import minimize

    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    hh, ww = g.shape
    x0, y0, x1, y1 = bx
    use = [q for q in L if q[4] > 0]
    O = [outline(q, top=top) for q in use]
    P = np.vstack([o[0] for o in O])
    N = np.vstack([o[1] for o in O])
    f = np.linspace(0.03, 0.97, 80)
    o1, i1 = 0 * f, 0 * f + 1
    E = np.r_[np.c_[f * W, o1], np.c_[f * W, o1 + D], np.c_[o1, f * D], np.c_[o1 + W, f * D]]
    EN = np.r_[np.c_[o1, -i1], np.c_[o1, i1], np.c_[-i1, o1], np.c_[i1, o1]]
    P, N = np.vstack([P, E]), np.vstack([N, EN])
    gid = np.r_[np.repeat(np.arange(len(O)), [len(o[0]) for o in O]), np.full(len(E), len(O))]
    cnt = np.bincount(gid)
    wt = np.r_[np.ones(len(O)), max(3, 0.15 * len(O))]

    def field(sig):
        b = cv2.GaussianBlur(g, (0, 0), sig)
        gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(b, cv2.CV_32F, 0, 1) / 8
        m = cv2.GaussianBlur(np.hypot(gx, gy), (0, 0), 12) + 1
        return gx / m, gy / m

    def strength(F, q, Q, M):
        U = (q[:2] + q[2] * Q * [1.0, deep]).astype(np.float32)
        a = cv2.remap(F[0], U[:, :1], U[:, 1:], 1).ravel()
        b = cv2.remap(F[1], U[:, :1], U[:, 1:], 1).ravel()
        return np.clip(a * M[:, 0] + b * M[:, 1], -4, 4)  # signed: an outline must sit on one kind of edge all the way round

    s0 = (y1 - y0) / D / deep
    q = np.array([(x0 + x1) / 2 - s0 * W / 2, y0, s0])
    for sig, rx, rs in ((2.5, 6, 0.008), (1.5, 2.5, 0.003), (0.9, 1.0, 0.001)):
        F = field(sig)
        score = lambda v: -float((np.abs(np.bincount(gid, strength(F, v, P, N)) / cnt) * wt).sum())
        mid = np.array([W / 2, D / 2 * deep])
        best = min(
            (
                (score(np.r_[q[:2] - ds * q[2] * mid + [a, b], q[2] * (1 + ds)]), a, b, ds)
                for a in np.linspace(-rx, rx, 9)
                for b in np.linspace(-rx, rx, 9)
                for ds in np.linspace(-rs, rs, 7)
            )
        )
        q = np.r_[q[:2] - best[3] * q[2] * mid + best[1:3], q[2] * (1 + best[3])]
        q = minimize(
            score,
            q,
            method="Nelder-Mead",
            options=dict(
                initial_simplex=[
                    q,
                    q + [rx / 4, 0, 0],
                    q + [0, rx / 4, 0],
                    q + [-rs / 4 * q[2] * W / 2, -rs / 4 * q[2] * D / 2, rs / 4 * q[2]],
                ],
                xatol=0.002,
                fatol=1e-6,
            ),
        ).x
    F = field(0.9)
    k = q[2]
    st = np.arange(-1.5, 1.51, 0.1)
    base, moved, weak = {}, {}, []
    for c, (Q, M) in zip(use, O):
        T = np.array([[abs(strength(F, q, Q + [a, b], M).mean()) for b in st] for a in st])
        i, j = np.unravel_index(T.argmax(), T.shape)
        pk = T[i, j]
        near = T[14:17, 14:17].max()
        if pk < 1.6 * np.median(T):
            weak.append(c[0])
            continue
        d = math.hypot(st[i], st[j]) if near < 0.8 * pk else min(0.15, math.hypot(st[i], st[j]))
        base[c[0]] = d
        if d > 0.5:
            moved[c[0]] = [round(float(st[i]), 1), round(float(st[j]), 1)]
    v = np.array(list(base.values()) or [9.0])
    res = dict(
        px_per_mm=round(float(k), 4),
        body_px=[round(float(t), 1) for t in (q[0], q[1], q[0] + k * W, q[1] + k * deep * D)],
        compared=len(base),
        within_half_mm=int((v <= 0.5).sum()),
        moved=moved,
        weak=weak,
    )
    if verbose:
        print(
            f"straight-on picture against the layout: {res['within_half_mm']} of {len(base)} pieces lie within 0.5 mm of their drawn place"
            + (
                f"; look at these, the outline may be drawn on another edge or the piece may be elsewhere (dx, dy in mm): {moved}"
                if moved
                else ""
            )
            + (f"; no clear edge on {len(weak)}" if weak else "")
        )
    return np.r_[q[:2], k, k * deep], res


def flat(a):
    d = json.load(open(f"{a[0]}/dossier.json"))
    W, D = d["top_panel"]["size_mm"]
    H, L = heights(d)
    top = Top.of(d)
    im = read(a[1])
    bx = list(map(float, a[2].split(",")))
    seen, deep = seen_from(a, top, W, D, bx)
    q, res = flatfit(im, L, W, D, bx, top=top, deep=deep)
    if not top.level:
        res["seen"] = seen
    json.dump(dict(picture=os.path.basename(a[1]), **res), open(a[3], "w"), indent=1)
    if "--overlay" in a:
        z = max(1, round(2600 / im.shape[1]))
        o = cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
        for c in L:
            cv2.polylines(
                o,
                [np.round((outline(c, 72, top=top)[0] * q[2:4] + q[0:2] + 0.5) * z).astype(np.int32)],
                True,
                (255, 0, 255),
                1,
                cv2.LINE_AA,
            )
        cv2.imwrite(opt(a, "--overlay"), o, [1, 88])


def solve(a):
    folder, flat, bx, ang, out = a[:5]
    d = json.load(open(f"{folder}/dossier.json"))
    W, D = d["top_panel"]["size_mm"]
    H, L = heights(d)
    top = Top.of(d)
    x0, y0, x1, y1 = map(float, bx.split(","))
    seen, deep = seen_from(a, top, W, D, (x0, y0, x1, y1))
    A, B = read(flat), read(ang)
    sb = min(1, 2400 / B.shape[1])
    B = cv2.resize(B, None, fx=sb, fy=sb, interpolation=cv2.INTER_AREA) if sb < 1 else B
    wh = (B.shape[1], B.shape[0])
    k = (x1 - x0) / W
    ky = (y1 - y0) / D
    if len(L) > 7:
        (x0, y0, k, ky), fl = flatfit(A, L, W, D, (x0, y0, x1, y1), top=top, deep=deep)
        y1, x1 = y0 + ky * D, x0 + k * W
    else:
        fl = None
    if abs(ky / k / deep - 1) > 0.012:
        print(
            f"warning: the straight-on picture is {100 * (ky / k - 1):+.1f} % off in depth: check the box or the picture is not straight on"
        )
    ga, gb = cv2.cvtColor(A, cv2.COLOR_BGR2GRAY), cv2.cvtColor(B, cv2.COLOR_BGR2GRAY)
    cl = cv2.createCLAHE(3, (8, 8))
    ga, gb = cl.apply(ga), cl.apply(gb)
    sift = cv2.SIFT_create(12000, contrastThreshold=0.02)
    ma = np.zeros_like(ga)
    ma[int(y0) : int(y1), int(x0) : int(x1)] = 255
    kb, db = sift.detectAndCompute(gb, None)
    mm = lambda p: np.c_[(p[:, 0] - x0) / k, (p[:, 1] - y0) / ky]
    best = (0, None)
    for tilt in (1, 1.6, 2.4):  # squeeze the straight-on picture the way an oblique view does, at several turns
        for ang_ in ([0] if tilt == 1 else range(0, 180, 30)):
            c, s = math.cos(math.radians(ang_)), math.sin(math.radians(ang_))
            h0, w0 = ga.shape
            M = np.array([[c, -s, 0], [s / tilt, c / tilt, 0]], float)
            q = M[:, :2] @ np.array([[0, w0, w0, 0], [0, 0, h0, h0]])
            M[:, 2] = -q.min(1)
            sz = tuple(int(v) for v in np.ceil(q.max(1) - q.min(1)))
            ka, da = sift.detectAndCompute(cv2.warpAffine(ga, M, sz, flags=cv2.INTER_AREA), cv2.warpAffine(ma, M, sz))
            if da is None or len(ka) < 20:
                continue
            m = [p for p, r in cv2.BFMatcher().knnMatch(da, db, k=2) if p.distance < 0.72 * r.distance]
            if len(m) < 12:
                continue
            Mi = cv2.invertAffineTransform(M)
            pa = np.array([ka[p.queryIdx].pt for p in m]) @ Mi[:, :2].T + Mi[:, 2]
            pb = np.array([kb[p.trainIdx].pt for p in m])
            Hm, inl = cv2.findHomography(pa, pb, cv2.USAC_MAGSAC, 6)
            if Hm is not None and inl.sum() > best[0]:
                best = (int(inl.sum()), Hm)
    if best[0] < 15:
        raise SystemExit(f"only {best[0]} matching marks: the pictures differ too much, mark points by hand with P.camera")
    Hm = best[1]
    big = 1.0
    X = U = None
    for turn in range(2):  # lay the straight-on picture onto the angled one and match again at close range
        wa = cv2.warpPerspective(ga, Hm, wh, flags=cv2.INTER_AREA)
        wm = cv2.warpPerspective(ma, Hm, wh)
        ka, da = sift.detectAndCompute(wa, cv2.erode(wm, np.ones((9, 9))))
        pa = np.array([q.pt for q in ka])
        pbk = np.array([q.pt for q in kb])
        m = []
        mt = cv2.BFMatcher().knnMatch(da, db, k=6)
        lim = 0.06 * wh[0]
        for L6 in mt:
            c = [q for q in L6 if np.hypot(*(pbk[q.trainIdx] - pa[q.queryIdx])) < lim]
            if c and c[0].distance < 260 and (len(c) == 1 or c[0].distance < 0.85 * c[1].distance):
                m.append(c[0])
        src = cv2.perspectiveTransform(
            pa[[q.queryIdx for q in m]].reshape(-1, 1, 2).astype(np.float64), np.linalg.inv(Hm)
        ).reshape(-1, 2)
        X, U = mm(src), pbk[[q.trainIdx for q in m]].astype(float)
        X, own, bad, way = zmap(X, top, L, seen)
        pan = (own == "") & ~bad
        if pan.sum() >= 12:
            Hp, inl = cv2.findHomography(src[pan], U[pan], cv2.USAC_MAGSAC, 2.5)
            Hm = Hp if Hp is not None else Hm
    keep = ~bad
    X, U, z, own, way = X[keep], U[keep], X[keep][:, 2], own[keep], way[keep] * [1, -1, 1]
    P3 = np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], z]
    rng = np.random.default_rng(1)
    test = rng.random(len(X)) < 0.2
    if (~test & (own == "")).sum() < 12:
        raise SystemExit(f"only {len(X)} matching marks: the pictures differ too much, mark points by hand with P.camera")
    q = fit(P3[~test & (own == "")][:2500], U[~test & (own == "")][:2500], wh, False)
    ok = np.hypot(*(project(q, P3, wh) - U).T) < 0.02 * wh[0]
    for lim in (12, 6, 3):
        q = fit(P3[ok & ~test], U[ok & ~test], wh, True, q)
        e = np.hypot(*(project(q, P3, wh) - U).T)
        ok = e < lim * wh[0] / 1800
    if ok.sum() < 20 or (ok & test).sum() < 4:
        raise SystemExit(f"{os.path.basename(ang)}: only {int(ok.sum())} marks agree: mark points by hand with P.camera")
    R = cv2.Rodrigues(q[3:6])[0]
    pos = -R.T @ q[6:9] * 1000
    mmpx = np.linalg.norm(pos) / (q[0] * wh[0])
    tp = ok & test
    res = dict(
        picture=os.path.basename(ang),
        straight_on=os.path.basename(flat),
        frame=[int(v) for v in wh],
        marks=int(ok.sum()),
        of=int(len(ok)),
        focal_px=round(float(q[0] * wh[0]), 1),
        centre_px=[round(float(wh[0] / 2 + q[1] * wh[0]), 1), round(float(wh[1] / 2 + q[2] * wh[0]), 1)],
        camera_position_mm=[round(float(v), 1) for v in pos],
        rotation=[[round(float(v), 6) for v in r] for r in R],
        mm_per_px=round(float(mmpx), 3),
        solve_px=round(float(e[ok & ~test].mean()), 2),
        test_px=round(float(e[tp].mean()), 2),
        test_marks=int(tp.sum()),
    )
    res["test_mm"] = round(res["test_px"] * res["mm_per_px"], 2)
    if "--marks" in a:
        json.dump(
            dict(
                x=[round(float(v), 2) for v in X[:, 0]],
                y=[round(float(v), 2) for v in X[:, 1]],
                z=[round(float(v - top.z(y)), 2) for v, y in zip(z, X[:, 1])],
                u=[[round(float(t), 1) for t in v] for v in U],
                r=[[round(float(t), 2) for t in v] for v in (project(q, P3, wh) - U)],
                ok=[bool(v) for v in ok],
            ),
            open(opt(a, "--marks"), "w"),
        )
    # heights, one control type at a time: slide z until the marks on that control fit
    part = {i: p for i, p, *_ in L}
    hh = {i: h for i, p, x, y, w, e_, r, h, f in L}
    rows = {}
    for p in sorted(set(part.values())):
        ids = [i for i in part if part[i] == p]
        s = np.isin(own, ids)
        n = int(s.sum())
        if n < 6:
            continue
        zz = np.linspace(-6, 6, 121)
        near = np.hypot(*(project(q, P3[s], wh) - U[s]).T) < 25
        Y, V, go = P3[s][near], U[s][near], way[s][near]
        if len(Y) < 6:
            continue
        cost = [np.median(np.hypot(*(project(q, Y + t * go, wh) - V).T)) for t in zz]
        b = int(np.argmin(cost))
        good = np.hypot(*(project(q, Y + zz[b] * go, wh) - V).T) < 2.5
        slope = np.hypot(*(project(q, Y + go, wh) - project(q, Y, wh)).T).mean()
        if good.sum() >= 6 and slope > 0.25:
            rows[p] = dict(
                h_packet=round(float(np.median([hh[i] for i in ids])), 2),
                h_picture=round(float(np.median([hh[i] for i in ids]) + zz[b]), 2),
                off=round(float(zz[b]), 2),
                marks=int(good.sum()),
                tol=round(float(max(0.15, 1.2 * cost[b] / slope)), 2),
            )
    res["heights"] = rows
    res["straight_on_fit"] = fl
    if not top.level:
        res["straight_on_seen"] = seen
    json.dump(res, open(out, "w"), indent=1)
    print(
        f"{res['picture']}: {res['marks']} of {res['of']} marks, solve {res['solve_px']} px, test {res['test_px']} px = {res['test_mm']} mm on {res['test_marks']} marks left out"
    )
    if rows:
        print(
            "   heights from marks on the piece: "
            + ", ".join(f"{p} {r['h_packet']:.2f} -> {r['h_picture']:.2f}+-{r['tol']:.2f}" for p, r in rows.items())
        )
    if "--overlay" in a:
        o = B.copy()
        T = lambda P: [
            tuple(int(round(v)) for v in p)
            for p in project(q, np.array([[x - W / 2, D / 2 - y, zz] for x, y, zz in P], float), wh)
        ]
        ln = lambda P, col, t=1: cv2.polylines(o, [np.array(T(P), np.int32)], True, col, t, cv2.LINE_AA)
        ln([(0, y, z_) for y, z_ in top.line] + [(W, y, z_) for y, z_ in top.line[::-1]], (0, 220, 255), 2)
        for i, p, x, y, w, e_, rnd, h, full in L:
            for hh_, col, r in ((0.0, (255, 200, 0), full), (h, (255, 0, 255), w)):
                ln(
                    (
                        [top.up(x, y, hh_, r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 6.2832, 41)]
                        if rnd
                        else [top.up(x, y, hh_, u, v) for u, v in ((-w, -e_), (w, -e_), (w, e_), (-w, e_))]
                    ),
                    col,
                )
        cv2.imwrite(opt(a, "--overlay"), o, [1, 88])


def result(q, wh, pic, X, U, test, how):
    """the camera in the form references.json takes"""
    e = np.hypot(*(project(q, X, wh) - U).T)
    R = cv2.Rodrigues(q[3:6])[0]
    pos = -R.T @ q[6:9] * 1000
    mmpx = np.linalg.norm(pos - X.mean(0)) / (q[0] * wh[0])
    res = dict(
        picture=os.path.basename(pic),
        how=how,
        frame=[int(v) for v in wh],
        marks=int(len(X)),
        focal_px=round(float(q[0] * wh[0]), 1),
        centre_px=[round(float(wh[0] / 2 + q[1] * wh[0]), 1), round(float(wh[1] / 2 + q[2] * wh[0]), 1)],
        camera_position_mm=[round(float(v), 1) for v in pos],
        rotation=[[round(float(v), 6) for v in r] for r in R],
        mm_per_px=round(float(mmpx), 4),
        solve_px=round(float(e[~test].mean()), 2),
        test_px=round(float(e[test].mean()), 2),
        test_marks=int(test.sum()),
    )
    res["test_mm"] = round(res["test_px"] * res["mm_per_px"], 3)
    return res


def spot3(top, p):
    """[x, y, z above the desk], [x, y] on the top face, or [x, y, '+h'] square above the top face"""
    if len(p) == 2 or isinstance(p[2], str):
        return top.up(float(p[0]), float(p[1]), float(p[2]) if len(p) > 2 else 0.0)
    return p


def by_hand(a):
    folder, pic, pts = a[:3]
    d = json.load(open(f"{folder}/dossier.json"))
    W, D = d["top_panel"]["size_mm"]
    im = read(pic)
    wh = (im.shape[1], im.shape[0])
    L = json.load(open(pts))
    X = np.array([[p[0] - W / 2, D / 2 - p[1], p[2]] for p in (spot3(Top.of(d), p) for p, _ in L)], float)
    U = np.array([u for _, u in L], float)
    if len(X) < 6:
        raise SystemExit("mark 6 points or more")
    q = fit(X, U, wh, False)
    return folder, pic, im, wh, W, D, X, U, q


def points(a):
    folder, pic, im, wh, W, D, X, U, q = by_hand(a)
    if len(X) >= 8:
        q = fit(X, U, wh, True, q)
    miss = np.hypot(*(project(q, X, wh) - U).T)
    left = []
    for i in range(len(X)):  # leave each mark out once: how far off would it have been?
        keep = np.arange(len(X)) != i
        r = fit(X[keep], U[keep], wh, False)
        left.append(float(np.hypot(*(project(r, X[i : i + 1], wh) - U[i : i + 1]).T)[0]))
    res = result(q, wh, pic, X, U, np.arange(len(X)) == int(np.argmax(miss)), "marks read by hand")
    res.update(solve_px=round(float(miss.mean()), 2), test_px=round(float(np.median(left)), 2), test_marks=len(X))
    res["test_mm"] = round(res["test_px"] * res["mm_per_px"], 3)
    json.dump(res, open(a[3], "w"), indent=1)
    print(
        f"{res['picture']}: {len(X)} hand marks, off by {np.round(miss, 1).tolist()} px, each left out once: {res['test_mm']} mm"
    )


def strobe(folder, W, D):
    """middle of the top of every strobe dot, in Blender axes, and its size"""
    parts = {p["id"]: p for p in json.load(open(f"{folder}/parts.json"))["parts"]}
    P, size = [], []
    for i in json.load(open(f"{folder}/assembly.json"))["instances"]:
        for r in (parts[i["part"]].get("profile") or {}).get("dots") or []:
            t = math.radians(r.get("lean_deg") or 0)
            w = np.radians((r.get("first_deg") or 0) + 360 * np.arange(r["count"]) / r["count"])
            far = r["r"] + (r.get("rise") or 0) * math.sin(t)
            z = i["z"] + r["z"] + (r.get("rise") or 0) * math.cos(t)
            P.append(np.c_[i["x"] + far * np.sin(w) - W / 2, D / 2 - i["y"] + far * np.cos(w), 0 * w + z])
            size += [r.get("top_dia") or r["dia"]] * r["count"]
    if not P:
        raise SystemExit("no piece of this packet has profile.dots")
    return np.vstack(P), np.array(size)


def dots(a):
    from scipy.optimize import minimize

    folder, pic, im, wh, W, D, X, U, q = by_hand(a)
    P, size = strobe(folder, W, D)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    hp = cv2.GaussianBlur(g, (0, 0), 1.5) - cv2.GaussianBlur(g, (0, 0), 12)

    def bright(v):
        u = project(v, P, wh).astype(np.float32)
        return float(np.clip(cv2.remap(hp, u[:, :1], u[:, 1:], 1), -40, 40).mean())

    reach = np.linspace(-0.008, 0.008, 25)
    q = max((q + np.r_[0, x, y, [0] * 6] for x in reach for y in reach), key=bright)
    unit = np.r_[0.01, 0.003, 0.003, 0.003, 0.003, 0.003, 0.002, 0.002, 0.01]
    o = minimize(lambda v: -bright(q + v * unit), np.zeros(9), method="Powell", options=dict(maxiter=6, xtol=0.02, ftol=0.001))
    q = q + o.x * unit
    for wide in (1.0, 0.8, 0.7, 0.7):
        uv = project(q, P, wh)
        a1, a2 = (np.hypot(*(project(q, P + s, wh) - uv).T) for s in ([1, 0, 0], [0, 1, 0]))
        S, C = [], []
        for i, (u, v) in enumerate(uv):
            r = int(max(5, wide * size[i] * max(a1[i], a2[i])))
            x0, y0 = int(u) - r, int(v) - r
            if x0 < 0 or y0 < 0 or x0 + 2 * r + 1 > wh[0] or y0 + 2 * r + 1 > wh[1]:
                continue
            w = g[y0 : y0 + 2 * r + 1, x0 : x0 + 2 * r + 1]
            lo, hi = np.percentile(w, 8), np.percentile(w, 96)
            if hi - lo < 50:
                continue
            n, lab, st, _ = cv2.connectedComponentsWithStats((w > (lo + hi) / 2).astype(np.uint8), connectivity=4)
            full, best = math.pi / 4 * size[i] ** 2 * a1[i] * a2[i], None
            for j in range(1, n):
                b, c, cw, ch, area = st[j]
                if b == 0 or c == 0 or b + cw == w.shape[1] or c + ch == w.shape[0] or not 0.3 * full < area < 2 * full:
                    continue
                yy, xx = np.nonzero(lab == j)
                k = w[yy, xx] - lo
                m = ((xx * k).sum() / k.sum() + x0, (yy * k).sum() / k.sum() + y0)
                off = math.hypot(m[0] - u, m[1] - v)
                if best is None or off < best[0]:
                    best = (off, m)
            if best and best[0] < 0.8 * r:
                S.append(i)
                C.append(best[1])
        if len(S) < 30:
            raise SystemExit(f"only {len(S)} dots found: check the hand marks, or the platter is turned in this picture")
        S, C = np.array(S), np.array(C)
        off = np.hypot(*(uv[S] - C).T)
        ok = off < max(3 * np.median(off), 1.5)
        S, C = S[ok], C[ok]
        test = np.arange(len(S)) % 5 == 0
        q = fit(P[S[~test]], C[~test], wh, True, q)
    res = result(q, wh, pic, P[S], C, test, "strobe dots of the platter found in the picture")
    json.dump(res, open(a[3], "w"), indent=1)
    print(
        f"{res['picture']}: {res['marks']} strobe dots, solve {res['solve_px']} px, test {res['test_px']} px = {res['test_mm']} mm on {res['test_marks']} dots left out"
    )
    if res["solve_px"] > 1:
        print("  more than 1 px: the platter may be turned in this picture, or the hand marks are off")


class Seen:
    """one solved picture: where does a point of the device lie on it, and which line of sight belongs to a pixel"""

    def __init__(self, cam, pic, W, D):
        c = json.load(open(cam))
        self.im, self.W, self.D = read(pic), W, D
        self.R, self.C = np.array(c["rotation"], float), np.array(c["camera_position_mm"], float)
        self.f, self.c, self.k = c["focal_px"], np.array(c["centre_px"], float), self.im.shape[1] / c["frame"][0]

    def at(self, x, y, z):
        v = self.R @ (np.array([x - self.W / 2, self.D / 2 - y, z]) - self.C)
        return (self.c + self.f * v[:2] / v[2]) * self.k

    def ray(self, px):
        u = (np.array(px, float) / self.k - self.c) / self.f
        v = self.R.T @ np.array([u[0], u[1], 1.0])
        v /= np.linalg.norm(v)
        return np.array([self.C[0] + self.W / 2, self.D / 2 - self.C[1], self.C[2]]), np.array([v[0], -v[1], v[2]])

    def spot(self, px, r):
        """middle of the bright (r > 0) or dark (r < 0) spot that lies nearest to the pixel"""
        n = abs(int(r))
        x0, y0 = int(round(px[0])) - n, int(round(px[1])) - n
        w = cv2.cvtColor(self.im, cv2.COLOR_BGR2GRAY)[y0 : y0 + 2 * n + 1, x0 : x0 + 2 * n + 1].astype(float)
        w = 255 - w if r < 0 else w
        lo, hi = np.percentile(w, 40), w.max()
        m = np.clip((w - lo - 0.25 * (hi - lo)) / max(0.75 * (hi - lo), 1), 0, 1)
        count, lab = cv2.connectedComponents((m > 0.02).astype(np.uint8), connectivity=4)
        yy, xx = np.mgrid[0 : m.shape[0], 0 : m.shape[1]]
        near = np.where(m > 0.6, np.hypot(xx - n, yy - n), 1e9)
        keep = m * (lab == lab[np.unravel_index(np.argmin(near), m.shape)])
        return [x0 + (keep * xx).sum() / keep.sum(), y0 + (keep * yy).sum() / keep.sum()]


def size_of(folder):
    return json.load(open(f"{folder}/dossier.json"))["top_panel"]["size_mm"]


def look(a):
    folder, cam, pic, place, out = a[:5]
    s = Seen(cam, pic, *size_of(folder))
    place = [v if v.startswith("+") else float(v) for v in place.split(",")]
    place = spot3(Top.of(json.load(open(f"{folder}/dossier.json"))), place)
    span, zoom, bright = int(opt(a, "--span", 120)), float(opt(a, "--zoom", 8)), float(opt(a, "--bright", 1))
    u, v = s.at(*place)
    h, w = s.im.shape[:2]
    x0, y0 = max(0, int(u - span / 2)), max(0, int(v - span * 0.36))
    x1, y1 = min(w, x0 + span), min(h, y0 + int(span * 0.72))
    if x1 - x0 < 8 or y1 - y0 < 8:
        raise SystemExit(f"that place is not in this picture (px {u:.0f}, {v:.0f} of {w} x {h})")
    im = cv2.resize(s.im[y0:y1, x0:x1], None, fx=zoom, fy=zoom, interpolation=cv2.INTER_CUBIC)
    im = np.clip(im.astype(float) * bright, 0, 255).astype(np.uint8)
    step = next(q for q in (5, 10, 20, 50, 100, 200, 500) if q * zoom >= 80)
    for q in range((x0 // step + 1) * step, x1, step):
        cv2.line(im, (int((q - x0) * zoom), 0), (int((q - x0) * zoom), im.shape[0]), (255, 160, 0), 1)
        cv2.putText(im, str(q), (int((q - x0) * zoom) + 3, 14), 0, 0.45, (0, 220, 255), 1, cv2.LINE_AA)
    for q in range((y0 // step + 1) * step, y1, step):
        cv2.line(im, (0, int((q - y0) * zoom)), (im.shape[1], int((q - y0) * zoom)), (255, 160, 0), 1)
        cv2.putText(im, str(q), (3, int((q - y0) * zoom) - 3), 0, 0.45, (0, 220, 255), 1, cv2.LINE_AA)
    cv2.imwrite(out, im, [1, 90])
    print(f"{out}: px {x0} to {x1} across, {y0} to {y1} down; the place asked for lies at {u:.1f}, {v:.1f}")


def meet(a):
    folder, marks = a[:2]
    W, D = size_of(folder)
    top = Top.of(json.load(open(f"{folder}/dossier.json")))
    L = json.load(open(marks))
    seen = {k: Seen(cam, pic, W, D) for k, (cam, pic) in L["pictures"].items()}
    rows = []
    for m in L["marks"]:
        r = m.get("spot", L.get("spot"))
        px = {k: seen[k].spot(m[k], r) if r else m[k] for k in seen if k in m}
        rays = [seen[k].ray(q) for k, q in px.items()]
        given = [k for k in ("x", "y", "z") if k in m]
        if len(rays) >= 2:  # the point nearest to all lines of sight
            M = [np.eye(3) - np.outer(d, d) for _, d in rays]
            P = np.linalg.solve(sum(M), sum(q @ c for q, (c, _) in zip(M, rays)))
            miss = max(float(np.linalg.norm(q @ (P - c))) for q, (c, _) in zip(M, rays))
            apart = math.degrees(math.acos(min(1.0, abs(float(rays[0][1] @ rays[1][1])))))
            note = f"miss {miss:.2f}" + ("  WEAK: both pictures look from nearly the same side" if apart < 8 else "")
        elif rays and "round" in m:
            (c, d), (cx, cy, rad) = rays[0], m["round"]
            o = c[:2] - np.array([cx, cy])
            q2, q1, q0 = d[:2] @ d[:2], 2 * o @ d[:2], o @ o - rad * rad
            if q1 * q1 < 4 * q2 * q0:
                print(f"  {m['name']}: this line of sight passes beside the round side")
                continue
            P = c + (-q1 - math.sqrt(q1 * q1 - 4 * q2 * q0)) / (2 * q2) * d
            turn = math.degrees(math.atan2(P[0] - cx, cy - P[1])) % 360
            note = f"on the round side, {turn:.2f} degrees from the rear edge, clockwise seen from above"
        elif rays and given:
            (c, d), i = rays[0], "xyz".index(given[0])
            P, note = c + (m[given[0]] - c[i]) / d[i] * d, f"{given[0]} given"
        else:
            print(f"  {m['name']}: needs two pictures, or one picture and x, y, z or round")
            continue
        rows.append(dict(name=m["name"], x=round(float(P[0]), 2), y=round(float(P[1]), 2), z=round(float(P[2]), 2)))
        if not top.level:
            foot, h = top.under(P[1], P[2])
            rows[-1].update(foot_y=round(foot, 2), h=round(h, 2))
            note = f"= foot y {foot:.2f} on the top face, h {h:.2f}   {note}"
        print(f"  {m['name'][:40]:40s} x {P[0]:8.2f}  y {P[1]:8.2f}  z {P[2]:8.2f}   {note}")
    if opt(a, "--out"):
        json.dump(rows, open(opt(a, "--out"), "w"), indent=1)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    commands = {
        "box": lambda a: box(a[0]),
        "flat": flat,
        "solve": solve,
        "points": points,
        "dots": dots,
        "look": look,
        "meet": meet,
    }
    if sys.argv[1] not in commands:
        raise SystemExit(__doc__)
    commands[sys.argv[1]](sys.argv[2:])
