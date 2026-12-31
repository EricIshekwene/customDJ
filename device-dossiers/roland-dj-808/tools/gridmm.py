"""View a region of the rectified top (S px/mm, margin m mm) with a mm grid.
usage: python3 -I gridmm.py <rect.png> <out.jpg> x0 y0 x1 y1 [zoom] [S] [m] [step]
Grid lines every `step` mm (default 10, labelled) with 5 mm ticks."""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); x0, y0, x1, y1 = map(float, a[2:6])
z = float(a[6]) if len(a) > 6 else 1.0; S = float(a[7]) if len(a) > 7 else 5.0; m = float(a[8]) if len(a) > 8 else 6.0; st = float(a[9]) if len(a) > 9 else 10.0
P = lambda x, y: ((x + m) * S, (y + m) * S)
c = im.crop((*map(int, P(x0, y0)), *map(int, P(x1, y1)))); c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS); d = ImageDraw.Draw(c)
k = S * z; import math
gx = math.ceil(x0 / (st / 2)) * st / 2
while gx < x1:
    X = (gx - x0) * k; major = abs(gx / st - round(gx / st)) < 1e-6
    d.line([(X, 0), (X, c.height)], fill=(255, 0, 255) if major else (0, 200, 255), width=1)
    if major: d.text((X + 2, 2), '%g' % gx, fill=(255, 255, 0))
    gx += st / 2
gy = math.ceil(y0 / (st / 2)) * st / 2
while gy < y1:
    Y = (gy - y0) * k; major = abs(gy / st - round(gy / st)) < 1e-6
    d.line([(0, Y), (c.width, Y)], fill=(255, 0, 255) if major else (0, 200, 255), width=1)
    if major: d.text((2, Y + 2), '%g' % gy, fill=(255, 255, 0))
    gy += st / 2
c.save(a[1], quality=90)
