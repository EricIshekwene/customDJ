"""Measure the top-panel parts on the Serato quick-start top line drawing (raster, orthographic, 1900 x 1225 px).
usage: python3 -I measure_qsg.py <drawing.png> <out.json>
Rect parts: the white face region holding the seed, grown out to the outer edge of its outline (cap base).
Round parts: centre refined on the strongest ring; the outer radius is the last dark ring inside rmax.
Scale: the base outline spans x 0.5..1899 px = the published 320 mm width -> 5.931 px/mm. The output stays in px;
make_dossier.py converts to mm."""
import sys, json
import numpy as np, cv2
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); H, W = im.shape
white = (im > 170).astype(np.uint8); n, lab = cv2.connectedComponents(white, connectivity=4)

def outer_rect(seed):
    sx, sy = seed; L = lab[sy, sx]; ys, xs = np.where(lab == L); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    def scan(px, py, dx, dy):
        last = None; whites = 0; seen = False
        for s in range(1, 16):
            x, y = px + dx * s, py + dy * s
            if not (0 <= x < W and 0 <= y < H): break
            v = im[y, x]
            if v < 150: last = s; seen = True; whites = 0
            elif v > 200: whites += 1
            if seen and whites >= 3: break
        return last or 0
    fr = [0.3, 0.5, 0.7]
    L_ = [scan(x0, int(y0 + f * (y1 - y0)), -1, 0) for f in fr]; R_ = [scan(x1, int(y0 + f * (y1 - y0)), 1, 0) for f in fr]
    T_ = [scan(int(x0 + f * (x1 - x0)), y0, 0, -1) for f in fr]; B_ = [scan(int(x0 + f * (x1 - x0)), y1, 0, 1) for f in fr]
    X0 = x0 - np.median(L_) + 0.5 - 1; X1 = x1 + np.median(R_) + 0.5; Y0 = y0 - np.median(T_) + 0.5 - 1; Y1 = y1 + np.median(B_) + 0.5
    return {'x0': float(X0), 'x1': float(X1), 'y0': float(Y0), 'y1': float(Y1), 'cx': float((X0 + X1) / 2), 'cy': float((Y0 + Y1) / 2),
            'w': float(X1 - X0), 'h': float(Y1 - Y0), 'face': [int(x0), int(y0), int(x1), int(y1)]}

imf = im.astype(np.float32); ang = np.radians(np.arange(0, 360, 1.0))
def prof(cx, cy, rmax):
    rs = np.arange(0, rmax, 0.5); P = []
    for r in rs:
        xs = (cx + r * np.cos(ang)).astype(np.float32).reshape(1, -1); ys = (cy + r * np.sin(ang)).astype(np.float32).reshape(1, -1)
        P.append(float(cv2.remap(imf, xs, ys, cv2.INTER_LINEAR).mean()))
    return rs, np.array(P)
def circle(seed, rmax, rmin_ring=5):
    cx, cy = seed; best = None
    for dx in np.arange(-3, 3.01, 0.5):
        for dy in np.arange(-3, 3.01, 0.5):
            rs, P = prof(cx + dx, cy + dy, rmax); s = -np.sort(P[rs > rmin_ring])[:3].mean()
            if best is None or s > best[0]: best = (s, dx, dy)
    cx += best[1]; cy += best[2]; rs, P = prof(cx, cy, rmax)
    rings = [float(rs[i]) for i in range(1, len(P) - 1) if P[i] < 140 and P[i] <= P[i - 1] and P[i] <= P[i + 1]]
    return {'cx': float(cx), 'cy': float(cy), 'rings_px': rings, 'r_out': rings[-1] if rings else None}

RECT = {
 'deck_left.half': (40, 775), 'deck_left.double': (122, 775), 'deck_left.shift': (55, 855), 'deck_left.hotcue': (200, 855),
 'deck_left.stems': (345, 855), 'deck_left.sync': (55, 920), 'deck_left.cue': (55, 1005), 'deck_left.play': (55, 1105),
 'deck_left.pad1': (200, 918), 'deck_left.pad2': (345, 918), 'deck_left.pad3': (200, 1063), 'deck_left.pad4': (345, 1063),
 'deck_right.half': (1294, 775), 'deck_right.double': (1376, 775), 'deck_right.shift': (1309, 855), 'deck_right.hotcue': (1453, 855),
 'deck_right.stems': (1599, 855), 'deck_right.sync': (1309, 920), 'deck_right.cue': (1309, 1005), 'deck_right.play': (1309, 1105),
 'deck_right.pad1': (1453, 918), 'deck_right.pad2': (1599, 918), 'deck_right.pad3': (1453, 1063), 'deck_right.pad4': (1599, 1063),
 'mixer.load_1': (690, 120), 'mixer.load_2': (1122, 120), 'mixer.pfl_1': (690, 742), 'mixer.pfl_2': (1122, 742),
 'mixer.master_cue': (905, 742), 'mixer.beatmatch_guide': (905, 840), 'deck_left.tempo_frame': (485, 810), 'deck_right.tempo_frame': (1739, 810),
 'mixer.centre_plate_probe': (870, 100),
}
CIRC = {
 'deck_left.jog': ((322.5, 458), 300), 'deck_right.jog': ((1577, 458.5), 300), 'deck_left.loop': ((63.5, 702), 36), 'deck_right.loop': ((1317, 702), 36),
 'mixer.gain_1': ((734, 229.5), 52), 'mixer.gain_2': ((1165.5, 229.5), 52), 'mixer.eq_high_1': ((734, 370), 58), 'mixer.eq_high_2': ((1166, 370), 58),
 'mixer.eq_low_1': ((734, 510), 58), 'mixer.eq_low_2': ((1166, 510), 58), 'mixer.filter_1': ((735, 650.5), 56), 'mixer.filter_2': ((1166, 650.5), 56),
 'mixer.browse': ((949.5, 243), 95), 'mixer.assist': ((950.5, 370), 46), 'mixer.master': ((949, 509.5), 58), 'mixer.headphones': ((949, 649.5), 58),
}
out = {'image': sys.argv[1], 'size': [W, H], 'rect': {}, 'circle': {}}
for k, s in RECT.items():
    try: out['rect'][k] = outer_rect(s)
    except Exception as e: print('fail', k, e)
for k, (s, rmax) in CIRC.items(): out['circle'][k] = circle(s, rmax)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for k, v in out['rect'].items(): print(f"{k:28s} c=({v['cx']:7.1f},{v['cy']:7.1f}) w={v['w']:6.1f} h={v['h']:6.1f}")
for k, v in out['circle'].items(): print(f"{k:28s} c=({v['cx']:7.1f},{v['cy']:7.1f}) rings={[round(r,1) for r in v['rings_px']][-6:]}")
