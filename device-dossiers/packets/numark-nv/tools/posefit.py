"""posefit.py <packet> <picture> <rough.json [[x,y,z],[px,py]]...> <out.json> [--r 6] [--ov o.jpg] : rough hand marks give a first camera; then every flat key outline (at its own height) and round/slot opening (at the top face) is searched near its projected place, outliers dropped, camera refitted; a fifth of the keys is left out as the test"""

import sys, json, re, math, numpy as np, cv2

sys.path.insert(0, "/home/user/measure-kit")
import camera as C
from slope import Top

p, pic, pts, out = sys.argv[1:5]
opt = lambda k, d: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d)
d = json.load(open(p + "/dossier.json"))
W, D = d["top_panel"]["size_mm"]
H, L = C.heights(d)
top = Top.of(d)
im = C.read(pic)
wh = (im.shape[1], im.shape[0])
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
R = json.load(open(pts))
X = np.array([[a[0] - W / 2, D / 2 - a[1], a[2]] for a, _ in R], float)
U = np.array([u for _, u in R], float)
q = C.fit(X, U, wh, False)
print("rough", np.round(np.hypot(*(C.project(q, X, wh) - U).T), 0).tolist(), "f/w", round(q[0], 2))
use = re.compile(
    r"\.(pad\d|mode_|fx\d$|beat$|slip|bleep|scratch|touch|filter_roll|sync|cue$|play|pitch_bend|fx_[ab]_\d|param_|cue_\d|mic_fx|shift)"
)
T = []
for c in L:
    if use.search(c[0]):
        O, _ = C.outline(c, top=top)
        T.append((c[0], O, H + c[7] - (0.1 if c[7] else 0)))
for c in L:
    if re.search(r"start_|contour|assign_", c[0]):
        O, _ = C.outline(c, top=top)
        T.append((c[0] + ".slot", O, H))
    if re.search(r"gain_|treble_|mid_|bass_\d|master$|booth|tone", c[0]) and "level" not in c[0]:
        t = np.linspace(0, 2 * np.pi, 64, endpoint=False)
        T.append((c[0] + ".hole", np.c_[c[2] + 7.5 * np.cos(t), c[3] + 7.5 * np.sin(t)], H))
    if re.search(r"filter_\d", c[0]):
        t = np.linspace(0, 2 * np.pi, 64, endpoint=False)
        T.append((c[0] + ".hole", np.c_[c[2] + 9.85 * np.cos(t), c[3] + 9.85 * np.sin(t)], H))
only = re.compile(opt("--only", "."))
T = [x for x in T if only.search(x[0])]
sig = float(opt("--sig", 1.2))
a = cv2.GaussianBlur(g, (0, 0), sig)
gx, gy = cv2.Sobel(a, 5, 1, 0) / 8, cv2.Sobel(a, 5, 0, 1) / 8
m = cv2.GaussianBlur(np.hypot(gx, gy), (0, 0), 14) + 1
gx, gy = gx / m, gy / m
pr = lambda q, O, z: C.project(q, np.c_[O[:, 0] - W / 2, D / 2 - O[:, 1], np.full(len(O), z)], wh)
r0 = float(opt("--r", 14))
rng = np.random.default_rng(1)
for it, r in enumerate([r0, r0 * 0.6] + [max(float(opt("--rmin", 5)), r0 * 0.35)] * 3):
    A, B, N = [], [], []
    n = max(6, int(r * 2))
    st = np.linspace(-r, r, 2 * n + 1)
    for name, O, z in T:
        V = pr(q, O, z)
        c = V.mean(0)
        if not (20 < c[0] < wh[0] - 20 and 20 < c[1] < wh[1] - 20) or np.ptp(V[:, 0]) < 8 or np.ptp(V[:, 1]) < 4:
            continue
        n2 = pr(q, O.mean(0) + (O - O.mean(0)) * 1.02, z) - V
        n2 /= np.linalg.norm(n2, axis=1)[:, None] + 1e-9
        Z = np.zeros((len(st), len(st)))
        for i, dx in enumerate(st):
            G = np.stack([V + [dx, dy] for dy in st]).astype(np.float32)
            s = np.clip(
                cv2.remap(gx, G[..., 0], G[..., 1], 1) * n2[:, 0] + cv2.remap(gy, G[..., 0], G[..., 1], 1) * n2[:, 1], -4, 4
            )
            Z[i] = abs(s.mean(1))
        i, j = np.unravel_index(Z.argmax(), Z.shape)
        if Z[i, j] < 1.8 * np.median(Z) or Z[i, j] < 0.35 or i in (0, len(st) - 1) or j in (0, len(st) - 1):
            continue
        A.append([O[:, 0].mean() - W / 2, D / 2 - O[:, 1].mean(), z])
        B.append(pr(q, O.mean(0)[None], z)[0] + [st[i], st[j]])
        N.append(name)
    A, B = np.array(A), np.array(B)
    if len(A) < 7:
        print("only", len(A))
        sys.exit(1)
    ok = np.ones(len(A), bool)
    for _ in range(5):
        q2 = C.fit(A[ok], B[ok], wh, len(A) > 18, q, loss="soft_l1")
        e = np.hypot(*(C.project(q2, A, wh) - B).T)
        k = e < max(1.2, 2.2 * np.median(e))
        if (k == ok).all():
            break
        ok = k
    q = q2
    print(it, len(A), "used", int(ok.sum()), "median", round(float(np.median(e[ok])), 2), "px  f/w", round(float(q[0]), 2))
idx = np.where(ok)[0]
test = np.zeros(len(A), bool)
test[rng.permutation(idx)[: max(2, len(idx) // 5)]] = True
q3 = C.fit(A[ok & ~test], B[ok & ~test], wh, len(idx) > 18, q)
res = C.result(
    q3, wh, pic, A[ok], B[ok], test[ok], "outlines of the keys found near their projected places, started from hand marks"
)
print(
    res["picture"],
    res["marks"],
    "keys, solve",
    res["solve_px"],
    "test",
    res["test_px"],
    "px =",
    res["test_mm"],
    "mm, mm/px",
    res["mm_per_px"],
    "pos",
    res["camera_position_mm"],
)
json.dump(res, open(out, "w"), indent=1)
print("left out:", [(n, round(float(v), 1)) for n, v, k in zip(N, e, ok) if not k][:14])
if "--ov" in sys.argv:
    o = im.copy()
    for name, O, z in T:
        cv2.polylines(
            o, [np.round(pr(q3, O, z)).astype(int)], True, (0, 255, 0) if name in N else (0, 140, 255), max(1, wh[0] // 1500)
        )
    cv2.imwrite(opt("--ov", ""), o)
