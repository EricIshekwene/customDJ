"""Top silhouette (max z of drawn path points) of an elevation view, per u bin, in mm.
usage: python3 -I tools/wd_silhouette.py <front|side|rear> u0 u1 [step]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
view = sys.argv[1]; u0, u1 = float(sys.argv[2]), float(sys.argv[3]); st = float(sys.argv[4]) if len(sys.argv) > 4 else 1
cfg = json.load(open(os.path.join(ROOT, 'work', 'views.json')))[view]
box = {'front': (180, 600, 440, 700), 'rear': (180, 60, 440, 180), 'side': (590, 590, 890, 700)}[view]
d = load(); pts = []
for p in d['paths']:
    if not (box[0] <= p['x0'] and p['x1'] <= box[2] and box[1] <= p['y0'] and p['y1'] <= box[3]): continue
    if p['w'] > 100: continue
    for x, y in p['pts']:
        pts.append(((x - cfg['ox']) * cfg['su'] * K, (y - cfg['oz']) * cfg['sz'] * K))
u = u0
while u < u1:
    zs = [z for a, z in pts if u <= a < u + st]
    print(f"{u:7.1f} {max(zs) if zs else float('nan'):7.2f}"); u += st
