"""Alpha-mask profile of a straight front/rear maker render (transparent PNG): body extents, scale by width, column heights.
usage: elev_mask.py <png> [x_mm ...]   prints width px, px/mm (482 mm), bottom row, and for each column x (mm from the image's left body edge) the top z in mm"""
import sys
import numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('RGBA')); a = im[:, :, 3] > 128
cols = np.where(a.any(0))[0]; rows = np.where(a.any(1))[0]
x0, x1 = cols[0], cols[-1]; k = (x1 - x0 + 1) / 482.0
bottom = rows[-1]
print('size', im.shape[1], im.shape[0], 'body x', x0, x1, 'px/mm', round(k, 4), 'bottom row', bottom, 'top row', rows[0], 'overall h mm', round((bottom - rows[0] + 1) / k, 2))
# height profile: for each mm column, top-most opaque row
prof = []
for xm in np.arange(0, 482, 0.5):
    c = int(x0 + xm * k); col = np.where(a[:, c])[0]
    prof.append((xm, round((bottom - col[0] + 1) / k, 2) if len(col) else None))
# body top: most common height
import collections
hs = collections.Counter(round(h, 1) for _, h in prof if h); print('common heights', hs.most_common(8))
for xm in sys.argv[2:]:
    xm = float(xm); c = int(x0 + xm * k); col = np.where(a[:, c])[0]; print('x', xm, 'top z', round((bottom - col[0] + 1) / k, 2))
mx = max(prof, key=lambda t: t[1] or 0); print('max', mx)
