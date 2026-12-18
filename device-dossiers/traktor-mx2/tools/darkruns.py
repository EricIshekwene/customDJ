"""Find dark slots: for a given mm window, print rows/cols where gray < th, in mm."""
import sys, numpy as np
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
g = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float).mean(2)
x0, x1, y0, y1, th = map(float, sys.argv[2:7])
px = lambda v: int(round(X0 + v * S)); py = lambda v: int(round(Y0 + v * S))
sub = g[py(y0):py(y1), px(x0):px(x1)] < th
cols = sub.sum(0); rows = sub.sum(1)
xs = np.where(cols > 0.5 * cols.max())[0]; ys = np.where(rows > 0.5 * rows.max())[0]
print('cols>50%%: x %.2f..%.2f' % ((px(x0) + xs[0] - X0) / S, (px(x0) + xs[-1] + 1 - X0) / S), 'rows>50%%: y %.2f..%.2f' % ((py(y0) + ys[0] - Y0) / S, (py(y0) + ys[-1] + 1 - Y0) / S))
print('col profile:', ' '.join('%.2f:%d' % ((px(x0) + i - X0) / S, c) for i, c in enumerate(cols) if c))
