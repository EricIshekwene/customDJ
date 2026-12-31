"""Find closed rectangular outlines (keys, pads, frames, slots) on the clean redraw of the ONE manual p5 (clean_page.py, 8 px/mm).
usage: python3 -I rects.py <clean8.png> <origin_x_px,origin_y_px> [min_mm] [max_mm]
Prints centre x,y and w,d in mm (top-panel frame) of each inner contour that is close to a rectangle."""
import sys
import numpy as np, cv2
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); ox, oy = [float(v) for v in sys.argv[2].split(',')]; ppm = 8.0
mn = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0; mx = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0
bw = (im < 160).astype(np.uint8) * 255
cnts, hier = cv2.findContours(bw, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
rows = []
for i, c in enumerate(cnts):
    if hier[0][i][3] < 0: continue  # keep holes (the white inside of an outline)
    x, y, w, h = cv2.boundingRect(c); a = cv2.contourArea(c)
    if w < mn * ppm or h < mn * ppm or w > mx * ppm or h > mx * ppm: continue
    fill = a / (w * h)
    if fill < 0.85: continue
    rows.append(((x + w / 2 - ox) / ppm, (y + h / 2 - oy) / ppm, w / ppm, h / ppm, fill))
rows.sort(key=lambda r: (round(r[1] / 3), r[0]))
for r in rows: print('%7.2f %7.2f   %6.2f x %6.2f   fill %.2f' % r)
print(len(rows), 'rects')
