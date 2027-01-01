"""depth of the rear panel and of the tips of the sockets: marks of the solved rear photo (camera with lens bend), laid at the heights read on the straight rear picture"""

from hv import *
from scipy.optimize import fsolve


def at(u, z, n="brear"):
    f = lambda q: project(R[n]["v"], np.array([[q[0], -q[1], z - 37.4]]), R[n]["wh"], V[n][4])[0] - np.array(u)
    q = fsolve(f, [177, 5])
    return q.round(1).tolist()


if __name__ == "__main__":
    for n, u, z in (
        ("ADAPTOR", (1340, 766.7), 21.1),
        ("dot", (1363.3, 775.7), 19.15),
        ("plate top", (343.3, 766), 22.3),
        ("plate low", (355.7, 835.3), 6.75),
        ("plate top r", (556, 766), 22.3),
        ("plate low r", (563.5, 835), 6.75),
        ("MASTER", (780, 824), 9.6),
        ("DC5V", (1492, 824), 7.75),
        ("slot top", (630, 767), 21.9),
        ("trim tick", (1045, 766.5), 21.7),
        ("RCA red tip", (734, 814), 16),
        ("RCA white tip", (815.5, 813.7), 16),
        ("trim tip", (1047, 811.7), 16.2),
        ("frame low edge", (1000, 741), 31.0),
        ("frame low edge l", (300, 741.5), 31.0),
        ("frame low edge r", (1600, 737), 31.0),
        ("usb upper edge", (1480, 767), 20.45),
        ("case bottom line", (1000, 846.5), 4.5),
    ):
        print(n, at(u, z))
