"""Print drawing regions and circles near a panel point (for picking controls).
usage: python3 -I near.py <x> <y> [radius_mm=6]   (reads work/blobs.json and work/shapes.json)"""
import sys, json, math, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
x, y = float(sys.argv[1]), float(sys.argv[2]); R = float(sys.argv[3]) if len(sys.argv) > 3 else 6
B = json.load(open(os.path.join(H, 'work/blobs.json'))); S = json.load(open(os.path.join(H, 'work/shapes.json')))
for b in sorted(B, key=lambda b: math.hypot(b['x'] - x, b['y'] - y)):
    if math.hypot(b['x'] - x, b['y'] - y) < R and b['w'] > 1.5: print('blob', b)
for c in sorted(S['circles'], key=lambda c: math.hypot(c['x'] - x, c['y'] - y)):
    if math.hypot(c['x'] - x, c['y'] - y) < R: print('circ', c)
