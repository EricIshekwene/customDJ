"""Crop an mm window from the clean 1200 dpi redraw of the top drawing and draw an mm grid.
usage: python3 -I gridcrop.py <clean.png> <out.png> <x0> <y0> <x1> <y1> [px_per_mm_out] [grid_mm]
Constants: clean png clip starts at pt (130,150), 16.6667 px/pt; top scale 1.503025 mm/pt, origin pt (131.408,150.897)."""
import sys
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
a = sys.argv[1:]
src, out = a[0], a[1]; X0, Y0, X1, Y1 = map(float, a[2:6])
ppm = float(a[6]) if len(a) > 6 else 8.0; g = float(a[7]) if len(a) > 7 else 5.0
K, OX, OY, PX, CX, CY = 1.503025, 131.408, 150.897, 16.6667, 130.0, 150.0
def px(mx, my): return ((mx / K + OX - CX) * PX, (my / K + OY - CY) * PX)
im = Image.open(src).convert('RGB')
l, t = px(X0, Y0); r, b = px(X1, Y1)
c = im.crop((int(l), int(t), int(r), int(b)))
W, H = int((X1 - X0) * ppm), int((Y1 - Y0) * ppm)
c = c.resize((W, H), Image.LANCZOS)
d = ImageDraw.Draw(c)
import math
x = math.ceil(X0 / g) * g
while x <= X1:
    u = (x - X0) * ppm; major = abs(x / (2 * g) - round(x / (2 * g))) < 1e-6
    d.line([(u, 0), (u, H)], fill=(0, 160, 255) if major else (150, 210, 255), width=1)
    if major: d.text((u + 2, 2), '%g' % x, fill=(0, 90, 200))
    x += g
y = math.ceil(Y0 / g) * g
while y <= Y1:
    v = (y - Y0) * ppm; major = abs(y / (2 * g) - round(y / (2 * g))) < 1e-6
    d.line([(0, v), (W, v)], fill=(0, 160, 255) if major else (150, 210, 255), width=1)
    if major: d.text((2, v + 2), '%g' % y, fill=(0, 90, 200))
    y += g
c.save(out)
print(out, c.size)
