"""Count strobe dots per row: angular brightness signal at each radius, dominant FFT frequency over the usable arc.
usage: python3 -I strobe_count.py <img> cx cy r0 r1 step"""
import sys, numpy as np
from PIL import Image
f = sys.argv[1]; cx, cy, r0, r1, st = map(float, sys.argv[2:7])
g = np.asarray(Image.open(f).convert('RGB')).astype(float).mean(axis=2)
N = 8192; ang = np.arange(N) / N * 2 * np.pi
for r in np.arange(r0, r1, st):
    xs = cx + r * np.cos(ang); ys = cy + r * np.sin(ang)
    x0 = np.floor(xs).astype(int); y0 = np.floor(ys).astype(int); fx = xs - x0; fy = ys - y0
    v = g[y0, x0] * (1 - fx) * (1 - fy) + g[y0, x0 + 1] * fx * (1 - fy) + g[y0 + 1, x0] * (1 - fx) * fy + g[y0 + 1, x0 + 1] * fx * fy
    v = v - np.median(v); v = np.clip(v, -60, 60)
    F = np.abs(np.fft.rfft(v)); F[:100] = 0; F[260:] = 0
    k = np.argsort(F)[::-1][:3]
    print(f'r {r:6.1f}  mean {np.mean(g[y0, x0]):6.1f}  peaks ' + '  '.join(f'{int(i)}:{F[i]:.0f}' for i in k))
