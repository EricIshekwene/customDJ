"""Make small JPEG previews of raw images for viewing. usage: python3 -I prev.py <outdir> <maxw> <img> [<img> ...]
Optional crop: img@x0,y0,x1,y1 (pixel box in the source)."""
import sys, os
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
out, mw = sys.argv[1], int(sys.argv[2])
for a in sys.argv[3:]:
    p, _, box = a.partition('@')
    im = Image.open(p).convert('RGB')
    if box: im = im.crop(tuple(int(float(v)) for v in box.split(',')))
    if im.width > mw: im = im.resize((mw, round(im.height * mw / im.width)), Image.LANCZOS)
    name = os.path.splitext(os.path.basename(p))[0] + ('_' + box.replace(',', '-') if box else '') + '.jpg'
    im.save(os.path.join(out, name), quality=85); print(os.path.join(out, name), im.size)
