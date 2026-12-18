"""Measure the NS4FX top panel on the user guide's vector drawing (v1.3, English page 4).

usage: python3 -I measure_top.py <device dir> <scratch dir>
1. redraws page 4 without the numbered callout bubbles (tools/redraw_page.py),
2. resamples it into panel millimetres at 10 px per mm with a 12 mm margin (origin = rear-left body corner),
3. finds closed outlines (OpenCV contours) and prints their centres and sizes in mm -> work/top_contours.json,
4. writes work/top_paths_mm.json: every vector path's bbox converted to mm (for exact circle and rectangle sizes),
5. writes mm-grid images (10 mm grid) of the drawing into the scratch dir for reading the rest by eye.

Scale: the drawing's outer body outline (stroke centres) runs from x = 32.16 to 366.00 pt and y = 84.51 to 227.94 pt.
Width 333.84 pt is set to the published 597 mm (1.788282 mm per pt); the depth then comes out as 256.5 mm.
"""
import json, os, subprocess, sys
import cv2
import numpy as np

dev, scratch = sys.argv[1], sys.argv[2]
os.makedirs(scratch, exist_ok=True)
PDF = os.path.join(dev, 'raw/manuals/NS4FX_User_Guide_v1.3.pdf')
X0, Y0, X1, Y1 = 32.16, 84.51, 366.00, 227.94
S_MM = 597.0 / (X1 - X0)       # mm per pt
DPI = 1000; K = DPI / 72.0      # px per pt of the page render
CLIP = (26, 72, 372, 238)
PX = 10.0; M = 12.0             # px per mm and margin of the mm images
W_MM, D_MM = 597.0, (Y1 - Y0) * S_MM
here = os.path.dirname(os.path.abspath(__file__))
png = os.path.join(scratch, 'p4_clean_1000.png')
if not os.path.exists(png):
    subprocess.run([sys.executable, '-I', os.path.join(here, 'redraw_page.py'), PDF, '4', ','.join(map(str, CLIP)), str(DPI), png, '--json', os.path.join(dev, 'work/p4_callouts.json')], check=True)
a = K / (S_MM * PX)   # page px per mm px
A = np.float32([[a, 0, (X0 - CLIP[0]) * K - M * K / S_MM], [0, a, (Y0 - CLIP[1]) * K - M * K / S_MM]])
g = cv2.imread(png, 0)
mm = cv2.warpAffine(g, A, (int((W_MM + 2 * M) * PX), int((D_MM + 2 * M) * PX)), flags=cv2.WARP_INVERSE_MAP | cv2.INTER_AREA, borderValue=255)
cv2.imwrite(os.path.join(scratch, 'mm.png'), mm)
# grid image
gi = cv2.cvtColor(mm, cv2.COLOR_GRAY2BGR)
for v in range(-10, int(W_MM) + 11, 10):
    x = int((v + M) * PX); cv2.line(gi, (x, 0), (x, gi.shape[0]), (255, 200, 120) if v % 50 else (60, 60, 255), 1)
    if v % 50 == 0: cv2.putText(gi, str(v), (x + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 255), 1)
for v in range(-10, int(D_MM) + 11, 10):
    y = int((v + M) * PX); cv2.line(gi, (0, y), (gi.shape[1], y), (255, 200, 120) if v % 50 else (60, 60, 255), 1)
    if v % 50 == 0: cv2.putText(gi, str(v), (2, y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 255), 1)
cv2.imwrite(os.path.join(scratch, 'mm-grid.png'), gi)
b = (mm < 140).astype(np.uint8) * 255
cnts, hier = cv2.findContours(b, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
rows = []
for i, c in enumerate(cnts):
    ar = cv2.contourArea(c)
    if ar < (2.5 * PX) ** 2: continue
    x, y, w, h = cv2.boundingRect(c); per = cv2.arcLength(c, True)
    rows.append({'i': i, 'x': round((x + w / 2) / PX - M, 2), 'y': round((y + h / 2) / PX - M, 2), 'w': round(w / PX, 2), 'h': round(h / PX, 2),
                 'circ': round(4 * np.pi * ar / per ** 2, 3), 'parent': int(hier[0][i][3])})
json.dump({'scale_mm_per_pt': S_MM, 'outline_pt': [X0, Y0, X1, Y1], 'depth_mm': D_MM, 'contours': rows}, open(os.path.join(dev, 'work/top_contours.json'), 'w'), indent=0)
P = json.load(open(os.path.join(dev, 'work/p4_nocall.json'))) if os.path.exists(os.path.join(dev, 'work/p4_nocall.json')) else []
T = lambda x, y: (round((x - X0) * S_MM, 2), round((y - Y0) * S_MM, 2))
pm = []
for p in P:
    cx, cy = T((p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2)
    pm.append({'x': cx, 'y': cy, 'w': round(p['w'] * S_MM, 2), 'd': round(p['h'] * S_MM, 2), 'fill': round(p['fill'][0], 2) if p['fill'] else None})
json.dump(pm, open(os.path.join(dev, 'work/top_paths_mm.json'), 'w'))
print('scale', round(S_MM, 6), 'mm/pt; depth', round(D_MM, 2), 'mm;', len(rows), 'outlines;', len(pm), 'paths -> work/')
