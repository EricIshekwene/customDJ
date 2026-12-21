"""PRIME 4 original controls with separate OLED recesses and stepped jog."""

import idle_screen
import sc5

import __main__ as S


def oled(p, c):
    g = S.M._Part()
    mat = S.mat(
        "Display • " + c["id"],
        r=0.21,
        glow=0.44,
        image=lambda: idle_screen.draw(S.dev.id, c, 171, 6.8),
    )
    for q in c["oleds"]:
        x = q["x"] - c["x"]
        S.box(p, x, 0, 0.01, 24.2, 7.51, 0.29, S.recess, 0.5, 0.09, "OLED seat")
        g.face(
            g.loop(
                [
                    (x - 11.75, -3.4, 0.31),
                    (x + 11.75, -3.4, 0.31),
                    (x + 11.75, 3.4, 0.31),
                    (x - 11.75, 3.4, 0.31),
                ]
            ),
            mat,
        )
    name = "Pixels:" + c["id"]
    ob = S.holder(name, p, mesh=g.mesh(name, (171, 6.8)))
    ob["screen"] = True
    ob["modules"] = 4


def component(p, c, w, d, h):
    if c.get("surface") != "top":
        return False
    k = c["id"]
    tail = k.split(".")[-1]
    if tail == "jog":
        sc5.jog(p, dict(c, dia=c["dia"] - 3.84))
    elif "oleds" in c:
        oled(p, c)
    elif k == "screen.touchscreen":
        S.box(p, 0, 0, 0.01, 238.8, 157.5, 0.48, S.poly, 2, 0.17, "Touch bezel")
        S.glass(p, c, 216, 139, 0.5)
    elif k.startswith("deck_") and tail in ("auto_loop",):
        sc5.dial(p, dict(c, ring_dia=16.31, style="silver"), w, h)
    elif c.get("style", "").startswith("dark knob"):
        S.cyl(p, 0, 0, 0.01, c["skirt_dia"] / 2, 0.9, S.recess, 0.2, 56, "Rotary seat")
        S.cyl(p, 0, 0, 0.5, w / 2, h - 0.85, S.black, 0.6, 64, "Rotary grip")
        S.cyl(
            p, 0, 0, h - 0.58, w / 2 - 0.45, 0.58, S.nickel, 0.21, 64, "Silver insert"
        )
    elif (
        k.startswith("deck_")
        and (
            c["type"] == "performance_pad"
            or tail
            in (
                "cue",
                "play_pause",
                "track_skip_back",
                "track_skip_fwd",
                "beat_jump_back",
                "beat_jump_fwd",
                "key_lock",
                "param_left",
                "param_right",
                "pitch_bend_down",
                "pitch_bend_up",
            )
        )
        or (
            c["type"] == "button"
            and c.get("cap_text")
            and c.get("light")
            and tail
            not in (
                "back",
                "fwd",
                "load_left",
                "load_right",
                "deck_upper",
                "deck_lower",
                "eject",
            )
        )
    ):
        sc5.key(p, dict(c, style="round_sc" if c.get("dia") else "framed"), w, d, h)
    elif k in ("media_fx2.usb1", "media_fx2.usb2", "media_fx2.sd_slot"):
        sd = tail == "sd_slot"
        width = 15.2 if sd else w
        S.box(p, 0, 0, 0.01, width, d, 0.22, S.recess, 0.8, 0.06, "Media recess")
        S.box(
            p,
            0,
            0,
            0.19,
            width - 1.8,
            d - 1.7,
            0.65,
            S.rubber,
            0.6,
            0.16,
            "Rubber dust cover",
        )
        S.box(
            p, 0, -d * 0.33, 0.82, width - 4, 0.62, 0.14, S.poly, 0.1, 0.05, "Pull grip"
        )
    else:
        return False
    return True
