"""Measure the top panel on the user guide's vector drawing (Mixstream Pro / Pro+ / Pro Go User Guide v5.4.0, page 6).

usage: python3 -I measure_top.py <device dir> <scratch dir>
1. redraws the page's paths by kind with vector_layers.py (callout bubbles left out),
2. resamples each layer into panel millimetres at 10 px per mm with a 10 mm margin (origin = rear-left body corner),
3. finds closed outlines in the 'all' layer (OpenCV contours, tree) and writes their centres and sizes in mm
   to <device dir>/work/top_contours.json; the mm images go to the scratch dir.

Scale: the drawing's outer body outline runs from x = 54.65 to 542.60 pt and y = 157.80 to 401.85 pt (edge lines found
by scanning a 1440 dpi render). Width 487.95 pt is set to the published 566 mm (1.159955 mm per pt); the depth then
comes out as 283.1 mm against the published 284 mm (-0.3 %).
"""
import json, os, subprocess, sys
import cv2
import numpy as np

dev, scratch = sys.argv[1], sys.argv[2]
os.makedirs(scratch, exist_ok=True)
PDF = os.path.join(dev, 'raw/manuals/mixstream-pro-proplus-progo_user-guide_v5.4.0.pdf')
X0, Y0, X1, Y1 = 54.65, 157.80, 542.60, 401.85
S_MM = 566.0 / (X1 - X0)       # mm per pt
DPI = 900; K = DPI / 72.0      # px per pt of the page render
CLIP = (45, 140, 552, 415)
PX = 10.0; M = 10.0            # px per mm and margin of the mm images
here = os.path.dirname(os.path.abspath(__file__))
pre = os.path.join(scratch, 'p6')
if not os.path.exists(pre + '-all.png'):
    subprocess.run([sys.executable, '-I', os.path.join(here, 'vector_layers.py'), PDF, '6', ','.join(map(str, CLIP)), str(DPI), pre], check=True)
a = K / (S_MM * PX)
A = np.float32([[a, 0, (X0 - CLIP[0]) * K - M * K / S_MM], [0, a, (Y0 - CLIP[1]) * K - M * K / S_MM]])
mm_img = {}
for n in ('all', 'black', 'white', 'grey', 'stroke'):
    g = cv2.imread(f'{pre}-{n}.png')
    out = cv2.warpAffine(g, A, (int(586 * PX), int(304 * PX)), flags=cv2.WARP_INVERSE_MAP | cv2.INTER_AREA, borderValue=(255, 255, 255))
    cv2.imwrite(os.path.join(scratch, f'mm-{n}.png'), out); mm_img[n] = out
g = cv2.cvtColor(mm_img['all'], cv2.COLOR_BGR2GRAY)
b = (g < 140).astype(np.uint8) * 255
cnts, hier = cv2.findContours(b, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
rows = []
for i, c in enumerate(cnts):
    ar = cv2.contourArea(c)
    if ar < (2.5 * PX) ** 2: continue
    x, y, w, h = cv2.boundingRect(c); per = cv2.arcLength(c, True)
    rows.append({'i': i, 'x': round((x + w / 2) / PX - M, 2), 'y': round((y + h / 2) / PX - M, 2), 'w': round(w / PX, 2), 'h': round(h / PX, 2),
                 'x0': round(x / PX - M, 2), 'y0': round(y / PX - M, 2), 'area': round(ar / PX ** 2, 1), 'circ': round(4 * np.pi * ar / per ** 2, 3), 'parent': int(hier[0][i][3])})
json.dump({'scale_mm_per_pt': S_MM, 'outline_pt': [X0, Y0, X1, Y1], 'contours': rows}, open(os.path.join(dev, 'work/top_contours.json'), 'w'), indent=0)
print(len(rows), 'outlines ->', os.path.join(dev, 'work/top_contours.json'))
