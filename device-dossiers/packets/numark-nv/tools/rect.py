"""rect.py <packet> <straight picture> <x0,y0,x1,y1> <out.jpg> : find every flat key on the picture, fit the plane-to-picture map (homography), write the picture squared up; the body box is then exact"""

import sys, json, re, math, numpy as np, cv2

sys.path.insert(0, "/home/user/measure-kit")
import camera as C
from slope import Top

p, pic, box, out = sys.argv[1:5]
b = [float(v) for v in box.split(",")]
d = json.load(open(p + "/dossier.json"))
W, D = d["top_panel"]["size_mm"]
H, L = C.heights(d)
top = Top.of(d)
im = C.read(pic)
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
s = (b[2] - b[0]) / W
use = re.compile(
    r"\.(pad\d|mode_|fx\d$|beat$|slip|bleep|scratch|touch|filter_roll|sync|cue$|play|pitch_bend|fx_[ab]_\d|start_|contour|param_|cue_\d|mic_fx|shift)"
)
Q = [q for q in L if use.search(q[0])]
M = np.array([[s, 0, b[0]], [0, (b[3] - b[1]) / D, b[1]], [0, 0, 1]], float)


def field(sig):
    a = cv2.GaussianBlur(g, (0, 0), sig)
    gx, gy = cv2.Sobel(a, 5, 1, 0) / 8, cv2.Sobel(a, 5, 0, 1) / 8
    m = cv2.GaussianBlur(np.hypot(gx, gy), (0, 0), 12) + 1
    return gx / m, gy / m


F = field(max(0.7, s * 0.3))
ap = lambda M, X: (lambda q: q[:, :2] / q[:, 2:])(np.c_[X, np.ones(len(X))] @ M.T)
for it, r in enumerate((2.6, 2.0, 1.4, 1.0, 0.8, 0.8)):
    st = np.arange(-r, r + 0.01, 0.1)
    A, B, N = [], [], []
    for q in Q:
        P, Nn = C.outline(q, top=top)
        T = np.zeros((len(st), len(st)))
        for i, dx in enumerate(st):
            for j, dy in enumerate(st):
                U = ap(M, P + [dx, dy]).astype(np.float32)
                T[i, j] = abs(
                    np.clip(
                        cv2.remap(F[0], U[:, :1], U[:, 1:], 1).ravel() * Nn[:, 0]
                        + cv2.remap(F[1], U[:, :1], U[:, 1:], 1).ravel() * Nn[:, 1],
                        -4,
                        4,
                    ).mean()
                )
        i, j = np.unravel_index(T.argmax(), T.shape)
        if T[i, j] < 1.6 * np.median(T) or i in (0, len(st) - 1) or j in (0, len(st) - 1):
            continue
        c = P.mean(0)
        A.append(c)
        B.append(ap(M, (c + [st[i], st[j]])[None])[0])
        N.append(q[0])
    A, B = np.array(A), np.array(B)
    M2, ok = cv2.findHomography(A, B, cv2.RANSAC, (1.0 if it < 2 else 0.45) * s)
    M = M2
    e = (ap(M, A) - B) / s
    print(it, len(A), "used", int(ok.sum()), "rms mm", round(float(np.sqrt((e[ok.ravel() == 1] ** 2).sum(1).mean())), 3))
bad = [(n, np.round(-v, 1).tolist()) for n, v in zip(N, e) if np.hypot(*v) > 0.45]
print("off:", bad)
z = max(s, 3.0) if s > 2.5 else s
m = 20
G = np.array([[1 / z, 0, -m], [0, 1 / z, -m], [0, 0, 1]], float)
o = cv2.warpPerspective(im, M @ G, (int((W + 2 * m) * z), int((D + 2 * m) * z)), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
cv2.imwrite(out, o, [cv2.IMWRITE_JPEG_QUALITY, 95])
print("corners px", np.round(ap(M, np.array([[0, 0], [W, 0], [W, D], [0, D]], float)), 1).tolist())
print("box", ",".join(f"{v:.2f}" for v in (m * z, m * z, (m + W) * z, (m + D) * z)), "px/mm", round(z, 4))
