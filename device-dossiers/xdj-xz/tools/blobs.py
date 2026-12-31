"""List saturated colour blobs in an image (centroid, bbox, area, mean colour) to find lit controls for camera solving.
usage: python3 -I blobs.py <image> [min_area] [sat_min] [val_min]"""
import sys
import numpy as np, cv2
im = cv2.imread(sys.argv[1]); mn = int(sys.argv[2]) if len(sys.argv) > 2 else 200
smin = int(sys.argv[3]) if len(sys.argv) > 3 else 120; vmin = int(sys.argv[4]) if len(sys.argv) > 4 else 120
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); m = ((hsv[..., 1] > smin) & (hsv[..., 2] > vmin)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
rows = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < mn: continue
    col = im[lab == i].mean(0)[::-1].astype(int); hue = int(np.median(hsv[..., 0][lab == i]))
    rows.append((cen[i][0], cen[i][1], x, y, w, h, a, '#%02x%02x%02x' % tuple(col), hue))
for r in sorted(rows, key=lambda r: (r[1] // 50, r[0])):
    print(f'c=({r[0]:.1f},{r[1]:.1f}) box=({r[2]},{r[3]},{r[4]}x{r[5]}) area={r[6]} col={r[7]} hue={r[8]}')
