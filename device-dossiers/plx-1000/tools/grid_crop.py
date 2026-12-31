"""Crop the p9 page render to a panel-mm window and draw a labelled mm grid (for reading parts by eye).
usage: python3 -I tools/grid_crop.py <page.png> <dpi> <x0_pt> <y0_pt> <mm_per_pt> <xmin> <ymin> <xmax> <ymax> <step_mm> <out.png> [cx,cy,r ...]"""
import sys
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); k = float(a[1]) / 72; X0, Y0, S = map(float, a[2:5]); xa, ya, xb, yb, st = map(float, a[5:10]); out = a[10]
P = lambda x, y: ((X0 + x / S) * k, (Y0 + y / S) * k)
d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
x = xa
while x <= xb + 1e-6:
    d.line([P(x, ya), P(x, yb)], fill=(0, 140, 255) if round(x) % (5 * st) == 0 else (170, 210, 255), width=1); d.text(P(x, ya), '%g' % x, fill=(0, 90, 200), font=f); x += st
y = ya
while y <= yb + 1e-6:
    d.line([P(xa, y), P(xb, y)], fill=(255, 0, 0) if round(y) % (5 * st) == 0 else (255, 180, 180), width=1); d.text(P(xa, y), '%g' % y, fill=(200, 0, 0), font=f); y += st
for c in a[11:]:
    cx, cy, r = map(float, c.split(',')); p0 = P(cx - r, cy - r); p1 = P(cx + r, cy + r); d.ellipse([p0, p1], outline=(255, 0, 255), width=2)
x0, y0 = P(xa, ya); x1, y1 = P(xb, yb); im.crop((int(x0), int(y0), int(x1), int(y1))).save(out); print('wrote', out)
