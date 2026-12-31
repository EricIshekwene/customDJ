"""List coloured (or bright) blobs in an image: centroid, area, mean colour. Used to pick pad centres for the camera solves.
usage: python3 -I tools/blobs.py <image> <sat|bright> amin amax [x0,y0,x1,y1]"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); mode = sys.argv[2]; amin, amax = float(sys.argv[3]), float(sys.argv[4])
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
m = ((hsv[..., 1] > 110) & (hsv[..., 2] > 120)) if mode == 'sat' else ((hsv[..., 2] > 200) & (hsv[..., 1] < 40))
m = m.astype(np.uint8) * 255
if len(sys.argv) > 5:
    x0, y0, x1, y1 = map(int, sys.argv[5].split(',')); roi = np.zeros_like(m); roi[y0:y1, x0:x1] = 255; m &= roi
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
for i in range(1, n):
    a = st[i, cv2.CC_STAT_AREA]
    if amin <= a <= amax:
        col = im[lab == i].mean(0)[::-1]
        print('%7.1f %7.1f  area %6d  bbox %4d %4d %3dx%3d  rgb #%02x%02x%02x' % (cen[i][0], cen[i][1], a, st[i, 0], st[i, 1], st[i, 2], st[i, 3], *[int(v) for v in col]))
