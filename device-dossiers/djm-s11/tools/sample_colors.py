"""Sample mean colours from the maker top render at top-panel mm positions (render scale 6.7154 px/mm, origin 150,233 px).
usage: python3 -I tools/sample_colors.py <render.png> x,y[,r] ..."""
import sys
from PIL import Image
import numpy as np
im = Image.open(sys.argv[1]).convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); a = np.array(Image.alpha_composite(bg, im).convert('RGB')).astype(float)
K, OX, OY = 6.7154, 150, 233
for s in sys.argv[2:]:
    v = [float(t) for t in s.split(',')]; x, y = v[0], v[1]; r = v[2] if len(v) > 2 else 1.0
    px, py, rp = int(OX + x * K), int(OY + y * K), max(1, int(r * K))
    m = a[py - rp:py + rp + 1, px - rp:px + rp + 1].reshape(-1, 3).mean(0)
    print('%s -> #%02x%02x%02x' % (s, *[int(round(t)) for t in m]))
