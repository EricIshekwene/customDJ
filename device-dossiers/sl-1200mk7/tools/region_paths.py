"""List vector paths of a dumped page (pdf_vectors.py dump) inside a region, largest first.
usage: python3 -I region_paths.py <page.json> x0 y0 x1 y1 [min_w] [limit]"""
import sys, json
d = json.load(open(sys.argv[1])); x0, y0, x1, y1 = map(float, sys.argv[2:6]); mw = float(sys.argv[6]) if len(sys.argv) > 6 else 0
lim = int(sys.argv[7]) if len(sys.argv) > 7 else 80
ps = [p for p in d['paths'] if p['x0'] >= x0 and p['x1'] <= x1 and p['y0'] >= y0 and p['y1'] <= y1 and max(p['w'], p['h']) >= mw]
ps.sort(key=lambda p: -(p['w'] * p['h'] + max(p['w'], p['h'])))
print(len(ps), 'paths')
for p in ps[:lim]:
    print(f"x {p['x0']:7.2f}..{p['x1']:7.2f} y {p['y0']:7.2f}..{p['y1']:7.2f}  w {p['w']:6.2f} h {p['h']:6.2f} {p['types'][:20]:20s} fill {p['fill']} col {p['color']} lw {p['width']}")
