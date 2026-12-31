"""Crop the maker top render (scaled to the drawing frame) with a 5/10 mm grid, for reading legend positions (private).
usage: python3 -I tools/render_grid.py x0 y0 x1 y1 out.jpg [px_per_mm]"""
import sys, os, math
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OX, OY, K = 73, 85, 9.077
x0, y0, x1, y1 = map(float, sys.argv[1:5]); out = sys.argv[5]; ppm = float(sys.argv[6]) if len(sys.argv) > 6 else 5
im = Image.open(os.path.join(ROOT, 'raw/diagrams/extracted_userguide-TopPanelOverview-svg_embedded_0.jpg')).convert('RGB')
c = im.crop((int(OX + x0 * K), int(OY + y0 * K), int(OX + x1 * K), int(OY + y1 * K)))
c = c.resize((int((x1 - x0) * ppm), int((y1 - y0) * ppm)), Image.LANCZOS); dr = ImageDraw.Draw(c)
for gx in range(int(math.ceil(x0 / 5)) * 5, int(x1) + 1, 5):
    X = (gx - x0) * ppm; dr.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if gx % 10 == 0 else (255, 190, 190), width=1)
    if gx % 10 == 0: dr.text((X + 2, 2), str(gx), fill=(255, 0, 0))
for gy in range(int(math.ceil(y0 / 5)) * 5, int(y1) + 1, 5):
    Y = (gy - y0) * ppm; dr.line([(0, Y), (c.width, Y)], fill=(0, 0, 255) if gy % 10 == 0 else (190, 190, 255), width=1)
    if gy % 10 == 0: dr.text((2, Y + 2), str(gy), fill=(0, 0, 255))
c.save(out, quality=88); print(out, c.size)
