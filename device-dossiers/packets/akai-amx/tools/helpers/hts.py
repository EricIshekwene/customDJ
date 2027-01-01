import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
from cams import *
from scipy.optimize import brentq, least_squares

B = json.load(open(R + "work/bundle.json"))["cams"]


def h_at(n, x, y, v, ax=1):
    return -brentq(lambda z: proj(np.array(B[n]), np.array([[x, y, z]]))[0, ax] - v, -40, 40)


def on(n, u, v, **fix):
    """point of a plane: fix one of x, y, h"""
    k = list(fix)[0]
    c = float(fix[k])
    names = [a for a in ("x", "y", "h") if a != k]

    def X(t):
        q = dict(zip(names, t))
        q[k] = c
        return np.array([[q["x"], q["y"], -q["h"]]])

    s = least_squares(
        lambda t: (proj(np.array(B[n]), X(t)) - [u, v]).ravel(), [66 if a == "x" else 126 if a == "y" else 0 for a in names]
    )
    return {a: round(float(t), 2) for a, t in zip(names, s.x)}


if __name__ == "__main__":
    r = "rear"
    f = "front"
    for nm, a in {
        "gain R shoulder": (r, 110.45, 32.65, 472),
        "gain R ring": (r, 110.45, 31.7, 500),
        "gain R rim front": (r, 110.45, 33.75, 358),
        "browse shoulder": (r, 66.5, 19.35, 500),
        "browse ring": (r, 66.5, 18.0, 522),
        "browse rim": (r, 66.5, 21.1, 368),
        "treble L shoulder": (r, 22.4, 54.95, 421),
        "treble L ring": (r, 22.4, 54.0, 441),
        "treble L rim": (r, 22.4, 56.3, 309),
        "load top": (r, 43, 34.6, 493),
        "load low": (r, 43, 33.9, 519),
        "sync top": (r, 51, 57.7, 433),
        "sync low": (r, 51, 57, 460),
        "touch top": (r, 116.6, 19.65, 546),
        "touch low": (r, 116.6, 19.15, 561),
        "search top": (r, 94.6, 19.65, 547),
        "search low": (r, 94.6, 19.15, 561),
        "pfl? cue top": (f, 43.95, 163.0, 470),
        "pfl top front": (f, 43.95, 163.0, 467),
        "pfl low": (f, 43.95, 163.5, 481),
        "cue shoulder": (f, 51.5, 139.9, 398),
        "cue rim": (f, 51.5, 138.7, 308),
        "master shoulder": (f, 66.5, 164.5, 447),
        "master rim": (f, 66.5, 163.3, 340),
        "filter rim": (f, 22.4, 139.4, 315),
        "chamfer front low": (f, 66, 252, 751),
        "chamfer rear low": (r, 66, 0, 640),
        "rear top edge": (r, 66, 2.05, 617),
        "front seam": (f, 66, 252, 915),
        "front red low": (f, 66, 252, 950),
        "rear seam": (r, 66, 0, 795),
        "rear red low": (r, 66, 0, 827),
        "rear recess top": (r, 66, 0, 652),
    }.items():
        print(nm, round(h_at(*a), 2))
    for nm, a in {
        "rear usb TL": (r, 1592, 661),
        "rear usb BR": (r, 1448, 783),
        "shield TL": (r, 1583, 665),
        "shield BR": (r, 1455, 776),
        "recess L": (r, 383, 700),
        "recess R": (r, 1628, 700),
        "corner L": (r, 322, 700),
        "corner R": (r, 1690, 700),
    }.items():
        print(nm, on(*a, y=0))
    for nm, a in {
        "akai TL": (f, 512, 777),
        "akai BR": (f, 887, 893),
        "serato TL": (f, 1124, 791),
        "serato BR": (f, 1501, 881),
        "jack c": (f, 1595, 825),
        "jack L": (f, 1553, 825),
        "jack R": (f, 1637, 825),
        "jack T": (f, 1595, 785),
        "jack B": (f, 1595, 866),
        "cornerL": (f, 262, 800),
        "cornerR": (f, 1742, 800),
    }.items():
        print(nm, on(*a, y=252))
    print(
        "knob face",
        on(f, 374, 868, y=262.6),
        on(f, 313, 868, y=261.6),
        on(f, 433, 868, y=261.6),
        "top",
        on(f, 374, 808 + 2, y=262.6),
    )
    print("knob shaft at wall", on(f, 402, 820, y=252))
    print("gnd face", {k: on(r, *v, y=-10) for k, v in dict(c=(1078, 765), l=(1034, 765), r=(1123, 765)).items()})
    # underside edge: height from the desk side unknown -> assume 45 degrees and other slopes
    for run in (4, 6, 7, 8, 9, 10):
        print("underside at inset", run, "front", round(h_at(f, 66, 252 - run, 976), 2), "rear", round(h_at(r, 66, run, 852), 2))
