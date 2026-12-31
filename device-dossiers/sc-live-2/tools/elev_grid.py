"""Crop a maker front or rear elevation and draw a 5/10 mm grid in unit coordinates (reading sockets by eye).
usage: python3 -I elev_grid.py <img> <px_per_mm> <x0_px> <row_top_face> <top_z_mm> <u0> <u1> <z0> <z1> <out.png> [scale]
  u = mm from the viewer's left edge of the face (front: unit x; rear: x_rear_view); z = mm above the desk.
  x0_px = image column of the viewer's left face edge; row_top_face = image row of the top-face edge (z = top_z_mm)."""
import sys, math
from PIL import Image, ImageDraw
img, k, x0, r0, tz, u0, u1, z0, z1, out = sys.argv[1], *map(float, sys.argv[2:10]), sys.argv[10]
sc = float(sys.argv[11]) if len(sys.argv) > 11 else 1.0
X = lambda u: x0 + u * k; R = lambda z: r0 + (tz - z) * k
im = Image.open(img).convert('RGB').crop((round(X(u0)), round(R(z1)), round(X(u1)), round(R(z0))))
im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS); d = ImageDraw.Draw(im, 'RGBA'); s = k * sc
for g in range(int(math.ceil(u0 / 5)) * 5, int(u1) + 1, 5):
    a = (g - u0) * s; d.line([(a, 0), (a, im.height)], fill=(0, 200, 255, 70 if g % 10 else 160))
    if g % 10 == 0: d.text((a + 2, 2), str(g), fill=(0, 255, 255, 255))
for g in range(int(math.ceil(z0 / 5)) * 5, int(z1) + 1, 5):
    a = (z1 - g) * s; d.line([(0, a), (im.width, a)], fill=(255, 200, 0, 70 if g % 10 else 160))
    if g % 10 == 0: d.text((2, a + 2), str(g), fill=(255, 220, 0, 255))
im.save(out); print(out, im.size)
