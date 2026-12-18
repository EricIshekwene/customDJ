"""Coloured / bright blobs (key frames, pads, LEDs) on a top render, bounding boxes in panel mm.
usage: python3 -I rects.py img X0 Y0 X1 Y1 Wmm Dmm [minarea_mm2] [mode]
mode: sat (saturated colour), white (bright, low saturation), any"""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1]); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
mina = float(a[8]) if len(a) > 8 else 4; mode = a[9] if len(a) > 9 else 'sat'
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); H, S, V = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
if mode == 'sat': m = (S > 110) & (V > 120)
elif mode == 'white': m = (S < 50) & (V > 185)
else: m = (V > 150)
m = m.astype(np.uint8)
# keep only inside the body
mm = np.zeros_like(m); mm[int(Y0) + 2:int(Y1) - 2, int(X0) + 2:int(X1) - 2] = 1; m &= mm
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
rows = []
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if ar < mina * sx * sy: continue
    sel = lab == i; b, g, r = [int(np.median(img[..., k][sel])) for k in range(3)]
    fill = ar / (w * h)
    rows.append(((x - X0) / sx, (y - Y0) / sy, (x + w - X0) / sx, (y + h - Y0) / sy, fill, '#%02x%02x%02x' % (r, g, b)))
rows.sort(key=lambda t: (round(t[1] / 4), t[0]))
for x0, y0, x1, y1, f, c in rows:
    print('rect %7.2f %7.2f %7.2f %7.2f  c %7.2f %7.2f  w %6.2f d %6.2f fill %.2f %s' % (x0, y0, x1, y1, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, f, c))
