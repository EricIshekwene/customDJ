"""Render a panel-mm window of a manual page at high dpi with a labelled mm grid (for reading parts by eye).
usage: python3 -I tools/grid_clip.py <pdf> <page> <x0_pt> <y0_pt> <mm_per_pt> <xmin> <ymin> <xmax> <ymax> <step_mm> <px_per_mm> <out.png> [cx,cy,r ...]
(For a rear elevation pass a negative mm_per_pt to flip y: y_mm then reads as height z = (y0_pt - y_pt)*|S|.)"""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; pg = fitz.open(a[0])[int(a[1]) - 1]; X0, Y0, S = map(float, a[2:5]); xa, ya, xb, yb, st, ppm = map(float, a[5:11]); out = a[11]
flip = S < 0; S = abs(S)
def pt(x, y): return (X0 + x / S, (Y0 - y / S) if flip else (Y0 + y / S))
p0 = pt(xa, ya); p1 = pt(xb, yb); r = fitz.Rect(min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1]))
zoom = ppm * S; pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=r); im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
def P(x, y): q = pt(x, y); return ((q[0] - r.x0) * zoom, (q[1] - r.y0) * zoom)
d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
x = xa
while x <= xb + 1e-6:
    maj = abs(x / st / 5 - round(x / st / 5)) < 1e-6
    d.line([P(x, ya), P(x, yb)], fill=(0, 140, 255) if maj else (190, 220, 255), width=1)
    if maj: d.text((P(x, ya)[0] + 2, 2), '%g' % x, fill=(0, 90, 200), font=f)
    x += st
y = ya
while y <= yb + 1e-6:
    maj = abs(y / st / 5 - round(y / st / 5)) < 1e-6
    d.line([P(xa, y), P(xb, y)], fill=(255, 0, 0) if maj else (255, 200, 200), width=1)
    if maj: d.text((2, P(xa, y)[1] + 1), '%g' % y, fill=(200, 0, 0), font=f)
    y += st
for c in a[12:]:
    cx, cy, rr = map(float, c.split(',')); q0 = P(cx - rr, cy - rr); q1 = P(cx + rr, cy + rr)
    d.ellipse([min(q0[0], q1[0]), min(q0[1], q1[1]), max(q0[0], q1[0]), max(q0[1], q1[1])], outline=(255, 0, 255), width=2)
im.save(out); print('wrote', out, im.size)
