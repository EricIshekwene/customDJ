import json, math

d = json.load(open("/home/user/raw/akai-amx/work/top.json"))
for nm, cx, cy, r0, r1 in (
    ("browse", 66.5, 27.67, 6.4, 7.5),
    ("gain", 22.41, 37.69, 3.9, 4.75),
    ("eq", 22.41, 60.74, 4.4, 5.3),
    ("cue", 51.47, 134.89, 3.9, 4.75),
    ("filter", 22.41, 131.88, 7.5, 8.85),
    ("curve", 14.4, 252, 99, 100),
):
    A = {}
    for q in d["features"]:
        if int(q["id"][1:]) >= 8600:
            continue
        dx, dy = q["x"] - cx, q["y"] - cy
        r = math.hypot(dx, dy)
        if r0 <= r <= r1 and max(q["w"], q["h"]) < 3.2 and max(q["w"], q["h"]) > 0.2:
            A.setdefault(round(math.degrees(math.atan2(dx, -dy)) % 360), []).append(
                (q["id"], round(r, 2), round(max(q["w"], q["h"]), 2))
            )
    print(nm, len(A))
    print("  ", [(a, len(v), v[0][1], v[0][2]) for a, v in sorted(A.items())])
