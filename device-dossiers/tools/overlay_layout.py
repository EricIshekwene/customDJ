"""Draw the dossier's top layout over a reference image (verification).

usage: python3 -I overlay_layout.py <dossier.json> <image> <out.jpg> (--corners x,y x,y x,y x,y | --scale px_per_mm --origin x,y)
  --corners: image px of the top face corners: rear-left, rear-right, front-right, front-left (a homography handles mild perspective)
  --scale/--origin: for an orthographic render or a page drawing (origin = image px of the rear-left corner)
Cyan = control outlines, magenta = centres, yellow = body outline."""
import sys, json, math
import numpy as np, cv2
from PIL import Image, ImageDraw
a = sys.argv[1:]; d = json.load(open(a[0])); im = Image.open(a[1]).convert('RGB'); out = a[2]
W, D = d['top_panel']['size_mm']
if '--corners' in a:
    i = a.index('--corners'); dst = np.float32([list(map(float, s.split(','))) for s in a[i + 1:i + 5]]); src = np.float32([[0, 0], [W, 0], [W, D], [0, D]])
    H = cv2.getPerspectiveTransform(src, dst)
    def P(x, y): v = H @ np.array([x, y, 1.0]); return (float(v[0] / v[2]), float(v[1] / v[2]))
else:
    k = float(a[a.index('--scale') + 1]); ox, oy = map(float, a[a.index('--origin') + 1].split(','))
    def P(x, y): return (ox + x * k, oy + y * k)
dr = ImageDraw.Draw(im); lw = max(2, im.width // 900)
dr.line([P(0, 0), P(W, 0), P(W, D), P(0, D), P(0, 0)], fill=(255, 220, 0), width=lw)
for c in d['top_panel']['controls']:
    sl = c.get('slot') if isinstance(c.get('slot'), dict) else {}
    if sl and 'w' in sl and (('x' in sl and 'y0' in sl) or ('x0' in sl and 'y' in sl)):
        s = sl; r = (s['x'] - s['w'] / 2, s['y0'], s['x'] + s['w'] / 2, s['y1']) if 'x' in s else (s['x0'], s['y'] - s['w'] / 2, s['x1'], s['y'] + s['w'] / 2)
        dr.line([P(r[0], r[1]), P(r[2], r[1]), P(r[2], r[3]), P(r[0], r[3]), P(r[0], r[1])], fill=(0, 255, 255), width=lw)
        cp = c.get('cap') or {}; w, dd = cp.get('w', 8), cp.get('d', 8)
        dr.line([P(c['x'] - w / 2, c['y'] - dd / 2), P(c['x'] + w / 2, c['y'] - dd / 2), P(c['x'] + w / 2, c['y'] + dd / 2), P(c['x'] - w / 2, c['y'] + dd / 2), P(c['x'] - w / 2, c['y'] - dd / 2)], fill=(0, 255, 255), width=lw)
    elif c.get('dia'):
        r = c['dia'] / 2; dr.line([P(c['x'] + r * math.cos(t), c['y'] + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)], fill=(0, 255, 255), width=lw)
    elif c.get('w'):
        x0, y0, x1, y1 = c['x'] - c['w'] / 2, c['y'] - c['d'] / 2, c['x'] + c['w'] / 2, c['y'] + c['d'] / 2
        dr.line([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1), P(x0, y0)], fill=(0, 255, 255), width=lw)
    cx, cy = P(c['x'], c['y']); dr.ellipse([cx - lw * 1.5, cy - lw * 1.5, cx + lw * 1.5, cy + lw * 1.5], fill=(255, 0, 255))
im.save(out, quality=88); print('wrote', out)
