"""Refine every seeded control on the Serato top render (raw/diagrams/serato_top-down-flat-xl.jpg).
Rects: each edge moved to the strongest brightness step near the seeded edge (Sobel), two passes.
Circles: HoughCircles in a window around the seed. Writes work/top_px.json and work/refine_overlay.png."""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seed_overlay import seeds, to_px, REN
img = cv2.imread(REN); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
lum = np.max(img, axis=2).astype(np.float32)  # max channel: lit pads read bright whatever their hue
gs = cv2.GaussianBlur(lum, (3, 3), 0.8)
GX = cv2.Sobel(gs, cv2.CV_32F, 1, 0, ksize=3); GY = cv2.Sobel(gs, cv2.CV_32F, 0, 1, ksize=3)
def edge(axis, pos, a0, a1, sign, win):
    best = None
    for p in range(int(round(pos - win)), int(round(pos + win)) + 1):
        if axis == 'x': v = GX[int(a0):int(a1), p].mean() * sign
        else: v = GY[p, int(a0):int(a1)].mean() * sign
        if best is None or v > best[0]: best = (v, p)
    return best[1] + (0.5 if sign > 0 else -0.5), best[0]
def refine_rect(x0, y0, x1, y1, win=7):
    for _ in range(2):
        mx, my = (x1 - x0) * 0.2, (y1 - y0) * 0.2
        nx0, s0 = edge('x', x0, y0 + my, y1 - my, +1, win); nx1, s1 = edge('x', x1, y0 + my, y1 - my, -1, win)
        ny0, s2 = edge('y', y0, x0 + mx, x1 - mx, +1, win); ny1, s3 = edge('y', y1, x0 + mx, x1 - mx, -1, win)
        x0, x1, y0, y1 = nx0, nx1, ny0, ny1; win = 3
    return [x0, y0, x1, y1], [round(float(s), 1) for s in (s0, s1, s2, s3)]
def refine_circle(cx, cy, r):
    m = int(r * 1.6) + 8; X0, Y0 = int(cx - m), int(cy - m); crop = cv2.GaussianBlur(g[Y0:Y0 + 2 * m, X0:X0 + 2 * m].astype(np.uint8), (5, 5), 1.2)
    c = cv2.HoughCircles(crop, cv2.HOUGH_GRADIENT, dp=1, minDist=5, param1=80, param2=18, minRadius=int(r * 0.7), maxRadius=int(r * 1.3))
    if c is None: return [cx, cy, r], False
    c = sorted(c[0], key=lambda t: (t[0] + X0 - cx) ** 2 + (t[1] + Y0 - cy) ** 2)[0]
    return [float(c[0] + X0), float(c[1] + Y0), float(c[2])], True
if __name__ == '__main__':
    out = {}; vis = img.copy()
    for cid, k, cx, cy, w, h in seeds():
        x0, y0 = to_px(cx - w / 2, cy - h / 2); x1, y1 = to_px(cx + w / 2, cy + h / 2)
        if k == 'rect':
            if cid.endswith('.vu') or cid.endswith('master_vu') or cid.endswith('.jog'): out[cid] = {'kind': k, 'seed': [x0, y0, x1, y1]}; continue
            r, s = refine_rect(x0, y0, x1, y1); out[cid] = {'kind': k, 'seed': [x0, y0, x1, y1], 'px': r, 'edge_strength': s}
            cv2.rectangle(vis, (int(r[0]), int(r[1])), (int(r[2]), int(r[3])), (255, 255, 0), 1)
        else:
            if cid.endswith('.jog'): out[cid] = {'kind': k, 'seed': [(x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2]}; continue
            c, ok = refine_circle((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2); out[cid] = {'kind': k, 'seed': [(x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2], 'px': c, 'hough': ok}
            cv2.circle(vis, (int(c[0]), int(c[1])), int(c[2]), (255, 255, 0) if ok else (0, 0, 255), 1)
    json.dump(out, open('work/top_px.json', 'w'), indent=0); cv2.imwrite('work/refine_overlay.png', vis); print(len(out), 'controls')
