"""Median colour of small patches of an orthographic top render, given panel mm (scale + origin). usage:
python3 -I sample.py <image> <px_per_mm> <ox,oy> name:x,y[,r_mm] ..."""
import sys, numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float); k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(','))
for a in sys.argv[4:]:
    n, v = a.split(':'); p = list(map(float, v.split(','))); r = p[2] if len(p) > 2 else 1.0
    cx, cy = ox + p[0] * k, oy + p[1] * k; R = max(1, int(r * k))
    patch = im[int(cy - R):int(cy + R) + 1, int(cx - R):int(cx + R) + 1].reshape(-1, 3); m = np.median(patch, 0)
    print(f"{n:16s} #{int(m[0]):02x}{int(m[1]):02x}{int(m[2]):02x}  (std {patch.std(0).mean():.1f})")
