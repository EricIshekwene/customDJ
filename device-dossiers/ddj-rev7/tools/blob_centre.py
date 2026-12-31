"""Centroid of coloured pixels in a window (for lit rings and screens).
usage: python3 -I blob_centre.py <image> <mode blue|sat|white> cx,cy,half ... ; prints one centroid per window."""
import sys
import numpy as np, cv2
im = cv2.imread(sys.argv[1]); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(float); H, S, V = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
mode = sys.argv[2]
m = ((H > 200) & (H < 250) & (S > 0.6) & (V > 0.5)) if mode == 'blue' else ((S > 0.45) & (V > 0.4)) if mode == 'sat' else ((S < 0.15) & (V > 0.85))
for w in sys.argv[3:]:
    cx, cy, h = map(int, w.split(',')); sub = m[cy - h:cy + h, cx - h:cx + h]; ys, xs = np.nonzero(sub)
    if len(xs) == 0: print(w, 'none'); continue
    if mode == 'blue':  # fit an ellipse to the ring pixels
        pts = np.stack([xs + cx - h, ys + cy - h], 1).astype(np.float32); (ex, ey), (a, b), ang = cv2.fitEllipse(pts); print(w, 'ellipse %.1f %.1f  axes %.1f %.1f n=%d' % (ex, ey, a, b, len(xs)))
    else: print(w, 'centroid %.1f %.1f n=%d' % (xs.mean() + cx - h, ys.mean() + cy - h, len(xs)))
