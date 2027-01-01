"""front sockets and knobs of the units that were sold: pixel marks in solved photos, laid on the planes of the front panel (y 232.9) and of the knob tips (y 241.2)"""

import json, numpy as np

R = "/home/user/raw/vestax-spin/work/cam-%s.json"
W, D = 354, 241.55


def ray(n, u, y):
    c = json.load(open(R % n))
    K = np.array(c["rotation"])
    d = K.T @ np.array([(u[0] - c["centre_px"][0]) / c["focal_px"], (u[1] - c["centre_px"][1]) / c["focal_px"], 1])
    p = np.array(c["camera_position_mm"])
    t = (D / 2 - y - p[1]) / d[1]
    q = p + t * d
    return (q[0] + W / 2).round(1), q[2].round(1)


for n, m in dict(
    SAMY=dict(jack_l=(171.7, 870), jack_r=(1036.7, 862), knob_l=(246, 878), knob_r=(962.7, 873)),
    LP9=dict(knob_l=(195, 556), knob_r=(842.7, 715)),
    TOTAL=dict(knob_l=(1701.7, 1701.7), knob_r=(2380.7, 754)),
).items():
    print(n, {k: tuple(map(float, ray(n, u, 232.9 if "jack" in k else 241.2))) for k, u in m.items()})
