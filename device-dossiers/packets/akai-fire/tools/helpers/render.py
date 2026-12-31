"""render.py <page> <mm box x0,y0,x1,y1> <px per mm> <out.png>   a part of the top drawing (p.4) by mm box"""

import sys, pymupdf

X0, Y0 = 43.664, 97.0115
KX = 316 / (365.9605 - 43.664)
KY = KX * 1.00052
x0, y0, x1, y1 = map(float, sys.argv[1].split(","))
s = float(sys.argv[2])
d = pymupdf.open("/home/user/raw/akai-fire/manual/Fire-UserGuide-v1.0.pdf")[3]
r = pymupdf.Rect(X0 + x0 / KX, Y0 + y0 / KY, X0 + x1 / KX, Y0 + y1 / KY)
d.get_pixmap(matrix=pymupdf.Matrix(s * KX, s * KY), clip=r).save(sys.argv[3])
