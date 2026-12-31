"""Crop an elevation drawing page (600 dpi png of a manual page) and draw an mm grid with z up from a floor line.
usage: python3 -I elevgrid.py <page600.png> <out.png> <mm_per_pt> <x0_pt> <floor_pt> <u0> <z0> <u1> <z1> [px_per_mm] [grid_mm]
u = mm along the face from the drawing's left body edge x0_pt; z = mm above the floor line."""
import sys, math
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
a = sys.argv[1:]
src, out = a[0], a[1]; k, X0, F = map(float, a[2:5]); U0, Z0, U1, Z1 = map(float, a[5:9])
ppm = float(a[9]) if len(a) > 9 else 4.0; g = float(a[10]) if len(a) > 10 else 5.0
S = 600 / 72
def px(u, z): return ((X0 + u / k) * S, (F - z / k) * S)
im = Image.open(src).convert('RGB')
l, t = px(U0, Z1); r, b = px(U1, Z0)
c = im.crop((int(l), int(t), int(r), int(b)))
W, H = int((U1 - U0) * ppm), int((Z1 - Z0) * ppm)
c = c.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(c)
u = math.ceil(U0 / g) * g
while u <= U1:
    x = (u - U0) * ppm; mj = abs(u / (2 * g) - round(u / (2 * g))) < 1e-6
    d.line([(x, 0), (x, H)], fill=(0, 160, 255) if mj else (160, 215, 255))
    if mj: d.text((x + 2, 2), '%g' % u, fill=(0, 90, 200))
    u += g
z = math.ceil(Z0 / g) * g
while z <= Z1:
    y = (Z1 - z) * ppm; mj = abs(z / (2 * g) - round(z / (2 * g))) < 1e-6
    d.line([(0, y), (W, y)], fill=(0, 160, 255) if mj else (160, 215, 255))
    if mj: d.text((2, y + 2), '%g' % z, fill=(0, 90, 200))
    z += g
c.save(out); print(out, c.size)
