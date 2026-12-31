"""Colour blobs on the rectified top (S px/mm, margin m): python3 -I blobs.py <rect.png> <mode> [S] [m] [out.jpg]
mode: green (lit key frames), bright (any saturated lit colour, V>0.75), white (unlit white/grey insets), dark (very dark).
Prints each blob's bbox and centre in panel mm, and writes an annotated preview."""
import sys
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0]); mode = a[1]; S = float(a[2]) if len(a) > 2 else 5; m = float(a[3]) if len(a) > 3 else 6
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H, Sa, V = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
if mode == 'green': mask = (H > 35) & (H < 85) & (Sa > 90) & (V > 120)
elif mode == 'bright': mask = (Sa > 80) & (V > 170)
elif mode == 'white': mask = (Sa < 40) & (V > 165)
elif mode == 'grey': mask = (Sa < 30) & (V > 120) & (V < 215)
else: mask = V < 25
mask = mask.astype(np.uint8) * 255
k = int(a[5]) if len(a) > 5 else 3
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((k, k), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(mask, 8)
out = im.copy(); rows = []
for i in range(1, n):
    x, y, w, h, area = st[i]
    if area < 40: continue
    x0, y0, x1, y1 = x / S - m, y / S - m, (x + w) / S - m, (y + h) / S - m
    rows.append((round((y0 + y1) / 2, 1), round((x0 + x1) / 2, 1), round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1), int(area)))
    cv2.rectangle(out, (x, y), (x + w, y + h), (255, 0, 255), 2)
for r in sorted(rows): print('cy %6.1f cx %6.1f  x0 %6.1f y0 %6.1f  w %5.1f d %5.1f  area %d' % r)
if len(a) > 4: cv2.imwrite(a[4], cv2.resize(out, None, fx=0.47, fy=0.47))
