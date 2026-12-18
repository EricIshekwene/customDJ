"""Find small bright coloured blobs (meter LEDs) on the zZounds top render, in panel mm.
usage: python3 -I photo_blobs.py <top image> [x0 y0 x1 y1 mm window]
Scale: the body spans x 2.5..1724 px = 285 mm (6.0403 px/mm), rear edge at y = 84 px."""
import sys
import numpy as np, cv2
S, OX, OY = 6.0403, 2.5, 84.0
im = cv2.imread(sys.argv[1]); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
win = list(map(float, sys.argv[2:6])) if len(sys.argv) > 5 else [0, 0, 285, 414]
m = ((hsv[..., 1] > 120) & (hsv[..., 2] > 150)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
for i in range(1, n):
    x, y, w, h, a = st[i]
    if not (40 <= a <= 400 and 0.6 < w / h < 1.6): continue
    cx, cy = (cen[i][0] - OX) / S, (cen[i][1] - OY) / S
    if win[0] <= cx <= win[2] and win[1] <= cy <= win[3]:
        b, g, r = im[int(cen[i][1]), int(cen[i][0])]
        print(f'{cx:7.2f} {cy:7.2f}  d={((w + h) / 2) / S:4.2f}  rgb=#{r:02x}{g:02x}{b:02x}')
