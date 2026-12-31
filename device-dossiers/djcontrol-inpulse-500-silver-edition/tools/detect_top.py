"""Detect control features on the Silver maker top render (raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg).
Pads by colour saturation, mixer knobs (black caps on the silver plate) by dark blobs + circle fit, jog rings by bright-ring
circle fit, mixer keys by dark rectangles. Writes work/top_px.json (image px). usage: python3 -I tools/detect_top.py"""
import json, os, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
IMG = os.path.join(ROOT, 'raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg')
im = cv2.imread(IMG); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
out = {}
# --- pads: saturated, bright blobs of about 21 mm (~65 px) in the lower decks
S, V = hsv[..., 1], hsv[..., 2]
m = ((S > 70) & (V > 120)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
pads = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if 45 < w < 85 and 45 < h < 85 and a > 1500 and y > 1150:
        pads.append((cen[i][0], cen[i][1], x, y, x + w, y + h))
pads.sort(key=lambda p: (round(p[1] / 40), p[0]))
print('pads', len(pads))
for p in pads: print('  pad', [round(v, 1) for v in p])
out['pads'] = [[round(v, 1) for v in p] for p in pads]
# --- dark blobs on the silver mixer (x 690..1310 px): knobs and keys
mix = np.zeros_like(g); mix[560:1450, 700:1300] = 1
dk = ((g < 70) & (mix > 0)).astype(np.uint8)
dk = cv2.morphologyEx(dk, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(dk)
blobs = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 250: continue
    blobs.append({'c': [round(cen[i][0], 1), round(cen[i][1], 1)], 'bbox': [int(x), int(y), int(x + w), int(y + h)], 'area': int(a)})
blobs.sort(key=lambda b: (b['c'][0] // 40, b['c'][1]))
for b in blobs: print('  blob', b)
out['mixer_dark_blobs'] = blobs
json.dump(out, open(os.path.join(ROOT, 'work/top_px_raw.json'), 'w'), indent=1)
