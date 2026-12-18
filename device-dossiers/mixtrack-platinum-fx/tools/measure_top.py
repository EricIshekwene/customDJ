"""Measure the top panel on the user guide's vector drawing (v1.2, English page 3).

usage: python3 -I measure_top.py <device dir> <scratch dir>
1. redraws the page's paths by colour with vector_layers.py (grey = line drawing, black = legends, pads and callouts),
2. resamples each layer into panel millimetres at 10 px per mm with a 10 mm margin (origin = rear-left body corner),
3. finds closed outlines in the grey layer (OpenCV contours) and prints their centres and sizes in mm,
4. finds printed tick rows (fader scales) in the black layer,
and writes <device dir>/work/top_contours.json, work/top_ticks.json and the mm images into the scratch dir.

Scale: the drawing's outer body outline runs from x = 34.08 to 365.82 pt and y = 81.42 to 230.70 pt.
Width 331.74 pt is set to the published 536 mm (1.615723 mm per pt); the depth then comes out as 241.2 mm.
"""
import json, os, subprocess, sys
import cv2
import numpy as np

dev, scratch = sys.argv[1], sys.argv[2]
os.makedirs(scratch, exist_ok=True)
PDF = os.path.join(dev, 'raw/manuals/mixtrack-platinum-fx_user-guide_v1.2.pdf')
X0, Y0, X1, Y1 = 34.08, 81.42, 365.82, 230.70
S_MM = 536.0 / (X1 - X0)      # mm per pt
DPI = 1163; K = DPI / 72.0     # px per pt of the page render
CLIP = (30, 76, 370, 236)
PX = 10.0; M = 10.0            # px per mm and margin of the mm images
here = os.path.dirname(os.path.abspath(__file__))
pre = os.path.join(scratch, 'p3L')
if not os.path.exists(pre + '-grey.png'):
    subprocess.run([sys.executable, '-I', os.path.join(here, 'vector_layers.py'), PDF, '3', ','.join(map(str, CLIP)), str(DPI), pre], check=True)
a = K / (S_MM * PX)
A = np.float32([[a, 0, (X0 - CLIP[0]) * K - M * K / S_MM], [0, a, (Y0 - CLIP[1]) * K - M * K / S_MM]])
mm_img = {}
for n in ('grey', 'black', 'all'):
    g = cv2.imread(f'{pre}-{n}.png')
    out = cv2.warpAffine(g, A, (int(556 * PX), int(262 * PX)), flags=cv2.WARP_INVERSE_MAP | cv2.INTER_AREA, borderValue=(255, 255, 255))
    cv2.imwrite(os.path.join(scratch, f'mm-{n}.png'), out); mm_img[n] = out
g = cv2.cvtColor(mm_img['grey'], cv2.COLOR_BGR2GRAY)
b = (g < 140).astype(np.uint8) * 255
cnts, hier = cv2.findContours(b, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
rows = []
for i, c in enumerate(cnts):
    ar = cv2.contourArea(c)
    if ar < (4 * PX) ** 2: continue
    x, y, w, h = cv2.boundingRect(c); per = cv2.arcLength(c, True)
    rows.append({'i': i, 'x': round((x + w / 2) / PX - M, 2), 'y': round((y + h / 2) / PX - M, 2), 'w': round(w / PX, 2), 'h': round(h / PX, 2),
                 'x0': round(x / PX - M, 2), 'y0': round(y / PX - M, 2), 'circ': round(4 * np.pi * ar / per ** 2, 3), 'parent': int(hier[0][i][3])})
json.dump({'scale_mm_per_pt': S_MM, 'outline_pt': [X0, Y0, X1, Y1], 'contours': rows}, open(os.path.join(dev, 'work/top_contours.json'), 'w'), indent=0)
print(len(rows), 'outlines ->', os.path.join(dev, 'work/top_contours.json'))
blk = cv2.cvtColor(mm_img['black'], cv2.COLOR_BGR2GRAY) < 128
def ticks(x0, x1, y0, y1, minlen=15):
    rr = [yy for yy in range(int((y0 + M) * PX), int((y1 + M) * PX)) if blk[yy, int((x0 + M) * PX):int((x1 + M) * PX)].sum() >= minlen]
    grp = []
    for r in rr:
        if grp and r - grp[-1][-1] <= 1: grp[-1].append(r)
        else: grp.append([r])
    return [[round(float(np.mean(q)) / PX - M, 2), len(q)] for q in grp]
T = {'pitch_left': ticks(170, 183, 20, 170), 'pitch_right': ticks(500, 513, 20, 170), 'ch1': ticks(226, 235, 140, 200), 'ch2': ticks(323, 332, 140, 200)}
json.dump(T, open(os.path.join(dev, 'work/top_ticks.json'), 'w')); print('ticks', T)
