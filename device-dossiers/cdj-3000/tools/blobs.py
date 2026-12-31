"""List coloured blobs (centroid, area, bbox) in an image, for picking camera points.
usage: python3 -I blobs.py <image> <name:hmin,hmax,smin,vmin[,minarea]> [...]   (OpenCV HSV, H 0-179)"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
for spec in sys.argv[2:]:
    name, v = spec.split(':'); vals = list(map(int, v.split(','))); h0, h1, s0, v0 = vals[:4]; mina = vals[4] if len(vals) > 4 else 150
    m = cv2.inRange(hsv, (h0, s0, v0), (h1, 255, 255)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    rows = sorted([(int(st[i, 4]), round(cen[i, 0], 1), round(cen[i, 1], 1), [int(t) for t in st[i, :4]]) for i in range(1, n) if st[i, 4] > mina], reverse=True)[:16]
    print(name); [print('  area', r[0], 'centre', r[1], r[2], 'bbox', r[3]) for r in rows]
