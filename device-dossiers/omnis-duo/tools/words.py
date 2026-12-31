"""Group the outlined legend glyphs of the cover drawing into words/lines (panel mm).
usage: python3 -I tools/words.py work/features.json work/words.json
Glyphs = small filled paths (dark) up to 4.5 mm tall. Glyphs on one baseline closer than 1.6 mm join a word."""
import json, sys
F = json.load(open(sys.argv[1]))
G = [f for f in F if f['fill'] == 'dark' and 0.15 < f['d'] < 4.5 and f['w'] < 5.0 and 0 < f['x'] < 500 and 0 < f['y'] < 307 and f['n'] >= 2]
G.sort(key=lambda f: (round(f['y1'] * 2) / 2, f['x0']))
words = []
for f in sorted(G, key=lambda f: f['x0']):
    for w in words:
        if abs(w['y1'] - f['y1']) < 0.6 and abs(w['h'] - f['d']) < 1.5 * max(w['h'], f['d']) and f['x0'] - w['x1'] < 1.6 and f['x0'] > w['x0'] - 0.5:
            w['x1'] = max(w['x1'], f['x1']); w['y0'] = min(w['y0'], f['y0']); w['n'] += 1; break
    else:
        words.append({'x0': f['x0'], 'x1': f['x1'], 'y0': f['y0'], 'y1': f['y1'], 'h': f['d'], 'n': 1})
out = [{'x': round((w['x0'] + w['x1']) / 2, 2), 'y': round((w['y0'] + w['y1']) / 2, 2), 'w': round(w['x1'] - w['x0'], 2), 'h': round(w['y1'] - w['y0'], 2), 'n': w['n']} for w in words if w['n'] >= 2]
out.sort(key=lambda w: (w['y'], w['x']))
json.dump(out, open(sys.argv[2], 'w'), indent=0); print(len(out), 'words')
for w in out: print(w)
