"""Second pass for rectangular keys and pads on the Serato render: the connected bright region (max channel > T)
that contains the seed centre, after a 1 px erosion that cuts the key off neighbouring prints. Updates work/top_px.json."""
import json, numpy as np, cv2
REN = 'raw/diagrams/serato_top-down-flat-xl.jpg'
img = cv2.imread(REN); lum = img.max(2)
D = json.load(open('work/top_px.json'))
def cc_box(seed, T, erode=1, pad=25):
    x0, y0, x1, y1 = seed; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    X0, Y0 = int(x0 - pad), int(y0 - pad); X1, Y1 = int(x1 + pad), int(y1 + pad)
    m = (lum[Y0:Y1, X0:X1] > T).astype(np.uint8)
    if erode: m = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=erode)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    best = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 40: continue
        inside = x <= cx - X0 <= x + w and y <= cy - Y0 <= y + h
        dist = (cen[i][0] + X0 - cx) ** 2 + (cen[i][1] + Y0 - cy) ** 2
        key = (0 if inside else 1, dist)
        if best is None or key < best[0]: best = (key, (x + X0 - erode, y + Y0 - erode, x + w + X0 + erode, y + h + Y0 + erode))
    return list(map(float, best[1])) if best else None
if __name__ == '__main__':
    import sys
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    vis = img.copy()
    for cid, r in D.items():
        if r['kind'] != 'rect' or 'px' not in r: continue
        b = cc_box(r['seed'], T if 'pad' not in cid else 60)
        if b: r['px_cc'] = b; cv2.rectangle(vis, (int(b[0]), int(b[1])), (int(b[2]), int(b[3])), (0, 255, 255), 1)
    json.dump(D, open('work/top_px.json', 'w'), indent=0); cv2.imwrite('work/refine_cc.png', vis)
