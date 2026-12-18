"""Second pass on the Silver top render for the parts refine_top.py leaves out: deck keys (grey caps on the black deck, found
as the local Otsu component under the predicted centre, white legend pixels filled), framed CUE / PLAY keys (lit frame colour),
autoloop encoders (Hough), VU windows and the curve switch (dark rects on silver), fader caps (dark box on the slot), and the
triangle LEDs (bright blobs). Appends to work/top_px.json. Predictions use the camera solved in pass 1 (work/cams/solved_top.json).
usage: python3 -I tools/refine_deck.py <dossier.json>"""
import json, os, sys, math
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
IMG = os.path.join(ROOT, 'raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg')
d = json.load(open(sys.argv[1])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
cam = json.load(open(os.path.join(ROOT, 'work/cams/solved_top.json')))
q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos = np.array(list(map(float, q['pos'].split(',')))); look = np.array(list(map(float, q['look'].split(',')))); up = np.array(list(map(float, q['up'].split(','))))
fov = float(q['fov']); w, h = cam['size']; f = h / 2 / math.tan(math.radians(fov) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
def proj(x, y, hh):
    p = np.array([x - W / 2, TOP + hh, y - D / 2]) - pos; zc = p @ fwd
    return (w / 2 + f * (p @ r) / zc, h / 2 - f * (p @ u) / zc)
K = 3.12
im = cv2.imread(IMG); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
res = json.load(open(os.path.join(ROOT, 'work/top_px.json')))
def comp_at(mask, cx, cy, x0, y0):
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask.astype(np.uint8))
    l = lab[int(round(cy - y0)), int(round(cx - x0))]
    if l == 0:
        best = None
        for k in range(1, n):
            dd = math.hypot(cen[k][0] + x0 - cx, cen[k][1] + y0 - cy)
            if st[k][4] > 40 and (best is None or dd < best[0]): best = (dd, k)
        if not best: return None
        l = best[1]
    x, y, ww, hh, a = st[l]; return [int(x + x0), int(y + y0), int(x + ww + x0), int(y + hh + y0)]
for c in d['top_panel']['controls']:
    i, t = c['id'], c['type']
    if i in res: continue
    hh = c.get('h') or 0
    if t == 'button' and i.startswith('deck_') and c.get('w'):
        px, py = proj(c['x'], c['y'], hh); hw, hd = c['w'] / 2 * K, c['d'] / 2 * K
        x0, y0, x1, y1 = int(px - hw - 12), int(py - hd - 12), int(px + hw + 12), int(py + hd + 12)
        sub = g[y0:y1, x0:x1].copy()
        if c.get('style') in ('framed', 'framed_icon'):
            S, V, H = hsv[y0:y1, x0:x1, 1], hsv[y0:y1, x0:x1, 2], hsv[y0:y1, x0:x1, 0]
            m = (S > 80) & (V > 90)
            ys, xs = np.nonzero(m)
            if len(xs) > 50: res[i] = {'px': [round(float((xs.min() + xs.max()) / 2 + x0), 1), round(float((ys.min() + ys.max()) / 2 + y0), 1)], 'box': [int(xs.min() + x0), int(ys.min() + y0), int(xs.max() + x0), int(ys.max() + y0)], 'at': 'cap', 'how': 'lit frame bbox'}
            continue
        sub[sub > 120] = 60  # fill white legends with cap grey
        sub = cv2.GaussianBlur(sub, (3, 3), 0)
        thr, m = cv2.threshold(sub, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        m = cv2.morphologyEx((m > 0).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        b = comp_at(m, px, py, x0, y0)
        if b and abs((b[2] - b[0]) / K - c['w']) < 4 and abs((b[3] - b[1]) / K - c['d']) < 4:
            res[i] = {'px': [round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1)], 'box': b, 'at': 'cap', 'how': 'otsu cap'}
    elif t == 'encoder' and i.endswith('autoloop'):
        px, py = proj(c['x'], c['y'], hh); x0, y0 = int(px - 30), int(py - 30)
        sub = cv2.GaussianBlur(g[y0:y0 + 60, x0:x0 + 60], (5, 5), 1.2)
        cs = cv2.HoughCircles(sub, cv2.HOUGH_GRADIENT, dp=1, minDist=3, param1=100, param2=15, minRadius=12, maxRadius=26)
        if cs is not None:
            cc = min(cs[0], key=lambda c_: math.hypot(c_[0] + x0 - px, c_[1] + y0 - py))
            res[i] = {'px': [round(float(cc[0] + x0), 1), round(float(cc[1] + y0), 1)], 'r_px': round(float(cc[2]), 1), 'at': 'top', 'how': 'hough collar'}
    elif t == 'led_meter' and c.get('w'):
        px, py = proj(c['x'], c['y'], 0); hw, hd = c['w'] / 2 * K, c['d'] / 2 * K
        x0, y0, x1, y1 = int(px - hw - 15), int(py - hd - 15), int(px + hw + 15), int(py + hd + 15)
        m = g[y0:y1, x0:x1] < 45; m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        b = comp_at(m, px, py, x0, y0)
        if b: res[i] = {'px': [round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1)], 'box': b, 'at': 'top', 'how': 'dark window'}
    elif t == 'switch':
        px, py = proj(c['x'], c['y'], 0); x0, y0 = int(px - 30), int(py - 30)
        m = g[y0:y0 + 60, x0:x0 + 60] < 50; b = comp_at(m, px, py, x0, y0)
        if b: res[i] = {'px': [round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1)], 'box': b, 'at': 'top', 'how': 'dark rect'}
json.dump(res, open(os.path.join(ROOT, 'work/top_px.json'), 'w'), indent=1)
for k, v in res.items():
    c = next(cc for cc in d['top_panel']['controls'] if cc['id'] == k)
    hh = (c.get('h') or (c.get('cap') or {}).get('h') or 0) if v['at'] == 'cap' else 0
    px, py = proj(c['x'], c['y'], hh)
    print(f"{k:28s} {v['how']:14s} found {v['px']} pred ({px:.1f},{py:.1f}) d=({(v['px'][0]-px)/K:+.2f},{(v['px'][1]-py)/K:+.2f}) mm  box {v.get('box','')}")
print(len(res), 'found of', len(d['top_panel']['controls']))
