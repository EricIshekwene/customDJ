# zoom.py <image> <out> <cx> <cy> <half> [scale]: crop around (cx,cy) with a labelled 10/50 px grid (original pixel units)
import sys
from PIL import Image, ImageDraw
img, out, cx, cy, half = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
k = int(sys.argv[6]) if len(sys.argv) > 6 else 4
a = Image.open(img)
if a.mode in ('P', 'LA', 'RGBA'):
    a = a.convert('RGBA'); bg = Image.new('RGBA', a.size, (0, 150, 0, 255)); bg.alpha_composite(a); a = bg
a = a.convert('RGB')
x0, y0 = cx - half, cy - half
c = a.crop((x0, y0, cx + half, cy + half)).resize((2 * half * k, 2 * half * k), Image.NEAREST)
d = ImageDraw.Draw(c)
for v in range((x0 // 10) * 10, cx + half + 1, 10):
    if v < x0: continue
    col = (255, 255, 0) if v % 50 == 0 else (90, 90, 0)
    d.line([((v - x0) * k, 0), ((v - x0) * k, c.height)], fill=col)
    if v % 50 == 0: d.text(((v - x0) * k + 2, 2), str(v), fill=(255, 255, 0))
for v in range((y0 // 10) * 10, cy + half + 1, 10):
    if v < y0: continue
    col = (255, 255, 0) if v % 50 == 0 else (90, 90, 0)
    d.line([(0, (v - y0) * k), (c.width, (v - y0) * k)], fill=col)
    if v % 50 == 0: d.text((2, (v - y0) * k + 2), str(v), fill=(255, 255, 0))
c.save(out)
