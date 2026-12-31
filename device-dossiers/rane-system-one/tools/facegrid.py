"""Draw a mm grid over a straight-on face render (front or rear) for reading socket positions.
usage: python3 -I facegrid.py <img> <px_x_at_u0> <px_y_at_zref> <zref_mm> <px_per_mm> <u0,z0,u1,z1 mm> <out.jpg> [step=5] [scale=1]
u runs right in the image (x_rear_view on the rear), z runs up."""
import sys, math
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); px0, py0, zr, k = float(a[1]), float(a[2]), float(a[3]), float(a[4])
u0, z0, u1, z1 = map(float, a[5].split(',')); out = a[6]; st = float(a[7]) if len(a) > 7 else 5; sc = float(a[8]) if len(a) > 8 else 1
P = lambda u, z: (px0 + u * k, py0 - (z - zr) * k)
L, T = P(u0, z1); R, B = P(u1, z0); c = im.crop((int(L), int(T), int(R), int(B)))
if sc != 1: c = c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS)
dr = ImageDraw.Draw(c, 'RGBA'); kk = k * sc
v = math.ceil(u0 / st) * st
while v <= u1:
    X = (v - u0) * kk; mj = abs(v / (2 * st) - round(v / (2 * st))) < 1e-6
    dr.line([(X, 0), (X, c.height)], fill=(255, 60, 60, 150) if mj else (60, 160, 255, 90))
    if mj: dr.text((X + 2, 2), '%g' % v, fill=(255, 80, 80, 255))
    v += st
v = math.ceil(z0 / st) * st
while v <= z1:
    Y = (z1 - v) * kk; mj = abs(v / (2 * st) - round(v / (2 * st))) < 1e-6
    dr.line([(0, Y), (c.width, Y)], fill=(255, 60, 60, 150) if mj else (60, 160, 255, 90))
    if mj: dr.text((2, Y + 2), '%g' % v, fill=(255, 80, 80, 255))
    v += st
c.save(out, quality=88); print(out, c.size)
