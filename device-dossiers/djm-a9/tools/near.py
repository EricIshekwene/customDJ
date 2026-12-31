"""List drawing features in a top-panel region (mm).  usage: python3 -I tools/near.py x0 y0 x1 y1 [minsize_mm] [kinds]
Circles are grouped by centre (0.25 mm) and listed with all their diameters."""
import sys, json, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = json.load(open(os.path.join(HERE, 'work/features.json')))['paths']
x0, y0, x1, y1 = map(float, sys.argv[1:5]); mn = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
kinds = sys.argv[6].split(',') if len(sys.argv) > 6 else ['circle', 'rrect', 'rect']
sel = [f for f in F if x0 <= f['x'] <= x1 and y0 <= f['y'] <= y1 and max(f['w'], f['d']) >= mn and f['kind'] in kinds]
groups = []
for f in sorted(sel, key=lambda f: (f['kind'], f['y'], f['x'])):
    if f['kind'] == 'circle':
        for g in groups:
            if g['kind'] == 'circle' and abs(g['x'] - f['x']) < 0.25 and abs(g['y'] - f['y']) < 0.25: g['dias'].append((f['w'], 'F' if f['fill'] else 'S')); break
        else: groups.append({'kind': 'circle', 'x': f['x'], 'y': f['y'], 'dias': [(f['w'], 'F' if f['fill'] else 'S')]})
    else: groups.append(f)
for g in sorted(groups, key=lambda g: (g['y'], g['x'])):
    if g['kind'] == 'circle': print(f"circle  x {g['x']:7.2f} y {g['y']:7.2f}  dia {sorted(set(round(d, 2) for d, _ in g['dias']), reverse=True)}")
    else: print(f"{g['kind']:6s}  x {g['x']:7.2f} y {g['y']:7.2f}  w {g['w']:6.2f} d {g['d']:6.2f}  {g['types'][:12]} fill {g['fill']} lw {g['lw']}")
