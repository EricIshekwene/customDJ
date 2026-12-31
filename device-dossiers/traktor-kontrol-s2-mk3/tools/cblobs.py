"""List bright or saturated blobs (lit pads, keys) in an image region: centroid px, area, bbox, mean colour.
usage: python3 -I cblobs.py <image> <x0,y0,x1,y1> <mode: sat|bright> <thr> [min_area]"""
import sys, numpy as np, cv2
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.uint8); x0, y0, x1, y1 = map(int, sys.argv[2].split(','))
mode = sys.argv[3]; thr = float(sys.argv[4]); mina = int(sys.argv[5]) if len(sys.argv) > 5 else 30
sub = im[y0:y1, x0:x1]; hsv = cv2.cvtColor(sub, cv2.COLOR_RGB2HSV)
mask = ((hsv[..., 1] > thr) & (hsv[..., 2] > 90)) if mode == 'sat' else (hsv[..., 2] > thr)
n, lab, st, cen = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
rows = []
for i in range(1, n):
    if st[i, 4] < mina: continue
    m = lab == i; col = sub[m].mean(0)
    rows.append((cen[i][1] + y0, cen[i][0] + x0, st[i, 4], st[i, 0] + x0, st[i, 1] + y0, st[i, 2], st[i, 3], col))
for r in sorted(rows):
    print(f'c=({r[1]:7.1f},{r[0]:7.1f}) a={r[2]:5d} bbox=({r[3]},{r[4]},{r[5]}x{r[6]}) rgb=#%02x%02x%02x' % tuple(int(v) for v in r[7]))
