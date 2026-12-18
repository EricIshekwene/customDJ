"""List coloured blobs (lit keys, rings, pads) in a reference image: centroid, area, bbox, per colour class.
usage: python3 -I tools/blobs.py <image> <class> [min_area]   classes: orange green blue lit"""
import sys
import numpy as np, cv2
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); R, G, B = im[..., 0], im[..., 1], im[..., 2]
mx, mn = im.max(2), im.min(2)
cls = sys.argv[2]; amin = int(sys.argv[3]) if len(sys.argv) > 3 else 20
M = {'orange': (R > 190) & (G > 80) & (G < 200) & (B < 110) & (R - B > 110),
     'green': (G > 130) & (G - R > 50) & (G - B > 40),
     'blue': (B > 200) & (B - R > 30) & (G > 120),
     'lit': (mx > 140) & (mx - mn > 80)}[cls].astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(M, 8)
rows = [(st[i, 4], cen[i], st[i, :4]) for i in range(1, n) if st[i, 4] >= amin]
for a, c, b in sorted(rows, key=lambda r: (r[1][1], r[1][0])):
    print('%6.1f %6.1f  area %5d  bbox %s' % (c[0], c[1], a, list(b)))
