"""Intensity profile along a row (y=const) or column (x=const) in panel mm, averaged over a band.
usage: python3 -I prof.py img X0 Y0 X1 Y1 Wmm Dmm row|col pos_mm from_mm to_mm [band_mm] [step_mm]"""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1], 0).astype(np.float32); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
mode, pos, f, t = a[8], float(a[9]), float(a[10]), float(a[11]); band = float(a[12]) if len(a) > 12 else 1.0; step = float(a[13]) if len(a) > 13 else 0.25
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
out = []
for v in np.arange(f, t, step):
    vals = []
    for b in np.linspace(-band / 2, band / 2, 5):
        if mode == 'row': x, y = X0 + v * sx, Y0 + (pos + b) * sy
        else: x, y = X0 + (pos + b) * sx, Y0 + v * sy
        vals.append(cv2.getRectSubPix(img, (1, 1), (float(x), float(y)))[0, 0])
    out.append('%.2f:%d' % (v, np.mean(vals)))
print(' '.join(out))
