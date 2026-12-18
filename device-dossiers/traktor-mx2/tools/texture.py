"""Map local texture (std of gray in 1.5 mm windows) to find textured insets; prints bbox of high-texture flat areas in mm."""
import sys, numpy as np, cv2
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
g = np.array(Image.open(sys.argv[1]).convert('L')).astype(np.float32)
k = 11
mu = cv2.blur(g, (k, k)); sd = np.sqrt(np.maximum(cv2.blur(g * g, (k, k)) - mu * mu, 0))
# flat textured panel: mean between 30 and 45, std between 1.2 and 4
m = ((sd > float(sys.argv[3])) & (sd < 5) & (mu > 26) & (mu < 48)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 20000: continue
    print('rect mm [%.1f, %.1f, %.1f, %.1f] area_px %d' % ((x - X0) / S, (y - Y0) / S, (x + w - X0) / S, (y + h - Y0) / S, a))
cv2.imwrite(sys.argv[2], (np.clip(sd * 40, 0, 255)).astype(np.uint8)[::4, ::4])
