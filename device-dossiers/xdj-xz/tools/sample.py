"""Mean RGB of small patches at panel coords in the maker top render and our top render.
usage: sample.py <maker_top> <our_top_render> <k> <y0> name:x,y ..."""
import sys, numpy as np
from PIL import Image
A = np.asarray(Image.open(sys.argv[1]).convert('RGB'), float); B = Image.open(sys.argv[2]).convert('RGB')
k, y0 = float(sys.argv[3]), float(sys.argv[4]); B = np.asarray(B.resize((A.shape[1], A.shape[0])), float)
for s in sys.argv[5:]:
    n, xy = s.split(':'); x, y = map(float, xy.split(',')); px, py = int(x * k), int((y - y0) * k); r = 8
    a = A[py - r:py + r, px - r:px + r].reshape(-1, 3).mean(0); b = B[py - r:py + r, px - r:px + r].reshape(-1, 3).mean(0)
    print('%-12s maker %s  ours %s' % (n, a.round().astype(int), b.round().astype(int)))
