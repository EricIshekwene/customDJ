"""zoomgrid.py <picture> <out> <zoom> <span px> <cx,cy> [<cx,cy> ...]: tiles of the picture enlarged, with its own pixel numbers"""

import sys, cv2, numpy as np

im = cv2.imread(sys.argv[1])
z = float(sys.argv[3])
n = int(sys.argv[4])
T = []
br = 1.0
for a in sys.argv[5:]:
    if a.startswith("b"):
        br = float(a[1:])
        continue
    cx, cy = map(float, a.split(","))
    x0, y0 = int(cx - n / 2), int(cy - n / 2)
    c = np.zeros((n, n, 3), np.uint8)
    p = im[max(y0, 0) : y0 + n, max(x0, 0) : x0 + n]
    c[max(-y0, 0) : max(-y0, 0) + p.shape[0], max(-x0, 0) : max(-x0, 0) + p.shape[1]] = p
    c = np.clip(cv2.resize(c, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC).astype(float) * br, 0, 255).astype(np.uint8)
    st = next(s for s in (5, 10, 20, 50, 100, 200) if s * z >= 60)
    for q in range((x0 // st + 1) * st, x0 + n, st):
        cv2.line(c, (int((q - x0) * z), 0), (int((q - x0) * z), c.shape[0]), (200, 140, 0), 1)
        cv2.putText(c, str(q), (int((q - x0) * z) + 2, 12), 0, 0.42, (0, 230, 255), 1)
    for q in range((y0 // st + 1) * st, y0 + n, st):
        cv2.line(c, (0, int((q - y0) * z)), (c.shape[1], int((q - y0) * z)), (200, 140, 0), 1)
        cv2.putText(c, str(q), (2, int((q - y0) * z) - 2), 0, 0.42, (0, 230, 255), 1)
    cv2.rectangle(c, (0, 0), (c.shape[1] - 1, c.shape[0] - 1), (0, 0, 255), 1)
    T.append(c)
k = min(4, len(T)) if len(T) != 3 else 3
while len(T) % k:
    T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[i : i + k]) for i in range(0, len(T), k)]), [1, 92])
