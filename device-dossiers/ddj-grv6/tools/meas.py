"""Read the DDJ-GRV6 top-panel vector drawing (manual DRI1927A page 9) in mm.
usage: python3 -I meas.py <p9.json from pdf_vectors.py dump> circles|shapes|text [x0 x1 y0 y1 minsize]
Scale: body outer width 354.660 pt = published 711.4 mm (2.005865 mm/pt). Origin: rear-left corner of the body outline (outer edge)."""
import json, sys
D = json.load(open(sys.argv[1])); MODE = sys.argv[2]
X0, Y0 = 80.616, 175.011; S = 711.4 / 354.66
def mm(r): return dict(cx=round(((r['x0'] + r['x1']) / 2 - X0) * S, 2), cy=round(((r['y0'] + r['y1']) / 2 - Y0) * S, 2), w=round(r['w'] * S, 2), h=round(r['h'] * S, 2))
top = [r for r in D['paths'] if r['y0'] > 165 and r['y1'] < 370 and r['x0'] > 70 and r['x1'] < 445]
red = lambda r: r['color'] and r['color'][0] > 0.8 and r['color'][1] < 0.3  # red callout frames
top = [r for r in top if not red(r) and not (r['color'] == [1.0, 1.0, 1.0] and r['width'] and r['width'] > 1.5)]
box = list(map(float, sys.argv[3:7])) if len(sys.argv) > 6 else [-99, 999, -99, 999]; minsz = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
def inbox(m): return box[0] <= m['cx'] <= box[1] and box[2] <= m['cy'] <= box[3]
col = lambda c: '-' if c is None else '%.2f' % c[0] if abs(c[0] - c[1]) < 0.06 and abs(c[1] - c[2]) < 0.06 else '(%.2f,%.2f,%.2f)' % tuple(c)
if MODE == 'circles':
    cl = []
    for r in top:
        if not (r['types'].startswith('cccc') and abs(r['w'] - r['h']) < 0.15 and r['w'] * S > minsz): continue
        m = mm(r)
        if not inbox(m): continue
        for c in cl:
            if abs(c['cx'] - m['cx']) < 0.5 and abs(c['cy'] - m['cy']) < 0.5: c['d'].append((m['w'], col(r['fill']), col(r['color']))); break
        else: cl.append(dict(cx=m['cx'], cy=m['cy'], d=[(m['w'], col(r['fill']), col(r['color']))]))
    for c in sorted(cl, key=lambda c: (round(c['cy'] / 4), c['cx'])):
        print('%7.2f %7.2f ' % (c['cx'], c['cy']), sorted(set(c['d']), reverse=True)[:8])
elif MODE == 'text':
    for t in D['text']:
        b = t['bbox']; cx = ((b[0] + b[2]) / 2 - X0) * S; cy = ((b[1] + b[3]) / 2 - Y0) * S
        if box[0] <= cx <= box[1] and box[2] <= cy <= box[3]: print('%7.2f %7.2f  %5.2f  %r' % (cx, cy, t['size'] * S, t['text']))
else:
    seen = set()
    for r in top:
        m = mm(r)
        if not inbox(m) or (m['w'] < minsz and m['h'] < minsz): continue
        if r['types'].startswith('cccc') and abs(r['w'] - r['h']) < 0.15: continue
        k = (round(m['cx'], 1), round(m['cy'], 1), round(m['w'], 1), round(m['h'], 1), col(r['fill']), col(r['color']))
        if k in seen: continue
        seen.add(k); print('%7.2f %7.2f  w%6.2f d%6.2f  %-14s F%s S%s lw%s' % (m['cx'], m['cy'], m['w'], m['h'], r['types'][:14], col(r['fill']), col(r['color']), round(r['width'] * S, 2) if r['width'] else '-'))
