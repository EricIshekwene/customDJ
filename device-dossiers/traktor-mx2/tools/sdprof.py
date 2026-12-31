import sys, numpy as np, cv2
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
g = np.array(Image.open(sys.argv[1]).convert('L')).astype(np.float32)
k = 7; mu = cv2.blur(g, (k, k)); sd = np.sqrt(np.maximum(cv2.blur(g * g, (k, k)) - mu * mu, 0))
mode, c, a0, a1 = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
out = []
for v in np.arange(a0, a1, 0.25):
    if mode == 'h': x, y = X0 + v * S, Y0 + c * S
    else: x, y = X0 + c * S, Y0 + v * S
    out.append('%.2f:%.1f/%d' % (v, sd[int(y), int(x)], mu[int(y), int(x)]))
print(' '.join(out))
