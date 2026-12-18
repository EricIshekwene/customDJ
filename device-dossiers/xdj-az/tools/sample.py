"""Sample colours on the maker top render at panel mm positions (k = 3000/895 px per mm, origin (150, 351) px).
usage: python3 -I sample.py <render> name:x,y[,r] ...   prints the median of the brightest-saturated pixels and the plain median."""
import sys, numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float); K = 3000 / 895; OX, OY = 150, 351
for a in sys.argv[2:]:
    n, v = a.split(':'); v = list(map(float, v.split(','))); x, y = v[0], v[1]; r = v[2] if len(v) > 2 else 2
    px, py = OX + x * K, OY + y * K; R = max(2, int(r * K))
    patch = im[int(py - R):int(py + R) + 1, int(px - R):int(px + R) + 1].reshape(-1, 3)
    mx, mn = patch.max(1), patch.min(1); sat = (mx - mn) / (mx + 1); score = sat * mx
    top = patch[np.argsort(score)[-max(3, len(patch) // 12):]]
    h = lambda c: '#%02x%02x%02x' % tuple(int(round(t)) for t in c)
    print(f'{n:22s} vivid {h(np.median(top, 0))}  median {h(np.median(patch, 0))}  max {h(patch[np.argmax(mx)])}')
