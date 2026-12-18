"""Find knobs on a top render: Hough circle for the knob body, the light top disc centre, and the circle through the printed
tick marks round it (panel level). usage: python3 -I tools/knobs_px.py <image> ox oy k > work/knobs_px.json"""
import sys, json, math, numpy as np, cv2
img = cv2.imread(sys.argv[1]); ox, oy, k = map(float, sys.argv[2:5])
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cs = cv2.HoughCircles(cv2.medianBlur(g, 5), cv2.HOUGH_GRADIENT, dp=1, minDist=40, param1=90, param2=24, minRadius=20, maxRadius=36)
res = []
def fit(P):
    P = np.array(P, float); A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; b = (P ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
    r = math.sqrt(s[2] + s[0] ** 2 + s[1] ** 2); return s[0], s[1], r, float(np.abs(np.sqrt(((P - s[:2]) ** 2).sum(1)) - r).max())
for x, y, r in (cs[0].astype(float).tolist() if cs is not None else []):
    x0, y0, R = int(x - 2.4 * r), int(y - 2.4 * r), int(4.8 * r)
    if x0 < 0 or y0 < 0: continue
    sub = g[y0:y0 + R, x0:x0 + R].astype(float)
    yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]]; rr = np.hypot(xx + x0 - x, yy + y0 - y)
    m = ((sub > 150) & (rr > 1.15 * r) & (rr < 2.05 * r)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    ticks = []
    for i in range(1, n):
        if st[i, 4] < 6 or st[i, 4] > 160: continue
        pts = np.c_[xx[lab == i], yy[lab == i]].astype(float); c = pts.mean(0)
        ev, evec = np.linalg.eigh(np.cov((pts - c).T)) if len(pts) > 2 else (np.array([0, 0]), None)
        elong = math.sqrt(ev[1] / max(ev[0], 1e-3)) if evec is not None else 0
        if elong < 2.0: continue
        dirv = evec[:, 1]; rad = np.array([c[0] + x0 - x, c[1] + y0 - y]); rad /= np.linalg.norm(rad)
        if abs(float(dirv @ rad)) < 0.85: continue
        ticks.append((c[0] + x0, c[1] + y0))
    o = {'hough_px': [round(float(x), 1), round(float(y), 1), round(float(r), 1)], 'ticks': len(ticks)}
    while len(ticks) >= 5:
        cx, cy, tr, mx = map(float, fit(ticks))
        if mx < 2.0: break
        d = [abs(math.hypot(tx - cx, ty - cy) - tr) for tx, ty in ticks]; ticks.pop(int(np.argmax(d)))
    if len(ticks) >= 4:
        cx, cy, tr, mx = map(float, fit(ticks)); o.update(tick_px=[round(cx, 2), round(cy, 2)], tick_r_px=round(tr, 2), tick_maxres=round(mx, 2),
                                           tick_mm=[round((cx - ox) / k, 2), round((cy - oy) / k, 2)])
    o['hough_mm'] = [round((x - ox) / k, 2), round((y - oy) / k, 2), round(2 * r / k, 2)]
    res.append(o)
res.sort(key=lambda o: (o['hough_px'][0] // 60, o['hough_px'][1]))
print(json.dumps(res, indent=0))
