"""Dark runs along a line at fixed x (mode v) or fixed y (mode h), in mm."""
import sys, numpy as np
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
g = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float).mean(2)
mode, c, a0, a1, th = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
if mode == 'v':
    x = int(round(X0 + c * S)); seg = g[int(Y0 + a0 * S):int(Y0 + a1 * S), x]; base = int(Y0 + a0 * S); conv = lambda p: (p - Y0) / S
else:
    y = int(round(Y0 + c * S)); seg = g[y, int(X0 + a0 * S):int(X0 + a1 * S)]; base = int(X0 + a0 * S); conv = lambda p: (p - X0) / S
d = seg < th; runs = []; i = 0
while i < len(d):
    if d[i]:
        j = i
        while j < len(d) and d[j]: j += 1
        runs.append((conv(base + i), conv(base + j))); i = j
    else: i += 1
print(' '.join('[%.2f-%.2f]' % r for r in runs if r[1] - r[0] > 0.3))
