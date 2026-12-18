"""Radii of the light jog ring (outer and inner edge) along rays, to test x/y scale of a top render.
usage: python3 -I ring_radii.py <img> cx cy r_lo r_hi [thresh]"""
import sys, math, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
cx, cy, rlo, rhi = map(float, sys.argv[2:6]); th = float(sys.argv[6]) if len(sys.argv) > 6 else 140
res = {}
for deg in range(0, 360, 5):
    t = math.radians(deg); prof = []
    for r10 in range(int(rlo * 10), int(rhi * 10)):
        r = r10 / 10; x, y = cx + r * math.cos(t), cy + r * math.sin(t); xi, yi = int(x), int(y); fx, fy = x - xi, y - yi
        v = a[yi, xi] * (1 - fx) * (1 - fy) + a[yi, xi + 1] * fx * (1 - fy) + a[yi + 1, xi] * (1 - fx) * fy + a[yi + 1, xi + 1] * fx * fy; prof.append((r, v))
    light = [r for r, v in prof if v > th]
    if light: res[deg] = (min(light), max(light))
for deg in (0, 90, 180, 270, 45, 135, 225, 315):
    if deg in res: print(deg, [round(v, 1) for v in res[deg]])
h = (res[0][1] + res[180][1]); v = (res[90][1] + res[270][1]); print('outer horiz dia', round(h, 1), 'vert dia', round(v, 1), 'ratio v/h', round(v / h, 4))
h = (res[0][0] + res[180][0]); v = (res[90][0] + res[270][0]); print('inner horiz dia', round(h, 1), 'vert dia', round(v, 1), 'ratio v/h', round(v / h, 4))
# least-squares ellipse on outer edge points
pts = np.array([[cx + res[d][1] * math.cos(math.radians(d)), cy + res[d][1] * math.sin(math.radians(d))] for d in res if d % 90 not in (45,) or True])
import cv2
(ex, ey), (ma, mb), ang = cv2.fitEllipse(pts.astype(np.float32)); print('ellipse outer', round(ex, 1), round(ey, 1), round(ma, 1), round(mb, 1), round(ang, 1))
