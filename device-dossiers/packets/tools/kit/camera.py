"""Solve a picture's camera by itself and measure heights from it.

  camera.py box   <straight-on picture>                         find the body box in px (check it against the picture)
  camera.py flat  <packet folder> <straight-on picture> <x0,y0,x1,y1> <out.json> [--overlay out.jpg]
                                                                lay the measured layout on the picture: is every control where we say?
  camera.py solve <packet folder> <straight-on picture> <x0,y0,x1,y1> <angled picture> <out.json> [--overlay out.jpg]
                                                                match the two pictures, solve the camera, check every height

How: a straight-on picture gives x and y in mm for every mark on it. The same marks are found in the angled picture (SIFT), each
one gets the height of the control it lies on (from dossier.json), and one camera is fitted to all of them. A fifth of the marks is
kept out and used as the test. Then each control's height is fitted again from its own marks: that is a second, independent
reading of h. Works best when both pictures are the maker's renders. Read-only on the packet."""

import sys, json, math, os
import numpy as np, cv2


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
    im = read(p)
    g = im.astype(int)
    bg = np.median(np.r_[g[:4].reshape(-1, 3), g[-4:].reshape(-1, 3)], 0)
    d = np.abs(g - bg).sum(2) > 40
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


def zmap(P, H, L):
    """height and owner of a panel position: inside the flat top of a control, on the panel, or on a slope (dropped)"""
    z = np.full(len(P), H)
    own = np.array([""] * len(P), dtype=object)
    bad = np.zeros(len(P), bool)
    for i, part, x, y, w, e, rnd, h, full in L:
        dx, dy = np.abs(P[:, 0] - x), np.abs(P[:, 1] - y)
        r = np.hypot(dx, dy)
        inn = r < 0.9 * w if rnd else (dx < 0.85 * w) & (dy < 0.85 * e)
        near = r < max(full, w) + 0.5 if rnd else (dx < w + 0.4) & (dy < e + 0.4)
        z[inn] = H + h
        own[inn] = i
        bad |= near & ~inn
    return z, own, bad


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


def outline(q, n=64, full=True):
    """points along a piece's outline seen from above, and the outward direction at each"""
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


def flatfit(im, L, W, D, bx, verbose=True):
    """fit the straight-on picture to the measured layout with one scale: px = origin + s * mm; then see how far each control is off"""
    from scipy.optimize import minimize

    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    hh, ww = g.shape
    x0, y0, x1, y1 = bx
    use = [q for q in L if q[4] > 0]
    O = [outline(q) for q in use]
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
        U = (q[:2] + q[2] * Q).astype(np.float32)
        a = cv2.remap(F[0], U[:, :1], U[:, 1:], 1).ravel()
        b = cv2.remap(F[1], U[:, :1], U[:, 1:], 1).ravel()
        return np.clip(a * M[:, 0] + b * M[:, 1], -4, 4)  # signed: an outline must sit on one kind of edge all the way round

    s0 = (y1 - y0) / D
    q = np.array([(x0 + x1) / 2 - s0 * W / 2, y0, s0])
    for sig, rx, rs in ((2.5, 6, 0.008), (1.5, 2.5, 0.003), (0.9, 1.0, 0.001)):
        F = field(sig)
        score = lambda v: -float((np.abs(np.bincount(gid, strength(F, v, P, N)) / cnt) * wt).sum())
        mid = np.array([W / 2, D / 2])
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
        body_px=[round(float(t), 1) for t in (q[0], q[1], q[0] + k * W, q[1] + k * D)],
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
    return np.r_[q[:2], k, k], res


def flat(a):
    d = json.load(open(f"{a[0]}/dossier.json"))
    W, D = d["top_panel"]["size_mm"]
    H, L = heights(d)
    im = read(a[1])
    q, res = flatfit(im, L, W, D, list(map(float, a[2].split(","))))
    json.dump(dict(picture=os.path.basename(a[1]), **res), open(a[3], "w"), indent=1)
    if "--overlay" in a:
        z = max(1, round(2600 / im.shape[1]))
        o = cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
        for c in L:
            cv2.polylines(
                o,
                [np.round((outline(c, 72)[0] * q[2:4] + q[0:2] + 0.5) * z).astype(np.int32)],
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
    x0, y0, x1, y1 = map(float, bx.split(","))
    A, B = read(flat), read(ang)
    sb = min(1, 2400 / B.shape[1])
    B = cv2.resize(B, None, fx=sb, fy=sb, interpolation=cv2.INTER_AREA) if sb < 1 else B
    wh = (B.shape[1], B.shape[0])
    k = (x1 - x0) / W
    ky = (y1 - y0) / D
    if len(L) > 7:
        (x0, y0, k, ky), fl = flatfit(A, L, W, D, (x0, y0, x1, y1))
        y1, x1 = y0 + ky * D, x0 + k * W
    else:
        fl = None
    if abs(ky / k - 1) > 0.012:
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
        z, own, bad = zmap(X, H, L)
        pan = (own == "") & ~bad
        if pan.sum() >= 12:
            Hp, inl = cv2.findHomography(src[pan], U[pan], cv2.USAC_MAGSAC, 2.5)
            Hm = Hp if Hp is not None else Hm
    keep = ~bad
    X, U, z, own = X[keep], U[keep], z[keep], own[keep]
    P3 = np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], z]
    rng = np.random.default_rng(1)
    test = rng.random(len(X)) < 0.2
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
                z=[round(float(v - H), 2) for v in z],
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
        Y, V = P3[s][near], U[s][near]
        if len(Y) < 6:
            continue
        cost = [np.median(np.hypot(*(project(q, Y + [0, 0, t], wh) - V).T)) for t in zz]
        b = int(np.argmin(cost))
        good = np.hypot(*(project(q, Y + [0, 0, zz[b]], wh) - V).T) < 2.5
        slope = np.hypot(*(project(q, Y + [0, 0, 1.0], wh) - project(q, Y, wh)).T).mean()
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
        ln([(0, 0, H), (W, 0, H), (W, D, H), (0, D, H)], (0, 220, 255), 2)
        for i, p, x, y, w, e_, rnd, h, full in L:
            for zz, col, r in ((H, (255, 200, 0), full), (H + h, (255, 0, 255), w)):
                ln(
                    (
                        [(x + r * math.cos(t), y + r * math.sin(t), zz) for t in np.linspace(0, 6.2832, 41)]
                        if rnd
                        else [(x - w, y - e_, zz), (x + w, y - e_, zz), (x + w, y + e_, zz), (x - w, y + e_, zz)]
                    ),
                    col,
                )
        cv2.imwrite(opt(a, "--overlay"), o, [1, 88])


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    {"box": lambda a: box(a[0]), "flat": flat, "solve": solve}[sys.argv[1]](sys.argv[2:])
