"""Silhouette heights above the top face from a straight-on maker elevation (front, rear or end render).

usage: python3 -I silhouette.py <image> <x_left_px> <x_right_px> <z0_px> <width_mm> <top_edge_px> u1 u2 ... [--thr 200]
For each position u (mm from the body's left edge in the image) prints the highest non-background pixel above the
top edge, in mm above the top face (median over +-0.4 mm). The highest part anywhere along that line of sight wins."""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
a = sys.argv[1:]
thr = float(a[a.index('--thr') + 1]) if '--thr' in a else 200
if '--thr' in a: i = a.index('--thr'); a = a[:i] + a[i + 2:]
im = np.asarray(Image.open(a[0]).convert('L')).astype(int)
xl, xr, z0, wmm, top = map(float, a[1:6]); S = (xr - xl) / wmm
for u in map(float, a[6:]):
    hs = []
    for dx in np.linspace(-0.4, 0.4, 5):
        col = im[:int(top), int(xl + (u + dx) * S)]; nz = np.where(col < thr)[0]
        hs.append((top - nz.min()) / S if len(nz) else 0.0)
    print(f'u {u:7.2f}  height above top {np.median(hs):6.2f} mm  (top face {(z0 - top) / S:.2f} mm above the base line)')
