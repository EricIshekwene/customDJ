"""Connected components of light pixels on a top image, as panel-mm boxes.
usage: python3 -I blobs.py <image> <px_per_mm> <ox,oy> <thr> <x0,y0,x1,y1 mm> [min_w_mm] [mode light|dark|grey]"""
import sys, numpy as np, cv2
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(int)
k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(',')); thr = int(sys.argv[4])
a, b, c, d = map(float, sys.argv[5].split(',')); mw = float(sys.argv[6]) if len(sys.argv) > 6 else 3.0
mode = sys.argv[7] if len(sys.argv) > 7 else 'light'
X0, Y0, X1, Y1 = int(ox + a * k), int(oy + b * k), int(ox + c * k), int(oy + d * k)
sub = im[Y0:Y1, X0:X1]
m = (sub > thr) if mode == 'light' else (sub < thr)
n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
rows = []
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if max(w, h) / k < mw: continue
    x0 = (x + X0 - ox) / k; y0 = (y + Y0 - oy) / k; x1 = (x + w + X0 - ox) / k; y1 = (y + h + Y0 - oy) / k
    rows.append((y0, x0, x1, y1, ar / (w * h)))
for y0, x0, x1, y1, fill in sorted(rows, key=lambda r: (round(r[0] / 3), r[1])):
    print(f'x {x0:7.2f}-{x1:7.2f}  y {y0:7.2f}-{y1:7.2f}  c ({(x0+x1)/2:7.2f},{(y0+y1)/2:7.2f})  {x1-x0:6.2f} x {y1-y0:6.2f}  fill {fill:.2f}')
