import json, random
import numpy as np
from PIL import Image, ImageDraw

A = json.load(open("/home/user/packets/akai-lpd8-mk2/assembly.json"))
P = {p["id"]: p for p in json.load(open("/home/user/packets/akai-lpd8-mk2/parts.json"))["parts"]}
I = A["instances"]
print(json.dumps(I[5])[:500])
print(json.dumps(P["pad"])[:300])
val = lambda v: v.get("v", v.get("value")) if isinstance(v, dict) else v
random.seed(8)
pick = random.sample([p for p in I if p["part"] not in ("lower_case", "cover_walls", "top_cover")], 5)
top = Image.open("work/../photo/" + json.load(open("work/flat.json"))["picture"]).convert("RGB")
b = json.load(open("work/flat.json"))["body_px"]
u = Image.open("work/under.png").convert("RGB")
W, D = 306.05, 79.8
# underside corners: unit x runs right to left; rear edge on top
src = [(306.05, 0), (0, 0), (0, D), (306.05, D)]
dst = [(87, 318), (1213, 333), (1217, 626), (77, 616)]
M = []
r = []
for (x, y), (X, Y) in zip(src, dst):
    M += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]
    r += [X, Y]
h = np.append(np.linalg.solve(np.array(M, float), np.array(r, float)), 1).reshape(3, 3)


def under(x, y):
    q = h @ [x, y, 1]
    return q[0] / q[2], q[1] / q[2]


def ontop(x, y):
    return b[0] + (b[2] - b[0]) * x / W, b[1] + (b[3] - b[1]) * y / D


sheet = Image.new("RGB", (2000, 420))
for k, p in enumerate(pick):
    s = json.dumps(p)
    print(s[:260])
    q = P[p["part"]]
    at = [val(p["x"]), val(p["y"])]
    sz = q.get("size") or q.get("size_mm")
    g = lambda n: val(sz[n]) if n in sz else None
    w = g("w") or g("dia")
    d = g("d") or g("dia")
    rd = g("dia") is not None
    bot = p["part"] in ("foot", "case_screw") or "label" in p["part"]
    f, im = (under, u) if bot else (ontop, top)
    x, y = at[:2]
    c = f(x, y)
    m = 20
    scale = 400 / (abs(f(x + m, y)[0] - f(x - m, y)[0]))
    half = 200 / scale
    cr = im.crop((int(c[0] - half), int(c[1] - half), int(c[0] + half), int(c[1] + half))).resize((400, 400))
    dr = ImageDraw.Draw(cr)
    ox, oy = int(c[0] - half), int(c[1] - half)
    pts = (
        [(x + w / 2 * np.cos(t), y + d / 2 * np.sin(t)) for t in np.linspace(0, 6.29, 60)]
        if rd
        else [
            (x - w / 2, y - d / 2),
            (x + w / 2, y - d / 2),
            (x + w / 2, y + d / 2),
            (x - w / 2, y + d / 2),
            (x - w / 2, y - d / 2),
        ]
    )
    dr.line([((X - ox) * scale, (Y - oy) * scale) for X, Y in (f(*t) for t in pts)], fill=(0, 255, 255), width=2)
    dr.text((5, 5), str(p.get("id")) + f" {w}x{d}", fill="yellow")
    sheet.paste(cr, (k * 400, 0))
sheet.save("work/five.png")
