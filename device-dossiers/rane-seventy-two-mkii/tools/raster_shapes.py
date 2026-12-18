"""Find closed outlines on the callout-free p.4 drawing by raster contours (12 px per mm), reported in panel mm.
usage: python3 -I raster_shapes.py work/p4-clean.pdf <out.json> [min_mm] [max_mm]"""
import sys, json
import numpy as np, cv2, pymupdf
OX, OY = 42.312, 90.035
K = 285.0 / (353.029 - 42.312)
PPM = 12.0
doc = pymupdf.open(sys.argv[1]); pg = doc[0]
z = PPM * K
clip = pymupdf.Rect(OX - 2 / K, OY - 2 / K, OX + 287 / K, OY + 416 / K)
pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip, colorspace=pymupdf.csGRAY)
g = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
b = (g < 160).astype(np.uint8) * 255
cnts, hier = cv2.findContours(b, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
lo = float(sys.argv[3]) if len(sys.argv) > 3 else 3; hi = float(sys.argv[4]) if len(sys.argv) > 4 else 40
out = []
for i, c in enumerate(cnts):
    x, y, w, h = cv2.boundingRect(c)
    wm, hm = w / PPM, h / PPM
    if not (lo <= wm <= hi and lo <= hm <= hi): continue
    area = cv2.contourArea(c) / PPM ** 2
    fill = area / (wm * hm)
    out.append({'cx': round((x + w / 2) / PPM - 2, 2), 'cy': round((y + h / 2) / PPM - 2, 2), 'w': round(wm, 2), 'd': round(hm, 2),
                'fill': round(fill, 3), 'parent': int(hier[0][i][3]), 'i': i})
json.dump(out, open(sys.argv[2], 'w'))
print(len(out), 'shapes')
