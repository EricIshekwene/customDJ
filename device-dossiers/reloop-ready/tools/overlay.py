"""Draw the dossier layout over the maker top render, the real top photo and the manual drawing,
and measure how far the real pads sit from the dossier positions.
usage: python3 -I overlay.py <dossier dir>"""
import json, sys, os, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
BARLOW = os.environ.get('BARLOW_TTF', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'Barlow-600.ttf'))  # Barlow SemiBold (OFL), any copy

root = sys.argv[1]
d = json.load(open(f'{root}/dossier.json'))
C = d['top_panel']['controls']
out = f'{root}/verification'; os.makedirs(out, exist_ok=True)
FONT = ImageFont.truetype(BARLOW, 22)

def shapes(c):
    """yield ('rect'|'circle'|'line', params in mm) for one control"""
    t = c['type']
    if t in ('pitch_fader', 'channel_fader', 'crossfader'):
        s = c['slot']
        if 'x' in s: yield ('rect', (s['x'] - s['w'] / 2, s['y0'], s['x'] + s['w'] / 2, s['y1']))
        else: yield ('rect', (s['x0'], s['y'] - s['w'] / 2, s['x1'], s['y'] + s['w'] / 2))
        cap = c['cap']; yield ('rect', (c['x'] - cap['w'] / 2, c['y'] - cap['d'] / 2, c['x'] + cap['w'] / 2, c['y'] + cap['d'] / 2))
    elif 'dia' in c:
        yield ('circle', (c['x'], c['y'], c['dia'] / 2))
        if 'skirt_dia' in c and c['type'] != 'knob': pass
    else:
        yield ('rect', (c['x'] - c['w'] / 2, c['y'] - c['d'] / 2, c['x'] + c['w'] / 2, c['y'] + c['d'] / 2))

def draw_on(img, tf, color=(0, 255, 255), width=3, label=True):
    dr = ImageDraw.Draw(img)
    def P(x, y): return tf(x, y)
    # body outline
    pts = [P(0, 0), P(315, 0), P(315, 220), P(0, 220), P(0, 0)]
    dr.line(pts, fill=(255, 220, 0), width=width)
    for c in C:
        for kind, a in shapes(c):
            if kind == 'rect':
                x0, y0, x1, y1 = a
                dr.line([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1), P(x0, y0)], fill=color, width=width)
            else:
                cx, cy, r = a
                dr.line([P(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)], fill=color, width=width)
        cx, cy = P(c['x'], c['y']); dr.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 0, 255))
    return img

# 1) maker orthographic render: body 147..1663 x 373..1432 px
tp = Image.open(f'{root}/raw/photos-official/reloop_TP.jpg').convert('RGB')
k = 1516 / 315.0
draw_on(tp, lambda x, y: (147 + x * k, 373 + y * (1059 / 220.0)))
tp.crop((120, 345, 1690, 1460)).save(f'{out}/overlay-maker-render.jpg', quality=88)

# 2) real top photo (slight perspective): homography from the 4 body corners found by thresholding
real = Image.open(f'{root}/raw/photos-retailer/thomann_18588910_800.jpg').convert('RGB')
S2 = 2
real2 = real.resize((real.width * S2, real.height * S2), Image.LANCZOS)
src = np.float32([[0, 0], [315, 0], [315, 220], [0, 220]])
dst = np.float32([[34, 34], [765.5, 37], [767, 545.5], [30.5, 545.5]]) * S2
Hm = cv2.getPerspectiveTransform(src, dst)
def tf_real(x, y):
    v = Hm @ np.array([x, y, 1.0]); return (float(v[0] / v[2]), float(v[1] / v[2]))
draw_on(real2, tf_real, width=2)
real2.save(f'{out}/overlay-real-photo.jpg', quality=88)

