"""Find the body edges of a top render on white: usage python3 -I tools/edges.py img"""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
h, w = a.shape; dark = a < 128
# left/right edge per row band, top/bottom per column band
for name, rows in (('rows 30%', int(h * 0.3)), ('rows 50%', int(h * 0.5)), ('rows 75%', int(h * 0.75))):
    r = dark[rows - 5:rows + 5].mean(0); xs = np.where(r > 0.5)[0]; print(name, 'x', xs[0], xs[-1])
for name, cols in (('cols 25%', int(w * 0.35)), ('cols 50%', int(w * 0.5)), ('cols 75%', int(w * 0.62))):
    c = dark[:, cols - 5:cols + 5].mean(1); ys = np.where(c > 0.5)[0]; print(name, 'y', ys[0], ys[-1])
