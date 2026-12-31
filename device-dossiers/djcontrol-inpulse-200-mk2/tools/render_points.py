"""Find lit pads (by colour) and round parts (circle fit) on a maker top render, to tie it to the line-drawing layout.
usage: python3 -I render_points.py <render.jpg>"""
import sys, json
import numpy as np, cv2
im = cv2.imread(sys.argv[1]); b, g, r = [im[:, :, i].astype(int) for i in range(3)]
red = ((r > 200) & (g < 150) & (b < 150) & (r - g > 90)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(red, 8)
pads = [(float(cen[i][0]), float(cen[i][1]), int(st[i][2]), int(st[i][3])) for i in range(1, n) if st[i][4] > 2500]
pads.sort(key=lambda p: (p[0] > im.shape[1] / 2, round(p[1] / 100), p[0]))
for p in pads: print('pad', [round(v, 1) for v in p])
# round parts: refine a centre near a guess by the strongest dark/bright ring symmetry (radial variance minimum)
gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
ang = np.radians(np.arange(0, 360, 2.0))
def ring_score(cx, cy, r0, r1):
    s = 0
    for r in np.arange(r0, r1, 1.0):
        xs = (cx + r * np.cos(ang)).astype(np.float32).reshape(1, -1); ys = (cy + r * np.sin(ang)).astype(np.float32).reshape(1, -1)
        s += float(cv2.remap(gray, xs, ys, cv2.INTER_LINEAR).std())
    return s
def refine(cx, cy, r0, r1, span=6, step=0.5):
    best = None
    for dx in np.arange(-span, span + 0.01, step):
        for dy in np.arange(-span, span + 0.01, step):
            s = ring_score(cx + dx, cy + dy, r0, r1)
            if best is None or s < best[0]: best = (s, cx + dx, cy + dy)
    return best[1], best[2]
if len(sys.argv) > 2:
    G = json.load(open(sys.argv[2])); out = {}
    for k, (cx, cy, r0, r1) in G.items():
        x, y = refine(cx, cy, r0, r1); out[k] = [round(x, 1), round(y, 1)]; print(k, out[k])
    if len(sys.argv) > 3: json.dump(out, open(sys.argv[3], 'w'), indent=1)
