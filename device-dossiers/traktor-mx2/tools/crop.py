import sys
from PIL import Image
# crop.py src out x0 y0 x1 y1 [scale]
src, out = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(int, sys.argv[3:7]); s = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
im = Image.open(src)
if im.mode == 'RGBA':
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
im = im.convert('RGB').crop((x0, y0, x1, y1))
if s != 1.0: im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
im.save(out, quality=90)
