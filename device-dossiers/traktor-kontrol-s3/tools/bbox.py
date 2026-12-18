"""Body bounding box on a light or dark background: python3 -I bbox.py img [thr] [mode=light|dark]"""
import sys, numpy as np
from PIL import Image
f = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 200; mode = sys.argv[3] if len(sys.argv) > 3 else 'light'
a = np.asarray(Image.open(f).convert('L')).astype(float)
m = a < thr if mode == 'light' else a > thr
cols = m.mean(0); rows = m.mean(1)
xs = np.where(cols > 0.3)[0]; ys = np.where(rows > 0.3)[0]
x0, x1, y0, y1 = xs[0], xs[-1], ys[0], ys[-1]
print(f, a.shape, 'x', x0, x1, 'y', y0, y1, 'w', x1 - x0 + 1, 'h', y1 - y0 + 1, 'ratio %.4f' % ((x1 - x0 + 1) / (y1 - y0 + 1)))
# sub-pixel edges from the mean profile across the middle half
for name, prof, lo, hi in [('left', a[(y0+y1)//2-200:(y0+y1)//2+200, x0-6:x0+6].mean(0), x0-6, None), ('right', a[(y0+y1)//2-200:(y0+y1)//2+200, x1-5:x1+7].mean(0), x1-5, None),
                           ('top', a[y0-6:y0+6, (x0+x1)//2-300:(x0+x1)//2+300].mean(1), y0-6, None), ('bottom', a[y1-5:y1+7, (x0+x1)//2-500:(x0+x1)//2-100].mean(1), y1-5, None)]:
    print(name, ' '.join('%d' % v for v in prof))
