"""Side-wall apertures and measured mounting hardware.

Openings use the same local coordinate frame as their component. Don't copy
device XY offsets into the cutter definitions. They include the pitch of the
splayed nose as well as the side wall rotations in forge.component().
"""

from math import cos, sin, pi, tau
import __main__ as S
import bpy
from mathutils import Vector
import mechanics as M
import flx_housing as F
import ports


def open_well(parent, w, d=None, r=0.65, depth=8):
    if not hasattr(S.dev, "openings"):
        S.dev.openings = []
    S.dev.openings.append((parent, w, d, r, depth))


def mill(dev, chassis):
    import turntable_io

    turntable_io.trim(dev, chassis)
    if dev.id == "ddj-flx4":
        mount = S.holder(
            "Master output clamp", chassis, (173.68 - dev.W / 2, dev.D / 2, 23.05 - dev.H)
        )
        mount.rotation_euler = (pi / 2, 0, pi)
        F.phillips(mount, 0, 0, 0.09, 2.54)

    if dev.id == "rane-twelve-mkii":
        import service_bays

        service_bays.twelve(dev, chassis)
    cutters = getattr(dev, "openings", None)
    if not cutters:
        return
    bpy.context.view_layer.update()
    inverse = chassis.matrix_world.inverted()
    negatives = M._Part()
    for p, w, d, r, depth in cutters:
        mark = len(negatives.v)
        if d is None:
            negatives.turn([(w / 2, -depth), (w / 2, 3)], S.recess, n=48, seal=True)
        else:
            negatives.mould([(w, d, -depth), (w, d, 3)], S.recess, r, 5)
        transform = inverse @ p.matrix_world
        for k in range(mark, len(negatives.v)):
            negatives.v[k] = tuple(transform @ Vector(negatives.v[k]))
    for target in tuple(chassis.children):
        if target.name in {
            "Unibody",
            "Chamfered pan",
            "Splayed shell",
            "Front",
            "Rear",
            "Rear apron",
            "Phono bracket",
            "Rear block",
            "Raised rear shoulder",
            "Lower tray",
            "Left",
            "Right",
            "Front wing",
        }:
            tool = S.holder("Port negatives", chassis, mesh=negatives.mesh("Aperture set"))
            F.subtract(target, tool)


def chisel(p, name, w, d, a, b, r, lip, floor, finish):
    F.frame(
        p,
        name,
        [
            (w, d, r, floor),
            (w, d, r, lip - 0.15),
            (w - 0.18, d - 0.18, r - 0.05, lip),
            (a + 0.19, b + 0.19, min(a, b, r * 2) / 2 - 0.08, lip),
            (a, b, min(a, b, r * 2) / 2 - 0.08, lip - 0.16),
            (a, b, min(a, b, r * 2) / 2 - 0.08, floor),
        ],
        finish,
    )
    S.box(p, 0, 0, floor - 0.27, w, d, 0.3, S.recess, r, 0.08, "Socket floor")


def iec(p, q):
    k = q["style"].lower()
    if k == "iec c8":
        # Twin-lobed C8 insert. Reloop records a 17 × 8.5 mm mouth.
        points = []
        for i in range(64):
            t = tau * i / 64
            x = 8.5 * cos(t)
            y = (1 if i < 32 else -1) * (max(0, 4.25**2 - (abs(x) - 4.25) ** 2)) ** 0.5
            if abs(x) < 0.2:
                y = 2.09 * (1 if i < 32 else -1)
            points.append((x, y))
        outer = [(10.4 * cos(tau * i / 64), 6.6 * sin(tau * i / 64)) for i in range(64)]
        ports._mouth(p, "Two-pole figure eight", outer, points, -0.2, 1.2, -8, S.poly, S.black)
        for x in (-4.25, 4.25):
            S.cyl(p, x, 0, -8, 1.2, 7.9, S.nickel, 0.35, 32, "AC contact")
        open_well(p, 17.46, 8.86, 3.5, 8.5)
        return
    plate = S.holder("Power inlet", p)
    vertical = q["w"] < q["hgt"]
    if S.dev.id == "xone-96":
        # 96-Rear-2800.jpg shows a horizontal inlet with earth above L and N.
        # The registered cutter follows the same rotated socket transform.
        plate.rotation_euler.z = pi
    elif vertical:
        plate.rotation_euler.z = pi / 2
    flange = q.get("flange_w", 31)
    module = S.mat("Keyed blue AC", "204ba8", 0.51) if "blue" in k else S.poly
    # For flanges with mounting tabs, preserve the measured screw spacing.
    if flange >= 40:
        ports._mouth(
            plate,
            "Mounting ears",
            ports._octagon(flange, 21.2, 8.7, 8.7),
            ports._octagon(24.2, 16.2, 1.8, 4.1),
            -0.18,
            0.91,
            -0.18,
            module if "blue" in k else S.black,
            module,
            True,
        )
        for sign in (-1, 1):
            F.phillips(plate, sign * q.get("screw_pitch", flange - 8) / 2, 0, 0.82, 2.51)
    w = max(27, min(flange, 31.4))
    ports._mouth(
        plate,
        "Moulded inlet",
        ports._octagon(w, 21.3, 2.1, 2.1),
        ports._octagon(23.4, 15.6, 1.4, 4.1),
        -0.18,
        1.85,
        -10,
        module,
        module,
    )
    for x, y, z in ((-7, 2.5, -0.9), (7, 2.5, -0.9), (0, -3.1, 0.35)):
        S.box(plate, x, y, -9.98, 1.9, 3.95, 9.98 + z, S.nickel, 0.26, 0.18, "Blade contact")
    open_well(plate, 24.1, 16.12, 1.58, 10.55)


