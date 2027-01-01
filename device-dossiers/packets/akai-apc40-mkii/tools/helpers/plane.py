"""solve a camera on the white printing of the top face: the letters of the guide's vector drawing are laid on the photo, word by word, and
moved until they fit; then focal length, picture middle, place and lens bend (k1) are fitted to all words. plane.py <picture> <start> <out.json> [fix]
start: a camera json, or a json with [[[x, y], [px, py]], ...] of 4 or more marks on the top face; fix: 'c' keeps the picture middle in the middle
"""

import json, sys, os, math
import numpy as np, cv2
from scipy.optimize import least_squares

R0 = "/home/user/raw/akai-apc40-mkii"
PK = "/home/user/packets/akai-apc40-mkii"
pic, start, out = sys.argv[1:4]
fixc = "c" in sys.argv[4:]
nok = "k" not in sys.argv[4:]
W, D = 424.0, 253.0
Ht = json.load(open(PK + "/dossier.json"))["body"]["measured"]["top_face_above_desk_mm"]["v"]
im = cv2.imread(pic, 0)
h, w = im.shape
draw = 255 - cv2.imread(R0 + "/work/p4hi-04.png", 0)
ox, oy = 48.40 * 1025 / 72, 73.73 * 1025 / 72
S = 1.0 / 1.42358 * 1025 / 72
P = [
    p
    for p in json.load(open(PK + "/dossier.json"))["top_panel"]["panels_and_prints"]
    if p.get("kind") in ("printed_text", "printed_icon") and (p.get("color") == "#e6e8ec") and not p.get("on")
]
rects = []
for p in P:
    for r in p.get("line_rects") or [p["rect"]]:
        rects.append(r)
rects += [
    [291, 28.5, 295.5, 36],
    [291, 74, 295.5, 81.6],
    [260.5, 6.5, 265.3, 14],
    [260.5, 29, 265.3, 36.4],
    [322.9, 46.6, 330, 51],
    [408, 46.6, 415.4, 51],
    [291, 83.7, 298, 88.2],
    [408, 83.7, 415.5, 88.2],
]
FP = 10.0 if "f2" in sys.argv[4:] else 0.0


def proj(q, X):
    f, cx, cy, k1 = q[0] * w, w / 2 + q[1] * w, h / 2 + q[2] * w, q[9]
    Y = X @ cv2.Rodrigues(q[3:6])[0].T + q[6:9] * 1000
    u = Y[:, :2] / Y[:, 2:]
    r2 = (u**2).sum(1, keepdims=True) * q[0] ** 2 * 4  # r = 1 at half the picture width
    return u * (1 + k1 * r2) * f + [cx, cy]


def world(x, y, z=None):
    x, y = np.asarray(x, float).ravel(), np.asarray(y, float).ravel()
    return np.c_[x - W / 2, D / 2 - y, np.full(x.size, Ht if z is None else z)]


MK = [a for z in sys.argv[4:] if z.startswith("marks=") for a in json.load(open(z[6:]))]
MX = np.array([world(a[0][0], a[0][1], Ht + a[0][2])[0] for a in MK]) if MK else np.zeros((0, 3))
MU = np.array([a[1] for a in MK], float).reshape(-1, 2)


def fit(X, U, q0, free, loss="soft_l1"):
    if len(MX) and len(X) > 9:
        X, U = np.r_[X, MX], np.r_[U, MU]

    def res(v):
        q = q0.copy()
        q[free] = v
        return np.r_[(proj(q, X) - U).ravel(), w / 400 * q[1:3], 3 * q[9], FP * (np.log(max(q[0], 0.05)) - 0.7)]

    o = least_squares(
        res, q0[free], loss=loss, f_scale=max(1, w / 3000), x_scale=np.maximum(np.abs(q0[free]), 0.02), max_nfev=300
    )
    q = q0.copy()
    q[free] = o.x
    return q


