"""Count strobe dots in a ring of a rectified top image: for each radius, sample brightness along the arc and find the
integer number of dots per revolution N (150-210) with the strongest Fourier response.
usage: python3 -I tools/dotcount.py <rect.png> cx_px cy_px px_per_mm a0 a1 r_mm [r_mm ...]"""
import sys, math, numpy as np
from PIL import Image
a = sys.argv[1:]; im = np.asarray(Image.open(a[0]).convert('L')).astype(float)
cx, cy, k, a0, a1 = map(float, a[1:6])
for r in map(float, a[6:]):
    best = []
    for dr in (-0.4, 0, 0.4):
        t = np.radians(np.arange(a0, a1, 0.02)); x = cx + (r + dr) * k * np.cos(t); y = cy + (r + dr) * k * np.sin(t)
        x0 = x.astype(int); y0 = y.astype(int); fx = x - x0; fy = y - y0
        v = im[y0, x0] * (1 - fx) * (1 - fy) + im[y0, x0 + 1] * fx * (1 - fy) + im[y0 + 1, x0] * (1 - fx) * fy + im[y0 + 1, x0 + 1] * fx * fy
        v = v - v.mean(); Ns = np.arange(140, 215); mag = [abs((v * np.exp(-1j * N * t)).sum()) / len(v) for N in Ns]
        i = int(np.argmax(mag)); best.append((int(Ns[i]), round(float(mag[i]), 1), round(float(sorted(mag)[-2]), 1)))
    print(f'r {r:6.1f} mm: N, peak, 2nd ->', best)
