"""Circle fit to a ring edge on a top image. For each ray from a guessed centre, find the outermost (or innermost) pixel
inside [r0, r1] whose grey value is within [lo, hi]; fit a circle to those points (2 passes, outliers dropped).
usage: python3 -I edgefit.py <image> <px_per_mm> <ox,oy> <lo,hi> <outer|inner> <cx,cy,r0,r1>..."""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(',')); lo, hi = map(float, sys.argv[4].split(',')); mode = sys.argv[5]
for spec in sys.argv[6:]:
    cx, cy, r0, r1 = map(float, spec.split(','))
    for it in range(3):
        pts = []
        for t in np.radians(np.arange(0, 360, 2)):
            rs = np.arange(r0, r1, 0.02); x = ox + (cx + rs * np.cos(t)) * k; y = oy + (cy + rs * np.sin(t)) * k
            v = im[np.clip(y.round().astype(int), 0, im.shape[0] - 1), np.clip(x.round().astype(int), 0, im.shape[1] - 1)]
            ok = np.nonzero((v >= lo) & (v <= hi))[0]
            if len(ok) == 0: continue
            r = rs[ok[-1]] if mode == 'outer' else rs[ok[0]]; pts.append((cx + r * np.cos(t), cy + r * np.sin(t)))
        P = np.array(pts); A = np.c_[2 * P, np.ones(len(P))]; b = (P ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
        R = np.sqrt(s[2] + s[0] ** 2 + s[1] ** 2); res = np.abs(np.sqrt(((P - s[:2]) ** 2).sum(1)) - R)
        keep = res < max(0.15, np.percentile(res, 70)); P = P[keep]; A = np.c_[2 * P, np.ones(len(P))]; b = (P ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
        R = np.sqrt(s[2] + s[0] ** 2 + s[1] ** 2); cx, cy = s[0], s[1]
    res = np.abs(np.sqrt(((P - s[:2]) ** 2).sum(1)) - R)
    print(f'{spec:>26} -> ({cx:7.2f}, {cy:7.2f}) dia {2*R:6.2f}  n {len(P)} resid {np.median(res):.2f}')
