import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
from hts import *

f = lambda cx, cy, y=0: on("rear", cx, cy, y=y)
row1 = lambda u, v: (380 + u / 3.2, 640 + v / 3.2)
row2 = lambda u, v: (1000 + u / 3.2, 640 + (v - 608) / 3.2)
for nm, q, y in [
    ("usb open TL", row2(1437, 675), 0),
    ("usb open BR", row2(1893, 1066), 0),
    ("shield TL", row2(1445, 690), 0),
    ("shield BR", row2(1873, 1046), 0),
    ("mouth L", row2(1490, 850), 0),
    ("mouth R", row2(1815, 850), 0),
    ("mouth top", row2(1660, 742), 0),
    ("mouth bottom", row2(1660, 1005), 0),
    ("tongue TL", row2(1553, 812), 0),
    ("tongue BR", row2(1745, 910), 0),
    ("panel TL", row1(12, 45), 0),
    ("panel bottom", row1(1000, 493), 0),
    ("band bottom?", row1(1000, 606), 0),
    ("panelR", (1626, 700), 0),
    ("rcaR ring L", row1(32, 315), -7.1),
    ("ring R", row1(318, 315), -7.1),
    ("ins L", row1(68, 320), -7.1),
    ("ins R", row1(265, 320), -7.1),
    ("hole L", row1(121, 312), -7.1),
    ("hole R", row1(230, 312), -7.1),
    ("gnd L", row2(110, 1010), -11.4),
    ("gnd R", row2(398, 1010), -11.4),
    ("gnd top", row2(250, 893), -11.4),
    ("gnd bot", row2(250, 1150), -11.4),
    ("base L", row2(75, 760), -3),
    ("base R", row2(370, 760), -3),
    ("shaft L", row2(115, 870), -6),
    ("shaft R", row2(345, 870), -6),
]:
    print(nm, f(*q, y=y))
g = lambda u, v, y=252: on("front", u, v, y=y)
for nm, q, y in [
    ("knob L", (311, 875), 262.6),
    ("knob R", (430, 865), 262.6),
    ("jack ring L", (1553, 828), 252),
    ("R", (1637, 828), 252),
    ("T", (1595, 790), 252),
    ("B", (1595, 864), 252),
    ("hole L", (1573, 826), 252),
    ("hole R", (1620, 826), 252),
    ("AKAI TL", (516, 777), 252),
    ("AKAI BR", (890, 893), 252),
    ("ser TL", (1125, 790), 252),
    ("BR", (1502, 880), 252),
    ("band T", (1000, 912), 252),
    ("band B", (1000, 945), 252),
]:
    print(nm, g(*q, y=y))
