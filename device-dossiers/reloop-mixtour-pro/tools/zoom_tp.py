"""Zoomed crop of the maker top render with a 1 mm grid (labels every 5 mm) for reading positions.
usage: python3 -I zoom_tp.py <image> <out.png> x0 y0 x1 y1 [up=4]   (mm, top-face frame)"""
import sys
from PIL import Image, ImageDraw
X0, Y0, K = 557.97, 103.09, 670.67 / 129.0
im = Image.open(sys.argv[1]).convert('RGB'); x0, y0, x1, y1 = map(float, sys.argv[3:7]); up = int(sys.argv[7]) if len(sys.argv) > 7 else 4
bx = (int(X0 + x0 * K), int(Y0 + y0 * K), int(X0 + x1 * K), int(Y0 + y1 * K))
c = im.crop(bx).resize(((bx[2] - bx[0]) * up, (bx[3] - bx[1]) * up), Image.LANCZOS); dr = ImageDraw.Draw(c)
P = lambda x, y: ((X0 + x * K - bx[0]) * up, (Y0 + y * K - bx[1]) * up)
for x in range(int(x0), int(x1) + 1):
    col = (255, 255, 0) if x % 5 == 0 else (0, 140, 255)
    if x % 5 == 0 or up >= 4: dr.line([P(x, y0), P(x, y1)], fill=col, width=1)
    if x % 5 == 0: dr.text((P(x, y0)[0] + 2, 2), str(x), fill=(255, 255, 0))
for y in range(int(y0), int(y1) + 1):
    col = (255, 255, 0) if y % 5 == 0 else (0, 140, 255)
    if y % 5 == 0 or up >= 4: dr.line([P(x0, y), P(x1, y)], fill=col, width=1)
    if y % 5 == 0: dr.text((2, P(x0, y)[1] + 2), str(y), fill=(255, 255, 0))
c.save(sys.argv[2]); print(sys.argv[2], c.size)
