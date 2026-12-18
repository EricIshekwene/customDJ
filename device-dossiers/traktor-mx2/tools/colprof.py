import sys, numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1])); x = int(sys.argv[2]); y0, y1 = int(sys.argv[3]), int(sys.argv[4]); st = int(sys.argv[5])
for y in range(y0, y1, st):
    p = im[y, x]; print(y, p.tolist())