def microphone(p, q, w):
    k = q["style"]
    nest = S.holder("Panel receptacle", p)
    if k == "xlr_female":
        F.dmx(nest)
        open_well(nest, 19.03)
    else:
        male = k.startswith("xlr_male")
        ports._xlr(nest, male)
        ratio = w / (22.5 if male else 24.56)
        nest.scale.x = nest.scale.y = max(0.86, min(1.08, ratio))
        if male and S.dev.id == "djm-s11":
            # DRI1653B rear elevation and straight-on rear render. The ears
            # flanking the shell sit under the title strip, on 5 mm screws.
            for part in nest.children:
                if part.name.startswith(("Flange ear", "Cross recess screw")):
                    part.location.x = (9.96 if part.location.x > 0 else -9.96) / nest.scale.x
                    part.location.y = (1 if part.location.y > 0 else -1) * q["flange"]["hgt"] / (2 * nest.scale.y)
                    part.scale.x = part.scale.y = 0.798 if part.name.startswith("Flange") else 0.92
        if "nickel" in k:
            for ch in nest.children:
                if ch.name.startswith(("XLR outlet", "Gold pin")):
                    for slot in ch.material_slots:
                        slot.link = "OBJECT"
                        slot.material = S.nickel
        open_well(nest, 19.28)


def phone(p, q, w, h):
    k = q["style"]
    r = w / 2
    bore = min(r * 0.81, 1.755 if "3_5" in k else 3.175)
    insert = (
        F.socket_gold()
        if "gold" in k or S.dev.id == "opus-quad" and "booth" in q["id"]
        else S.black if "black" in k else S.nickel
    )
    flx4 = S.dev.id == "ddj-flx4" and q["id"] == "rear.mic_in"
    if flx4:
        # Gold ring on a turned black shroud, 6.49 mm clear bore (p34).
        bore = q["hole_dia"] / 2
        insert = F.socket_gold()
        h = 0.94
        S.tube(p, 0, 0, 0.31, 4.31, r - 0.32, 0.55, S.poly, 64, "Insulating boss")
    # The sleeve returns into the well, behind the retaining nut.
    S.cyl(p, 0, 0, -6.65, bore + 0.44, 0.36, S.recess, n="Jack floor")
    S.tube(p, 0, 0, -6.38, bore, bore + 0.36, 6.55, S.poly, 48, "Jack body")
    S.tube(p, 0, 0, -0.16, bore + 0.05, r, 0.57, S.black, 52, "Jack bushing")
    nut = "hex" in k or "nut" in k
    if nut:
        S.tube(
            p,
            0,
            0,
            0.22,
            bore + 0.13,
            r - 0.08,
            max(0.45, h - 0.49),
            insert,
            6 if "hex" in k else 44,
            "Socket nut",
        )
    S.tube(
        p,
        0,
        0,
        0.08,
        bore,
        4.05 if flx4 else max(bore + 0.32, min(0.91 * r, 4.42)),
        max(0.42, h - 0.07),
        insert,
        56,
        "Jack lip",
    )
    S.tube(p, 0, 0, -3.8, bore - 0.075, bore + 0.11, 0.71, S.brass, 44, "Sleeve contact")
    open_well(p, (bore + 0.39) * 2)


def phono(p, q, w):
    k = q["style"]
    depth = max(1.55, S.v(q.get("protrude"), 7.8))
    metal = F.socket_gold() if "gold" in k or S.dev.id.startswith(("rane", "djm")) else S.nickel
    if S.dev.id in ("cdj-3000", "plx-1000", "plx-crss12", "opus-quad"):
        metal = F.socket_gold()
    if S.dev.id == "rane-twelve-mkii":
        metal = S.nickel
    insulator = next(
        (
            S.mat("RCA " + c, rgb, 0.52)
            for c, rgb in (
                ("red", "b92621"),
                ("orange", "ed7b18"),
                ("white", "eeeeeb"),
                ("yellow", "eed434"),
            )
            if c in k
        ),
        S.poly,
    )
    if S.dev.id == "rane-four":
        # In the rear socket macro the RCA sleeves have a distinct
        # gold shoulder and share a black bridge with a screw at +6.5.
        depth = 6.5
        S.tube(p, 0, 0, -0.11, 4.13, 5.6, 1.17, S.poly, 64, "Pair support")
        S.tube(p, 0, 0, 0.9, 3.97, 4.71, 1.04, metal, 64, "Plated collar")
        if q["id"].endswith("_l"):
            S.box(p, 0, -7, -0.11, 10.82, 2.62, 0.97, S.poly, 1.12, 0.22, "Moulded bridge")
            S.cyl(p, 6.38, -7, -0.12, 3.56, 1.06, S.poly, 0.3, 52, "Screw tab")
            F.phillips(p, 6.38, -7, 0.78, 2.56)
    r = max(4.12, w / 2)
    ro = q["sleeve_dia"] / 2 if S.dev.id == "ddj-flx4" else min(4.13, r - 0.07)
    S.cyl(p, 0, 0, -5.69, 2.74, 0.4, S.recess, n="Signal well")
    S.tube(p, 0, 0, -0.16, ro - 0.45, r, min(0.91, depth * 0.43), S.poly, 44, "RCA mounting shoulder")
    S.tube(p, 0, 0, -1.6, ro - 0.54, ro, depth + 1.6, metal, 52, "RCA barrel")
    S.tube(p, 0, 0, -4.31, 1.89, ro - 0.49, depth + 4.16, insulator, 48, "Dielectric")
    S.tube(p, 0, 0, -5.4, 1.63, 1.94, depth + 4.93, S.brass, 44, "Signal contact")
    open_well(p, ro * 2 + 0.06, depth=6.3)


