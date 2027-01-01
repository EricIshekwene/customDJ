from photo import *
import glob

C = dict(
    cross=(176.7, 47.4),
    status=(176.87, 95.66),
    scratch_l=(128.9, 95.5),
    scratch_r=(224.9, 95.5),
    cue_l=(154.9, 95.5),
    play_l=(36.05, 218.2),
    play_r=(262, 218),
    jump_l=(93.65, 218.07),
    jump_r=(319.4, 218),
    set_l=(67.6, 218.1),
    automix=(176.75, 19.4),
    auto_l=(70.17, 42.9),
    auto_r=(283.5, 43),
    fx_r=(283.45, 75.3),
    fx_l=(70.1, 75.3),
    plus_r=(336.6, 76.1),
    minus_l=(17, 75.9),
    sync_l=(31.85, 75.9),
    inout_r=(283.3, 58.8),
    rec=(208.8, 20.3),
)
V = dict(
    total=(
        "bonedo_Vestax_Spin_Totale.jpg",
        2,
        dict(
            cross=(492, 310),
            status=(620, 367),
            auto_l=(265, 510),
            fx_l=(355, 551),
            minus_l=(238, 671),
            play_l=(722, 848),
            play_r=(1100, 354),
            jump_r=(1177, 254),
            plus_r=(822, 89),
            scratch_r=(703, 283),
            rec=(481, 228),
        ),
        4823,
        (1, 0, 1),
    ),
    samy=(
        "*094138samy*",
        1,
        dict(
            cross=(600, 548),
            status=(601, 601),
            scratch_l=(483, 600),
            scratch_r=(718, 599),
            play_l=(160, 785),
            play_r=(869, 779),
            jump_l=(343, 783),
            jump_r=(1049, 777),
            set_l=(259, 784),
            automix=(600, 522),
            auto_l=(360, 546),
        ),
        870,
        (0, 0, 1),
    ),
    brear=(
        "bonedo_Vestax_Spin_Backpanel*",
        2048 / 1200,
        dict(
            status=(601, 252),
            cross=(607, 325),
            scratch_r=(461, 253),
            scratch_l=(740, 253),
            automix=(609, 376),
            auto_r=(264, 335),
            inout_r=(270, 308),
            auto_l=(947, 338),
            plus_r=(118, 282),
            sync_l=(1030, 282),
        ),
        3500,
        (1, 1, 1),
    ),
    lp9=(
        "*12098lp9*",
        1,
        dict(
            cross=(667, 210),
            status=(631, 294),
            scratch_l=(507, 267),
            scratch_r=(760, 319),
            cue_l=(574, 281),
            play_l=(129, 451),
            play_r=(782, 602),
            jump_l=(289, 486),
            jump_r=(961, 644),
            automix=(687, 160),
            auto_l=(404, 147),
            plus_r=(1081, 348),
        ),
        2000,
        (0, 0, 1),
    ),
    owner=(
        "*3834548*",
        1.36,
        dict(
            cross=(589, 194),
            status=(601, 273),
            scratch_l=(470, 280),
            scratch_r=(733, 264),
            play_l=(138, 591),
            play_r=(933, 528),
            jump_l=(350, 574),
            jump_r=(1124, 514),
            automix=(581, 152),
            auto_l=(315, 201),
            fx_r=(870, 220),
            minus_l=(160, 264),
        ),
        1300,
        (0, 0, 1),
    ),
)


def go(n, verbose=False):
    p, s, h, f0, free = V[n]
    pic = glob.glob(RAW + "photo/" + p)[0].split("/")[-1]
    r = run(pic, [(C[k], u) for k, u in h.items()], s, verbose=verbose)
    X = np.c_[r["src"][:, 0], -r["src"][:, 1], 0 * r["src"][:, 0]]
    v = camera(X, r["dst"], r["wh"], r["H"], f0, free)
    e = np.hypot(*(project(v, X, r["wh"], free) - r["dst"]).T)
    r["v"] = v
    r["e"] = e
    r["pic"] = pic
    r["X"] = X
    R = cv2.Rodrigues(v[1:4])[0]
    pos = -R.T @ v[4:7] * 1000
    r["pos"] = pos
    d = np.linalg.norm(pos - [177, -121, 0])
    r["mm"] = d / v[0] / 1000
    print(
        f"{n}: {len(X)} marks f {v[0]*1000:.0f} c {v[7]*100:.0f},{v[8]*100:.0f} k {v[9]:.3f} camera at {pos.round().tolist()} med {np.median(e):.2f} max {e.max():.2f} px = {np.median(e)*r['mm']:.2f} mm"
    )
    return r


if __name__ == "__main__":
    for n in V:
        go(n, True)
