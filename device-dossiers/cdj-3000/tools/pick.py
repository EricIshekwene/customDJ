"""Zoomed crops around approximate points with a labelled pixel grid, to read exact image coordinates (private).
usage: python3 -I pick.py <image> <out.png> <half_px> <zoom> name:x,y [...]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); out = sys.argv[2]; hp = int(sys.argv[3]); z = float(sys.argv[4]); pts = sys.argv[5:]
tiles = []
for p in pts:
    name, v = p.split(':'); x, y = map(float, v.split(','))
    x0, y0 = int(x - hp), int(y - hp); c = im.crop((x0, y0, x0 + 2 * hp, y0 + 2 * hp)).resize((int(2 * hp * z), int(2 * hp * z)), Image.LANCZOS); dr = ImageDraw.Draw(c)
    step = 10 if hp <= 80 else 20
    for gx in range((x0 // step + 1) * step, x0 + 2 * hp, step):
        X = (gx - x0) * z; dr.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if gx % (5 * step) == 0 else (255, 160, 160)); 
        if gx % (2 * step) == 0: dr.text((X + 1, 1), str(gx), fill=(255, 0, 0))
    for gy in range((y0 // step + 1) * step, y0 + 2 * hp, step):
        Y = (gy - y0) * z; dr.line([(0, Y), (c.width, Y)], fill=(0, 0, 255) if gy % (5 * step) == 0 else (160, 160, 255))
        if gy % (2 * step) == 0: dr.text((1, Y + 1), str(gy), fill=(0, 0, 255))
    dr.rectangle([0, c.height - 14, 120, c.height], fill=(0, 0, 0)); dr.text((2, c.height - 13), name, fill=(255, 255, 0)); tiles.append(c)
cols = min(4, len(tiles)); rows = (len(tiles) + cols - 1) // cols; T = tiles[0].width
sheet = Image.new('RGB', (cols * (T + 6), rows * (T + 6)), 'white')
for i, t in enumerate(tiles): sheet.paste(t, ((i % cols) * (T + 6), (i // cols) * (T + 6)))
sheet.save(out); print('wrote', out, sheet.size)