def data(p, q, w, d):
    k = q.get("style", "")
    gap = q.get("opening") or {}
    w = q.get("w", gap.get("w", w))
    d = q.get("hgt", gap.get("hgt", d))
    if k.startswith("usb_b"):
        if S.dev.id == "cdj-3000":
            import service_bays

            service_bays.usb3(p)
            return True
        shell = S.holder("Shield", p)
        if S.dev.id == "ddj-rev1":
            shell.scale.x, shell.scale.y = 0.90, 0.86
        elif S.dev.id == "xdj-700":
            shell.rotation_euler.z = pi
        elif d > w and S.dev.id not in ("sc6000-prime", "sc6000m-prime", "sc5000-prime"):
            shell.rotation_euler.z = pi / 2
        color = (
            S.mat("USB blue", "185a94", 0.46)
            if "blue" in k
            else S.mat("USB amber", "ef661d", 0.46) if "orange" in k else S.poly
        )
        ports._mouth(
            shell,
            "USB B",
            ports._octagon(12.04, 11.1, 0.42, 0.42),
            ports._octagon(9.9, 8.8, 2.25, 0.5),
            -0.2,
            0.64,
            -8.2,
            S.steel,
            color,
        )
        S.box(shell, 0, 0, -8.18, 5.62, 3.09, 8.22, color, 0.24, 0.14, "Cable insert")
        for x in (-1.2, 1.2):
            for y in (-1.55, 1.55):
                S.box(shell, x, y, -6.7, 0.73, 0.15, 6.1, S.nickel, 0.05, 0.035, "USB signal leaf")
        for s in (-1, 1):
            S.box(
                shell, 4.6 * s, -0.18, -4.6, 0.35, 2.6, 4.6, S.steel, 0.08, 0.05, "Shield retention"
            )
        open_well(shell, 10.23, 9.11, 0.66, 8.71)
    elif k.startswith("usb_a"):
        shell = S.holder("Host", p)
        if "vertical" in k or d > w:
            shell.rotation_euler.z = pi / 2
            w, d = d, w
        w = max(w, 13.52)
        d = max(d, 5.94)
        chisel(shell, "USB-A shield", w, d, 12.28, 4.62, 0.49, 0.54, -8.92, S.steel)
        blue = "blue" in k
        core = S.mat("Host blue", "29619c", 0.5) if blue else S.poly
        S.box(shell, 0, 1, -8.9, 11.75, 1.55, 8.12, core, 0.16, 0.08, "Host tongue")
        for x in (-3.5, -1, 1, 3.5):
            S.box(shell, x, 0.18, -7.92, 0.93, 0.23, 6.05, S.brass, 0.11, 0.063, "Host leaf")
        if blue:
            for x in (-4, -2, 0, 2, 4):
                S.box(shell, x, 1.79, -7.6, 0.54, 0.14, 3.58, S.brass, 0.05, 0.03, "Superspeed leaf")
        open_well(shell, 12.67, 5, 0.5, 9.48)
    elif k.startswith("usb_c"):
        w = max(8.86, w)
        d = max(2.83, d)
        if S.dev.id == "ddj-flx4":
            chisel(
                p,
                "Reversible shield",
                w,
                d,
                q["opening"]["w"],
                q["opening"]["hgt"],
                1.57,
                0.13,
                -6.39,
                S.black,
            )
        else:
            chisel(p, "Reversible shield", w, d, 8.31, 2.35, 1.31, 0.46, -6.39, S.steel)
        S.box(p, 0, 0, -6.38, 6.52, 0.95, 5.82, S.poly, 0.32, 0.12, "Reversible tongue")
        for j in range(12):
            for sign in (-1, 1):
                S.box(
                    p,
                    (j - 5.5) * 0.5,
                    sign * 0.477,
                    -3.68,
                    0.18,
                    0.063,
                    2.79,
                    S.brass,
                    0.03,
                    0.02,
                    "Reversible contact",
                )
        open_well(p, 8.59, 2.62, 1.25, 7.1)
    elif k.startswith("rj45"):
        if S.dev.id in ("cdj-3000", "cdj-3000x", "xdj-700", "sc6000-prime", "sc6000m-prime", "sc5000-prime", "opus-quad"):
            p = S.holder("Link", p)
            p.rotation_euler.z = pi
        w = max(w, 14.25)
        d = max(d, 12.13)
        chisel(p, "Ethernet shield", w, d, 12.47, 10.87, 0.5, 0.54, -11.65, S.steel)
        for j in range(8):
            spring = S.box(
                p, (j - 3.5) * 1.019, 3, -11.5, 0.39, 0.37, 8, S.brass, 0.09, 0.08, "8P8C spring"
            )
            spring.rotation_euler.x = -0.265
        for side in (-1, 1):
            S.box(p, side * 4.34, -4.06, -11.57, 3.86, 2.92, 12, S.poly, 0.17, 0.07, "Latch shoulder")
        open_well(p, 12.98, 11.47, 0.6, 12.4)
    elif k in ("kensington", "sd"):
        border = min(w, d) * 0.074
        chisel(
            p,
            "Lock slot" if k == "kensington" else "Card slot",
            w,
            d,
            w - 2 * border,
            d - 2 * border,
            0.45,
            0.25,
            -7.18,
            S.black,
        )
        if k == "sd":
            for i in range(9):
                S.box(
                    p,
                    (i - 4) * 2.23,
                    -d * 0.36,
                    -7.16,
                    0.82,
                    0.18,
                    3.9,
                    S.brass,
                    0.07,
                    0.04,
                    "Card contact",
                )
        open_well(p, w - border, d - border, 0.38)
    else:
        return False
    return True


