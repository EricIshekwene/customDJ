"""Zoomed tiles round guessed image points, for picking camera-solve points by eye.
usage: python3 -I pick_tiles.py <image> <out.png> <half_px> <zoom> name:x,y [name:x,y ...]
Each tile shows the image round (x, y) with a red crosshair at the guess and grey ticks every 5 image px (labels are offsets)."""
import sys
from PIL import Image, ImageDraw
img, out, half, zoom = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
pts = [(a.split(':')[0], *map(float, a.split(':')[1].split(','))) for a in sys.argv[5:]]
im = Image.open(img).convert('RGB'); T = 2 * half * zoom; cols = min(4, len(pts)); rows = (len(pts) + cols - 1) // cols
sheet = Image.new('RGB', (cols * (T + 6), rows * (T + 22)), 'white'); dr = ImageDraw.Draw(sheet)
for i, (nm, x, y) in enumerate(pts):
    t = im.crop((round(x) - half, round(y) - half, round(x) + half, round(y) + half)).resize((T, T), Image.NEAREST); d = ImageDraw.Draw(t)
    for k in range(-half, half + 1, 5):
        c = (255, 255, 0) if k % 25 == 0 else (150, 150, 150)
        d.line([((k + half) * zoom, 0), ((k + half) * zoom, 6)], fill=c, width=2); d.line([(0, (k + half) * zoom), (6, (k + half) * zoom)], fill=c, width=2)
        d.line([((k + half) * zoom, T - 6), ((k + half) * zoom, T)], fill=c, width=2); d.line([(T - 6, (k + half) * zoom), (T, (k + half) * zoom)], fill=c, width=2)
    d.line([(T / 2 - 12, T / 2), (T / 2 + 12, T / 2)], fill=(255, 0, 0)); d.line([(T / 2, T / 2 - 12), (T / 2, T / 2 + 12)], fill=(255, 0, 0))
    ox, oy = (i % cols) * (T + 6), (i // cols) * (T + 22); sheet.paste(t, (ox, oy + 20)); dr.text((ox + 2, oy + 3), f'{nm} ({x:.0f},{y:.0f})', fill=(0, 0, 0))
sheet.save(out); print(out, sheet.size)
