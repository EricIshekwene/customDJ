"""Draw a mm grid (top-face plane) on the maker top render, upscaled, in sections for reading positions.
usage: python3 -I grid_tp.py <image> <outprefix> [up=2]"""
import sys
from PIL import Image, ImageDraw
X0, Y0, K = 557.97, 103.09, 670.67 / 129.0
im = Image.open(sys.argv[1]).convert('RGB'); pre = sys.argv[2]; up = int(sys.argv[3]) if len(sys.argv) > 3 else 2
for i, (ya, yb) in enumerate([(-5, 60), (55, 120), (115, 180), (175, 240), (235, 315)]):
    box = (int(X0 - 6 * K), int(Y0 + ya * K), int(X0 + 135 * K), int(Y0 + yb * K))
    c = im.crop(box).resize(((box[2] - box[0]) * up, (box[3] - box[1]) * up), Image.LANCZOS); dr = ImageDraw.Draw(c)
    P = lambda x, y: ((X0 + x * K - box[0]) * up, (Y0 + y * K - box[1]) * up)
    for x in range(0, 131, 5):
        col = (255, 255, 0) if x % 10 == 0 else (0, 160, 255); dr.line([P(x, ya), P(x, yb)], fill=col, width=1)
        if x % 10 == 0: dr.text((P(x, ya)[0] + 2, 2), str(x), fill=(255, 255, 0))
    for y in range(ya - ya % 5, yb + 1, 5):
        col = (255, 255, 0) if y % 10 == 0 else (0, 160, 255); dr.line([P(-6, y), P(135, y)], fill=col, width=1)
        if y % 10 == 0: dr.text((2, P(0, y)[1] + 2), str(y), fill=(255, 255, 0))
    c.save(f'{pre}{i}.png'); print(f'{pre}{i}.png', c.size)
