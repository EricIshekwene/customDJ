"""Map the page-2 control list onto the Serato top render with the affine fitted on knob centres, draw it (work/)."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p2_controls import DECK, MIXER, DX_RIGHT
from PIL import Image, ImageDraw
REN = 'raw/diagrams/serato_top-down-flat-xl.jpg'
# knob centres found by Hough on the render (px) matched to their page-2 centres (pt)
PAIRS = [(298.03,164.41,901.5,252.5),(263.97,165.44,778.5,259.5),(332.08,165.44,1025.5,259.5),(236.96,178.0,680.5,308.5),(359.1,178.0,1122.5,308.5),
 (263.97,191.78,776.5,356.5),(332.08,191.78,1024.5,356.5),(236.96,204.34,679.5,404.5),(263.97,218.11,777.5,454.5),(332.08,218.11,1024.5,453.5),
 (236.96,230.67,679.5,502.5),(263.97,244.45,777.5,551.5),(332.08,244.45,1023.5,551.5),(236.96,262.54,678.5,615.5),(359.1,262.54,1122.5,616.5),
 (263.97,275.71,775.5,660.5),(332.08,275.71,1026.5,661.5),(95.0,286.37,166.5,702.5),(386.1,286.37,1232.5,701.5),(236.96,288.87,679.5,713.5),(359.1,288.88,1122.5,713.5)]
P = np.array(PAIRS); X = np.c_[P[:, 0], P[:, 1], np.ones(len(P))]
AX = np.linalg.lstsq(X, P[:, 2], rcond=None)[0]; AY = np.linalg.lstsq(X, P[:, 3], rcond=None)[0]
def to_px(x, y): return float(AX @ [x, y, 1]), float(AY @ [x, y, 1])
def seeds():
    out = []
    for side, dx in (('deck_left', 0.0), ('deck_right', DX_RIGHT)):
        for i, k, cx, cy, w, h in DECK: out.append((f'{side}.{i}', k, cx + dx, cy, w, h))
    for i, k, cx, cy, w, h in MIXER: out.append((f'mixer.{i}', k, cx, cy, w, h))
    return out
if __name__ == '__main__':
    im = Image.open(REN).convert('RGB'); dr = ImageDraw.Draw(im)
    for cid, k, cx, cy, w, h in seeds():
        x0, y0 = to_px(cx - w / 2, cy - h / 2); x1, y1 = to_px(cx + w / 2, cy + h / 2)
        (dr.ellipse if k == 'circle' else dr.rectangle)([x0, y0, x1, y1], outline=(0, 255, 255), width=1)
    im.save('work/seed_overlay.png'); print(AX, AY)
