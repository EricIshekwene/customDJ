"""List enclosed white regions (key outlines, rings, slots) in the clean redraw of the manual top drawing, in mm.
usage: python3 -I shapes.py <clean.png> <px_per_pt> <clip_x0_pt> <clip_y0_pt> <mm_per_pt> <origin_x_pt> <origin_y_pt> [min_mm] [max_mm] [x0 y0 x1 y1 mm window]
Prints centre (mm), bbox w x d (mm), area ratio to bbox (1 = rect, 0.785 = circle) and a circularity measure."""
import sys, cv2, numpy as np
a = sys.argv[1:]; im = cv2.imread(a[0], cv2.IMREAD_GRAYSCALE); ppt = float(a[1]); cx0, cy0 = float(a[2]), float(a[3]); k = float(a[4]); ox, oy = float(a[5]), float(a[6])
mn = float(a[7]) if len(a) > 7 else 2; mx = float(a[8]) if len(a) > 8 else 60; win = list(map(float, a[9:13])) if len(a) > 12 else None
pxmm = ppt / k  # px per mm
X = lambda px: ((px / ppt + cx0) - ox) * k
Y = lambda py: ((py / ppt + cy0) - oy) * k
bw = (im > 160).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(bw, 4)
rows = []
for i in range(1, n):
    x, y, w, h, area = st[i]
    wm, hm = w / pxmm, h / pxmm
    if max(wm, hm) < mn or max(wm, hm) > mx: continue
    cxm, cym = X(x + w / 2), Y(y + h / 2)
    if win and not (win[0] <= cxm <= win[2] and win[1] <= cym <= win[3]): continue
    rows.append((round(cxm, 2), round(cym, 2), round(wm, 2), round(hm, 2), round(area / (w * h), 3)))
rows.sort(key=lambda r: (round(r[1] / 4), r[0]))
for r in rows: print(*r)
