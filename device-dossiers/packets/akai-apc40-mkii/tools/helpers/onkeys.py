"""height of signs printed on keys: the sign of the drawing is laid on the photo at the height of the top face; how far it seems moved away from
the camera gives its height. onkeys.py <camera.json> <straightened picture>"""

import json, sys, cv2, numpy as np

c = json.load(open(sys.argv[1]))
im = cv2.imread(sys.argv[2]).max(2)
R = np.array(c["rotation"])
C = np.array(c["camera_position_mm"])
f = c["focal_px"]
cc = np.array(c["centre_px"])
H = 29.7


def px(x, y):
    v = R @ (np.stack([x.ravel() - 212, 126.5 - y.ravel(), np.full(x.size, H)]) - C[:, None])
    return (cc[:, None] + f * v[:2] / v[2]).T.reshape(x.shape + (2,)).astype(np.float32)


cam = np.array([C[0] + 212, 126.5 - C[1]])
zc = C[2] - H
draw = 255 - cv2.imread("/home/user/raw/akai-apc40-mkii/work/p4hi-04.png", 0)
ox, oy = 48.40 * 1025 / 72, 73.73 * 1025 / 72
S = 1 / 1.42358 * 1025 / 72
Q = 10
COL = [21.51, 53.66, 85.80, 117.95, 150.10, 182.24, 214.39, 246.54]
T = [
    ("cursor up", [311.5, 194.2, 317.9, 197.4]),
    ("cursor down", [311.5, 211.2, 317.9, 214.3]),
    ("cursor left", [300.1, 201.0, 304.0, 207.6]),
    ("cursor right", [325.4, 201.0, 329.4, 207.6]),
    ("box A", [343.9, 216.4, 350.6, 223]),
    ("box B", [389, 216.4, 395.6, 223]),
    ("box SHIFT", [362, 199, 376, 203.6]),
]
for x in COL:
    T += [
        ("number", [x - 8.04 - 2.4, 156.2, x - 8.04 + 2.4, 161.2]),
        ("AB", [x + 8.03 - 4.5, 156.3, x + 8.03 + 4.5, 161.2]),
        ("solo", [x - 8.04 - 2.4, 170.3, x - 8.04 + 2.4, 175.2]),
        ("arm dot", [x + 8.03 - 3.2, 169.6, x + 8.03 + 3.2, 176]),
    ]
out = {}
for n, r in T:
    m = 3.0
    g = lambda m: np.meshgrid(np.arange(r[0] - m, r[2] + m, 1 / Q), np.arange(r[1] - m, r[3] + m, 1 / Q))
    gx, gy = g(m)
    uv = px(gx, gy)
    if uv.min() < 2 or uv[..., 0].max() > im.shape[1] - 3 or uv[..., 1].max() > im.shape[0] - 3:
        continue
    a = cv2.remap(im, uv[..., 0], uv[..., 1], cv2.INTER_LINEAR)
    tx, ty = g(0)
    t = cv2.remap(draw, (ox + tx * S).astype(np.float32), (oy + ty * S).astype(np.float32), cv2.INTER_LINEAR)
    t = cv2.GaussianBlur(t, (0, 0), 1.2)
    k = cv2.matchTemplate(a, t, cv2.TM_CCOEFF_NORMED)
    k = np.maximum(k, -k)
    p = np.array([(r[0] + r[2]) / 2, (r[1] + r[3]) / 2])
    away = (p - cam) / zc
    best = None
    for h in np.arange(-3, 4.5, 0.05):  # only along the line away from the camera, 0.35 mm of play to either side
        d = away * h
        for e in np.arange(-0.35, 0.36, 0.1):
            q = d + e * np.array([-away[1], away[0]]) / np.linalg.norm(away)
            i, j = q[0] * Q + m * Q, q[1] * Q + m * Q
            if 0 <= i < k.shape[1] - 1 and 0 <= j < k.shape[0] - 1:
                v = cv2.getRectSubPix(k.astype(np.float32), (1, 1), (i, j))[0, 0]
                best = max(best or (-1,), (float(v), round(float(h), 2), round(float(e), 2)))
    if best and best[0] > 0.5:
        out.setdefault(n, []).append(best)
for n, v in out.items():
    a = np.array([q[1] for q in v])
    print(f"{n:12s} {len(a)} h median {np.median(a):.2f}  all {a.tolist()}  fit {[round(q[0], 2) for q in v]}")
