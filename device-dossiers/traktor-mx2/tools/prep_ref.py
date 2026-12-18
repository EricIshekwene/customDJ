"""prep_ref.py src out x0 y0 x1 y1 W H: crop a reference image (white behind transparency) and resize to W x H (private, work/)."""
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; x0, y0, x1, y1, W, H = map(int, sys.argv[3:9])
im = Image.open(src)
if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg
im.convert('RGB').crop((x0, y0, x1, y1)).resize((W, H), Image.LANCZOS).save(out, quality=92)
print('wrote', out, 'scale', W / (x1 - x0))
