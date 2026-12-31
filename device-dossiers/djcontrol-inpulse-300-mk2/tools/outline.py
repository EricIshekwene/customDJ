"""Find the dark body outline in a top render on a white background.
usage: python3 -I tools/outline.py <image> [thresh]"""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
t = float(sys.argv[2]) if len(sys.argv) > 2 else 120
H, W = im.shape
dark = im < t
# columns: for selected rows, first/last dark px
for y in range(int(H*0.15), int(H*0.95), int(H*0.05)):
    xs = np.where(dark[y])[0]
    if len(xs): print('row', y, 'x', xs[0], xs[-1], 'w', xs[-1]-xs[0]+1)
for x in range(int(W*0.08), int(W*0.95), int(W*0.06)):
    ys = np.where(dark[:, x])[0]
    if len(ys): print('col', x, 'y', ys[0], ys[-1], 'h', ys[-1]-ys[0]+1)
