"""Find lit-red blobs (pads, keys, CUE rings) in an image and print their centroids, area and bbox.
usage: python3 -I tools/blobs.py <image> [minarea] [rmin] [gmax]"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); mina = int(sys.argv[2]) if len(sys.argv) > 2 else 200
rmin = int(sys.argv[3]) if len(sys.argv) > 3 else 170; gmax = int(sys.argv[4]) if len(sys.argv) > 4 else 130
b, g, r = im[:, :, 0].astype(int), im[:, :, 1].astype(int), im[:, :, 2].astype(int)
m = ((r > rmin) & (g < gmax) & (b < gmax) & (r - g > 60)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
rows = [(cen[i][0], cen[i][1], st[i][4], st[i][0], st[i][1], st[i][2], st[i][3]) for i in range(1, n) if st[i][4] >= mina]
rows.sort(key=lambda t: (round(t[1] / 20), t[0]))
for x, y, a, bx, by, bw, bh in rows: print(f"{x:8.1f} {y:8.1f}  area {a:6d}  bbox {bx},{by} {bw}x{bh}")
