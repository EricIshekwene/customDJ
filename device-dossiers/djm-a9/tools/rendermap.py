"""Quick check of the maker top render mapping, DJ City AU copy (private; the zZounds copy first used was removed 2026-12-18): draw drawing-measured circles on the render.
usage: python3 -I tools/rendermap.py <k_px_per_mm> <ox> <oy> <out.jpg>"""
import sys, json
from PIL import Image, ImageDraw
k, ox, oy = map(float, sys.argv[1:4])
im = Image.open('raw/photos-retailer/djcityau_Pioneer-DJ-DJM-A9-DJ-Mixer-4-Channel00019.jpg').convert('RGB'); dr = ImageDraw.Draw(im)
pts = [(299.85, 31.6, 18.28), (26.9, 71.8, 14.06), (123.68, 98.6, 16.0), (252.65, 163.57, 16.0), (362.55, 394.0, 25.06), (26.9, 384.2, 13.4), (74.7, 403.89, 11.0), (362.6, 196.6, 18.5), (123.6, 208.55, 17.7), (336.1, 64.84, 16.0)]
for x, y, d in pts:
    X, Y, R = ox + x * k, oy + y * k, d / 2 * k; dr.ellipse([X - R, Y - R, X + R, Y + R], outline=(0, 255, 255), width=3)
W, D = 407.4, 423.8
dr.rectangle([ox, oy, ox + W * k, oy + D * k], outline=(255, 220, 0), width=3)
for (x0, y0, x1, y1) in [(0, 380, 140, 430), (220, 0, 420, 120), (280, 330, 420, 430)]:
    pass
im.crop((0, 0, im.width, im.height)).resize((im.width // 3, im.height // 3)).save(sys.argv[4])
for nm, (x0, y0, x1, y1) in {'tl': (0, 0, 90, 90), 'br': (330, 360, 407.4, 430), 'bl': (0, 360, 90, 430)}.items():
    im.crop((int(ox + x0 * k), int(oy + y0 * k), int(ox + x1 * k), int(oy + y1 * k))).save(sys.argv[4].replace('.jpg', f'_{nm}.jpg'))
