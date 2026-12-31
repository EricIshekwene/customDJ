"""Bounding box (mm) of the black line-work inside a mm window of a clean page redraw (blue text ignored).
usage: python3 -I inkbox.py <clean.png> <dpi> <clip_x0_pt> <clip_y0_pt> <origin_x_pt> <origin_y_pt> <mm_per_pt> name:x0,y0,x1,y1 ...
Prints name, centre x,y and w,d of the ink in each window."""
import sys
import numpy as np
from PIL import Image
a = sys.argv[1:]; im = np.asarray(Image.open(a[0]).convert('RGB')).astype(int); dpi, cx0, cy0, ox, oy, s = map(float, a[1:7]); k = dpi / 72.0
ink = (im.max(2) < 140)  # black/grey line-work only (blue text has a bright blue channel)
P = lambda xm, ym: (int(round((xm / s + ox - cx0) * k)), int(round((ym / s + oy - cy0) * k)))
M = lambda px, py: ((px / k + cx0 - ox) * s, (py / k + cy0 - oy) * s)
for w in a[7:]:
    name, box = w.split(':'); x0, y0, x1, y1 = map(float, box.split(','))
    (a0, b0), (a1, b1) = P(x0, y0), P(x1, y1); sub = ink[b0:b1, a0:a1]; ys, xs = np.nonzero(sub)
    if not len(xs): print(name, 'no ink'); continue
    l, r, t, b = xs.min() + a0, xs.max() + a0 + 1, ys.min() + b0, ys.max() + b0 + 1
    (mx0, my0), (mx1, my1) = M(l, t), M(r, b)
    print('%-28s x %7.2f y %7.2f  w %6.2f d %6.2f   [%.2f,%.2f,%.2f,%.2f]' % (name, (mx0 + mx1) / 2, (my0 + my1) / 2, mx1 - mx0, my1 - my0, mx0, my0, mx1, my1))
