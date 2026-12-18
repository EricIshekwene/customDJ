"""Group the manual page's vector paths (callouts removed) by centre, so each control's concentric outlines read as one row.

usage: python3 -I vector_groups.py <p4_nocall.json> <x0,y0,x1,y1 window pt> [min_size_pt]
Prints rows: centre x, y (pt), then the (w x h) of every path sharing that centre (within 0.35 pt), largest first."""
import sys, json
P = json.load(open(sys.argv[1])); x0, y0, x1, y1 = map(float, sys.argv[2].split(',')); ms = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
rows = []
for p in P:
    if p['w'] < ms and p['h'] < ms: continue
    cx, cy = (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2
    if not (x0 <= cx <= x1 and y0 <= cy <= y1): continue
    for r in rows:
        if abs(r[0] - cx) < 0.35 and abs(r[1] - cy) < 0.35: r[2].append((p['w'], p['h'])); break
    else: rows.append([cx, cy, [(p['w'], p['h'])]])
rows.sort(key=lambda r: (round(r[1] / 3), r[0]))
for cx, cy, s in rows:
    s.sort(key=lambda t: -t[0] * t[1])
    print(f'{cx:7.2f} {cy:7.2f}  ' + ' '.join(f'{w:.2f}x{h:.2f}' for w, h in s[:8]) + (f' (+{len(s) - 8})' if len(s) > 8 else ''))
