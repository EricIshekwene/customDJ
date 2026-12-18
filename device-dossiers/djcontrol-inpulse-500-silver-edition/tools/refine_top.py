"""Find each top control of the parent layout on the Silver maker top render, by local search around its predicted place.
Source: raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg (2000x2000, straight-down CGI).
Initial mapping: orthographic, body 1692 px = 542 mm (3.1218 px/mm), rear-left corner (156.0, 552.3) px.
Knobs/encoders: Hough circle in a local window (cap top). Pads: saturated blob centroid. Jogs: Hough on the bright bevel
ring. Mixer keys (dark on silver): dark rectangle bbox. Writes work/top_px.json.
usage: python3 -I tools/refine_top.py <dossier.json>"""
import json, os, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
IMG = os.path.join(ROOT, 'raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg')
d = json.load(open(sys.argv[1]))
K = 1692.2 / 542.0; OX, OY = 156.0, 552.3
P = lambda x, y: (OX + x * K, OY + y * K)
im = cv2.imread(IMG); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
res = {}
def hough(cx, cy, half, rmin, rmax, p2=22):
    x0, y0 = int(cx - half), int(cy - half); sub = cv2.GaussianBlur(g[y0:y0 + 2 * half, x0:x0 + 2 * half], (5, 5), 1.2)
    best = None
    for p in (p2, p2 - 6, p2 - 10):
        cs = cv2.HoughCircles(sub, cv2.HOUGH_GRADIENT, dp=1, minDist=4, param1=110, param2=p, minRadius=rmin, maxRadius=rmax)
        if cs is None: continue
        for c in cs[0]:
            X, Y, R = c[0] + x0, c[1] + y0, c[2]; dd = np.hypot(X - cx, Y - cy)
            if best is None or dd < best[0]: best = (dd, X, Y, R)
        if best and best[0] < 10: break
    return best
for c in d['top_panel']['controls']:
    i, t = c['id'], c['type']; px, py = P(c['x'], c['y'])
    if t in ('knob', 'encoder') and c.get('dia'):
        r = c['dia'] / 2 * K * 1.02
        if i.endswith('autoloop'): continue  # small encoder on black deck: checked on the overlay
        b = hough(px, py, int(r * 2.2), int(r * 0.8), int(r * 1.2))
        if b: res[i] = {'px': [round(float(b[1]), 1), round(float(b[2]), 1)], 'r_px': round(float(b[3]), 1), 'at': 'cap', 'how': 'hough'}
    elif t == 'performance_pad':
        x0, y0 = int(px - 45), int(py - 45); S = hsv[y0:y0 + 90, x0:x0 + 90, 1]; V = hsv[y0:y0 + 90, x0:x0 + 90, 2]
        m = ((S > 40) & (V > 140)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        n, lab, st, cen = cv2.connectedComponentsWithStats(m)
        if n > 1:
            k = 1 + int(np.argmax(st[1:, 4])); x, y, w, h, a = st[k]
            res[i] = {'px': [round(float(cen[k][0] + x0), 1), round(float(cen[k][1] + y0), 1)], 'box': [int(x + x0), int(y + y0), int(x + w + x0), int(y + h + y0)], 'at': 'cap', 'how': 'colour blob'}
    elif t == 'jog_wheel':
        r = (c.get('ring_outer_dia') or 158.3) / 2 * K
        b = hough(px, py, int(r * 1.15), int(r * 0.95), int(r * 1.05), p2=40)
        if b: res[i] = {'px': [round(float(b[1]), 1), round(float(b[2]), 1)], 'r_px': round(float(b[3]), 1), 'at': 'top', 'how': 'hough bevel ring'}
    elif t == 'button' and i.startswith('mixer.') and c.get('w'):
        hw, hd = c['w'] / 2 * K, c['d'] / 2 * K; x0, y0 = int(px - hw - 15), int(py - hd - 15); x1, y1 = int(px + hw + 15), int(py + hd + 15)
        m = (g[y0:y1, x0:x1] < 60).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        n, lab, st, cen = cv2.connectedComponentsWithStats(m)
        if n > 1:
            k = 1 + int(np.argmax(st[1:, 4])); x, y, w, h, a = st[k]
            res[i] = {'px': [round(float(x + w / 2 + x0), 1), round(float(y + h / 2 + y0), 1)], 'box': [int(x + x0), int(y + y0), int(x + w + x0), int(y + h + y0)], 'at': 'top', 'how': 'dark rect'}
json.dump(res, open(os.path.join(ROOT, 'work/top_px.json'), 'w'), indent=1)
for k, v in res.items():
    c = next(cc for cc in d['top_panel']['controls'] if cc['id'] == k); px, py = P(c['x'], c['y'])
    print(f"{k:28s} found {v['px']}  ortho-pred ({px:.1f},{py:.1f})  d=({v['px'][0]-px:+.1f},{v['px'][1]-py:+.1f}) {v.get('r_px','')} {v.get('box','')}")
print(len(res), 'found')
