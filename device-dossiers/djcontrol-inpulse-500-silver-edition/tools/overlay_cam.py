"""Draw the dossier's top controls through a solved camera (perspective, each outline at its own height) over a reference
image, plus the points found by refine_*.py (yellow crosses). Checking aid; the plain overlays come from ../../tools/overlay_layout.py.
usage: python3 -I tools/overlay_cam.py <dossier.json> <solved.json> <image> <out.jpg> [found.json] [--prints]"""
import json, math, sys
import numpy as np
from PIL import Image, ImageDraw
d = json.load(open(sys.argv[1])); cam = json.load(open(sys.argv[2])); im = Image.open(sys.argv[3]).convert('RGB'); out = sys.argv[4]
found = json.load(open(sys.argv[5])) if len(sys.argv) > 5 and not sys.argv[5].startswith('--') else {}
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos = np.array(list(map(float, q['pos'].split(',')))); look = np.array(list(map(float, q['look'].split(',')))); up = np.array(list(map(float, q['up'].split(','))))
fov = float(q['fov']); w, h = cam['size']; sx = im.width / w; f = h / 2 / math.tan(math.radians(fov) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
def P(x, y, hh=0.0):
    p = np.array([x - W / 2, TOP + hh, y - D / 2]) - pos; zc = p @ fwd
    return ((w / 2 + f * (p @ r) / zc) * sx, (h / 2 - f * (p @ u) / zc) * sx)
dr = ImageDraw.Draw(im); lw = max(1, im.width // 1000)
dr.line([P(0, 0), P(W, 0), P(W, D), P(0, D), P(0, 0)], fill=(255, 220, 0), width=lw)
def rect(x0, y0, x1, y1, hh, col):
    dr.line([P(x0, y0, hh), P(x1, y0, hh), P(x1, y1, hh), P(x0, y1, hh), P(x0, y0, hh)], fill=col, width=lw)
for c in d['top_panel']['controls']:
    hh = c.get('h') or 0; col = (0, 255, 255)
    sl = c.get('slot') if isinstance(c.get('slot'), dict) else {}
    if sl and 'w' in sl:
        s = sl; rr = (s['x'] - s['w'] / 2, s['y0'], s['x'] + s['w'] / 2, s['y1']) if 'x' in s else (s['x0'], s['y'] - s['w'] / 2, s['x1'], s['y'] + s['w'] / 2)
        rect(*rr, 0, (0, 200, 255)); cp = c.get('cap') or {}; cw, cd = cp.get('w', 8), cp.get('d', 8)
        rect(c['x'] - cw / 2, c['y'] - cd / 2, c['x'] + cw / 2, c['y'] + cd / 2, cp.get('h', hh), col)
    elif c.get('dia'):
        rr = c['dia'] / 2; hh2 = hh if c['type'] != 'jog_wheel' else 0
        dr.line([P(c['x'] + rr * math.cos(t), c['y'] + rr * math.sin(t), hh2) for t in np.linspace(0, 2 * math.pi, 73)], fill=col, width=lw)
        if c.get('ring_outer_dia'):
            rr = c['ring_outer_dia'] / 2; dr.line([P(c['x'] + rr * math.cos(t), c['y'] + rr * math.sin(t), 0) for t in np.linspace(0, 2 * math.pi, 97)], fill=(0, 255, 120), width=lw)
    elif c.get('w'):
        rect(c['x'] - c['w'] / 2, c['y'] - c['d'] / 2, c['x'] + c['w'] / 2, c['y'] + c['d'] / 2, hh, col)
    cx, cy = P(c['x'], c['y'], hh); dr.ellipse([cx - 2 * lw, cy - 2 * lw, cx + 2 * lw, cy + 2 * lw], fill=(255, 0, 255))
if '--prints' in sys.argv:
    for p in d['top_panel'].get('panels_and_prints', []):
        if 'rect' in p and p.get('kind') != 'brand_mark':
            rect(*p['rect'], 0, (255, 140, 0))
for k, v in found.items():
    x, y = v['px'][0] * sx, v['px'][1] * sx; dr.line([(x - 6, y), (x + 6, y)], fill=(255, 255, 0), width=lw); dr.line([(x, y - 6), (x, y + 6)], fill=(255, 255, 0), width=lw)
im.save(out, quality=90); print('wrote', out)
