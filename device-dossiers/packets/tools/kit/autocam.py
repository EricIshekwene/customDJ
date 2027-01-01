"""autocam.py <packet> <photo> <out.json> [--draw top.json] [--scale 1.0] [--add dx,dy] [--z on_desk] id=u,v id=u,v x,y=u,v x,y,z=u,v ...
Camera of a photo from four or more rough marks: every filled mark of the line drawing (or print outline of the packet) and every flat key is then
looked for where the camera expects it, so lit and unlit pictures both work. Every fourth mark is kept out of the solution and tests it.
--scale and --add: the marks were read on a crop (u = mark/scale + add). Good for drawings and photos whose look differs too much for camera.py solve.
"""

import sys, json, os, cv2, numpy as np, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import camera as C
from match import match


def main(a):
    o = {"--scale": "1", "--add": "0,0"}
    for k in ("--draw", "--scale", "--add", "--skip"):
        if k in a:
            i = a.index(k)
            o[k] = a[i + 1]
            del a[i : i + 2]
    folder, pic, out, *seeds = a
    d = json.load(open(folder + "/dossier.json"))
    W, D = d["top_panel"]["size_mm"]
    top = C.Top.of(d)
    H, L = C.heights(d)
    im = C.read(pic)
    wh = (im.shape[1], im.shape[0])
    place = {l[0]: (l[2], l[3], top.z(l[3]) + l[7]) for l in L}
    w3 = lambda p: [p[0] - W / 2, D / 2 - p[1], p[2]]
    add = np.array([float(v) for v in o["--add"].split(",")])
    X, U = [], []
    for s in seeds:
        k, v = s.split("=")
        p = place.get(k) or [float(q) for q in k.split(",")]
        X.append(w3(p if len(p) == 3 else (p[0], p[1], top.z(p[1]))))
        U.append(np.array([float(q) for q in v.split(",")]) / float(o["--scale"]) + add)
    X, U = np.array(X, float), np.array(U, float)
    S = (X, U)
    q = C.fit(X, U, wh, False)
    e = np.hypot(*(C.project(q, X, wh) - U).T)
    print("marks by hand, off by px:", dict(zip([s.split("=")[0] for s in seeds], e.round(1).tolist())))
    F = []
    if "--draw" in o:
        f = json.load(open(o["--draw"]))["features"]
        for f in f.values() if isinstance(f, dict) else f:
            if (
                f.get("pts")
                and f.get("closed")
                and f.get("fill")
                and 1 < max(f["w"], f["h"]) < 17
                and min(f["w"], f["h"]) > 0.25
                and 0 < f["x"] < W
                and 0 < f["y"] < D
            ):
                F.append((f["id"], f["pts"], top.z(f["y"])))
    else:
        for i, p in enumerate(d["top_panel"]["panels_and_prints"]):
            for j, r in enumerate(p.get("outlines") or []):
                r = np.array(r if len(r) > 2 else [[0, 0]] * 3, float)
                if 1 < np.ptp(r, 0).max() < 17 and np.ptp(r, 0).min() > 0.25:
                    F.append((f"p{i}.{j}", r.tolist(), top.z(r[:, 1].mean()) + (p.get("level") or 0)))
    for i, part, x, y, w, e_, rnd, h, full in L:
        if h < 4 and w > 1 and e_ > 1:
            t = np.linspace(0, 2 * np.pi, 40, endpoint=False)
            F.append(
                (
                    i,
                    (
                        np.c_[x + w * np.cos(t), y + e_ * np.sin(t)]
                        if rnd
                        else np.array([[x - w, y - e_], [x + w, y - e_], [x + w, y + e_], [x - w, y + e_]])
                    ).tolist(),
                    top.z(y) + h,
                )
            )
    bad = set(o.get("--skip", "").split(","))
    F = [f for f in F if f[0] not in bad]
    t = tempfile.mktemp(suffix=".png")
    k = 2.0
    cv2.imwrite(t, cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC))
    dist = np.linalg.norm(q[6:9]) * 1000
    ppm = q[0] * wh[0] / dist  # picture points per mm
    json.dump(dict(px_per_mm=k, pad_mm=0, source_px_per_mm=1.0), open(t + ".json", "w"))
    how_far = max(4.0, min(3 * np.median(e), 6 * ppm))
    for n, reach in enumerate((how_far, max(3.0, how_far / 2), max(2.5, 1.2 * ppm), max(2.5, 1.2 * ppm))):
        objs, P3 = [], {}
        for i, p, z in F:
            p = np.array(p, float)
            u = C.project(q, np.array([w3((x, y, z)) for x, y in p]), wh)
            if (
                u.min() < 4
                or u[:, 0].max() > wh[0] - 4
                or u[:, 1].max() > wh[1] - 4
                or np.ptp(u, 0).max() < 4
                or np.ptp(u, 0).min() < 1.2
            ):
                continue
            objs.append(dict(id=i, polys=[u.tolist()]))
            c = (p.min(0) + p.max(0)) / 2
            P3[i] = w3((*c, z))
        r = match(t, objs, search=reach, scales=(1.0,), margin=2.0, soft=0.7)
        K = [b["id"] for b in objs if r.get(b["id"]) and r[b["id"]]["score"] > (0.62, 0.66, 0.7, 0.7)[n]]
        if len(K) < 8:
            print("only", len(K), "marks found")
            return 1
        X = np.array([P3[i] for i in K])
        U = C.project(q, X, wh) + np.array([(r[i]["dx"], r[i]["dy"]) for i in K])
        keep = np.ones(len(K), bool)
        for lim in (reach * 0.7, 2.5, 1.6, 1.6):
            q = C.fit(X[keep], U[keep], wh, n > 0, q)
            m = np.hypot(*(C.project(q, X, wh) - U).T)
            keep = m < max(lim, 2.2 * np.median(m[keep]))
            if keep.sum() < 8:
                break
        print(f"round {n + 1}: looked for {len(objs)}, found {len(K)}, agree {keep.sum()}, off by {m[keep].mean():.2f} px")
    K = [i for i, b in zip(K, keep) if b]
    X, U = X[keep], U[keep]
    test = np.arange(len(K)) % 4 == 3
    q = C.fit(X[~test], U[~test], wh, True, q)
    res = C.result(q, wh, pic, X, U, test, "marks of the drawing and keys found on the photo")
    json.dump(res, open(out, "w"), indent=1)
    v = cv2.resize(im, None, fx=2, fy=2)
    for i, p, z in F:
        cv2.polylines(
            v,
            [np.int32(2 * C.project(q, np.array([w3((x, y, z)) for x, y in p]), wh))],
            True,
            (0, 255, 0) if i in K else (0, 0, 255),
            1,
            cv2.LINE_AA,
        )
    cv2.imwrite(out.replace(".json", "-check.jpg"), v)
    print(
        {
            k: res[k]
            for k in ("marks", "focal_px", "centre_px", "camera_position_mm", "mm_per_px", "solve_px", "test_px", "test_mm")
        }
    )


sys.exit(main(sys.argv[1:]))
