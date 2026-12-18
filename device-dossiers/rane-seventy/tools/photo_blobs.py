"""Find small bright coloured blobs (meter LEDs, lit keys) on the maker orthographic top render, in panel mm.
usage: python3 -I tools/photo_blobs.py <image> <px_per_mm> <ox,oy> [x0 y0 x1 y1 mm window] [min_area max_area]
Ortho press render raw/photos-official/ddt_Seventy_Ortho_8x10.jpg: body x 527.3..1391.6 px = 285 mm (3.0326 px/mm),
rear edge y 130.3 px."""
import sys
import numpy as np, cv2
im = cv2.imread(sys.argv[1]); S = float(sys.argv[2]); OX, OY = map(float, sys.argv[3].split(','))
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
win = list(map(float, sys.argv[4:8])) if len(sys.argv) > 7 else [0, 0, 285, 415]
amin, amax = (float(sys.argv[8]), float(sys.argv[9])) if len(sys.argv) > 9 else (4, 400)
m = ((hsv[..., 1] > 110) & (hsv[..., 2] > 140)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
for i in range(1, n):
    x, y, w, h, a = st[i]
    if not (amin <= a <= amax): continue
    cx, cy = (cen[i][0] - OX) / S, (cen[i][1] - OY) / S
    if win[0] <= cx <= win[2] and win[1] <= cy <= win[3]:
        b, g, r = im[int(cen[i][1]), int(cen[i][0])]
        print(f'{cx:7.2f} {cy:7.2f}  w={w / S:5.2f} d={h / S:5.2f} a={a:4d} rgb=#{r:02x}{g:02x}{b:02x}')
