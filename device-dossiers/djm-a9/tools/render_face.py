"""Render a face drawing with a u/z grid (u from the viewer's left, z up from the desk), private viewing aid.
usage: python3 -I tools/render_face.py <pdf> <page> <x0_pt> <base_y_pt> <mm_per_pt> <ppm> <u0,z0,u1,z1> <out.png>"""
import sys, math, pymupdf as fitz
from PIL import Image, ImageDraw
a = sys.argv[1:]; pdf, page, x0, base, k, ppm = a[0], int(a[1]), float(a[2]), float(a[3]), float(a[4]), float(a[5])
u0, z0, u1, z1 = map(float, a[6].split(',')); out = a[7]
pg = fitz.open(pdf)[page - 1]; z = k * ppm
r = fitz.Rect(x0 + u0 / k, base - z1 / k, x0 + u1 / k, base - z0 / k)
pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=r, alpha=False); pix.save(out)
im = Image.open(out).convert('RGB'); dr = ImageDraw.Draw(im)
for gu in range(int(math.ceil(u0 / 10)) * 10, int(u1) + 1, 10):
    X = (gu - u0) * ppm; dr.line([(X, 0), (X, im.height)], fill=(0, 160, 255) if gu % 50 else (255, 0, 160)); dr.text((X + 2, 2), str(gu), fill=(0, 90, 200))
for gz in range(int(math.ceil(z0 / 10)) * 10, int(z1) + 1, 10):
    Y = (z1 - gz) * ppm; dr.line([(0, Y), (im.width, Y)], fill=(0, 160, 255) if gz % 50 else (255, 0, 160)); dr.text((2, Y + 2), str(gz), fill=(0, 90, 200))
im.save(out); print(out, im.size)
