"""Render the top-panel drawing (manual p.10) at a fixed px/mm with a 10 mm grid in panel mm (private, work/ only).
usage: python3 -I grid.py <manual.pdf> <out.png> <px_per_mm> [x0 x1 y0 y1 mm crop]"""
import sys, pymupdf as fitz
from PIL import Image, ImageDraw, ImageFont
pdf, out, k = sys.argv[1], sys.argv[2], float(sys.argv[3])
X0, Y0 = 67.283, 184.671; S = 716 / 381.607
crop = list(map(float, sys.argv[4:8])) if len(sys.argv) > 7 else [-5, 721, -12, 395]
pg = fitz.open(pdf)[9]
clip = fitz.Rect(X0 + crop[0] / S, Y0 + crop[2] / S, X0 + crop[1] / S, Y0 + crop[3] / S)
pix = pg.get_pixmap(matrix=fitz.Matrix(k * S, k * S), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); d = ImageDraw.Draw(im)
P = lambda x, y: ((x - crop[0]) * k, (y - crop[2]) * k)
f = ImageFont.load_default()
for x in range(int(crop[0] // 10 * 10), int(crop[1]) + 1, 10):
    c = (0, 160, 255) if x % 50 else (255, 0, 160); d.line([P(x, crop[2]), P(x, crop[3])], fill=c, width=1)
    if x % 50 == 0: d.text((P(x, crop[2])[0] + 2, 2), str(x), fill=(255, 0, 160), font=f)
for y in range(int(crop[2] // 10 * 10), int(crop[3]) + 1, 10):
    c = (0, 160, 255) if y % 50 else (255, 0, 160); d.line([P(crop[0], y), P(crop[1], y)], fill=c, width=1)
    if y % 50 == 0: d.text((2, P(0, y)[1] + 2), str(y), fill=(255, 0, 160), font=f)
im.save(out); print(out, im.size)
