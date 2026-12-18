"""Scale+offset fit of the maker top render (near-orthographic) against deck-level features of the dossier.
Features are found by colour masks in the full-size render; prints each residual in px and mm.
usage: python3 -I tools/ortho_fit.py <render.png>"""
import sys, json, math
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(int); r, g, b, a = im[..., 0], im[..., 1], im[..., 2], im[..., 3]
S0, OX, OY = 8.5563, 3.0, 1.0  # starting guess (alpha extents)
def win(x0, y0, x1, y1):  # deck mm window -> px slices
    return slice(int(OY + y0 * S0), int(OY + y1 * S0)), slice(int(OX + x0 * S0), int(OX + x1 * S0))
def centroid(mask, sl):
    ys, xs = np.nonzero(mask[sl]); return xs.mean() + sl[1].start, ys.mean() + sl[0].start, len(xs)
def circle(mask, sl):
    ys, xs = np.nonzero(mask[sl]); xs = xs + sl[1].start; ys = ys + sl[0].start
    A = np.c_[2 * xs, 2 * ys, np.ones(len(xs))]; c = np.linalg.lstsq(A, xs ** 2 + ys ** 2, rcond=None)[0]; return c[0], c[1], math.sqrt(c[2] + c[0] ** 2 + c[1] ** 2)
F = []
blue = (b > 170) & (b - r > 40)
F.append(('START/STOP blue ring (circle fit)', (30.5, 325.5), circle(blue & (a > 0), win(10, 305, 51, 346))[:2]))
lip = (r > 150) & (abs(r - b) < 20) & (a > 0)
sl = win(0, 0, 360, 350); ys, xs = np.nonzero(lip[sl]); xs = xs + sl[1].start; ys = ys + sl[0].start
cx0, cy0 = OX + 181.5 * S0, OY + 176.5 * S0; rr = np.hypot(xs - cx0, ys - cy0) / S0; k = (rr > 165.3) & (rr < 166.8)
A = np.c_[2 * xs[k], 2 * ys[k], np.ones(k.sum())]; c = np.linalg.lstsq(A, xs[k] ** 2 + ys[k] ** 2, rcond=None)[0]
F.append(('platter lip r166 (circle fit)', (181.5, 176.5), (c[0], c[1])))
yel = (r > 200) & (g > 200) & (b < 160)
F.append(('RESET indicator (yellow)', (404.0, 269.5), centroid(yel, win(398, 266, 410, 273))[:2]))
lb = (b > 220) & (g > 220) & (r > 190) & (b - r > 8)
F.append(('+-16 window (lit)', (426.5, 166.5), centroid(lb, win(415, 163.5, 438, 169.5))[:2]))
ep = (r > 175) & (abs(r - b) < 15)
F.append(('EP adaptor disc', (35.3, 35.3), circle(ep, win(15, 15, 56, 56))[:2]))
dark = (r < 12) & (g < 12) & (b < 14)
sx = centroid(dark, win(424.5, 225, 428.5, 255)); F.append(('TEMPO slot (x only)', (426.5, None), (sx[0], None)))
ref = np.array([[f[1][0], f[1][1]] for f in F if f[1][1] is not None]); obs = np.array([[f[2][0], f[2][1]] for f in F if f[1][1] is not None])
# fit px = s*mm + o (same s both axes)
n = len(ref); M = np.zeros((2 * n, 3)); v = np.zeros(2 * n)
M[0::2, 0] = ref[:, 0]; M[0::2, 1] = 1; v[0::2] = obs[:, 0]; M[1::2, 0] = ref[:, 1]; M[1::2, 2] = 1; v[1::2] = obs[:, 1]
s, ox, oy = np.linalg.lstsq(M, v, rcond=None)[0]
print('fit: %.4f px/mm, origin (%.1f, %.1f) px   [alpha extents: 8.5563, (3, 1)]' % (s, ox, oy)); errs = []
for name, (x, y), (px, py) in F:
    ex = px - (s * x + ox); ey = (py - (s * y + oy)) if y is not None else 0.0; e = math.hypot(ex, ey); errs.append(e)
    print('%-34s dx %6.2f dy %6.2f px  |e| %5.2f px = %4.2f mm' % (name, ex, ey, e, e / s))
print('mean %.2f px = %.2f mm (full-size render; x0.3308 at the 1000-px comparison size)' % (np.mean(errs), np.mean(errs) / s))
