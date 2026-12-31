"""Crop a region of a top render in mm and draw a mm grid (5 mm minor, 10 mm major with labels) for reading positions.
usage: python3 -I tools/gridcrop.py <image> ox oy k x0 y0 x1 y1 zoom out.png"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); ox, oy, k = map(float, sys.argv[2:5]); x0, y0, x1, y1 = map(float, sys.argv[5:9]); z = float(sys.argv[9])
P = lambda x, y: (ox + x * k, oy + y * k)
a, b = P(x0, y0); c, d = P(x1, y1)
cr = im.crop((int(a), int(b), int(c), int(d))).resize((int((c - a) * z), int((d - b) * z)), Image.LANCZOS)
dr = ImageDraw.Draw(cr)
Q = lambda x, y: ((ox + x * k - int(a)) * z, (oy + y * k - int(b)) * z)
for xm in range(int(x0) - int(x0) % 5, int(x1) + 1, 5):
    if xm < x0: continue
    col = (0, 255, 255) if xm % 10 == 0 else (0, 140, 140); dr.line([Q(xm, y0), Q(xm, y1)], fill=col, width=1)
    if xm % 10 == 0: dr.text((Q(xm, y0)[0] + 2, 2), str(xm), fill=(255, 255, 0))
for ym in range(int(y0) - int(y0) % 5, int(y1) + 1, 5):
    if ym < y0: continue
    col = (255, 0, 255) if ym % 10 == 0 else (140, 0, 140); dr.line([Q(x0, ym), Q(x1, ym)], fill=col, width=1)
    if ym % 10 == 0: dr.text((2, Q(x0, ym)[1] + 2), str(ym), fill=(255, 255, 0))
cr.save(sys.argv[10]); print(sys.argv[10], cr.size)
