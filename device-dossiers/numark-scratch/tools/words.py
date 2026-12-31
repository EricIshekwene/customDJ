"""Group small filled glyph paths into text words/lines. usage: python3 -I tools/words.py work/p5.json x0 y0 x1 y1 [maxh]"""
import json, sys
d = json.load(open(sys.argv[1])); box = list(map(float, sys.argv[2:6])); maxh = float(sys.argv[6]) if len(sys.argv) > 6 else 4.0
G = [p for p in d['paths'] if p['fill'] and p['fill'] == [0.0, 0.0, 0.0] and 0.2 < p['h'] <= maxh and p['w'] < 6 and p['x0'] >= box[0] and p['y0'] >= box[1] and p['x1'] <= box[2] and p['y1'] <= box[3]]
seen = set(); U = []
for p in G:
    k = (p['x0'], p['y0'], p['x1'], p['y1'])
    if k in seen: continue
    seen.add(k); U.append(p)
U.sort(key=lambda p: (p['x0']))
words = []
for p in U:
    cy = (p['y0'] + p['y1']) / 2
    for w in words:
        if abs(w['cy'] - cy) < 1.2 and p['x0'] - w['x1'] < 1.4 and p['x0'] >= w['x0'] - 0.5:
            w['x1'] = max(w['x1'], p['x1']); w['y0'] = min(w['y0'], p['y0']); w['y1'] = max(w['y1'], p['y1']); w['n'] += 1; break
    else: words.append({'x0': p['x0'], 'x1': p['x1'], 'y0': p['y0'], 'y1': p['y1'], 'cy': cy, 'n': 1})
words.sort(key=lambda w: (round(w['y0']), w['x0']))
for w in words:
    if w['n'] >= 1: print(f"cx {(w['x0']+w['x1'])/2:7.2f} cy {(w['y0']+w['y1'])/2:7.2f}  w {w['x1']-w['x0']:6.2f} h {w['y1']-w['y0']:5.2f} n {w['n']}")
