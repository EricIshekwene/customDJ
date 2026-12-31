"""Find lit (orange) blobs on the maker top render and print their centres in panel mm.
usage: python3 -I blobs.py <image> <px_per_mm> <origin_x> <origin_y> [min_area_px]"""
import sys, cv2, numpy as np
img = cv2.imread(sys.argv[1]); k = float(sys.argv[2]); ox, oy = float(sys.argv[3]), float(sys.argv[4])
amin = int(sys.argv[5]) if len(sys.argv) > 5 else 200
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
m = cv2.inRange(hsv, (5, 90, 120), (30, 255, 255))
n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
rows = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < amin: continue
    cx, cy = cen[i]
    rows.append(((cx - ox) / k, (cy - oy) / k, w / k, h / k, a))
for r in sorted(rows, key=lambda r: (round(r[1] / 6), r[0])):
    print('x=%7.2f y=%7.2f  w=%6.2f h=%6.2f  a=%d' % r)