def control(dev, p, q, w, d, h):
    if dev.id in (
        "technics-sl-1200gr2",
        "plx-1000",
        "plx-crss12",
        "audio-technica-at-lp140xp",
        "sl-1200mk7",
    ):
        import turntable_io

        if turntable_io.part(dev, p, q, w, h):
            return True
    k = q.get("style", "").lower()
    if p["surface"] == "top":
        if dev.id == "plx-crss12" and q["id"] in ("pitch.reset_led", "deck.motor_off_led"):
            S.cyl(
                p, 0, 0, h - 0.29, w / 2, 0.29, S.gel(q["light"]), 0.081, 48, "Flush indicator lens"
            )
            return True
        return False
    if dev.id == "cdj-2000nxs2" and p["surface"]=="front":
        import nxs
        return nxs.front(p,q,w,d)
    if dev.id == "ddj-flx10":
        return False
    if dev.id == "ddj-flx4" and q["id"] == "rear.android_switch":
        S.box(p, 0, 0, -0.13, w, d, 0.29, S.recess, 0.49, 0.12, "Pivot")
        S.box(p, 0, 0, 0.14, 2.31, 3.12, h - 0.19, S.black, 0.19, 0.11, "Slide")
        for j in range(4):
            S.box(p, (j - 1.5) * 0.45, 0, h - 0.09, 0.19, 2.89, 0.09, S.poly, 0.063, 0.038, "Rib")
        return True
    if (
        dev.id in ("prime-4-plus", "denon-dj-prime-4", "sc-live-2", "sc-live-4", "sc6000-prime", "sc6000m-prime", "sc5000-prime")
        and q["id"] == "rear.power"
    ):
        import service_bays

        service_bays.power_button(p, q, w, h)
        return True
    if dev.id in ("cdj-3000","cdj-3000x","cdj-2000nxs2","djs-1000","xdj-1000mk2","xdj-700") and q["id"] == "rear.power":
        S.box(p, 0, 0, -3.21, 19.6, 15.3, 3.81, S.poly, 1.06, 0.3, "Key housing")
        S.box(p, 0, 0, 0.34, 15.9, 11.3, h - 0.3, S.black, 0.89, 0.36, "Power key")
        return True
    if dev.id == "rane-four" and k.startswith("slide"):
        S.box(p, 0, 0, -0.11, w + 0.16, d + 0.14, 0.36, S.recess, 0.58, 0.08, "Pivot")
        if p["surface"] == "front":
            # The runtime selects direct children named Slide or Rib.
            S.box(p, 0, 0, 0.16, 3.92, 5.87, h - 0.27, S.poly, 0.44, 0.18, "Slide")
            S.box(p, 0, 0, h - 0.12, 1.06, 4.46, 0.16, S.ice, 0.31, 0.06, "Rib")
        else:
            S.box(p, 0, 0.94, 0.13, 4.3, 4.19, h - 0.38, S.poly, 0.34, 0.14, "Slide")
            for i in range(7):
                S.box(
                    p,
                    0,
                    0.94 + (i - 3) * 0.54,
                    h - 0.33,
                    3.87,
                    0.26,
                    0.34,
                    S.black,
                    0.09,
                    0.05,
                    "Rib",
                )
        return True
    if k.startswith(("xlr", "combo")):
        microphone(p, q, w)
    elif k.startswith("iec"):
        iec(p, q)
    elif k.startswith(("jack", "trs", "mini_3_5")):
        phone(p, q, w, h)
    elif k.startswith("rca"):
        phono(p, q, w)
    elif k.startswith("dc"):
        bore = min(2.88, w * 0.38)
        S.cyl(p, 0, 0, -6.25, bore + 0.22, 0.35, S.recess, n="DC floor")
        S.tube(p, 0, 0, -6, bore, w / 2, 6.84, S.black, 56, "DC barrel")
        S.cyl(p, 0, 0, -5.96, 1.03, 6.59, S.nickel, 0.22, 36, "DC centre pin")
        open_well(p, bore * 2 + 0.42)
    elif k == "din":
        din(p, q, w)
    elif k in ("post", "hole", "cable_boot"):
        S.cyl(
            p,
            0,
            0,
            -0.1,
            w / 2,
            0.35 if k == "hole" else h,
            S.recess if k == "hole" else S.rubber,
            n="Grommet",
        )
        if k == "cable_boot":
            for j in range(4):
                S.cyl(p, 0, 0, h * (j + 1) * 0.19, w * 0.54, h * 0.12, S.black, n="Strain relief")
    elif k in ("hook", "cable_clamp", "cord_hook", "cable_hook", "cable_restraint"):
        jaw = S.holder("Cable retainer", p)
        jaw.scale = (w / 17.1, d / 18.41, S.v(q.get("protrude"), 8.1) / 9.15)
        F.cord_hook(jaw)
    elif k.startswith("fan"):
        ports._fan(p)
        open_well(p, 34.64)
    elif dev.id == "ddj-rev1" and q["id"] == "rear.usb_boss":
        S.cyl(p, 0, 0, -0.05, w / 2, h + 0.05, S.rubber, 0.68, 44, "Round boss")
    elif k == "round_push_metal_bezel":
        ports.rear(q, p)
    else:
        return data(p, q, w, d)
    return True


