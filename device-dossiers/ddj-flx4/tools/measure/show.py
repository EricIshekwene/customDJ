"""Print ring/contour summary of rings.py output inside a mm window. usage: show.py rings.json x0 y0 x1 y1 [minsize]"""
import sys, json
d = json.load(open(sys.argv[1])); x0, y0, x1, y1 = map(float, sys.argv[2:6]); mn = float(sys.argv[6]) if len(sys.argv) > 6 else 2
for p in d['paths']:
    c = p['contours']
    if not c or p['fill'] == 'R': continue
    bx = [min(q[0] for q in c), min(q[1] for q in c), max(q[2] for q in c), max(q[3] for q in c)]
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    if not (x0 <= cx <= x1 and y0 <= cy <= y1) or max(bx[2] - bx[0], bx[3] - bx[1]) < mn: continue
    dims = ' | '.join(f"{q[2]-q[0]:.2f}x{q[3]-q[1]:.2f}@({(q[0]+q[2])/2:.2f},{(q[1]+q[3])/2:.2f})" for q in c[:4])
    print(f"{p['i']:5d} {p['fill']} n={len(c)} {dims}  {p['types'][:20]}")
