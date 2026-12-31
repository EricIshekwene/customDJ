"""Sample colours of the maker top render (reloop TP.jpg) at panel mm points.
usage: python3 -I tools/sample.py name:x,y[,r_mm] ...   prints median and brightest-quartile colour in a small window"""
import sys, os
import numpy as np
from PIL import Image
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
im = np.array(Image.open(os.path.join(DEV, 'raw/photos-official/reloop_238128_TP.jpg')).convert('RGB')).astype(int)
OX, OY, SX, SY = 318.75, 92.5, 1161.5 / 290, 1604 / 400
for s in sys.argv[1:]:
    n, v = s.split(':'); p = list(map(float, v.split(','))); x, y = p[0], p[1]; r = p[2] if len(p) > 2 else 1.0
    px, py = OX + x * SX, OY + y * SY; R = max(1, int(r * SX))
    win = im[int(py) - R:int(py) + R + 1, int(px) - R:int(px) + R + 1].reshape(-1, 3)
    med = np.median(win, 0).astype(int); lum = win.sum(1); top = win[lum >= np.percentile(lum, 85)].mean(0).astype(int)
    print('%-16s med #%02x%02x%02x  bright #%02x%02x%02x' % (n, *med, *top))
