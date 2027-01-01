import sys

sys.path.insert(0, "/home/user/raw/akai-midimix/scripts")
from look import *
from scipy.optimize import fsolve


def inv(u, v, back=0):
    f = lambda q: P("R1", [[q[0], back + (0.47 * (q[1] + 13.3) / 11.1 if q[1] > -13.3 else 0), q[1]]])[0] - [u, v]
    x = fsolve(f, [239 - (u - 70) / 4.5, -(v - 578) / 4.5])
    return x


B = dict(
    lock=(901.75, 606.75, 933, 619.9),
    sign=(942.3, 603.8, 954.1, 619.9),
    usb=(1004.1, 596, 1059, 644.75),
    mouth=(1011, 600.6, 1052.4, 637.6),
    cut=(1018.9, 600.6, 1045.4, 609.7),
    tongue=(1018, 611.2, 1043.5, 624.1),
    word=(1067.1, 617.2, 1091, 626.9),
    redcut=(1001.4, 640, 1061.5, 645.4),
    akai=(135.7, 595, 259, 634),
    midimix=(293, 598.2, 490.5, 630),
)
for k, (a, b, c, d) in B.items():
    for back in ((0,) if k not in ("mouth", "tongue") else (0,)):
        p = inv(a, b, back)
        q = inv(c, d, back)
        p2 = inv(a, d, back)
        print(
            "%-8s x %.2f..%.2f  z %.2f..%.2f (%.2f) w %.2f h %.2f  c %.2f %.2f"
            % (k, q[0], p[0], q[1], p[1], p2[1], p[0] - q[0], p[1] - q[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        )