# 2b) numeric check: lit pads are the most saturated blobs in the real photo
hsv = cv2.cvtColor(np.asarray(real), cv2.COLOR_RGB2HSV)
mask = ((hsv[..., 1] > 90) & (hsv[..., 2] > 110)).astype(np.uint8)
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, stats, cent = cv2.connectedComponentsWithStats(mask)
Hinv = np.linalg.inv(cv2.getPerspectiveTransform(src, dst / S2))
pads = [c for c in C if c['type'] == 'performance_pad']
rows = []
for i in range(1, n):
    x, y, w, h, a = stats[i]
    if a < 400 or not (0.7 < w / h < 1.4): continue
    v = Hinv @ np.array([cent[i][0], cent[i][1], 1.0]); mx, my = v[0] / v[2], v[1] / v[2]
    best = min(pads, key=lambda p: (p['x'] - mx) ** 2 + (p['y'] - my) ** 2)
    rows.append({'pad': best['id'], 'photo_mm': [round(mx, 2), round(my, 2)], 'dossier_mm': [best['x'], best['y']],
                 'dx': round(mx - best['x'], 2), 'dy': round(my - best['y'], 2), 'blob_mm': [round(w / 2.326, 1), round(h / 2.322, 1)]})
err = [math.hypot(r['dx'], r['dy']) for r in rows]
check = {'what': 'centroids of the lit pads in the real photo (thomann_18588910_800.jpg, 2.33 px/mm, perspective removed with the 4 body corners) vs dossier pad centres',
         'pads_found': len(rows), 'mean_err_mm': round(float(np.mean(err)), 2) if err else None, 'max_err_mm': round(float(np.max(err)), 2) if err else None,
         'note': 'at 2.33 px per mm one pixel is 0.43 mm; the glow of a lit pad spreads past its cap, so the blob is larger than 23 mm', 'pads': sorted(rows, key=lambda r: r['pad'])}
json.dump(check, open(f'{out}/pad-check-real-photo.json', 'w'), indent=1)
print('pads', len(rows), 'mean', check['mean_err_mm'], 'max', check['max_err_mm'])

# 3) manual vector drawing at 6 px/mm
import pymupdf as fitz
doc = fitz.open(f'{root}/raw/manuals/reloop-ready_instruction-manual.pdf')
S = 220 / 314.14; X0, Y0 = 61.79, 65.95; ppmm = 6
pg = doc[2]
clip = fitz.Rect(X0 - 10, Y0 - 10, X0 + 315 / S + 10, Y0 + 220 / S + 10)
pix = pg.get_pixmap(matrix=fitz.Matrix(ppmm * S, ppmm * S), clip=clip)
man = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
off = 10 * ppmm * S
draw_on(man, lambda x, y: (off + x * ppmm, off + y * ppmm), color=(0, 160, 255), width=2)
man.save(f'{out}/overlay-manual-drawing.png')

# 4) side panels on the manual's side drawings (y from rear, z up)
sides = {'left_panel': d['left_panel']['controls'], 'right_panel': d['right_panel']['controls']}
for name, ctl in sides.items():
    img = Image.new('RGB', (220 * 6 + 40, 50 * 6 + 40), (255, 255, 255)); dr = ImageDraw.Draw(img)
    flip = name == 'right_panel'  # seen from the right, the rear is on the right
    def P(y, z): return (20 + ((220 - y) if flip else y) * 6, 20 + (48 - z) * 6)
    dr.rectangle([P(0, 29)[0], P(0, 29)[1], P(220, 1)[0], P(220, 1)[1]] if not flip else [P(220, 29)[0], P(220, 29)[1], P(0, 1)[0], P(0, 1)[1]], outline=(0, 0, 0), width=2)
    for ins in d['body']['side_insets']:
        if ins['face'] + '_panel' != name: continue
        a, b = P(ins['y0'], ins['z1']), P(ins['y1'], ins['z0'])
        dr.rectangle([min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]], outline=(120, 120, 120), width=2)
    for c in ctl:
        if 'dia' in c:
            r = c['dia'] / 2 * 6; x, y = P(c['y'], c['z']); dr.ellipse([x - r, y - r, x + r, y + r], outline=(0, 120, 255), width=3)
        else:
            a, b = P(c['y'] - c['w'] / 2, c['z'] + c['hgt'] / 2), P(c['y'] + c['w'] / 2, c['z'] - c['hgt'] / 2)
            dr.rectangle([min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]], outline=(0, 120, 255), width=3)
        x, y = P(c['y'], c['z']); dr.text((x - 30, y + 40), c['id'].split('.')[1], fill=(0, 0, 0), font=ImageFont.truetype(BARLOW, 14))
    img.save(f'{out}/layout-{name}.png')
print('ok')
