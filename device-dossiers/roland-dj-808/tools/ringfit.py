"""Fit a circle to pixels of a mask inside an annulus, and print a radial profile.
usage: python3 -I ringfit.py <rect.png> cx cy r0 r1 mode [S] [m] [sectors]
mode: green (lit green), bright (V>200), white (S<40,V>150), edge (gradient magnitude peak). Prints the fitted centre/radius (mm)
and the mean V / green fraction per 0.5 mm radius from 0 to r1+5. sectors: e.g. 0,360 or 200,340 (degrees, image y down)."""
import sys, math
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0]); cx, cy, r0, r1 = map(float, a[1:5]); mode = a[5]; S = float(a[6]) if len(a) > 6 else 5; m = float(a[7]) if len(a) > 7 else 6
sec = list(map(float, a[8].split(','))) if len(a) > 8 else [0, 360]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); H, Sa, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]; X = xx / S - m; Y = yy / S - m
R = np.hypot(X - cx, Y - cy); A = (np.degrees(np.arctan2(Y - cy, X - cx)) + 360) % 360
insec = (A >= sec[0]) & (A <= sec[1]) if sec[0] < sec[1] else (A >= sec[0]) | (A <= sec[1])
if mode == 'green': mk = (H > 35) & (H < 85) & (Sa > 90) & (V > 120)
elif mode == 'bright': mk = V > 200
elif mode == 'white': mk = (Sa < 40) & (V > 150)
else: mk = V > 0
sel = mk & (R >= r0) & (R <= r1) & insec
px, py = X[sel], Y[sel]
if len(px) > 10:
    Am = np.c_[2 * px, 2 * py, np.ones(len(px))]; b = px ** 2 + py ** 2; c = np.linalg.lstsq(Am, b, rcond=None)[0]
    fx, fy = c[0], c[1]; fr = math.sqrt(c[2] + fx ** 2 + fy ** 2); print('fit centre %.2f %.2f  r %.2f (dia %.2f)  n=%d' % (fx, fy, fr, 2 * fr, len(px)))
for r in np.arange(0, r1 + 5, 0.5):
    ring = (R >= r) & (R < r + 0.5) & insec
    if ring.sum() == 0: continue
    print('r %5.1f  V %5.1f  S %5.1f  green %.2f' % (r, V[ring].mean(), Sa[ring].mean(), ((H > 35) & (H < 85) & (Sa > 90) & (V > 120))[ring].mean()))
