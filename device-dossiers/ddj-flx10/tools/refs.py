"""Make downscaled reference copies (private, work/refs/) so comparison renders stay at most 1600 x 1000 px,
and gridded copies for reading pixel positions.  usage: python3 -I tools/refs.py"""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: os.path.join(ROOT, p)
JOBS = [('raw/photos-official/pressrender_black_ddj-flx10_prm_top_230209.png', 'work/refs/top_1600.png', 1600),
        ('raw/photos-official/pressrender_black_ddj-flx10_prm_angle_230209.png', 'work/refs/angle_1580.png', 1580),
        ('raw/photos-other/review-bonedo-01_Pioneer_DJ_DDJ-FLX10-74835.jpg', 'work/refs/bonedo01_1600.jpg', 1600),
        ('raw/photos-official/pressrender_black_ddj-flx10_prm_front_230209.png', 'work/refs/front_1600.png', 1600),
        ('raw/photos-official/pressrender_black_ddj-flx10_prm_rear_230209.png', 'work/refs/rear_1600.png', 1600),
        ('raw/photos-other/review-bonedo-07_Pioneer_DJ_DDJ-FLX10-74814.jpg', 'work/refs/left_1600.jpg', 1600),
        ('raw/photos-other/review-bonedo-08_Pioneer_DJ_DDJ-FLX10-74841.jpg', 'work/refs/right_1600.jpg', 1600)]
for src, dst, w in JOBS:
    im = Image.open(R(src)); im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im.convert('RGB')
    if im.mode == 'RGBA': bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im).convert('RGB')
    s = w / im.width; im = im.resize((w, round(im.height * s)), Image.LANCZOS); im.save(R(dst)); print(dst, im.size, round(s, 5))
    g = im.copy(); d = ImageDraw.Draw(g)
    for x in range(0, g.width, 50): d.line([(x, 0), (x, g.height)], fill=(255, 0, 255) if x % 250 == 0 else (0, 200, 255), width=1)
    for y in range(0, g.height, 50): d.line([(0, y), (g.width, y)], fill=(255, 0, 255) if y % 250 == 0 else (0, 200, 255), width=1)
    g.save(R(dst.rsplit('.', 1)[0] + '_grid.jpg'), quality=85)
