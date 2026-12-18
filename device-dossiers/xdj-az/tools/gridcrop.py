"""Crop a region of an image (coordinates in a reference size, e.g. the 1600-px copy) and draw a labelled pixel grid,
so control centres can be read for camera solving.
usage: python3 -I gridcrop.py <image> <ref_width> x0,y0,x1,y1 <zoom> <out.png> [step]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); rw = float(sys.argv[2]); s = im.width / rw
x0, y0, x1, y1 = map(float, sys.argv[3].split(',')); z = float(sys.argv[4]); step = int(sys.argv[6]) if len(sys.argv) > 6 else 10
c = im.crop((int(x0 * s), int(y0 * s), int(x1 * s), int(y1 * s))).resize((int((x1 - x0) * z), int((y1 - y0) * z)), Image.LANCZOS)
d = ImageDraw.Draw(c)
for gx in range(int(x0 // step * step), int(x1) + 1, step):
    X = (gx - x0) * z; major = gx % (step * 5) == 0
    d.line([(X, 0), (X, c.height)], fill=(255, 0, 255) if major else (0, 160, 160), width=1)
    if major: d.text((X + 2, 2), str(gx), fill=(255, 255, 0))
for gy in range(int(y0 // step * step), int(y1) + 1, step):
    Y = (gy - y0) * z; major = gy % (step * 5) == 0
    d.line([(0, Y), (c.width, Y)], fill=(255, 0, 255) if major else (0, 160, 160), width=1)
    if major: d.text((2, Y + 2), str(gy), fill=(255, 255, 0))
c.save(sys.argv[5])
