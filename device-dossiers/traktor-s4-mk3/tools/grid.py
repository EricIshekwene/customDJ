"""Crop a rectified image (panel mm space, k px/mm, pad mm) and draw a mm grid for reading positions.
usage: python3 -I grid.py <rect.png> <out.jpg> <k> <pad> x0 y0 x1 y1 [zoom=2] [step=5] [marks.json]
marks.json: optional list of [x, y, r_mm or 0, label] to draw (circles / crosses) in mm."""
import sys, json
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); out = a[1]; k = float(a[2]); pad = float(a[3])
x0, y0, x1, y1 = map(float, a[4:8]); z = float(a[8]) if len(a) > 8 else 2; step = float(a[9]) if len(a) > 9 else 5
marks = json.load(open(a[10])) if len(a) > 10 else []
P = lambda x, y: ((x + pad) * k, (y + pad) * k)
c = im.crop((*P(x0, y0), *P(x1, y1))); c = c.resize((round(c.width * z), round(c.height * z)), Image.LANCZOS); d = ImageDraw.Draw(c)
Q = lambda x, y: ((x - x0) * k * z, (y - y0) * k * z)
import math
v = math.ceil(x0 / step) * step
while v < x1:
    X = Q(v, 0)[0]; major = abs(v / (2 * step) - round(v / (2 * step))) < 1e-6
    d.line([(X, 0), (X, c.height)], fill=(255, 60, 60) if major else (255, 160, 0), width=1)
    if major: d.text((X + 2, 2), '%g' % v, fill=(255, 255, 0))
    v += step
v = math.ceil(y0 / step) * step
while v < y1:
    Y = Q(0, v)[1]; major = abs(v / (2 * step) - round(v / (2 * step))) < 1e-6
    d.line([(0, Y), (c.width, Y)], fill=(255, 60, 60) if major else (255, 160, 0), width=1)
    if major: d.text((2, Y + 2), '%g' % v, fill=(255, 255, 0))
    v += step
for m in marks:
    X, Y = Q(m[0], m[1]); r = m[2] * k * z
    if r: d.ellipse([X - r, Y - r, X + r, Y + r], outline=(0, 255, 255), width=2)
    d.line([(X - 6, Y), (X + 6, Y)], fill=(255, 0, 255), width=2); d.line([(X, Y - 6), (X, Y + 6)], fill=(255, 0, 255), width=2)
    if len(m) > 3 and m[3]: d.text((X + 4, Y + 4), str(m[3]), fill=(0, 255, 255))
c.save(out, quality=90); print(c.size)
