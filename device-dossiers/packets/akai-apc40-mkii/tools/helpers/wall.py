"""wall.py <camera.json> <straightened picture> rear|front x0 z0 x1 z1 <scale px/mm> <out> [bright]: a wall laid flat (y 0 or 253), seen from outside, with a mm grid (unit x, z over the desk)"""

import json, sys, cv2, numpy as np

c = json.load(open(sys.argv[1]))
im = cv2.imread(sys.argv[2])
face = sys.argv[3]
x0, z0, x1, z1, s = map(float, sys.argv[4:9])
br = float(sys.argv[10]) if len(sys.argv) > 10 else 1
R = np.array(c["rotation"])
C = np.array(c["camera_position_mm"])
f = c["focal_px"]
cc = np.array(c["centre_px"])
gx, gz = np.meshgrid(np.arange(x0, x1, 1 / s), np.arange(z1, z0, -1 / s))
if face == "rear":
    gx = gx[:, ::-1]
y = 0 if face == "rear" else 253.0
v = R @ (np.stack([gx.ravel() - 212, np.full(gx.size, 126.5 - y), gz.ravel()]) - C[:, None])
uv = (cc[:, None] + f * v[:2] / v[2]).T.reshape(gx.shape + (2,)).astype(np.float32)
a = np.clip(cv2.remap(im, uv[..., 0], uv[..., 1], cv2.INTER_CUBIC).astype(float) * br, 0, 255).astype(np.uint8)
X = lambda x: int(((x1 - x) if face == "rear" else (x - x0)) * s)
st = 5
for x in np.arange(np.ceil(x0 / st) * st, x1, st):
    cv2.line(a, (X(x), 0), (X(x), a.shape[0]), (200, 150, 0), 1)
    cv2.putText(a, f"{x:g}", (X(x) + 2, 12), 0, 0.4, (0, 230, 255), 1)
for z in np.arange(np.ceil(z0 / 5) * 5, z1, 5):
    q = int((z1 - z) * s)
    cv2.line(a, (0, q), (a.shape[1], q), (200, 150, 0), 1)
    cv2.putText(a, f"{z:g}", (2, q - 2), 0, 0.4, (0, 230, 255), 1)
cv2.imwrite(sys.argv[9], a, [1, 92])
