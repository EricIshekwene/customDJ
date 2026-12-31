"""Find blobs by colour/brightness in a rectified image (k px/mm, pad mm); print bbox and centre in mm.
usage: python3 -I blobs.py <rect.png> k pad <mode> [minarea_mm2=20] [x0 y0 x1 y1]
mode: 'bright:T' (gray > T), 'sat:S:V' (HSV saturation > S and value > V), 'dark:T' (gray < T)"""
import sys
import numpy as np, cv2
a = sys.argv[1:]; img = cv2.imread(a[0]); k, pad = float(a[1]), float(a[2]); mode = a[3]; mina = float(a[4]) if len(a) > 4 else 20
roi = list(map(float, a[5:9])) if len(a) > 8 else None
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
m = mode.split(':')
if m[0] == 'bright': mask = g > float(m[1])
elif m[0] == 'dark': mask = g < float(m[1])
elif m[0] == 'sat': mask = (hsv[..., 1] > float(m[1])) & (hsv[..., 2] > float(m[2]))
mask = mask.astype(np.uint8)
if roi:
    X0, Y0, X1, Y1 = [int((v + pad) * k) for v in roi]; z = np.zeros_like(mask); z[Y0:Y1, X0:X1] = mask[Y0:Y1, X0:X1]; mask = z
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(mask)
rows = []
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if ar < mina * k * k: continue
    rows.append((round(x / k - pad, 2), round(y / k - pad, 2), round((x + w) / k - pad, 2), round((y + h) / k - pad, 2), round(cen[i][0] / k - pad, 2), round(cen[i][1] / k - pad, 2), round(w / k, 2), round(h / k, 2), round(ar / k / k, 1)))
rows.sort(key=lambda r: (round(r[5] / 5), r[4]))
print('x0 y0 x1 y1 cx cy w d area')
for r in rows: print(*r)
