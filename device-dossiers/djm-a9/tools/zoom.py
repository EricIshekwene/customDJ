"""Zoomed crops with a fine pixel grid, to read point positions for camera solving (private viewing aid).
usage: python3 -I tools/zoom.py <image> <out.jpg> <zoom> cx,cy[,half] ...   (tiles the crops in one sheet)"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); out = a[1]; z = float(a[2]); tiles = []
for s in a[3:]:
    v = list(map(float, s.split(','))); cx, cy = v[0], v[1]; h = v[2] if len(v) > 2 else 30
    c = im.crop((int(cx - h), int(cy - h), int(cx + h), int(cy + h))).resize((int(2 * h * z), int(2 * h * z)), Image.LANCZOS); dr = ImageDraw.Draw(c)
    x0, y0 = int(cx - h), int(cy - h)
    for gx in range(x0 - x0 % 5, int(cx + h) + 1, 5):
        X = (gx - x0) * z; dr.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if gx % 10 == 0 else (0, 160, 255), width=1)
    for gy in range(y0 - y0 % 5, int(cy + h) + 1, 5):
        Y = (gy - y0) * z; dr.line([(0, Y), (c.width, Y)], fill=(255, 0, 0) if gy % 10 == 0 else (0, 160, 255), width=1)
    dr.text((3, 3), f'{x0},{y0} (red=10px)', fill=(255, 255, 0)); tiles.append(c)
W = sum(t.width for t in tiles[:4]); rows = [tiles[i:i + 4] for i in range(0, len(tiles), 4)]
sheet = Image.new('RGB', (max(sum(t.width for t in r) for r in rows), sum(max(t.height for t in r) for r in rows)), 'white'); y = 0
for r in rows:
    x = 0
    for t in r: sheet.paste(t, (x, y)); x += t.width
    y += max(t.height for t in r)
sheet.save(out, quality=90); print(out, sheet.size)
