"""Crop several windows of an image, enlarge them and draw a labelled pixel grid (to read point coordinates).
usage: python3 -I gridcrop.py <image> <out.png> <step_px> x0,y0,x1,y1[,zoom] ...  (windows are tiled side by side)"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); out = sys.argv[2]; step = int(sys.argv[3]); tiles = []
for spec in sys.argv[4:]:
    v = [float(t) for t in spec.split(',')]; x0, y0, x1, y1 = map(int, v[:4]); z = v[4] if len(v) > 4 else 3
    c = im.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * z), int((y1 - y0) * z)), Image.LANCZOS); d = ImageDraw.Draw(c)
    for gx in range((x0 // step + 1) * step, x1, step):
        X = (gx - x0) * z; d.line([(X, 0), (X, c.height)], fill=(0, 255, 255) if gx % (step * 5) else (255, 0, 255), width=1); d.text((X + 2, 2), str(gx), fill=(255, 255, 0))
    for gy in range((y0 // step + 1) * step, y1, step):
        Y = (gy - y0) * z; d.line([(0, Y), (c.width, Y)], fill=(0, 255, 255) if gy % (step * 5) else (255, 0, 255), width=1); d.text((2, Y + 2), str(gy), fill=(255, 255, 0))
    tiles.append(c)
W = sum(t.width for t in tiles) + 10 * (len(tiles) - 1); H = max(t.height for t in tiles); o = Image.new('RGB', (W, H), 'white'); x = 0
for t in tiles: o.paste(t, (x, 0)); x += t.width + 10
o.save(out)
