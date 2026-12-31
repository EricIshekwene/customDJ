"""(adapted from the sl-1200mk7 helper) Median radial profile in mm for one or more top images: python3 -I radial_mm.py r0_mm r1_mm step_mm img:cx:cy:px_per_mm:a0:a1 ..."""
import sys, math, numpy as np
from PIL import Image
r0, r1, st = map(float, sys.argv[1:4]); specs = sys.argv[4:]; cols = []
for s in specs:
    f, cx, cy, k, a0, a1 = s.rsplit(':', 5); cx, cy, k, a0, a1 = map(float, (cx, cy, k, a0, a1))
    im = np.asarray(Image.open(f).convert('L')).astype(float); rs = np.arange(r0, r1, st); out = []
    for r in rs:
        v = [im[int(round(cy + r * k * math.sin(math.radians(t)))), int(round(cx + r * k * math.cos(math.radians(t))))] for t in np.arange(a0, a1, 2)]
        out.append(np.median(v))
    cols.append(out)
for i, r in enumerate(np.arange(r0, r1, st)): print(f'{r:6.1f} ' + ' '.join(f'{c[i]:6.1f} ' + '#' * int(c[i] / 10) + ' ' * (26 - int(c[i] / 10)) for c in cols))
