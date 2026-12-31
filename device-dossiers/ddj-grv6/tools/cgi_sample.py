"""Sample colours on the maker's top CGI at top-panel mm points (private look-up helper).
usage: python3 -I cgi_sample.py <top.webp> x,y [x,y ...]
Body box from the alpha channel; mm = px / (bbox width / 711.4); y from the rear of the bbox (rear jacks excluded by row scan)."""
import sys
import numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('RGBA')); A = im[..., 3] > 128
ys, xs = np.where(A); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
k = (x1 - x0 + 1) / 711.4
# the top edge of the body proper: first row where the opaque run is > 90 % of the width
for y in range(y0, y1):
    r = np.where(A[y])[0]
    if len(r) > 0.9 * (x1 - x0): yb = y; break
print('bbox', x0, x1, y0, y1, 'px/mm %.4f' % k, 'body rows from', yb, 'depth mm %.2f' % ((y1 - yb + 1) / k), 'total %.2f' % ((y1 - y0 + 1) / k))
for a in sys.argv[2:]:
    x, y = map(float, a.split(',')); px, py = int(x0 + x * k), int(yb + y * k)
    p = im[py - 2:py + 3, px - 2:px + 3, :3].reshape(-1, 3).mean(0)
    print('%7.1f %7.1f  #%02x%02x%02x' % (x, y, *[int(v) for v in p]))