s = json.load(open(start))
if isinstance(s, list):
    X = world([a[0][0] for a in s], [a[0][1] for a in s])
    for i, a in enumerate(s):
        if len(a[0]) > 2:
            X[i, 2] = Ht + a[0][2]
    U = np.array([a[1] for a in s], float)
    best = None
    for f in np.geomspace(0.6, 12, 14):
        K = np.array([[f * w, 0, w / 2], [0, f * w, h / 2], [0, 0, 1]])
        ok, rv, tv = cv2.solvePnP(X, U, K, None, flags=cv2.SOLVEPNP_SQPNP)
        if not ok or tv[2] < 0:
            continue
        q = fit(X, U, np.r_[f, 0, 0, rv.ravel(), tv.ravel() / 1000, 0], np.r_[0, 3:9])
        e = np.hypot(*(proj(q, X) - U).T).mean()
        if best is None or e < best[0]:
            best = (e, q)
    q = best[1]
    print("start marks fit", round(best[0], 1), "px")
else:
    k = w / s["frame"][0]
    Rm, C = np.array(s["rotation"]), np.array(s["camera_position_mm"])
    q = np.r_[
        s["focal_px"] * k / w,
        (s["centre_px"][0] * k - w / 2) / w,
        (s["centre_px"][1] * k - h / 2) / w,
        cv2.Rodrigues(Rm)[0].ravel(),
        -Rm @ C / 1000,
        0,
    ]
free = np.r_[0, 3:9] if fixc else np.r_[0:9]
Q = 10
NEED = next((float(z[5:]) for z in sys.argv[4:] if z.startswith("need=")), 1.0)


def patch(q, r, m):
    x = np.arange(r[0] - m, r[2] + m, 1 / Q)
    y = np.arange(r[1] - m, r[3] + m, 1 / Q)
    gx, gy = np.meshgrid(x, y)
    uv = proj(q, world(gx, gy)).astype(np.float32).reshape(gx.shape + (2,))
    if uv[..., 0].min() < 2 or uv[..., 1].min() < 2 or uv[..., 0].max() > w - 3 or uv[..., 1].max() > h - 3:
        return None
    return cv2.remap(im, uv[..., 0], uv[..., 1], cv2.INTER_LINEAR), x[0], y[0]


def tmpl(q, r, m):
    x = np.arange(r[0] - m, r[2] + m, 1 / Q)
    y = np.arange(r[1] - m, r[3] + m, 1 / Q)
    gx, gy = np.meshgrid(x, y)
    t = cv2.remap(draw, (ox + gx * S).astype(np.float32), (oy + gy * S).astype(np.float32), cv2.INTER_LINEAR)
    c = proj(
        q, world([(r[0] + r[2]) / 2] * 2 + [(r[0] + r[2]) / 2 + 1], [(r[1] + r[3]) / 2, (r[1] + r[3]) / 2 + 1, (r[1] + r[3]) / 2])
    )
    pxmm = min(np.hypot(*(c[1] - c[0])), np.hypot(*(c[2] - c[0])))
    return cv2.GaussianBlur(t, (0, 0), max(0.5, 0.45 * Q / pxmm + 0.35)), x[0], y[0]


