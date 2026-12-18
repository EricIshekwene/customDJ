"""Find closed rectangular outlines (keys, pads, frames, slots) on a clean redraw (clean_page.py).
usage: python3 -I rects.py <clean.png> <origin_px x,y> <px_per_mm> [min_mm] [max_mm] [x0,y0,x1,y1 mm window]
Prints centre x,y and w,d in mm (top-panel frame) of each inner contour (hole) that is close to a rectangle."""
import sys
import numpy as np, cv2
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); ox, oy = map(float, sys.argv[2].split(',')); ppm = float(sys.argv[3])
mn = float(sys.argv[4]) if len(sys.argv) > 4 else 3.0; mx = float(sys.argv[5]) if len(sys.argv) > 5 else 60.0
win = [float(v) for v in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
bw = (im < 160).astype(np.uint8) * 255
cnts, hier = cv2.findContours(bw, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
rows = []
for i, c in enumerate(cnts):
    if hier[0][i][3] < 0: continue
    x, y, w, h = cv2.boundingRect(c); a = cv2.contourArea(c)
    if w < mn * ppm or h < mn * ppm or w > mx * ppm or h > mx * ppm: continue
    fill = a / (w * h)
    if fill < 0.80: continue
    r = ((x + w / 2 - ox) / ppm, (y + h / 2 - oy) / ppm, w / ppm, h / ppm, fill)
    if win and not (win[0] <= r[0] <= win[2] and win[1] <= r[1] <= win[3]): continue
    rows.append(r)
rows.sort(key=lambda r: (round(r[1] / 3), r[0]))
for r in rows: print('%7.2f %7.2f   %6.2f x %6.2f   fill %.2f' % r)
print(len(rows), 'rects')
