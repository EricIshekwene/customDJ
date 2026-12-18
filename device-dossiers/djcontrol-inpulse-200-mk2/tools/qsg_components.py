"""List closed white regions (key caps, pads, slots, frames) in the Serato quick-start top line drawing.
usage: python3 -I qsg_components.py <drawing.png> <out.json>
Prints each region's bounding box in px and in mm (scale and origin given below)."""
import sys, json
import numpy as np, cv2
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
white = (im > 170).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(white, connectivity=4)
out = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 60 or w > 1500: continue
    fill = a / (w * h)
    out.append({'i': i, 'x0': int(x), 'y0': int(y), 'x1': int(x + w), 'y1': int(y + h), 'w': int(w), 'h': int(h), 'area': int(a), 'fill': round(fill, 3), 'cx': round(float(cen[i][0]), 1), 'cy': round(float(cen[i][1]), 1)})
json.dump(out, open(sys.argv[2], 'w'), indent=0)
print(len(out), 'regions')
