"""Find rectangular outlines (keys, pads, screens) in a rectified image: Canny + contours + bounding boxes.
usage: python3 -I rects.py <rect.png> k pad [wmin=4] [wmax=60] [x0 y0 x1 y1] [canny_lo=20 canny_hi=60]"""
import sys
import numpy as np, cv2
a = sys.argv[1:]; img = cv2.imread(a[0]); k, pad = float(a[1]), float(a[2]); wmin = float(a[3]) if len(a) > 3 else 4; wmax = float(a[4]) if len(a) > 4 else 60
roi = list(map(float, a[5:9])) if len(a) > 8 else None; lo, hi = (int(a[9]), int(a[10])) if len(a) > 10 else (20, 60)
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); e = cv2.Canny(g, lo, hi); e = cv2.dilate(e, np.ones((2, 2), np.uint8))
cs, hier = cv2.findContours(e, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE); rows = []
for c in cs:
    x, y, w, h = cv2.boundingRect(c)
    if not (wmin * k <= w <= wmax * k and wmin * k <= h <= wmax * k): continue
    ar = cv2.contourArea(c)
    if ar < 0.8 * w * h: continue  # nearly fills its box: a rectangle
    X0, Y0, X1, Y1 = x / k - pad, y / k - pad, (x + w) / k - pad, (y + h) / k - pad
    if roi and not (roi[0] <= X0 and X1 <= roi[2] and roi[1] <= Y0 and Y1 <= roi[3]): continue
    rows.append((round(X0, 2), round(Y0, 2), round(X1, 2), round(Y1, 2), round((X0 + X1) / 2, 2), round((Y0 + Y1) / 2, 2), round(w / k, 2), round(h / k, 2)))
rows = sorted(set(rows), key=lambda r: (round(r[5] / 4), r[4]))
# merge near-duplicates (inner and outer edge of the same outline)
out = []
for r in rows:
    if out and any(abs(r[4] - q[4]) < 1.0 and abs(r[5] - q[5]) < 1.0 and abs(r[6] - q[6]) < 2 for q in out): continue
    out.append(r)
print('x0 y0 x1 y1 cx cy w d')
for r in out: print(*r)
