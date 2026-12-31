"""Montage of several grid crops (see gridcrop.py) in one image. usage: python3 -I montage.py <image> <ref_width> <zoom> <out.png> x0,y0,x1,y1 ..."""
import sys, subprocess, os
from PIL import Image
img, rw, z, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]; boxes = sys.argv[5:]; here = os.path.dirname(os.path.abspath(__file__)); tiles = []
for i, b in enumerate(boxes):
    t = f'/tmp/xdj-az/_m{i}.png'; subprocess.run([sys.executable, '-I', os.path.join(here, 'gridcrop.py'), img, rw, b, z, t, '10'], check=True); tiles.append(Image.open(t))
cols = 2; W = max(t.width for t in tiles); H = max(t.height for t in tiles); rows = (len(tiles) + cols - 1) // cols
m = Image.new('RGB', (cols * W + 6, rows * H + 6 * rows), 'white')
for i, t in enumerate(tiles): m.paste(t, ((i % cols) * (W + 6), (i // cols) * (H + 6)))
m.save(out)
