"""Contact sheet of images (private scratch): python3 -I tools/sheet.py out.jpg cols thumbw img1 img2 ..."""
import sys
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
th = int(tw * 0.75); rows = (len(files) + cols - 1) // cols
S = Image.new('RGB', (cols * tw, rows * (th + 14)), 'white'); dr = ImageDraw.Draw(S)
for i, f in enumerate(files):
    try: im = Image.open(f).convert('RGB')
    except Exception as e: continue
    w, h = im.size; im.thumbnail((tw, th)); r, c = divmod(i, cols)
    S.paste(im, (c * tw, r * (th + 14) + 14)); dr.text((c * tw + 2, r * (th + 14)), f'{i} {f.split("/")[-1][:38]} {w}x{h}', fill='black')
S.save(out, quality=85)