def wall(dev, face, width, depth, top, mid):
    """Create wall artwork in outside-view millimetres, aligned to the physical face."""
    from PIL import Image, ImageDraw
    from legends import wall_label

    engine = dev.body.get("engine") or {}
    bg = S.ink.color(engine.get("face_color"), "#1a1b1f")
    fg = S.ink.color(engine.get("legend_color"), "#d7d7da")
    if dev.id == "technics-sl-1200gr2":
        fg = "#ededed"
    scale = max(5, min(10, round(5250 / width)))
    image = Image.new("RGB", (round(width * scale), round(depth * scale)), bg)
    draw = ImageDraw.Draw(image)

    def xy(u, z):
        return round((u - mid + width / 2) * scale), round((top - z) * scale)

    if dev.id == "djs-1000":
        import djs
        djs.wall(face,draw,xy,scale)
        return image
    if dev.id == "xdj-1000mk2":
        import xdj1000
        if face=="rear":
            xdj1000.rear(draw,xy,scale)
        return image
    if dev.id == "cdj-2000nxs2":
        import nxs
        if face == "rear":
            nxs.rear(draw, xy, scale)
        return image
    if dev.id == "cdj-3000x":
        import cdjx
        if face == "rear":
            cdjx.rear(draw, xy, scale)
        return image
    if S.ink.mixer250.wall(dev, face, draw, scale, S.ink.lettering, xy):
        return image

    def u(q):
        if face == "rear":
            return q.get("x_rear_view", dev.W - q.get("x", 0))
        if face == "left":
            return q.get("y")
        if face == "right":
            return dev.D - q.get("y", 0)
        return q.get("x", q.get("u"))

    def rect(row):
        if face in ("left", "right"):
            b = row.get("rect_yz")
            if face == "right" and b:
                return dev.D - b[2], b[1], dev.D - b[0], b[3]
            return b
        b = row.get("rect_xz")
        if face == "rear":
            if row.get("rect_xz_rear_view"):
                return row["rect_xz_rear_view"]
            if b:
                return dev.W - b[2], b[1], dev.W - b[0], b[3]
        return b

    drawn = []

    def mark(x, z, txt, sz=2.2, color=fg, span=64):
        if (
            not isinstance(txt, str)
            or not isinstance(x, (float, int))
            or not isinstance(z, (float, int))
        ):
            return
        if "(on the top face)" in txt or "(printed on the top edge)" in txt:
            return
        if abs(x - mid) > width / 2 or z > top or z < top - depth:
            return
        if txt == "⏻":
            txt = "power icon"
        if txt == "⏚":
            txt = "ground icon"
        txt = txt.replace("⎓", "DC").replace("⦿", "•").replace("⊖-●-⊕", "− • +")
        if txt in ("└•─•─•┘", "✕      ⊓"):
            return
        if any(abs(x - xx) < 1.15 and abs(z - zz) < 1.3 and txt == tt for xx, zz, tt in drawn):
            return
        wall_label(draw, xy(x, z), txt, color, sz * scale, span * scale, S.ink.lettering)
        drawn.append((x, z, txt))

    if dev.id == "mixstream-pro-plus" and face == "front":
        for x, y, a, b in engine["front_grilles"]:
            S.ink.grille(
                draw,
                scale,
                ((x - mid + width / 2), top - b, (a - mid + width / 2), top - y),
                engine["front_grille_color"],
                engine["grille_pitch_mm"],
                engine["grille_hole_mm"],
            )
    if dev.id in ("prime-4-plus", "denon-dj-prime-4", "prime-2") and face == "rear":
        import service_bays

        service_bays.legend_backdrop(dev, draw, xy, scale)
    rows = [r for r in (dev.data.get(face + "_panel") or {}).get("prints", []) if isinstance(r, dict)]
    import mk3_review
    rows = mk3_review.wall_rows(dev, face, rows)
    import review_fit
    rows = list(review_fit.wall_rows(dev, face, rows))
    if dev.id in ("sc-live-2", "sc-live-4") and face == "rear":
        import service_bays

        service_bays.live_legends(dev, rows, draw, xy, mark, scale, fg)
        return image
    if dev.id == "ddj-flx4" and face == "rear":
        # Actual DC symbol via mixed_legend. Preserve the small selector dots.
        for delta in (-1.0, 1.0):
            dot = dev.W - 273.5 + delta
            draw.ellipse((*xy(dot - 0.43, 19.42), *xy(dot + 0.43, 18.56)), fill=fg)
        rows = [r for r in rows if r.get("kind") != "recess"]
        for row in rows:
            if "⎓" in row.get("text", ""):
                assert row["z"] - 1.16 > top - depth
                S.ink.lettering(draw, xy(u(row), row["z"]), row["text"], fg, 2.44 * scale, 19 * scale)
        rows = [r for r in rows if "⎓" not in r.get("text", "")]
    if dev.id == "plx-crss12" and face == "rear":
        rows = [
            (
                {**r, "color": "#a9aaac", "text_color": "#141518"}
                if r.get("kind") == "printed_box"
                else r
            )
            for r in rows
        ]
        mark(100.2, 24.6, "power icon", 3.5)
        mark(124.4, 27.6, "laptop icon", 3.52)
        mark(154.4, 28.1, "ground icon", 3.31)
    if dev.id == "plx-1000" and face == "rear":
        for row in list(rows):
            if row.get("kind") == "printed_frame" and row.get("text"):
                x0, z0, x1, z1 = row["rect_xz_rear_view"]
                rows.append(
                    dict(
                        kind="printed_box",
                        text=row["text"],
                        rect_xz_rear_view=[x0, z0, x1, z0 + 3.88],
                    )
                )
    if dev.id in ("sc6000-prime", "sc6000m-prime", "sc5000-prime"):
        for row in rows:
            if dev.id == "sc5000-prime" and row.get("kind") == "vent_slots":
                import sc5
                sc5.exhaust(draw,xy,scale,row)
            elif row.get("kind") == "vent_holes":
                for a, b in row["blocks_x_rear_view"]:
                    for j, z in enumerate(row["rows_z"]):
                        x = a + (j % 2) * row["pitch_mm"] / 2
                        r = row["hole_dia"] / 2
                        while x <= b:
                            draw.ellipse((*xy(x - r, z + r), *xy(x + r, z - r)), fill="#030406")
                            x += row["pitch_mm"]
            elif row.get("text") == "□ SD":
                row["text"] = "SD"
                draw.rectangle(
                    (*xy(127.6, 28.3), *xy(129.45, 25.92)),
                    outline=fg,
                    width=max(1, round(scale * 0.27)),
                )
    group = []
    for row in rows:
        if row.get("kind") == "label_groups":
            group.extend(
                {
                    **item,
                    "kind": "printed_text",
                    "size": row.get("size", 2.2),
                    "z": item.get("z", row["z"]),
                }
                for item in row["groups"]
            )
    rows.extend(group)
    priority = {
        "recess": 0,
        "printed_pattern": 1,
        "printed_frame": 2,
        "printed_line": 2,
        "printed_box": 3,
        "label_boxes": 3,
    }
    for row in sorted(rows, key=lambda row: priority.get(row.get("kind"), 5)):
        k = row.get("kind")
        z = row.get("z")
        color = S.ink.color(row.get("color"), fg)
        sz = S.v(row.get("size"), S.v(row.get("text_size"), 2.42))
        if k in priority and k != "label_boxes":
            b = rect(row)
            if not b or len(b) != 4:
                continue
            x, z, x1, z1 = b
            x, x1 = sorted((x, x1))
            z, z1 = sorted((z, z1))
            area = (*xy(x, z1), *xy(x1, z))
            if k == "recess":
                draw.rounded_rectangle(
                    area, S.v(row.get("r"), 1) * scale, fill=S.ink.color(row.get("color"), "#111216")
                )
            elif k == "printed_pattern":
                if "slot_mm" not in row:
                    continue
                n, m = row["cols"], row["rows"]
                w, h = row["slot_mm"]
                for i in range(n):
                    for j in range(m):
                        a = x + (i + 0.5) * (x1 - x) / n
                        c = z + (j + 0.5) * (z1 - z) / m
                        draw.rounded_rectangle(
                            (*xy(a - w / 2, c + h / 2), *xy(a + w / 2, c - h / 2)),
                            w * scale * 0.33,
                            "#090a0d",
                        )
            elif k == "printed_frame":
                draw.rounded_rectangle(
                    area,
                    S.v(row.get("r"), 0.83) * scale,
                    outline=color,
                    width=max(1, round(0.34 * scale)),
                )
                if row.get("title"):
                    t = row["title"]
                    w = min(len(t) * 1.85 + 3, x1 - x)
                    draw.rectangle(
                        (*xy((x + x1 - w) / 2, z1 + 2), *xy((x + x1 + w) / 2, z1 - 1.6)), bg
                    )
                    mark((x + x1) / 2, z1, t, 3.1, color, w)
            else:
                draw.rectangle(area, color)
                if row.get("text"):
                    mark(
                        (x + x1) / 2,
                        (z + z1) / 2,
                        row["text"],
                        min(3.8, (z1 - z) * 0.91),
                        S.ink.color(
                            row.get("text_color"), "#e6e7ea" if dev.id == "plx-crss12" else "#131418"
                        ),
                        max(2, x1 - x - 1.2),
                    )
        elif k == "label_boxes" and dev.id == "xdj-az":
            b, t = row["z"]
            for a, c in row["boxes_x"]:
                draw.rectangle((*xy(dev.W - c, t), *xy(dev.W - a, t - 4.2)), "#101112")
                draw.rectangle(
                    (*xy(dev.W - c, t), *xy(dev.W - a, b)),
                    outline="#79797b",
                    width=max(1, round(0.31 * scale)),
                )
        elif k == "printed_lines":
            if isinstance(row.get("x_rear_view"), list) and isinstance(z, list) and len(z) == 2:
                for x in row["x_rear_view"]:
                    draw.line(
                        (xy(x, z[0]), xy(x, z[1])), fill=color, width=max(1, round(0.33 * scale))
                    )
        elif k in ("printed_text", "io_label", None):
            if isinstance(row.get("text"), list) and dev.id in ("prime-4-plus", "denon-dj-prime-4"):
                for line, text in enumerate(row["text"]):
                    mark(u(row), z - line * 3.3, text, 2.98, color)
            else:
                mark(u(row), z, row.get("text"), sz * 1.19, color)
        elif k in ("printed_icon", "printed_icon_face"):
            tag = row.get("icon", "").split(" ")[0]
            if tag in (
                "lock",
                "headphones",
                "laptop",
                "phone",
                "plug",
                "power",
                "power_plug",
                "ground",
            ):
                mark(u(row), z, tag.replace("power_plug", "plug") + " icon", sz, color)
        elif k in ("printed_arc", "printed_dots", "recess_circle"):
            x, r = u(row), row.get("r")
            if not x or not z or not r:
                continue
            area = (*xy(x - r, z + r), *xy(x + r, z - r))
            if k == "recess_circle":
                draw.ellipse(area, fill=S.ink.color(row.get("color"), "#111115"))
            elif k == "printed_arc":
                draw.arc(
                    area,
                    row.get("from_deg", 140),
                    row.get("to_deg", 400),
                    fill=color,
                    width=max(1, round(S.v(row.get("line_mm"), 0.3) * scale)),
                )
            else:
                for i in range(row["count"]):
                    a = (
                        pi
                        / 180
                        * (
                            row["from_deg"]
                            + i * (row["to_deg"] - row["from_deg"]) / (row["count"] - 1)
                        )
                    )
                    du, dz = x + r * cos(a), z - r * sin(a)
                    t = row.get("dot_mm", 0.75) / 2
                    draw.ellipse((*xy(du - t, dz + t), *xy(du + t, dz - t)), color)
    detailed = (
        sum(
            bool(row.get("text"))
            for row in rows
            if row.get("kind") in ("printed_text", None, "io_label")
        )
        >= 3
    )
    if dev.id == "opus-quad" and face == "rear":
        # Printed lines below the sockets on the manufacturer's straight rear view.
        for u0, t in [
            (102.9, "USB 3"),
            (155.66, "USB"),
            (200.7, "LINK"),
            (233.3, "lock icon"),
            (319.86, "MASTER 2"),
            (360.86, "MASTER 1"),
            (416.86, "ZONE"),
            (467.36, "BOOTH"),
            (548.86, "LINE/PHONO"),
            (614.86, "MIC 1"),
            (717.86, "power icon"),
            (777.86, "AC IN"),
        ]:
            mark(u0, 14.5, t, 3.8 if t.endswith("icon") else 3.17)
        for u0, z, t in [
            (347.86, 19, "R"),
            (373.86, 19, "L"),
            (403.86, 19, "R"),
            (429.86, 19, "L"),
            (457.86, 18.4, "R"),
            (476.86, 18.4, "L"),
            (536.86, 18.6, "CH4"),
            (560.86, 18.6, "CH3"),
            (506.86, 29.6, "SIGNAL GND"),
            (467.36, 37.7, "BALANCED"),
            (614.86, 51.9, "BALANCED"),
            (360.86, 52.4, "BALANCED"),
            (416.86, 52.4, "BALANCED"),
            (309, 41.2, "L"),
            (309, 27.2, "R"),
            (571, 41.2, "L"),
            (571, 27.2, "R"),
        ]:
            mark(u0, z, t, 3.03)
        return image
    if dev.id == "technics-sl-1200gr2" and face == "rear":
        return image
    if dev.id == "cdj-3000" and face == "rear":
        mark(233.5, 61.8, "laptop icon", 4.5)
        mark(245.7, 21, "lock icon", 4.1)
    elif dev.id == "rane-four":
        four_legend(face, mark, draw, xy, fg)
    elif not detailed:
        for f, q in dev.ctrls:
            if f != face:
                continue
            label = q.get("label") or q.get("legend")
            if not label:
                continue
            x, z = u(q), q["z"]
            w, h = S.size(q)
            style = q.get("style", "")
            if style.startswith("iec"):
                w, h = q.get("flange_w", 31), max(h, 21.3)
            if style.startswith(("xlr", "combo")):
                h = max(27, h)
            if any(label == tt and abs(xx - x) < w + 9 for xx, zz, tt in drawn):
                continue
            if any(hh.get("kind") == "printed_box" and hh.get("text") == label for hh in rows):
                continue
            offset = h / 2 + 3.25
            zz = z + offset if z + offset < top - 1.3 else z - offset
            mark(x, zz, label, 2.92, fg, max(14, w + 7))
    if dev.id == "rane-seventy" and face == "front" and (S.HERE / "seventy.py").is_file():
        import seventy

        seventy.front(dev, mark, draw, xy, fg)
    import turntable_review, review_fit
    mk3_review.wall(dev, face, mark, draw, xy, fg)
    turntable_review.wall(dev, face, mark, draw, xy, fg)
    review_fit.wall(dev, face, mark, draw, xy, fg)
    return image


