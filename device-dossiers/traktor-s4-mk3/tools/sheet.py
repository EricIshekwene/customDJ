"""Contact sheet of images for viewing.  usage: python3 -I sheet.py out.jpg cols cellw img1 img2 ..."""
import sys
from PIL import Image, ImageDraw
out, cols, cw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]
ims = []
for f in fs:
    im = Image.open(f)
    if im.mode != 'RGB':
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im.convert('RGBA')); im = bg.convert('RGB')
    im = im.resize((cw, round(im.height * cw / im.width)), Image.LANCZOS); ims.append((f.split('/')[-1][:60], im))
rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
H = sum(max(im.height for _, im in r) + 18 for r in rows)
S = Image.new('RGB', (cols * cw + (cols - 1) * 6, H), 'white'); y = 0; d = ImageDraw.Draw(S)
for r in rows:
    h = max(im.height for _, im in r)
    for i, (n, im) in enumerate(r):
        S.paste(im, (i * (cw + 6), y + 16)); d.text((i * (cw + 6) + 2, y + 2), n, fill='black')
    y += h + 18
S.save(out, quality=85); print(S.size)
