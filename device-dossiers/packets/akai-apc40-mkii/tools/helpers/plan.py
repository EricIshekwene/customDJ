"""plan.py <camera.json> <straightened picture> <h> x0 y0 x1 y1 <scale px/mm> <out> [bright]: the picture laid flat h above the top face, beside the drawing, with a mm grid"""

import json, sys, cv2, numpy as np

c = json.load(open(sys.argv[1]))
im = cv2.imread(sys.argv[2])
hh, x0, y0, x1, y1, s = map(float, sys.argv[3:9])
br = float(sys.argv[10]) if len(sys.argv) > 10 else 1
R = np.array(c["rotation"])
C = np.array(c["camera_position_mm"])
f = c["focal_px"]
cc = np.array(c["centre_px"])
gx, gy = np.meshgrid(np.arange(x0, x1, 1 / s), np.arange(y0, y1, 1 / s))
v = R @ (np.stack([gx.ravel() - 212, 126.5 - gy.ravel(), np.full(gx.size, 29.7 + hh)]) - C[:, None])
uv = (cc[:, None] + f * v[:2] / v[2]).T.reshape(gx.shape + (2,)).astype(np.float32)
a = np.clip(cv2.remap(im, uv[..., 0], uv[..., 1], cv2.INTER_CUBIC).astype(float) * br, 0, 255).astype(np.uint8)
d = cv2.imread("/home/user/raw/akai-apc40-mkii/work/p4hi-04.png", 0)
S = 1 / 1.42358 * 1025 / 72
e = cv2.remap(
    d,
    (48.40 * 1025 / 72 + gx * S).astype(np.float32),
    (73.73 * 1025 / 72 + gy * S).astype(np.float32),
    cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,
)
b = a.copy()
b[e < 110] = (0, 255, 255)
o = [a, b]
for q in o:
    st = 5
    for x in np.arange(np.ceil(x0 / st) * st, x1, st):
        cv2.line(q, (int((x - x0) * s), 0), (int((x - x0) * s), 8), (255, 200, 0), 1)
        cv2.putText(q, f"{x:g}", (int((x - x0) * s) + 2, 12), 0, 0.4, (255, 200, 0), 1)
    for y in np.arange(np.ceil(y0 / st) * st, y1, st):
        cv2.line(q, (0, int((y - y0) * s)), (8, int((y - y0) * s)), (255, 200, 0), 1)
        cv2.putText(q, f"{y:g}", (10, int((y - y0) * s) + 4), 0, 0.4, (255, 200, 0), 1)
cv2.imwrite(sys.argv[9], np.hstack(o), [1, 92])
