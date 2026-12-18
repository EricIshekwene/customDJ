"""Render a region of the dimension drawing's top view (panel mm) with a 10 mm grid, for reading positions.
usage: python3 -I tile.py <pdf> x0,y0,x1,y1 <px_per_mm> <out.png> [view=top|front|rear|side_r|side_l]
top: x=(pt-717.166)k, y=(pt-1037.476)k. front: x as top, z=(3004.72-pt)k. rear: x as top, z=(pt-175.74)k.
side_r: y as top, z=(3965.669-pt)k."""
import sys, pymupdf
from PIL import Image, ImageDraw, ImageFont
K = 25.4 / 72
pdf = sys.argv[1]; x0, y0, x1, y1 = map(float, sys.argv[2].split(',')); s = float(sys.argv[3]); out = sys.argv[4]
view = sys.argv[5] if len(sys.argv) > 5 else 'top'
def to_pt(x, y):
    if view == 'top': return 717.166 + x / K, 1037.476 + y / K
    if view == 'front': return 717.166 + x / K, 3004.72 - y / K
    if view == 'rear': return 717.166 + x / K, 175.74 + y / K
    if view == 'side_r': return 3965.669 - x / K, 1037.476 + y / K
a = to_pt(x0, y0); b = to_pt(x1, y1)
clip = pymupdf.Rect(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
z = s * K; doc = pymupdf.open(pdf); pg = doc[0]
pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip, alpha=False)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im)
f = ImageFont.load_default()
def P(x, y):
    px, py = to_pt(x, y); return (px - clip.x0) * z, (py - clip.y0) * z
import math
for gx in range(int(math.ceil(min(x0, x1) / 10) * 10), int(max(x0, x1)) + 1, 10):
    p0 = P(gx, y0); p1 = P(gx, y1); dr.line([p0, p1], fill=(0, 200, 255) if gx % 50 else (255, 0, 160), width=1)
    dr.text((p0[0] + 2, 2), str(gx), fill=(255, 0, 160), font=f)
for gy in range(int(math.ceil(min(y0, y1) / 10) * 10), int(max(y0, y1)) + 1, 10):
    p0 = P(x0, gy); p1 = P(x1, gy); dr.line([p0, p1], fill=(0, 200, 255) if gy % 50 else (255, 0, 160), width=1)
    dr.text((2, p0[1] + 2), str(gy), fill=(255, 0, 160), font=f)
im.save(out); print(out, im.size)
