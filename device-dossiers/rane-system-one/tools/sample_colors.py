"""Median colour of small boxes on a top render at given mm positions (straight-down render, linear mm -> px map).
usage: python3 -I sample_colors.py <img> <origin_px x,y> <px_per_mm> <half_box_mm> name=x,y [name=x,y ...]"""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
ox, oy = map(float, sys.argv[2].split(',')); k = float(sys.argv[3]); hb = float(sys.argv[4])
for a in sys.argv[5:]:
    n, v = a.split('='); x, y = map(float, v.split(','))
    px, py = ox + k * x, oy + k * y; r = max(1, int(hb * k))
    box = im[int(py) - r:int(py) + r + 1, int(px) - r:int(px) + r + 1].reshape(-1, 3)
    m = np.median(box, axis=0).astype(int)
    print(f'{n:18s} ({x:7.2f},{y:7.2f}) #{m[0]:02x}{m[1]:02x}{m[2]:02x}')
