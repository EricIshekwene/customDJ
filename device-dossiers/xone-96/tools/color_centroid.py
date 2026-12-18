"""Centroid of saturated coloured pixels (lit rings, LEDs) near approximate points.
usage: python3 -I tools/color_centroid.py <image> <frame_width> '<json [[name, x, y, r, hue]]>'   hue: red|orange|blue|green|white|dark (screw holes: keep r small)"""
import sys, json, colorsys
from PIL import Image
import numpy as np
im = Image.open(sys.argv[1]).convert('RGB'); s = im.width / float(sys.argv[2]); A = np.asarray(im).astype(float) / 255
for name, x, y, r, hue in json.loads(sys.argv[3]):
    X, Y, R = x * s, y * s, r * s; x0, x1, y0, y1 = int(X - R), int(X + R), int(Y - R), int(Y + R)
    sub = A[y0:y1, x0:x1]; mx = sub.max(2); mn = sub.min(2); sat = (mx - mn) / (mx + 1e-6)
    rr, gg, bb = sub[..., 0], sub[..., 1], sub[..., 2]
    if hue == 'white': m = mn > 0.85
    elif hue == 'dark': m = mx < 0.22
    else:
        m = (sat > 0.45) & (mx > 0.35)
        if hue == 'red': m &= (rr > gg * 1.8) & (rr > bb * 1.8)
        if hue == 'orange': m &= (rr > bb * 2) & (gg > bb * 1.3) & (gg < rr)
        if hue == 'blue': m &= (bb > rr * 1.5) & (bb > gg)
        if hue == 'green': m &= (gg > rr * 1.3) & (gg > bb * 1.2)
    yy, xx = np.nonzero(m)
    if len(xx) < 5: print(name, 'none'); continue
    cx, cy = (xx.mean() + x0) / s, (yy.mean() + y0) / s
    print(json.dumps({'name': name, 'px': [round(cx, 1), round(cy, 1)], 'n': int(len(xx))}))
