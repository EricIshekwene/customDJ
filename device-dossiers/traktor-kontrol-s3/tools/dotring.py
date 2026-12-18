"""Knob centre from its printed scale dots (panel level) and from the cap (raised), in panel mm.
usage: python3 -I dotring.py img X0 Y0 X1 Y1 Wmm Dmm r0 r1 x,y [x,y ...]
r0..r1 = annulus (mm) that holds the dots. Prints the dot-ring circle and the cap centre (dark disc fit)."""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1]); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
r0, r1 = float(a[8]), float(a[9]); pts = [tuple(map(float, p.split(','))) for p in a[10:]]
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
def circ(x, y):
    A = np.c_[2 * x, 2 * y, np.ones_like(x)]; b = x ** 2 + y ** 2
    (cx, cy, c), *_ = np.linalg.lstsq(A, b, rcond=None); return cx, cy, np.sqrt(c + cx ** 2 + cy ** 2)
for (mx, my) in pts:
    px, py = X0 + mx * sx, Y0 + my * sy; R = int((r1 + 3) * sx)
    x0, y0 = int(px - R), int(py - R); sub = g[y0:y0 + 2 * R, x0:x0 + 2 * R]
    m = (sub > 150).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    cx, cy = px, py; res = None
    for it in range(4):
        xs, ys = [], []
        for i in range(1, n):
            area = st[i, cv2.CC_STAT_AREA]
            if area < 2 or area > 60: continue
            X, Y = cen[i][0] + x0, cen[i][1] + y0
            d = np.hypot(X - cx, Y - cy) / sx
            if r0 <= d <= r1: xs.append(X); ys.append(Y)
        if len(xs) < 5: break
        cx, cy, r = circ(np.array(xs), np.array(ys)); res = (len(xs), r)
    # cap: dark disc -> threshold dark, take component containing the dot-ring centre
    dm = (sub < 45).astype(np.uint8)
    dm = cv2.morphologyEx(dm, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n2, lab2, st2, cen2 = cv2.connectedComponentsWithStats(dm)
    best = None
    for i in range(1, n2):
        X, Y = cen2[i][0] + x0, cen2[i][1] + y0
        if st2[i, cv2.CC_STAT_AREA] < 20: continue
        d = np.hypot(X - cx, Y - cy)
        if best is None or d < best[0]: best = (d, X, Y, st2[i, cv2.CC_STAT_WIDTH], st2[i, cv2.CC_STAT_HEIGHT])
    if res:
        s = 'guess %6.1f %6.1f  dots n=%2d centre %7.2f %7.2f  ring dia %5.2f' % (mx, my, res[0], (cx - X0) / sx, (cy - Y0) / sy, 2 * res[1] / sx)
    else:
        s = 'guess %6.1f %6.1f  dots: none' % (mx, my)
    if best: s += '   dark blob %7.2f %7.2f  w %5.2f h %5.2f' % ((best[1] - X0) / sx, (best[2] - Y0) / sy, best[3] / sx, best[4] / sx)
    print(s)
