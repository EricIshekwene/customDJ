"""Sample colours from the maker top render (orthographic, 4546x2372): body x 1..4544 px, rear edge y 59 px,
6.2072 px per mm (body depth 2247 px = 362.0 mm, the drawing's depth). usage: python3 -I sample_colors.py <render> x,y,w,d[,mode] ...
mode: lit (median of the most saturated/bright 15 %), mean (median of all), dark (median of the darkest 30 %)."""
import sys
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float); K = 6.2072; OX, OY = 1.0, 59.0
for arg in sys.argv[2:]:
    p = arg.split(','); x, y, w, d = map(float, p[:4]); mode = p[4] if len(p) > 4 else 'lit'
    a = im[int(OY + (y - d / 2) * K):int(OY + (y + d / 2) * K), int(OX + (x - w / 2) * K):int(OX + (x + w / 2) * K)].reshape(-1, 3)
    mx = a.max(1); mn = a.min(1); sat = (mx - mn) / (mx + 1)
    if mode == 'lit': sc = sat * mx; sel = a[sc >= np.quantile(sc, 0.85)]
    elif mode == 'dark': sel = a[mx <= np.quantile(mx, 0.3)]
    elif mode == 'bright': sel = a[mx >= np.quantile(mx, 0.85)]
    else: sel = a
    c = np.median(sel, 0)
    print(arg, '#%02x%02x%02x' % tuple(int(v) for v in c))
