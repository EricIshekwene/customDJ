"""Find diagonal vent slots in an elevation view of the W&D drawing: pairs of parallel diagonal straight edges.
usage: python3 -I tools/wd_vents.py <front|side> u0 z0 u1 z1  -> prints slot centre lines (u, z of both ends), length, angle"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
view = sys.argv[1]; U0, Z0, U1, Z1 = map(float, sys.argv[2:6])
cfg = json.load(open(os.path.join(ROOT, 'work', 'views.json')))[view]
box = {'front': (180, 600, 440, 700), 'side': (590, 590, 890, 700)}[view]
d = load(); segs = []
for p in d['paths']:
    if not (box[0] <= p['x0'] and p['x1'] <= box[2] and box[1] <= p['y0'] and p['y1'] <= box[3]): continue
    pts = p['pts']
    for a, b in zip(pts, pts[1:]):
        ua = (a[0] - cfg['ox']) * cfg['su'] * K; za = (a[1] - cfg['oz']) * cfg['sz'] * K
        ub = (b[0] - cfg['ox']) * cfg['su'] * K; zb = (b[1] - cfg['oz']) * cfg['sz'] * K
        L = math.hypot(ub - ua, zb - za)
        if L < 5 or abs(ub - ua) < 2 or abs(zb - za) < 2: continue
        if not (U0 <= min(ua, ub) and max(ua, ub) <= U1 and Z0 <= min(za, zb) and max(za, zb) <= Z1): continue
        if ua > ub: ua, za, ub, zb = ub, zb, ua, za
        segs.append((ua, za, ub, zb, L))
segs.sort()
used = set(); slots = []
for i, s in enumerate(segs):
    if i in used: continue
    ang = math.atan2(s[3] - s[1], s[2] - s[0]); nx, nz = -math.sin(ang), math.cos(ang)
    best = None
    for j, t in enumerate(segs):
        if j == i or j in used: continue
        a2 = math.atan2(t[3] - t[1], t[2] - t[0])
        if abs(a2 - ang) > 0.03: continue
        mx, mz = (t[0] + t[2]) / 2 - (s[0] + s[2]) / 2, (t[1] + t[3]) / 2 - (s[1] + s[3]) / 2
        dist = mx * nx + mz * nz; along = mx * math.cos(ang) + mz * math.sin(ang)
        if 1.5 < abs(dist) < 3.2 and abs(along) < 1.5 and (best is None or abs(dist) < abs(best[1])): best = (j, dist)
    if best:
        j, dist = best; used.add(i); used.add(j); t = segs[j]
        slots.append(((s[0] + t[0]) / 2, (s[1] + t[1]) / 2, (s[2] + t[2]) / 2, (s[3] + t[3]) / 2, abs(dist), (s[4] + t[4]) / 2, math.degrees(ang)))
for sl in sorted(slots):
    print(f"{sl[0]:7.2f} {sl[1]:6.2f} -> {sl[2]:7.2f} {sl[3]:6.2f}  width {sl[4]:.2f} straight {sl[5]:.2f} ang {sl[6]:.1f}")
print(len(slots), 'slots')
