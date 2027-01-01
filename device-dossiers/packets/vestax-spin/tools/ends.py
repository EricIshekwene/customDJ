"""camera of the two photos of the ends; outline of the front and of the rear wall seen at the ends"""

from hv import *
import views

C.update(
    inout_l=(70.05, 58.8),
    plus_l=(46.55, 76.1),
    minus_r=(307.1, 76.1),
    sync_r=(321.9, 76.2),
    set_r=(293.4, 218),
    cue_r=(198.8, 95.5),
)
E = {
    "endl": (
        "*8353842*",
        1,
        dict(
            minus_l=(418.7, 594),
            sync_l=(430.7, 568.7),
            plus_l=(441.3, 548),
            auto_l=(344, 518.7),
            inout_l=(398, 519.3),
            fx_l=(454, 519.3),
            play_l=(1011, 568.7),
            set_l=(960, 526.7),
            jump_l=(928.7, 498),
            cross=(443, 434),
            cue_l=(550, 447.3),
            cue_r=(557, 422.7),
        ),
        1000,
        (0, 0, 1),
    ),
    "endr": (
        "*8177435*",
        1,
        dict(
            plus_r=(812, 560),
            sync_r=(792, 537.3),
            minus_r=(782, 516.7),
            fx_r=(768, 489.3),
            inout_r=(826.7, 489.3),
            auto_r=(885.3, 489.3),
            jump_r=(184.7, 534.7),
            set_r=(232, 499.3),
            play_r=(272, 467.3),
            cue_r=(665.3, 422),
            cross=(786.7, 406.7),
        ),
        1000,
        (0, 0, 1),
    ),
}
V.update(E)
if __name__ == "__main__":
    out = {}
    for n in E:
        r = go(n, True)
        r["sm"] = r["g"]
        R[n] = r
        out[n] = r
        # sharp check: corners of the frame
        for p in ((0, 120, 37.7), (354, 120, 37.7), (177, 0, 37.7), (177, 241.5, 37.7)):
            pass
    pickle.dump(out, open(RAW + "work/ends.pkl", "wb"))
