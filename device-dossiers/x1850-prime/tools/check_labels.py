"""Check printed legend positions against the text blobs of the clean vector drawing.

usage: python3 -I check_labels.py <dossier.json> <p6_clean.png> <px_per_mm> <origin_x,origin_y> [max_mm]
Finds word blobs in the drawing (dark glyphs merged horizontally), then for every printed_text and every engine
label / sublabel position reports the nearest blob centre and the offset (dossier - drawing) in mm.
"""
import sys, json
import numpy as np, cv2

d = json.load(open(sys.argv[1])); img = cv2.imread(sys.argv[2], cv2.IMREAD_GRAYSCALE); k = float(sys.argv[3])
ox, oy = map(float, sys.argv[4].split(',')); lim = float(sys.argv[5]) if len(sys.argv) > 5 else 3.0
bw = (img < 128).astype(np.uint8)
# drop long thin lines (frames, rules, scale lines) so only glyph-sized blobs remain
n, lab, st, cen = cv2.connectedComponentsWithStats(bw, 8)
keep = np.zeros(n, bool)
for i in range(1, n):
    x, y, w, h, a = st[i]
    if h <= 4.5 * k and w <= 6 * k and max(w, h) >= 0.5 * k: keep[i] = True
glyph = keep[lab].astype(np.uint8)
word = cv2.morphologyEx(glyph, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (max(3, int(0.9 * k)), 1)))
n2, lab2, st2, cen2 = cv2.connectedComponentsWithStats(word, 8)
blobs = []
for i in range(1, n2):
    x, y, w, h, a = st2[i]
    if h < 0.8 * k or h > 4.5 * k or w > 45 * k: continue
    blobs.append(((x + w / 2 - ox) / k, (y + h / 2 - oy) / k, w / k, h / k))
B = np.array([b[:2] for b in blobs])


def near(x, y):
    dd = np.hypot(B[:, 0] - x, B[:, 1] - y); i = int(np.argmin(dd)); return blobs[i], dd[i]


rows = []
for i, p in enumerate(d['top_panel']['panels_and_prints']):
    if p['kind'] != 'printed_text': continue
    R = p['rect']; t = p['text'] if isinstance(p['text'], list) else [p['text']]
    h = (R[3] - R[1]) / len(t)
    for j, s in enumerate(t):
        cy = R[1] + h * (j + 0.5); cx = R[0] if p.get('align') == 'left' else R[2] if p.get('align') == 'right' else (R[0] + R[2]) / 2
        rows.append(('print#%d' % i, s, cx, cy, p.get('align', 'center')))
for c in d['top_panel']['controls']:
    half = (c.get('skirt_dia') or c.get('ring_outer_dia') or c.get('dia')) / 2 if c.get('dia') else (c.get('d') or 0) / 2
    if c.get('label') and c['type'] != 'display': rows.append((c['id'] + '.label', c['label'], c['x'], c['y'] - half - c.get('label_gap_mm', 2.4), 'center'))
    if c.get('sublabel'): rows.append((c['id'] + '.sublabel', c['sublabel'], c['x'], c['y'] + half + c.get('sublabel_gap_mm', 2.4), 'center'))
bad = 0
for (id_, s, x, y, al) in rows:
    if not s.strip(): continue
    (bx, by, bw_, bh), dist = near(x, y)
    if al == 'left': bx = bx - bw_ / 2
    if al == 'right': bx = bx + bw_ / 2
    flag = '' if dist < 0.6 else ' <-- %.2f' % dist
    if dist >= 0.6: bad += 1
    if dist >= 0.6 or '-v' in sys.argv:
        print('%-34s %-14s dossier (%.2f, %.2f)  drawing (%.2f, %.2f) w %.1f h %.1f  d=(%.2f, %.2f)%s' % (id_, s[:14], x, y, bx, by, bw_, bh, x - bx, y - by, flag))
print(len(rows), 'legends,', bad, 'off by 0.6 mm or more')
