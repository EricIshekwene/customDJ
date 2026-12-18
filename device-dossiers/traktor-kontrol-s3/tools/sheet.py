"""Contact sheet: python3 -I sheet.py out.jpg cols thumbw file1 file2 ... (labels = file basenames)"""
import sys, os
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
ims = []
for f in files:
    try:
        im = Image.open(f).convert('RGB')
    except Exception as e:
        print('skip', f, e); continue
    s = tw / im.width; im = im.resize((tw, max(1, int(im.height * s))))
    ims.append((os.path.basename(f) + f' {Image.open(f).size}', im))
rows = (len(ims) + cols - 1) // cols
rh = [max(im.height for _, im in ims[r*cols:(r+1)*cols]) + 18 for r in range(rows)]
sheet = Image.new('RGB', (cols * (tw + 6), sum(rh)), 'white'); d = ImageDraw.Draw(sheet)
y = 0
for r in range(rows):
    for c, (lab, im) in enumerate(ims[r*cols:(r+1)*cols]):
        x = c * (tw + 6); sheet.paste(im, (x, y + 16)); d.text((x + 2, y + 2), lab[:60], fill='black')
    y += rh[r]
sheet.save(out, quality=85); print(out, sheet.size)
