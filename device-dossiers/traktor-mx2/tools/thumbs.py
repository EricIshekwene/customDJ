import sys, os
from PIL import Image
out = sys.argv[1]; maxw = int(sys.argv[2])
for p in sys.argv[3:]:
    im = Image.open(p)
    print(os.path.basename(p), im.size, im.mode)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    s = min(1.0, maxw / max(im.size))
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    im.save(os.path.join(out, os.path.splitext(os.path.basename(p))[0] + '.jpg'), quality=88)
