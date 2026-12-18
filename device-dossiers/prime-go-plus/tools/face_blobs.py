"""Dark (or bright) blobs on a straight-on maker face render, in face mm (sockets, knobs, slots).

usage: python3 -I face_blobs.py <image> <x_left_px> <x_right_px> <z0_px> <width_mm> <zmin_mm> <zmax_mm> [--thr 45] [--bright] [--min 4]
x from the body's left edge in the image (x_rear_view for a rear render), z up from z0_px. Prints bbox centre, size, area."""
import sys
import numpy as np, cv2
a = sys.argv[1:]
img = cv2.imread(a[0], cv2.IMREAD_GRAYSCALE)
xl, xr, z0, wmm, zmin, zmax = map(float, a[1:7])
S = (xr - xl) / wmm
thr = float(a[a.index('--thr') + 1]) if '--thr' in a else 45
mn = float(a[a.index('--min') + 1]) if '--min' in a else 4
Y0, Y1 = int(z0 - zmax * S), int(z0 - zmin * S)
sub = cv2.GaussianBlur(img[Y0:Y1, int(xl):int(xr)], (0, 0), 3)
m = (sub > thr) if '--bright' in a else (sub < thr)
n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
print(f'scale {S:.3f} px/mm')
rows = []
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if ar < (mn * S) ** 2 * 0.3: continue
    rows.append((x / S + w / S / 2, (z0 - Y0 - y - h / 2) / S, w / S, h / S, ar / S / S))
for r in sorted(rows):
    print(f'x {r[0]:7.2f}  z {r[1]:6.2f}  w {r[2]:6.2f}  h {r[3]:6.2f}  area {r[4]:7.1f}')
