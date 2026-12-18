"""Shapes of the DDJ-FLX6 top-panel vector drawing (quick start DRH1607A page 3, bottom right) in panel mm.
Scale: body top-face outline width 455.353 pt = published 676.0 mm; origin at the rear-left corner of the top face.
Reads work/qs3.json (our own dump of the PDF page with ../tools/pdf_vectors.py)."""
import json, os
X0, Y0 = 451.67, 463.954
S = 676.0 / 455.353
HERE = os.path.dirname(os.path.abspath(__file__))


def grey(c):
    if c is None: return None
    return round(c[0], 2) if abs(c[0] - c[1]) < 0.05 and abs(c[1] - c[2]) < 0.05 else tuple(round(v, 2) for v in c)


def is_callout(r):
    c = r['color'] or r['fill']
    if c and c[2] > c[0] + 0.15: return True  # blue callout frames
    return False


def shapes(path=os.path.join(HERE, '..', 'work', 'qs3.json'), keep_callouts=False):
    D = json.load(open(path)); out = []
    for r in D['paths']:
        if not (r['y0'] > 440 and r['y1'] < 705 and r['x0'] > 430 and r['x1'] < 920): continue
        if not keep_callouts and is_callout(r): continue
        out.append(dict(cx=((r['x0'] + r['x1']) / 2 - X0) * S, cy=((r['y0'] + r['y1']) / 2 - Y0) * S,
                        x0=(r['x0'] - X0) * S, y0=(r['y0'] - Y0) * S, x1=(r['x1'] - X0) * S, y1=(r['y1'] - Y0) * S,
                        w=r['w'] * S, d=r['h'] * S, types=r['types'], fill=grey(r['fill']), stroke=grey(r['color']),
                        lw=(r['width'] or 0) * S, pts=[[(x - X0) * S, (y - Y0) * S] for x, y in r['pts']],
                        circle=r['types'].replace('l', '') .startswith('cccc') and abs(r['w'] - r['h']) < 0.2 * max(1, r['w'] / 10)))
    return out


def text(path=os.path.join(HERE, '..', 'work', 'qs3.json')):
    D = json.load(open(path))
    return [dict(t=s['text'], cx=((s['bbox'][0] + s['bbox'][2]) / 2 - X0) * S, cy=((s['bbox'][1] + s['bbox'][3]) / 2 - Y0) * S, size=s['size'] * S)
            for s in D['text'] if s['bbox'][1] > 440 and s['bbox'][0] > 430]
