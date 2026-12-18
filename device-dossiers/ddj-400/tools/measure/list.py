"""List shapes from shapes.py output inside a window. usage: list.py <p5_mm.json> x0 y0 x1 y1 [minsize] [maxsize]"""
import sys, json
d = json.load(open(sys.argv[1])); x0, y0, x1, y1 = map(float, sys.argv[2:6]); mn = float(sys.argv[6]) if len(sys.argv) > 6 else 3; mx = float(sys.argv[7]) if len(sys.argv) > 7 else 1e9
for e in d['paths']:
    if x0 <= e['cx'] <= x1 and y0 <= e['cy'] <= y1 and mn <= max(e['w'], e['h']) <= mx:
        print(f"{e['i']:5d} c=({e['cx']:7.2f},{e['cy']:7.2f}) {e['w']:6.2f}x{e['h']:6.2f} f={e['fill']} s={e['stroke']} lw={e['lw']:.2f} {e['types'][:28]}")
