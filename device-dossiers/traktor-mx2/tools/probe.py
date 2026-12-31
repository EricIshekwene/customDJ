import sys, numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)
# horizontal profile through a row between x0..x1
y = int(sys.argv[2]); x0, x1 = int(sys.argv[3]), int(sys.argv[4]); step = int(sys.argv[5]) if len(sys.argv) > 5 else 4
g = im[y, x0:x1].mean(1)
print(' '.join(f'{x0+i}:{int(v)}' for i, v in enumerate(g) if i % step == 0))
