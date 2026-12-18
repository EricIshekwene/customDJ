"""Find round parts (jacks, knobs, buttons) on a straight-on maker face render and print them in face mm.

usage: python3 -I face_circles.py <image> <x_left_px> <x_right_px> <z0_px (desk / body bottom)> <width_mm> [x0_mm x1_mm] [--rmin mm --rmax mm]
Scale = (x_right - x_left) / width_mm px per mm. x is measured from the body's left edge in the image, z up from z0_px.
For a rear render (looking at the back) x comes out as x_rear_view. The image in raw/ is only read."""
import sys
import numpy as np, cv2
a = sys.argv[1:]
img = cv2.imread(a[0], cv2.IMREAD_GRAYSCALE)
xl, xr, z0, wmm = float(a[1]), float(a[2]), float(a[3]), float(a[4])
S = (xr - xl) / wmm
x0m, x1m = (float(a[5]), float(a[6])) if len(a) > 6 and not a[5].startswith('--') else (0, wmm)
rmin = float(a[a.index('--rmin') + 1]) if '--rmin' in a else 1.2
rmax = float(a[a.index('--rmax') + 1]) if '--rmax' in a else 14
X0 = int(xl + x0m * S); X1 = int(xl + x1m * S)
sub = cv2.GaussianBlur(img[:, X0:X1], (0, 0), 2)
cs = cv2.HoughCircles(sub, cv2.HOUGH_GRADIENT, dp=1, minDist=int(2.5 * S), param1=90, param2=40, minRadius=int(rmin * S), maxRadius=int(rmax * S))
print(f'scale {S:.3f} px/mm')
if cs is not None:
    for x, y, r in sorted(cs[0], key=lambda c: c[0]):
        print(f'x {(x + X0 - xl) / S:7.2f}  z {(z0 - y) / S:6.2f}  dia {2 * r / S:5.2f}')
