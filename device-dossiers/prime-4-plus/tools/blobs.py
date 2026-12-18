"""Enclosed regions of the clean page-6 drawing: white regions (cap faces, frames, slots) and black filled regions
(dark keys, pads, filled buttons), in panel mm.

usage: python3 -I blobs.py <clean10.png> <out.json>
The image comes from clean_mm.py (10 px/mm, pixel 0,0 = panel -5,-62 mm). A region's bbox is its own pixels; a white
region inside an outline is about 0.1-0.2 mm smaller than the outline's outer edge."""
import sys, json
import numpy as np, cv2
S = 10.0; OX, OY = -5.0, -62.0
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); regs = []
for kind, mask in (('white', (im > 170).astype(np.uint8)), ('black', (im < 70).astype(np.uint8))):
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask, connectivity=4)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 40 or w > 3000: continue
        regs.append({'k': kind, 'x': round(OX + (x + w / 2) / S, 2), 'y': round(OY + (y + h / 2) / S, 2), 'w': round(w / S, 2), 'd': round(h / S, 2),
                     'fill': round(a / float(w * h), 3)})
json.dump(regs, open(sys.argv[2], 'w')); print(len(regs), 'regions ->', sys.argv[2])
