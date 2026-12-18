"""List elevation-view paths (non-circle) inside a (u, z) mm box. usage: python3 -I tools/wd_view_paths.py <view> u0 z0 u1 z1 [minsize]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
view = sys.argv[1]; u0, z0, u1, z1 = map(float, sys.argv[2:6]); ms = float(sys.argv[6]) if len(sys.argv) > 6 else 0
cfg = json.load(open(os.path.join(ROOT, 'work', 'views.json')))[view]
box = {'front': (180, 600, 440, 700), 'rear': (180, 60, 440, 180), 'side': (590, 590, 890, 700)}[view]
d = load()
for p in d['paths']:
    if not (box[0] <= p['x0'] and p['x1'] <= box[2] and box[1] <= p['y0'] and p['y1'] <= box[3]): continue
    ua = (p['x0'] - cfg['ox']) * cfg['su'] * K; ub = (p['x1'] - cfg['ox']) * cfg['su'] * K
    za = (p['y0'] - cfg['oz']) * cfg['sz'] * K; zb = (p['y1'] - cfg['oz']) * cfg['sz'] * K
    a, b = sorted([ua, ub]); c, e = sorted([za, zb])
    if a >= u0 and b <= u1 and c >= z0 and e <= z1 and max(b - a, e - c) >= ms and not (set(p['types']) <= {'c'} and abs(p['w'] - p['h']) < 0.15):
        print(f"{a:7.2f} {c:7.2f} {b:7.2f} {e:7.2f}  w{b-a:6.2f} h{e-c:6.2f} {p['types'][:14]}")
