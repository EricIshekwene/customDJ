"""ls.py <read.json> x0,y0,x1,y1 [min size] [kinds]    list the shapes of a read drawing that lie inside a box (mm), biggest first"""

import sys, json

J = json.load(open(sys.argv[1]))
b = [float(v) for v in sys.argv[2].split(",")]
mn = float(sys.argv[3]) if len(sys.argv) > 3 else 0
kinds = sys.argv[4].split(",") if len(sys.argv) > 4 else None
F = J["features"]
it = F.items() if isinstance(F, dict) else ((f.get("id"), f) for f in F)
R = []
for i, f in it:
    x0, y0, x1, y1 = (
        f.get("box") or f.get("rect") or [f["x"] - f["w"] / 2, f["y"] - f["h"] / 2, f["x"] + f["w"] / 2, f["y"] + f["h"] / 2]
    )
    if (
        x0 >= b[0] - 0.01
        and y0 >= b[1] - 0.01
        and x1 <= b[2] + 0.01
        and y1 <= b[3] + 0.01
        and max(x1 - x0, y1 - y0) >= mn
        and (not kinds or f.get("kind") in kinds)
    ):
        R.append((-(x1 - x0) * (y1 - y0), i, f, x0, y0, x1, y1))
R.sort(key=lambda r: (r[0], r[1]))
for a, i, f, x0, y0, x1, y1 in R:
    print(
        f"{i:7s} {f.get('kind', ''):8s} x {x0:8.2f} {x1:8.2f}  y {y0:7.2f} {y1:7.2f}  w {x1 - x0:7.2f} h {y1 - y0:7.2f}  c {(x0 + x1) / 2:8.2f} {(y0 + y1) / 2:7.2f}",
        {k: v for k, v in f.items() if k not in ("kind", "box", "rect", "pts", "x", "y", "w", "h", "x0", "x1", "y0", "y1", "id")},
    )
print(len(R))
