"""Measure panel-level features on the maker top render (246959_Reloop_TP.jpg).
The render is a straight-down perspective view, so only features printed on or sitting low on the top face are measured
here (scale-dot rings, pads, key frames, LEDs, fader slots and ticks); cap tops of tall parts are shifted outward and are
not used for positions. Scale: body width 670.67 px = 129.0 mm (published width), origin = rear-left corner of the top face.
usage: python3 -I measure_tp.py <image> <out.json>"""
import sys, json, math
import numpy as np, cv2
X0, Y0, K = 557.97, 103.09, 670.67 / 129.0
img = cv2.imread(sys.argv[1]); rgb = img[:, :, ::-1].astype(int); L = rgb.sum(2) / 3
mm = lambda px, py: (round((px - X0) / K, 2), round((py - Y0) / K, 2))
out = {'scale_px_per_mm': round(K, 4), 'origin_px': [X0, Y0]}

# ---- white scale dots: small bright round blobs
white = ((L > 185) & (np.abs(rgb[:, :, 0] - rgb[:, :, 2]) < 40)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(white, 8)
dots = [cen[i] for i in range(1, n) if 6 <= st[i, 4] <= 45 and st[i, 2] <= 8 and st[i, 3] <= 8 and 0.6 < st[i, 2] / max(1, st[i, 3]) < 1.6]
dots = np.array(dots)
def fit(cx, cy, r0, r1):
    p = np.array([((x - X0) / K, (y - Y0) / K) for x, y in dots]); d = np.hypot(p[:, 0] - cx, p[:, 1] - cy); q = p[(d > r0) & (d < r1)]
    if len(q) < 4: return None
    A = np.c_[2 * q[:, 0], 2 * q[:, 1], np.ones(len(q))]; b = (q ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
    r = math.sqrt(s[2] + s[0] ** 2 + s[1] ** 2); res = np.abs(np.hypot(q[:, 0] - s[0], q[:, 1] - s[1]) - r)
    return {'x': round(s[0], 2), 'y': round(s[1], 2), 'ring_r': round(r, 2), 'dots': int(len(q)), 'resid_mm': round(float(res.max()), 2)}
rings = {'main': (64.7, 18.8), 'gain_l': (26.2, 28.7), 'gain_r': (103.6, 28.7), 'high_l': (20.7, 50.8), 'high_r': (108.9, 50.8),
         'mid_l': (20.5, 76.6), 'mid_r': (108.9, 76.6), 'low_l': (20.5, 102.1), 'low_r': (108.9, 102.1),
         'cue_vol': (64.5, 239.5), 'cue_mix': (64.5, 262.2)}
out['dot_rings'] = {k: fit(cx, cy, 4.5, 11.5) for k, (cx, cy) in rings.items()}

# ---- coloured pads (saturated, bright, large)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
sat = ((hsv[:, :, 1] > 90) & (hsv[:, :, 2] > 120)).astype(np.uint8)
sat = cv2.morphologyEx(sat, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(sat, 8); pads = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a > 2500 and 70 < w < 130 and 40 < h < 75:
        x0, y0 = mm(x, y); x1, y1 = mm(x + w, y + h); pads.append({'rect': [x0, y0, x1, y1], 'c': [round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2)], 'w': round(x1 - x0, 2), 'd': round(y1 - y0, 2),
                                                                 'rgb': [int(v) for v in rgb[y + h // 2 - 8:y + h // 2 + 8, x + w // 2 - 8:x + w // 2 + 8].reshape(-1, 3).mean(0)]})
out['pads'] = sorted(pads, key=lambda p: (round(p['c'][1] / 5), p['c'][0]))

# ---- blue key frames (lit blue outline keys) and small blue LEDs
blue = ((rgb[:, :, 2] > 150) & (rgb[:, :, 2] - rgb[:, :, 0] > 90) & (rgb[:, :, 1] < 200)).astype(np.uint8)
blue = cv2.dilate(blue, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(blue, 8); keys = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a > 40:
        x0, y0 = mm(x + 1, y + 1); x1, y1 = mm(x + w - 1, y + h - 1); keys.append({'rect': [x0, y0, x1, y1], 'c': [round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2)], 'w': round(x1 - x0, 2), 'd': round(y1 - y0, 2), 'area': int(a)})
out['blue'] = sorted(keys, key=lambda p: (round(p['c'][1] / 4), p['c'][0]))

# ---- red and green meter / indicator LEDs
for name, m in [('red', (rgb[:, :, 0] > 170) & (rgb[:, :, 1] < 110) & (rgb[:, :, 2] < 110)), ('green', (rgb[:, :, 1] > 150) & (rgb[:, :, 0] < 120) & (rgb[:, :, 2] < 140)),
                ('amber', (rgb[:, :, 0] > 170) & (rgb[:, :, 1] > 120) & (rgb[:, :, 1] < 210) & (rgb[:, :, 2] < 80))]:
    n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8); res = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 15 < a < 2500:
            x0, y0 = mm(x, y); x1, y1 = mm(x + w, y + h); res.append({'rect': [x0, y0, x1, y1], 'c': [round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2)], 'w': round(x1 - x0, 2), 'd': round(y1 - y0, 2), 'area': int(a)})
    out[name] = sorted(res, key=lambda p: (p['c'][0] > 64.5, p['c'][1]))
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('wrote', sys.argv[2], len(dots), 'dots')
