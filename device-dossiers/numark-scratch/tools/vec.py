"""Helpers to read the p5/p7/p8 vector dumps. usage: python3 -I tools/vec.py work/p5.json circles|rects|all [x0 y0 x1 y1]"""
import json, sys
from collections import defaultdict
d = json.load(open(sys.argv[1])); P = d['paths']; mode = sys.argv[2]
box = list(map(float, sys.argv[3:7])) if len(sys.argv) > 6 else None
def inb(p): return box is None or (p['x0'] >= box[0] and p['y0'] >= box[1] and p['x1'] <= box[2] and p['y1'] <= box[3])
for i, p in enumerate(P):
    if not inb(p): continue
    t = p['types']
    if mode == 'circles' and 'c' in t and abs(p['w'] - p['h']) < 0.15 * max(p['w'], p['h'], 0.01) and p['w'] > 1.0:
        print(i, 'C', round((p['x0'] + p['x1']) / 2, 2), round((p['y0'] + p['y1']) / 2, 2), 'dia', round(p['w'], 2), round(p['h'], 2), t[:12], 'fill', p['fill'], 'col', p['color'], 'lw', p['width'])
    elif mode == 'rects' and ('re' in t or (t.count('l') >= 3)) and p['w'] > 2 and p['h'] > 2:
        print(i, 'R', p['x0'], p['y0'], p['x1'], p['y1'], 'wh', p['w'], p['h'], t[:16], 'fill', p['fill'], 'col', p['color'], 'lw', p['width'])
    elif mode == 'all':
        print(i, p['x0'], p['y0'], p['x1'], p['y1'], 'wh', p['w'], p['h'], t[:20], 'fill', p['fill'], 'col', p['color'], 'lw', p['width'])
