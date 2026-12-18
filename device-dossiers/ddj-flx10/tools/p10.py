"""Shapes of the DDJ-FLX10 top-panel vector drawing (manual DRI1822D page 10) in panel mm.
Scale: body outer width 381.607 pt = published 716 mm; origin at the rear-left corner of the body.
Import from the ddj-flx10 tools folder only (reads work/p10.json, our own dump of the PDF page)."""
import json, os
X0, Y0 = 67.283, 184.671
S = 716 / 381.607
HERE = os.path.dirname(os.path.abspath(__file__))


def grey(c):
    if c is None: return None
    return round(c[0], 2) if abs(c[0] - c[1]) < 0.05 and abs(c[1] - c[2]) < 0.05 else tuple(round(v, 2) for v in c)


def shapes(path=os.path.join(HERE, '..', 'work', 'p10.json')):
    D = json.load(open(path)); out = []
    for r in D['paths']:
        if not (r['y0'] > 175 and r['y1'] < 395 and r['x0'] > 60 and r['x1'] < 455): continue
        if r['color'] and r['color'][0] > 0.8 and r['color'][1] < 0.3: continue  # red callout frames
        if r['color'] == [1.0, 1.0, 1.0] and r['width'] and r['width'] > 1.5: continue  # white halo strokes
        out.append(dict(cx=((r['x0'] + r['x1']) / 2 - X0) * S, cy=((r['y0'] + r['y1']) / 2 - Y0) * S,
                        w=r['w'] * S, d=r['h'] * S, types=r['types'], fill=grey(r['fill']), stroke=grey(r['color']),
                        lw=(r['width'] or 0) * S,
                        circle=r['types'].startswith('cccc') and abs(r['w'] - r['h']) < 0.15))
    return out
