"""Read silhouettes of the maker's orthographic front/rear renders (alpha channel) in mm.
usage: python3 -I face_profile.py <render.webp> rows|cols [x0 x1]
Scale: opaque body width (px) = published 711.4 mm; z = height above the desk (lowest opaque row = 0)."""
import sys
import numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('RGBA')); A = im[..., 3] > 128
ys, xs = np.where(A); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
k = (x1 - x0 + 1) / 711.4; print('bbox px', x0, x1, y0, y1, 'px/mm %.4f' % k, 'height mm %.2f' % ((y1 - y0 + 1) / k))
z = lambda y: (y1 + 1 - y) / k
if sys.argv[2] == 'rows':
    for y in range(y0, y1 + 1, 2):
        r = np.where(A[y])[0]
        print('z %6.2f  left %7.2f  right %7.2f  n %d' % (z(y), (r.min() - x0) / k, (x1 - r.max()) / k, len(r)))
else:
    a, b = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0, 711.4)
    for xm in np.arange(a, b, 1.0):
        x = int(round(x0 + xm * k)); c = np.where(A[:, x])[0]
        print('x %7.1f top z %6.2f bottom z %6.2f' % (xm, z(c.min()), z(c.max() + 1)))
