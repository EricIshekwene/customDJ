"""Fit ellipses to the light jog rings in the maker top render, to test its x/y scale.
usage: python3 -I render_ellipses.py <render.png> x0,y0,x1,y1 [thresh]"""
import sys, cv2, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L'))
x0, y0, x1, y1 = map(int, sys.argv[2].split(',')); th = int(sys.argv[3]) if len(sys.argv) > 3 else 170
roi = (a[y0:y1, x0:x1] > th).astype(np.uint8) * 255
cs, _ = cv2.findContours(roi, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
cs = sorted(cs, key=lambda c: -cv2.contourArea(c))[:6]
for c in cs:
    if len(c) < 50: continue
    (cx, cy), (MA, ma), ang = cv2.fitEllipse(c)
    print(f'centre {cx + x0:.1f},{cy + y0:.1f}  axes {MA:.1f} x {ma:.1f}  angle {ang:.1f}  area {cv2.contourArea(c):.0f} n {len(c)}')
