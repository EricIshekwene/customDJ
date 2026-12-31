"""Zoom a region of an image (coordinates in the image's own px, or in a downscaled frame via --scale) with a fine grid.
usage: python3 -I tools/zoom.py <image> x0 y0 x1 y1 out.png [zoom] [--frame W]  (--frame: coordinates are in a copy resized to width W)"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; src = a[0]; x0, y0, x1, y1 = map(float, a[1:5]); out = a[5]; z = float(a[6]) if len(a) > 6 and not a[6].startswith('--') else 4
im = Image.open(src).convert('RGB'); s = 1.0
if '--frame' in a: s = im.width / float(a[a.index('--frame') + 1])
c = im.crop((int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))).resize((int((x1 - x0) * z), int((y1 - y0) * z)), Image.LANCZOS); d = ImageDraw.Draw(c)
step = 5 if (x1 - x0) <= 120 else 10
for gx in range(int(x0 // step * step), int(x1) + 1, step):
    X = (gx - x0) * z; d.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if gx % (step * 2) == 0 else (255, 180, 180))
    if gx % (step * 2) == 0: d.text((X + 2, 2), str(gx), fill=(255, 0, 0))
for gy in range(int(y0 // step * step), int(y1) + 1, step):
    Y = (gy - y0) * z; d.line([(0, Y), (c.width, Y)], fill=(0, 0, 255) if gy % (step * 2) == 0 else (180, 180, 255))
    if gy % (step * 2) == 0: d.text((2, Y + 2), str(gy), fill=(0, 0, 255))
c.save(out); print(out, c.size)
