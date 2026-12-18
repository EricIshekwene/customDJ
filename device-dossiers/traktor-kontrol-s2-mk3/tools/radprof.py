"""Radial profile (mean grey per radius, over angle ranges) around a centre given in panel mm.
usage: python3 -I radprof.py <image> <px_per_mm> <ox,oy> <cx_mm,cy_mm> <r0_mm> <r1_mm> [step_mm] [angles a0:a1,...]"""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(',')); cx, cy = map(float, sys.argv[4].split(','))
r0, r1 = float(sys.argv[5]), float(sys.argv[6]); st = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
angs = [tuple(map(float, s.split(':'))) for s in sys.argv[8].split(',')] if len(sys.argv) > 8 else [(0, 360)]
for r in np.arange(r0, r1 + 1e-9, st):
    row = []
    for a0, a1 in angs:
        t = np.radians(np.linspace(a0, a1, 90)); x = ox + (cx + r * np.cos(t)) * k; y = oy + (cy + r * np.sin(t)) * k
        v = im[np.clip(y.round().astype(int), 0, im.shape[0] - 1), np.clip(x.round().astype(int), 0, im.shape[1] - 1)]
        row.append(f'{v.mean():6.1f}')
    print(f'{r:6.2f} ' + ' '.join(row))
