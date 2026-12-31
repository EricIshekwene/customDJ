"""Enclosed white regions of the clean top drawing (each key cap, pad, knob face, slot and frame interior is one).

usage: python3 -I blobs.py <clean10.png> <out.json>                  # every enclosed region, in panel mm
       python3 -I blobs.py <clean10.png> --near x y [r]              # regions whose centre is within r (4) mm of (x, y)
       python3 -I blobs.py <clean10.png> --box x0 y0 x1 y1 [minw]    # regions whose centre is inside the box
The image comes from clean_render.py (10 px/mm, pixel 0,0 = panel -5,-5 mm). A region's bbox is the inside of its outline."""
import sys, json
import numpy as np, cv2
S = 10.0; OX, OY = -5.0, -5.0
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
white = (im > 170).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(white, connectivity=4)
regs = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 12 or w > 4000: continue
    regs.append({'x': round(OX + (x + w / 2) / S, 2), 'y': round(OY + (y + h / 2) / S, 2), 'w': round(w / S, 2), 'd': round(h / S, 2),
                 'fill': round(a / float(w * h), 3), 'area_mm2': round(a / S / S, 1), 'cx': round(OX + cen[i][0] / S, 2), 'cy': round(OY + cen[i][1] / S, 2)})
a = sys.argv
if '--near' in a:
    k = a.index('--near'); qx, qy = float(a[k + 1]), float(a[k + 2]); rr = float(a[k + 3]) if len(a) > k + 3 else 4
    for r in sorted(regs, key=lambda r: abs(r['x'] - qx) + abs(r['y'] - qy)):
        if abs(r['x'] - qx) < rr and abs(r['y'] - qy) < rr and r['w'] > 1.0: print(r)
elif '--box' in a:
    k = a.index('--box'); x0, y0, x1, y1 = map(float, a[k + 1:k + 5]); mw = float(a[k + 5]) if len(a) > k + 5 else 2.0
    for r in sorted(regs, key=lambda r: (round(r['y']), r['x'])):
        if x0 <= r['x'] <= x1 and y0 <= r['y'] <= y1 and r['w'] >= mw and r['d'] >= mw: print(r)
else:
    json.dump(regs, open(a[2], 'w')); print(len(regs), 'regions ->', a[2])
