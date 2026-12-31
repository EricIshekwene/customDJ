"""Read knob pointer angles off the maker top render (white pointer line; red stripe on selectors).
usage: python3 -I tools/knob_angles.py  -> work/knob_angles.json (degrees clockwise from 12 o'clock)"""
import json, os, math
from PIL import Image
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OX, OY, K = 73, 85, 9.077
im = np.asarray(Image.open(os.path.join(ROOT, 'raw/diagrams/extracted_userguide-TopPanelOverview-svg_embedded_0.jpg')).convert('RGB')).astype(int)
d = json.load(open(os.path.join(ROOT, 'dossier.json'))); out = {}
for c in d['top_panel']['controls']:
    if c['type'] not in ('knob', 'rotary_switch'): continue
    cx, cy = OX + c['x'] * K, OY + c['y'] * K
    sel = c['type'] == 'rotary_switch'
    R = (9.0 if sel else c['dia'] / 2 - 0.2) * K; r0 = (2.0 if sel else 0.8) * K
    x0, x1, y0, y1 = int(cx - R), int(cx + R) + 1, int(cy - R), int(cy + R) + 1
    sub = im[y0:y1, x0:x1]; yy, xx = np.mgrid[y0:y1, x0:x1]; dx = xx - cx; dy = yy - cy; rr = np.hypot(dx, dy)
    if sel: m = (sub[..., 0] > 150) & (sub[..., 1] < 100) & (sub[..., 2] < 100)
    else: m = (sub.min(axis=2) > 205)
    m &= (rr < R) & (rr > r0)
    if m.sum() < 8: print(c['id'], 'no pointer found', m.sum()); continue
    px, py = dx[m].astype(float), dy[m].astype(float)
    if sel: vx, vy = px.mean(), py.mean()
    else:
        mx, my = px.mean(), py.mean(); cov = np.cov(np.vstack([px - mx, py - my])); w, v = np.linalg.eigh(cov); ax = v[:, 1]
        t = (px - mx) * ax[0] + (py - my) * ax[1]; e1 = (mx + t.max() * ax[0], my + t.max() * ax[1]); e2 = (mx + t.min() * ax[0], my + t.min() * ax[1])
        vx, vy = e1 if math.hypot(*e1) > math.hypot(*e2) else e2
    a = math.degrees(math.atan2(vx, -vy))
    if not sel:  # perspective: the render camera sits above x ~ 140 mm, so tall knob tops lean outward; the EQ knobs (all at their centre
        # detent in the render) read 0.1327 deg per mm of x off 139.9 mm. Remove that lean (scaled by cos(angle)), then snap EQ knobs to 0.
        a -= 0.1327 * (c['x'] - 139.9) * math.cos(math.radians(a))
        if c['id'].split('.')[-1].startswith('eq_') and abs(a) < 6: a = 0.0
    a = round((a + 180) % 360 - 180, 1)
    out[c['id']] = a; print(f"{c['id']:28s} {a:7.1f}  n={int(m.sum())}")
json.dump(out, open(os.path.join(ROOT, 'work', 'knob_angles.json'), 'w'), indent=1)
print(len(out), 'angles')
