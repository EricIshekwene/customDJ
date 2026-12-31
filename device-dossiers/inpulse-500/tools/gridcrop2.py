"""Zoomed crop of the Serato top render with a 1 mm grid; labels every 5 mm in the margins. gridcrop2.py x0 y0 x1 y1 zoom out.png"""
import sys, math
from PIL import Image, ImageDraw
K, OX, OY = 1599.5 / 542.0, 101.5, 174.5
x0, y0, x1, y1, z = map(float, sys.argv[1:6]); out = sys.argv[6]
im = Image.open(sys.argv[7] if len(sys.argv) > 7 else 'raw/diagrams/serato_top-down-flat-xl.jpg').convert('RGB')
px0, py0 = OX + x0 * K, OY + y0 * K
c = im.crop((int(px0), int(py0), int(math.ceil(OX + x1 * K)), int(math.ceil(OY + y1 * K)))); c = c.resize((int(c.width * z), int(c.height * z)), Image.NEAREST)
M = 34; S = Image.new('RGB', (c.width + M, c.height + M), (255, 255, 255)); S.paste(c, (M, M)); dr = ImageDraw.Draw(S)
P = lambda x, y: (M + (OX + x * K - int(px0)) * z, M + (OY + y * K - int(py0)) * z)
for v in range(int(math.ceil(x0)), int(x1) + 1):
    a, b = P(v, y0), P(v, y1); col = (255, 0, 255) if v % 5 == 0 else (0, 120, 200)
    dr.line([a, b], fill=col, width=1)
    if v % 5 == 0: dr.text((a[0] - 8, 4), str(v), fill=(0, 0, 0))
for v in range(int(math.ceil(y0)), int(y1) + 1):
    a, b = P(x0, v), P(x1, v); col = (255, 0, 255) if v % 5 == 0 else (0, 120, 200)
    dr.line([a, b], fill=col, width=1)
    if v % 5 == 0: dr.text((2, a[1] - 5), str(v), fill=(0, 0, 0))
S.save(out); print(S.size)
