"""Find pad-like blobs (saturated colours, or bright patches) in an image region and print their centroids.
usage: python3 -I find_blobs.py <image> x0 y0 x1 y1 <sat|bright|dark> [min_area] [max_area]
Prints one line per blob: cx cy area w h, sorted by y then x."""
import sys
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0]); x0, y0, x1, y1 = map(int, a[1:5]); mode = a[5]
amin = float(a[6]) if len(a) > 6 else 30; amax = float(a[7]) if len(a) > 7 else 1e9
sub = im[y0:y1, x0:x1]; hsv = cv2.cvtColor(sub, cv2.COLOR_BGR2HSV)
if mode == 'sat': m = ((hsv[..., 1] > 110) & (hsv[..., 2] > 120)).astype(np.uint8)
elif mode == 'bright': m = (cv2.cvtColor(sub, cv2.COLOR_BGR2GRAY) > 165).astype(np.uint8)
else: m = (cv2.cvtColor(sub, cv2.COLOR_BGR2GRAY) < 40).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
out = [(cen[i][0] + x0, cen[i][1] + y0, st[i][4], st[i][2], st[i][3]) for i in range(1, n) if amin <= st[i][4] <= amax]
for c in sorted(out, key=lambda t: (round(t[1] / 15), t[0])): print('%.1f %.1f %d %d %d' % c)
