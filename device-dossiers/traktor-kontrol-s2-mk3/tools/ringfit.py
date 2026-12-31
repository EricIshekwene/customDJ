"""Fit circles to the outer dark/light edge of round parts on a top image: refine centre and diameter.
usage: python3 -I ringfit.py <image> <px_per_mm> <ox,oy> <cx,cy,r_guess_mm>... (radial edge search +-3 mm, strongest gradient)"""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(','))
for spec in sys.argv[4:]:
    cx, cy, rg = map(float, spec.split(','))
    for it in range(3):
        pts = []
        for t in np.radians(np.arange(0, 360, 3)):
            rs = np.arange(rg - 3, rg + 3, 0.05); x = ox + (cx + rs * np.cos(t)) * k; y = oy + (cy + rs * np.sin(t)) * k
            v = im[np.clip(y.round().astype(int), 0, im.shape[0] - 1), np.clip(x.round().astype(int), 0, im.shape[1] - 1)]
            g = np.abs(np.diff(v)); i = int(np.argmax(g)); r = rs[i] + 0.025; pts.append((cx + r * np.cos(t), cy + r * np.sin(t)))
        P = np.array(pts); A = np.c_[2 * P, np.ones(len(P))]; b = (P ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
        cx, cy = s[0], s[1]; R = np.sqrt(s[2] + cx ** 2 + cy ** 2); res = np.abs(np.sqrt(((P - [cx, cy]) ** 2).sum(1)) - R); rg = R
    print(f'{spec:>22} -> centre ({cx:.2f}, {cy:.2f}) dia {2*R:.2f}  resid median {np.median(res):.2f} mm')