def four_legend(face, mark, draw, xy, fg):
    # Registered by the control centres in rane-rear-440a6e and rane-front-d3363a.
    if face == "rear":
        for x, z, txt, size in [
            (29, 75, "POWER", 4.1),
            (72.5, 75, "AC IN", 4.1),
            (72.5, 43, "AC INPUT  100–240V~  50/60Hz  65W", 2.45),
            (245, 54.8, "USB B", 3.9),
            (263.5, 54.8, "USB A", 3.9),
            (307, 71.3, "MAIN OUT", 4),
            (303.2, 64.3, "R", 3.5),
            (330.6, 64.3, "L", 3.5),
            (356.5, 71.3, "MAIN OUT", 4),
            (364.7, 64, "L", 3.5),
            (364.7, 43.1, "R", 3.5),
            (377.5, 80, "BOOTH / ZONE", 3.4),
            (385.1, 74.2, "L", 3.25),
            (385.1, 38.1, "R", 3.25),
            (409, 71.3, "CH 4", 4),
            (425, 71.3, "CH 3", 4),
            (417, 60.5, "L", 3.5),
            (417, 46.5, "R", 3.5),
            (440, 81.5, "PHONO", 3.1),
            (440, 78.2, "GROUND", 3.1),
            (462, 71.3, "MIC 2", 4),
            (489.5, 71.3, "MIC 1", 4),
        ]:
            mark(x, z, txt, size)
        for x in (343, 393.5, 441):
            mark(x, 53.25, "STEREO" if x == 343 else "LINE", 2.5)
            mark(x, 39.8, "MONO" if x == 343 else "PHONO", 2.5)
    if face == "front":
        mark(44.5, 61.3, "MIC ON", 3.5)
        for x in (303.5, 347.5, 432.5, 476.5):
            mark(x, 69, {303.5: "CH 3", 347.5: "CH 1", 432.5: "CH 2", 476.5: "CH 4"}[x], 4)
            mark(x, 57.2, "THRU", 3.6)
            mark(x, 53.2, "L   I  I  I   R", 3.8)
        for x, z, txt, left, right in [
            (73, 57, "LEVEL", "−∞", "+10dB"),
            (103, 57, "HIGH", "−∞", "+10dB"),
            (133, 57, "LOW", "−∞", "+10dB"),
            (391.6, 52, "CONTOUR", "SLOW", "FAST"),
            (632.5, 56.5, "MIX", "CUE", "MAIN"),
            (662.5, 56.5, "LEVEL", "−∞", "0dB"),
        ]:
            mark(x, z + 15.3, txt, 3.52)
            for dx, label in ((-7.4, left), (7.4, right)):
                mark(x + dx, z - 9.2, label, 3.1)
            for i in range(9):
                a = i * pi / 6 - pi / 6
                u = x + 9.55 * cos(a)
                v = z + 9.55 * sin(a)
                draw.ellipse((*xy(u - 0.48, v + 0.48), *xy(u + 0.48, v - 0.48)), fg)
        mark(391.6, 70.8, "CROSSFADER", 3.6)
        mark(690.5, 63.2, "SPLIT CUE", 3.5)
        mark(690.5, 59.2, "ON • OFF", 3.45)


