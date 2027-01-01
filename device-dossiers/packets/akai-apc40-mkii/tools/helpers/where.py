"""where.py <camera.json> x,y,h ...: pixel of a point h above the top face"""

import json, sys, numpy as np

c = json.load(open(sys.argv[1]))
R = np.array(c["rotation"])
C = np.array(c["camera_position_mm"])
k1 = c.get("lens_bend_k1", 0)
w = c["frame"][0]
for a in sys.argv[2:]:
    x, y, z = map(float, a.split(","))
    v = R @ (np.array([x - 212, 126.5 - y, 29.7 + z]) - C)
    u = v[:2] / v[2]
    f = c["focal_px"]
    print(a, (np.array(c["centre_px"]) + f * u * (1 + k1 * (u @ u) * (f / w) ** 2 * 4)).round(1))
