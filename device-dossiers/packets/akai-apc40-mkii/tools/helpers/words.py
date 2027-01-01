import json

F = json.load(open("work/top.json"))["features"]
S = [f for f in F if f["fill"] and 0 < f["x"] < 424 and 0 < f["y"] < 253 and 0.3 < f["h"] < 4 and f["w"] < 5.5]
S.sort(key=lambda f: f["x0"])
G = []
for f in S:
    for g in G:
        if f["x0"] - g[1] < 1.0 and min(g[3], f["y1"]) - max(g[2], f["y0"]) > 0.4 * min(f["h"], g[3] - g[2]):
            g[1] = max(g[1], f["x1"])
            g[2] = min(g[2], f["y0"])
            g[3] = max(g[3], f["y1"])
            g[4] += 1
            g[5].append(f["id"])
            break
    else:
        G.append([f["x0"], f["x1"], f["y0"], f["y1"], 1, [f["id"]]])
for g in sorted(G, key=lambda g: (round(g[2]), g[0])):
    print(" ".join("%.2f" % v for v in g[:4]), g[4], g[5][0], F[int(g[5][0][1:])]["fill"])
