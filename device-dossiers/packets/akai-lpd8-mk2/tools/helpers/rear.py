import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from edges import *

r = "energyson_lpd8-mk2_911b3a.png"
l = "energyson_lpd8-mk2_94422d.png"
X = lambda c: 30 + c / 3
X2 = lambda c: 580 + c / 3
print("REAR")
print("cheekL outer/inner", edge(r, "x", 500 + 300 / 3, 55, 82))
print("cheekR", edge(r, "x", 600, 1105, 1130))
print("cheek top/bot L", edge(r, "y", X(112), 560, 650), "R", edge(r, "y", X2(1608), 560, 650))
for c in (700, 1150):
    print("cover col", c, edge(r, "y", X(c), 560, 645))
for c in (100, 500, 1000, 1400):
    print("cover col2", c, edge(r, "y", X2(c), 555, 645))
for nm, c in (("foot1", X(295)), ("foot2", X2(1430))):
    print(nm, edge(r, "y", c, 630, 655))
print("foot x", edge(r, "x", 500 + 432 / 3, 100, 160), edge(r, "x", 500 + 432 / 3, 1030, 1085))
for nm, c in (
    ("K8 rear row", 360),
    ("K7", 655),
    ("K6", 950),
    ("K5", 1248),
    ("back1", 465),
    ("back2", 750),
    ("back3", 1042),
    ("back4", 1332),
):
    print(nm, edge(r, "y", X(c), 530, 575))
for y in (130, 160, 190, 208):
    print("knob rows y", y, edge(r, "x", 500 + y / 3, 120, 490, w=1))
for c in (300, 660, 1000):
    print("pad", c, edge(r, "y", X2(c), 555, 580))
print("pad8", edge(r, "y", X(1600), 555, 580))
print("keys", edge(r, "y", X2(1280), 555, 580), edge(r, "y", X2(1430), 555, 580))
for y in (190, 207):
    print("pads row", edge(r, "x", 500 + y / 3, 500, 1090, w=1))
print("LEFT")
U = lambda c: 250 + c * 0.35
V = lambda c: 450 + c * 0.35
print("sides", edge(l, "x", V(440), 285, 300), edge(l, "x", V(440), 895, 910))
print("top/bot", edge(l, "y", U(600), 500, 700), edge(l, "y", U(1650), 490, 700))
print(
    "feet",
    edge(l, "y", U(400), 685, 715),
    edge(l, "y", U(1580), 685, 715),
    edge(l, "x", V(710), 330, 450, w=1),
    edge(l, "x", V(710), 750, 860, w=1),
)
for y in (115, 135, 150, 165, 180):
    print("row", y, edge(l, "x", V(y), 370, 830, w=1))
for c in (450, 680, 780, 900, 1240, 1340, 1500, 1600, 1100, 1200):
    print("col", c, edge(l, "y", U(c), 470, 525))
print("recess", edge(l, "x", V(400), 285, 460), edge(l, "x", V(400), 820, 900), edge(l, "y", U(1500), 515, 690))
print("usb", edge(l, "x", V(500), 330, 450), edge(l, "y", U(400), 520, 680))
