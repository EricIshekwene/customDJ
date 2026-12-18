"""Enclosed white regions of the clean page-28 drawing (each key cap, pad, knob face, slot and frame interior is one).

usage: python3 -I blobs.py <clean10.png> <out.json>            # every enclosed region, in panel mm
       python3 -I blobs.py <clean10.png> --near x y [w d]      # regions whose centre is within 4 mm of (x, y) mm
The image comes from clean_render.py (10 px/mm, pixel 0,0 = panel -5,-62 mm). A region's bbox is the inside of its
outline; the outline itself is about 0.1 mm thick at this scale, so outer sizes are bbox + 0.2 mm."""
import sys, json
import numpy as np, cv2
S = 10.0; OX, OY = -5.0, -62.0
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
white = (im > 170).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(white, connectivity=4)
regs = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 12 or (w > 7000): continue
    regs.append({'x': round(OX + (x + w / 2) / S, 2), 'y': round(OY + (y + h / 2) / S, 2), 'w': round(w / S, 2), 'd': round(h / S, 2), 'fill': round(a / float(w * h), 3), 'area_mm2': round(a / S / S, 1)})
if '--near' in sys.argv:
    k = sys.argv.index('--near'); qx, qy = float(sys.argv[k + 1]), float(sys.argv[k + 2])
    qw = float(sys.argv[k + 3]) if len(sys.argv) > k + 3 else None
    for r in sorted(regs, key=lambda r: abs(r['x'] - qx) + abs(r['y'] - qy)):
        if abs(r['x'] - qx) < 4 and abs(r['y'] - qy) < 4 and r['w'] > 1.5: print(r)
else:
    json.dump(regs, open(sys.argv[2], 'w')); print(len(regs), 'regions ->', sys.argv[2])
