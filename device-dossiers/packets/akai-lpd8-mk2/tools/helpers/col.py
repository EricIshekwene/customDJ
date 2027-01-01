import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from edges import img
import numpy as np

b = "builder_assets_47c5d023e7b3451a86ac03602c65dce8_7e8f18773e7d44a9ab06e00f923a76fa.jpg"
l = "energyson_lpd8-mk2_94422d.png"
r = "energyson_lpd8-mk2_911b3a.png"
u = "imageflux_IMG_20251223_164726.jpg"


def h(n, x0, y0, x1, y1):
    return "#%02x%02x%02x" % tuple(int(v) for v in np.median(img(n)[y0:y1, x0:x1].reshape(-1, 3), 0))


for nm, a in dict(
    panel=(b, 1150, 620, 1190, 640),
    panel2=(b, 240, 580, 340, 620),
    pad=(b, 420, 490, 500, 560),
    cheek_top=(b, 125, 500, 132, 700),
    key_grey=(b, 176, 741, 226, 743),
    key_in=(b, 190, 755, 214, 780),
    knobcap=(b, 1225, 530, 1240, 550),
    red_print=(b, 166, 515, 172, 535),
    cheek=(l, 560, 650, 800, 655),
    cheek_floor=(l, 760, 590, 840, 630),
    wall=(r, 650, 590, 850, 615),
    used_panel=(u, 560, 520, 640, 560),
    used_pad=(u, 980, 400, 1100, 480),
    used_cheek=(u, 340, 300, 360, 330),
    used_grey=(u, 560, 700, 570, 720),
    under=("imageflux_IMG_20251223_164736.jpg", 900, 700, 1000, 800),
    usedred=("imageflux_IMG_20261128_172221.jpg", 300, 520, 400, 560),
).items():
    print(nm, h(*a))
