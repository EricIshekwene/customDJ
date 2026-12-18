"""Centroid of bright or saturated pixels in a window: python3 -I blob.py img x0,y0,x1,y1 mode(bright|sat|dark) thr"""
import sys, numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); x0, y0, x1, y1 = map(int, sys.argv[2].split(',')); mode = sys.argv[3]; thr = float(sys.argv[4])
a = np.asarray(im.crop((x0, y0, x1, y1))).astype(float); L = a.mean(2); S = a.max(2) - a.min(2)
m = (L > thr) if mode == 'bright' else (S > thr) if mode == 'sat' else (L < thr)
ys, xs = np.nonzero(m)
print(round(xs.mean() + x0, 1), round(ys.mean() + y0, 1), 'n', len(xs), 'bbox', xs.min() + x0, ys.min() + y0, xs.max() + x0, ys.max() + y0)
