"""Sample colours on the zZounds top render at panel mm (private aid).  usage: python3 -I tools/sample.py name:x,y,r [...]
Prints the median colour, the median of the 15 % most saturated pixels and of the 15 % brightest pixels in a disc of radius r mm."""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open('raw/photos-retailer/zzounds_Pioneer_DJM-A9_Professional_DJ_Mixer-6-_860278-648f8e633143541f4753a57aa6be42c6.jpg').convert('RGB')).astype(float)
k, oy = 6.5513, 225.9
hx = lambda c: '#%02x%02x%02x' % tuple(int(round(v)) for v in c)
for a in sys.argv[1:]:
    nm, v = a.split(':'); x, y, r = map(float, v.split(','))
    X, Y, R = x * k, y * k + oy, r * k; yy, xx = np.mgrid[int(Y - R):int(Y + R) + 1, int(X - R):int(X + R) + 1]
    m = (xx - X) ** 2 + (yy - Y) ** 2 <= R * R; p = im[yy[m], xx[m]]
    sat = p.max(1) - p.min(1); bri = p.sum(1)
    top_s = p[sat >= np.percentile(sat, 85)]; top_b = p[bri >= np.percentile(bri, 85)]
    print(f'{nm:18s} median {hx(np.median(p, 0))}  sat {hx(np.median(top_s, 0))}  bright {hx(np.median(top_b, 0))}')
