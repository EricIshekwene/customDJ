"""crop.py <picture> <out.jpg> x0,y0,x1,y1 [scale]   cut a piece out of a picture and enlarge it (EXIF applied)"""

import sys
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = None
im = ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB")
b = [int(float(v)) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] != "all" else [0, 0, *im.size]
s = float(sys.argv[4]) if len(sys.argv) > 4 else 1
c = im.crop(b)
c = c.resize((max(1, round(c.width * s)), max(1, round(c.height * s))), Image.LANCZOS)
c.save(sys.argv[2], quality=93)
print(c.size)
