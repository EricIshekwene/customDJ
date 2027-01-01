import json, sys

d = json.load(open("/home/user/raw/akai-midimix/work/top.json"))
x0, y0, x1, y1 = map(float, sys.argv[1:5])
mn = float(sys.argv[5]) if len(sys.argv) > 5 else 0
seen = set()
for q in d["features"]:
    if q["x0"] >= x0 and q["x1"] <= x1 and q["y0"] >= y0 and q["y1"] <= y1 and max(q["w"], q["h"]) >= mn:
        k = (round(q["x0"], 1), round(q["y0"], 1), round(q["x1"], 1), round(q["y1"], 1), q["kind"])
        if k in seen:
            continue
        seen.add(k)
        p = q.get("pts") or []
        print(
            q["id"],
            q["kind"],
            "x %.2f..%.2f y %.2f..%.2f  w %.2f h %.2f c %.2f,%.2f"
            % (q["x0"], q["x1"], q["y0"], q["y1"], q["w"], q["h"], q["x"], q["y"]),
            "r",
            q.get("r"),
            q.get("closed"),
            "fill" if q.get("fill") else "",
            " ".join("%.2f,%.2f" % tuple(a) for a in p[: 0 if len(p) > 30 else 12]) if len(sys.argv) > 6 else "",
        )
