"""Fit circles to the polylines of a full vector dump (tools/vec_full.py) and print them in panel mm.
usage: python3 -I tools/circles.py <full.json> <x0_pt> <y0_pt> <mm_per_pt> [min_dia_mm]
Polylines that close on themselves (or whose points lie on a circle) are fitted by least squares; rms in mm."""
import sys, json, math
import numpy as np
d = json.load(open(sys.argv[1])); X0, Y0, S = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); mn = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
def fit(pts):
    p = np.array(pts); x, y = p[:, 0], p[:, 1]; A = np.c_[2 * x, 2 * y, np.ones(len(x))]; b = x * x + y * y
    c, *_ = np.linalg.lstsq(A, b, rcond=None); cx, cy = c[0], c[1]; r = math.sqrt(c[2] + cx * cx + cy * cy)
    rms = float(np.sqrt(((np.hypot(x - cx, y - cy) - r) ** 2).mean())); return cx, cy, r, rms
out = []
for i, p in enumerate(d['paths']):
    for j, s in enumerate(p['segs']):
        if len(s) < 8: continue
        cx, cy, r, rms = fit(s)
        span = 0
        a = [math.atan2(q[1] - cy, q[0] - cx) for q in s]; a = sorted(a); gaps = [a[k + 1] - a[k] for k in range(len(a) - 1)] + [a[0] + 2 * math.pi - a[-1]]; span = 360 - math.degrees(max(gaps))
        if rms * S < 0.08 and 2 * r * S >= mn and span > 200:
            out.append(((cx - X0) * S, (cy - Y0) * S, 2 * r * S, rms * S, span, i, j, len(s), p['width'], p['fill'] is not None))
out.sort(key=lambda o: -o[2])
for o in out: print('x %7.2f y %7.2f dia %7.2f rms %.3f span %3.0f  path %d seg %d n %d lw %s fill %s' % o)
print(len(out), 'circles')