for it, (m, need) in enumerate(((3.0, 0.55), (1.6, 0.6), (1.0, 0.65), (0.8, 0.7), (0.8, 0.7), (0.8, 0.7))):
    A, B, G = [], [], []
    for r in rects:
        a = patch(q, r, 0.3 + m)
        if a is None:
            continue
        t, tx, ty = tmpl(q, r, 0.3)
        if t.shape[0] >= a[0].shape[0]:
            continue
        c = cv2.matchTemplate(a[0], t, cv2.TM_CCOEFF_NORMED)
        _, v, _, (i, j) = cv2.minMaxLoc(c)
        if v < need * NEED or i in (0, c.shape[1] - 1) or j in (0, c.shape[0] - 1):
            continue
        sub = lambda a, b, d: 0.5 * (a - d) / (a - 2 * b + d) if a - 2 * b + d else 0
        dx = a[1] + (i + sub(c[j, i - 1], c[j, i], c[j, i + 1])) / Q - tx
        dy = a[2] + (j + sub(c[j - 1, i], c[j, i], c[j + 1, i])) / Q - ty
        mx, my = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        A.append((mx, my))
        B.append(proj(q, world(mx + dx, my + dy))[0])
        G.append((round(v, 2), round(dx, 2), round(dy, 2)))
    A, B = np.array(A), np.array(B)
    if len(A) < 6:
        raise SystemExit(f"only {len(A)} words found")
    fr = np.r_[free, 9] if it > 1 and nok is False else free
    XA = world(A[:, 0], A[:, 1])
    cand = [q]
    if it in (2, 3) and not nok and not fixc:  # the lens bend and the picture middle: several starts, the best one wins
        for u in (-0.08, 0, 0.08):
            for v in (-0.12, -0.06, 0, 0.06, 0.12):
                z = q.copy()
                z[1:3] = u, v
                cand.append(fit(XA, B, z, np.r_[0, 3:9]))
    cand = [fit(XA, B, z, fr) for z in cand]
    cost = [np.minimum(np.hypot(*(proj(z, XA) - B).T), 4 * w / 4000).sum() for z in cand]
    q = cand[int(np.argmin(cost))]
    e = np.hypot(*(proj(q, XA) - B).T)
    keep = e < max(2.5 * np.median(e), 0.5)
    q = fit(world(A[keep, 0], A[keep, 1]), B[keep], q, fr)
    e = np.hypot(*(proj(q, world(A[:, 0], A[:, 1])) - B).T)
    print(
        it,
        len(A),
        "words, kept",
        keep.sum(),
        "median",
        round(float(np.median(e[keep])), 2),
        "px, worst kept",
        round(float(e[keep].max()), 2),
        "f",
        round(q[0], 3),
        "c",
        q[1:3].round(3),
        "k1",
        round(q[9], 4),
    )
X = world(A[keep, 0], A[keep, 1])
U = B[keep]
left = []
for i in range(len(X)):
    o = np.arange(len(X)) != i
    left.append(float(np.hypot(*(proj(fit(X[o], U[o], q, fr), X[i : i + 1]) - U[i : i + 1])[0])))
Rm = cv2.Rodrigues(q[3:6])[0]
pos = -Rm.T @ q[6:9] * 1000
mm = np.linalg.norm(pos - X.mean(0)) / (q[0] * w)
if q[9]:  # straighten the picture so that every tool of the kit can use the camera
    gx, gy = np.meshgrid(np.arange(w), np.arange(h))
    ux, uy = (gx - w / 2 - q[1] * w) / (q[0] * w), (gy - h / 2 - q[2] * w) / (q[0] * w)
    g = 1 + q[9] * (ux**2 + uy**2) * q[0] ** 2 * 4
    col = cv2.imread(pic)
    cv2.imwrite(
        out.replace(".json", "-flat.jpg"),
        cv2.remap(
            col,
            (ux * g * q[0] * w + w / 2 + q[1] * w).astype(np.float32),
            (uy * g * q[0] * w + h / 2 + q[2] * w).astype(np.float32),
            cv2.INTER_CUBIC,
        ),
        [1, 93],
    )
res = dict(
    picture=os.path.basename(pic),
    how="fitted to the white words of the top face: the letters of the vector drawing laid on the photo word by word (tools/helpers/plane.py)",
    frame=[w, h],
    marks=int(len(X)),
    focal_px=round(q[0] * w, 1),
    centre_px=[round(w / 2 + q[1] * w, 1), round(h / 2 + q[2] * w, 1)],
    camera_position_mm=[round(float(v), 1) for v in pos],
    rotation=[[round(float(v), 6) for v in r] for r in Rm],
    mm_per_px=round(float(mm), 4),
    solve_px=round(float(e[keep].mean()), 2),
    test_px=round(float(np.median(left)), 2),
    test_marks=len(X),
    lens_bend_k1=round(float(q[9]), 5),
)
res["test_mm"] = round(res["test_px"] * res["mm_per_px"], 3)
json.dump(res, open(out, "w"), indent=1)
print(
    out,
    res["marks"],
    "words, each left out once",
    res["test_px"],
    "px =",
    res["test_mm"],
    "mm; camera at",
    res["camera_position_mm"],
)
if len(MX):
    print("marks above the face, off by px:", (proj(q, MX) - MU).round(1).tolist())
if "v" in sys.argv[4:]:
    for (x, y), b, g, k in zip(A, B, G, keep):
        print(x.round(1), y.round(1), (proj(q, world(x, y))[0] - b).round(1), g, "" if k else "out")
