from meet import *

f = lambda a, b: (1115 + a * 2480 / 1932 / 20 - 0.5, 697 + b * 2480 / 1932 / 20 - 0.5)
yc = 156.42
for n, (a, b), dy in (
    ("front ridge rear L", (300, 1165), 4.40),
    ("front ridge front L", (205, 1325), 6.95),
    ("front ridge rear R", (1285, 1590), 4.40),
    ("front ridge front R", (1180, 1770), 6.95),
    ("rear ridge rear L", (830, 440), -6.95),
    ("rear ridge front L", (752, 545), -4.40),
    ("rear ridge rear R", (1800, 835), -6.95),
    ("rear ridge front R", (1700, 960), -4.40),
    ("mid front L", (385, 870), 2.6),
    ("mid rear L", (560, 590), -2.6),
    ("mid front R", (1310, 1265), 2.6),
    ("mid rear R", (1500, 985), -2.6),
):
    print(n, [round(v, 2) for v in meet({"H1": f(a, b)}, known={"y": yc + dy}, x0=(220, 0, 3))[0]])
# R1: cap silhouettes: master cap top edge v, and left edge
for v in (529.5, 530, 530.5):
    print(
        v,
        [
            round([z for z in np.arange(0, 9, 0.01) if P("R1", [[219.92, yc + dy, z]])[0][1] <= v][0], 2)
            for dy in (-1.76, 0, 1.76, -6.95)
        ],
    )
