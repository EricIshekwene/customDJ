"""Least-squares circle fit to a ring edge on the Silver top render: cast rays from a seed centre, take the strongest
dark->bright (or bright->dark) step between r0 and r1 on each ray, fit a circle (Kasa), drop outliers, refit.
usage: [RING_IMG=raw/...jpg] python3 -I tools/ring_fit.py cx,cy r0,r1 [rise|fall] [n_rays]"""
import sys, math, os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
IMG = os.path.join(ROOT, os.environ.get('RING_IMG', 'raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg'))
g = cv2.GaussianBlur(cv2.cvtColor(cv2.imread(IMG), cv2.COLOR_BGR2GRAY).astype(np.float32), (3, 3), 0.8)
cx, cy = map(float, sys.argv[1].split(',')); r0, r1 = map(float, sys.argv[2].split(',')); mode = sys.argv[3] if len(sys.argv) > 3 else 'fall'
n = int(sys.argv[4]) if len(sys.argv) > 4 else 360
pts = []
for a in np.linspace(0, 2 * math.pi, n, endpoint=False):
    rs = np.arange(r0, r1, 0.25); xs = cx + rs * math.cos(a); ys = cy + rs * math.sin(a)
    v = cv2.remap(g, xs.astype(np.float32).reshape(1, -1), ys.astype(np.float32).reshape(1, -1), cv2.INTER_LINEAR).ravel()
    dv = np.gradient(v); k = int(np.argmin(dv)) if mode == 'fall' else int(np.argmax(dv))
    if abs(dv[k]) > 6: pts.append((xs[k], ys[k]))
P = np.array(pts)
def fit(P):
    A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; b = (P ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
    return s[0], s[1], math.sqrt(s[2] + s[0] ** 2 + s[1] ** 2)
for it in range(3):
    x, y, r = fit(P); res = np.hypot(P[:, 0] - x, P[:, 1] - y) - r; keep = np.abs(res) < max(1.0, 2.5 * res.std()); P = P[keep]
print(f"centre ({x:.2f},{y:.2f}) r {r:.2f} px  pts {len(P)}/{n}  rms {res[keep].std():.2f}")