def din(p, q, w):
    # MIDI uses five sprung contacts. Accessory pinouts are not specified.
    r = w / 2
    S.tube(p, 0, 0, -0.12, 0.76 * r, r, 1.27, S.poly, 64, "DIN shoulder")
    S.tube(p, 0, 0, -5.9, 0.71 * r, 0.79 * r, 7, S.nickel, 56, "DIN screen")
    S.cyl(p, 0, 0, -6.33, r * 0.8, 0.54, S.recess, n="Connector floor")
    if "midi" in q["id"]:
        insert = S.cyl(p, 0, 0, -5.84, 0.68 * r, 6.26, S.poly, n="MIDI insert")
        negatives = M._Part()
        for i in range(5):
            x, y = r * 0.47 * cos(i * pi / 4), r * 0.47 * sin(i * pi / 4)
            negatives.turn(
                [(0.83, -6.2), (0.83, 0.11), (1.05, 0.49), (1.05, 2)],
                S.poly,
                n=24,
                seal=True,
                origin=(x, y, 0),
            )
            S.tube(p, x, y, -5.75, 0.63, 0.87, 4.6, S.brass, 24, "DIN spring")
        F.subtract(insert, S.holder("DIN contact wells", p, mesh=negatives.mesh("MIDI holes")))
        S.box(p, 0, -r * 0.59, -5.8, 1.82, 1.24, 6.12, S.black, 0.18, 0.13, "DIN key")
    open_well(p, 1.59 * r)
