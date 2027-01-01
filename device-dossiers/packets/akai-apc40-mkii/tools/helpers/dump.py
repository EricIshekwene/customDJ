import json, sys

F = json.load(open("/home/user/raw/akai-apc40-mkii/work/top.json"))["features"]
x0, y0, x1, y1 = map(float, sys.argv[1].split(","))
mn = float(sys.argv[2]) if len(sys.argv) > 2 else 1
seen = set()
for f in F:
    if f["x0"] >= x0 and f["x1"] <= x1 and f["y0"] >= y0 and f["y1"] <= y1 and max(f["w"], f["h"]) >= mn:
        k = (f["kind"],) + tuple(round(f[a], 1) for a in ("x0", "x1", "y0", "y1"))
        if k in seen:
            continue
        seen.add(k)
        print(
            f["id"],
            f["kind"],
            " ".join(f"{a}={f[a]:.2f}" for a in ("x0", "x1", "y0", "y1", "w", "h")),
            "c=%.2f,%.2f" % (f["x"], f["y"]),
            "r=",
            f.get("corner_r"),
            "fill",
            f["fill"],
        )
