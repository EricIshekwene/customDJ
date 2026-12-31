"""Orthographic camera fit for the maker top render: scale and offset only (no rotation, no perspective).
Points: the four plate corners (image edges) and Hough circle centres of knobs and screws (tools/fit_circle.py output,
mm in the render frame converted back to px), matched to the dossier positions. Prints the fit, the mean and max error in px
and mm, and the engine query (view=top&w=..&cx=..&cz=..) for a reference image scaled to out_w px wide.
usage: python3 -I tools/ortho_fit.py <dossier.json> <out_w>"""
import sys, json
import numpy as np
d = json.load(open(sys.argv[1])); C = {c['id']: c for c in d['top_panel']['controls']}; W, D = d['top_panel']['size_mm']; out_w = float(sys.argv[2])
IW, IH, K, OY = 3069, 4546, 3069 / 245.0, 55.0
hough = {'mixer.eq_hi_1': (69.41, 19.60), 'mixer.eq_mid_1': (69.49, 48.18), 'mixer.eq_low_1': (69.33, 76.60), 'mixer.eq_hi_2': (175.35, 19.52), 'mixer.eq_mid_2': (175.43, 48.10),
         'mixer.eq_low_2': (175.43, 76.68), 'mixer.master_level': (122.42, 19.60), 'mixer.booth_level': (122.42, 48.18), 'mixer.trim_1': (31.25, 47.22), 'mixer.trim_2': (213.59, 47.14),
         'fx.level_depth': (122.42, 132.80), 'browse.browse': (122.34, 86.58), 'headphones.level': (206.96, 211.03), 'headphones.mix': (230.91, 211.03)}
screws = {(9.75, 9.0): (9.54, 8.98), (235.25, 9.0): (234.90, 9.06), (9.75, 337.9): (9.86, 337.72), (235.25, 337.9): (235.22, 337.80), (9.75, 253.9): (9.78, 253.74), (235.25, 253.9): (235.14, 253.66)}
mm, px = [], []
for i, (hx, hy) in hough.items(): mm.append((C[i]['x'], C[i]['y'])); px.append((hx * K, OY + hy * K))
for (x, y), (hx, hy) in screws.items(): mm.append((x, y)); px.append((hx * K, OY + hy * K))
for (x, y), p in (((0, 0), (0, 55)), ((W, 0), (3069, 55)), ((W, D), (3069, 4429.5)), ((0, D), (0, 4429.5))): mm.append((x, y)); px.append(p)
mm, px = np.array(mm), np.array(px)
A = np.zeros((2 * len(mm), 3)); b = px.reshape(-1)
A[0::2, 0] = mm[:, 0]; A[0::2, 1] = 1; A[1::2, 0] = mm[:, 1]; A[1::2, 2] = 1
s, ox, oy = np.linalg.lstsq(A, b, rcond=None)[0]
pred = np.c_[mm[:, 0] * s + ox, mm[:, 1] * s + oy]; e = np.sqrt(((pred - px) ** 2).sum(1))
k = out_w / IW; wmm = IW / s; cx = (IW / 2 - ox) / s - W / 2; cz = (IH / 2 - oy) / s - D / 2
print(json.dumps({'points': len(mm), 'scale_px_per_mm': round(s, 4), 'offset_px': [round(ox, 2), round(oy, 2)], 'mean_err_px': round(float(e.mean()), 2), 'max_err_px': round(float(e.max()), 2),
                  'mean_err_mm': round(float(e.mean() / s), 3), 'ref_size': [round(IW * k), round(IH * k)], 'mean_err_px_at_ref': round(float(e.mean() * k), 2),
                  'query': f'view=top&shot=1&w={wmm:.2f}&cx={cx:.2f}&cz={cz:.2f}'}))
