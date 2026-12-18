"""Find the top plate's edges in a straight top image: mean colour profiles across rows/columns.
usage: python3 -I tools/plate_bbox.py <image> [x0,y0,x1,y1 search box] -- prints the strongest edges in each half."""
import sys
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
H, W = im.shape
x0, y0, x1, y1 = map(int, sys.argv[2].split(',')) if len(sys.argv) > 2 else (0, 0, W, H)
sub = im[y0:y1, x0:x1]
def edges(prof, off, label):
    g = np.abs(np.diff(prof)); n = len(g); h = n // 2
    a = np.argsort(-g[:h])[:4]; b = np.argsort(-g[h:])[:4] + h
    print(label, 'first half', [(int(i + off), round(float(g[i]), 1)) for i in a], 'second half', [(int(i + off), round(float(g[i]), 1)) for i in b])
# columns: use the middle band of rows; rows: middle band of columns
mid_r = sub[int(sub.shape[0] * 0.3):int(sub.shape[0] * 0.7), :]
mid_c = sub[:, int(sub.shape[1] * 0.3):int(sub.shape[1] * 0.7)]
edges(mid_r.mean(0), x0, 'x edges (col means)')
edges(mid_c.mean(1), y0, 'y edges (row means)')
