"""Integral button artwork, projected in millimetres on the moving moulding.

Only measured caps use this path. No independent label mesh. The RGB map
contains the surface finish, and the emission map leaves opaque plastic dark.
"""

import __main__ as S
from PIL import Image, ImageDraw, ImageFont
import mechanics as M
import numpy as np


class Face:
    def __init__(self, w, d, base):
        self.scale = min(48, 768 / max(w, d))
        size = round(w * self.scale), round(d * self.scale)
        self.surface = Image.new("RGB", size, base)
        self.mask = Image.new("RGB", size, "black")
        self.cx, self.cy = size[0] / 2, size[1] / 2

    def point(self, x, y):
        return self.cx + x * self.scale, self.cy + y * self.scale

    def arrow(self, sign, w, h, color, x=0):
        for im in self.surface, self.mask:
            ImageDraw.Draw(im).polygon(
                [self.point(x + sign * a, b) for a, b in [(-w / 2, -h / 2), (-w / 2, h / 2), (w / 2, 0)]],
                color,
            )

    def bar(self, x, w, h, color):
        for im in self.surface, self.mask:
            ImageDraw.Draw(im).rectangle(
                (*self.point(x - w / 2, -h / 2), *self.point(x + w / 2, h / 2)), fill=color
            )

    def lettering(self, label, color, height, width):
        # Match uppercase height in mm. Uniformly reduce the font only when
        # the full line would spill out of its measured aperture.
        rows = label.splitlines()
        path = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        font = ImageFont.truetype(path, 120)
        l, t, r, b = font.getbbox("H")
        ratio = min(height / (b - t), width / max(font.getlength(line) for line in rows))
        font = font.font_variant(size=round(120 * self.scale * ratio))
        for j, row in enumerate(rows):
            x, y = self.point(0, (j - (len(rows) - 1) / 2) * height * 1.32)
            l, t, r, b = font.getbbox(row)
            for im in self.surface, self.mask:
                ImageDraw.Draw(im).text((x - (l + r) / 2, y - (t + b) / 2), row, font=font, fill=color)

    def material(self, name, glow, metal=False):
        name = "Key print " + name
        a = S.mat(name, r=0.31 if metal else 0.46, m=0.53 if metal else 0.035, image=lambda: self.surface)
        tree = a.node_tree
        if glow and not tree.nodes.get("Ink light"):
            tex = tree.nodes.new("ShaderNodeTexImage")
            tex.name = "Ink light"
            tex.image = M._pack(name + " light", self.mask)
            tex.extension = "EXTEND"
            tex.location = (-700, -180)
            bs = tree.nodes.get("Principled BSDF")
            tree.links.new(tex.outputs["Color"], bs.inputs["Emission Color"])
            bs.inputs["Emission Strength"].default_value = glow
        return a


def button(p, name, w, d, z, h, material, corner=0.5, bevel=0.27):
    if d:
        o = S.box(p, 0, 0, z, w, d, h - z, material, corner, bevel, name, True)
    else:
        r = w / 2
        b = min(bevel, 0.4 * (h - z))
        g = M._Part()
        g.turn(
            [(r - b, z), (r, z + b), (r, h - b), (r - 0.27 * b, h - 0.25 * b), (r - b, h)],
            material,
            n=96,
            seal=True,
        )
        o = S.holder(name, p, mesh=g.mesh(name, (w, w)))
    o["printSurface"] = "integral"


def compact(p, c, w, d, h):
    """Dossier outlines. Face treatment checked against the two 400 top
    images (Serato and Teufel) and the 3500 px FLX2 straight-on render.
    Both 400 images show a black SYNC centre with red type inside a ring.
    """
    dev, key = S.dev.id, c["id"].split(".")[-1]
    if dev=="ddj-200" and c.get("style")=="framed":
        import ddj200
        ddj200.small(p,c,w,d,h)
        return True
    if dev == "ddj-rev1" and key == "deck_select":
        # The manual gives separate actuator, rim and aperture diameters.
        # The top reference shows amber numerals about 12 px high at 3 px/mm.
        r = c["dia"] / 2
        light = c["light"]
        face = Face(2*r, 2*r, "#17171a")
        face.lettering(c["cap_text"], light, 4.0, 4.2)
        S.cyl(p, 0, 0, .01, c["hole_dia"]/2, .2, S.recess, .05, 96, "Deck key seat")
        S.tube(p, 0, 0, .15, r+.035, c["ring_dia"]/2, h-.43, S.gel(light), 96, "Deck light guide")
        button(p, "Deck actuator", 2*r, None, .05, h, face.material("Deck "+c["cap_text"], .54))
        return True
    if dev == "ddj-rev1" and c.get("lit_bar"):
        bar = dict(c["lit_bar"], dx=0, dy=0, color=c["light"])
        strip_key(p, dict(c, style="framed", lit_strip=bar), w, d, h)
        return True
    if dev == "ddj-rev5" and key in ("stem_vocal", "stem_melody", "stem_bass", "stem_drums"):
        # REV5 dossier, manual p. 7 and matching top view. The luminous
        # section spans the width of a dark key and does not wrap its edges.
        bar = dict(w=18.0, d=2.5, dx=0, dy=0, color=c["light"])
        strip_key(p, dict(c, style="rubber", lit_strip=bar, corner_r=0.8), w, d, h, bevel=0.29)
        return True
    if dev == "ddj-grv6" and c.get("lit_strip"):
        strip_key(p, c, w, d, h)
        return True
    if dev == "ddj-flx6" and c.get("style") == "icon" and c.get("cap_text"):
        # Both VIEW and the four LOAD keys have white print on dark plastic.
        face = Face(w - 0.7, d - 0.7, c["cap_color"])
        face.lettering(c["cap_text"], c["light"], 2.34, w * 0.76)
        S.box(p, 0, 0, 0, w + 0.72, d + 0.72, 0.11, S.recess, 1, 0.04, "Cap reveal")
        button(p, "Key lens", w, d, 0.04, h, face.material(key, 0), c["corner_r"], 0.35)
        return True
    if dev not in ("ddj-200", "ddj-400", "ddj-flx2", "ddj-grv6", "ddj-flx6") or c["type"] != "button":
        return False
    if dev == "ddj-flx2" and c.get("cap_frame"):
        # SHIFT is an unlit print within a frame on an opaque black key.
        spec = c["cap_frame"]
        frame = Face(w - 0.7, d - 0.7, "#26262a")
        a, b = spec["w"] / 2, spec["d"] / 2
        ImageDraw.Draw(frame.surface).rounded_rectangle(
            (*frame.point(-a, -b), *frame.point(a, b)),
            radius=round(0.55 * frame.scale), outline=c["light"], width=round(0.23 * frame.scale)
        )
        frame.lettering(c["cap_text"], c["light"], 2.12, 8.4)
        S.box(p, 0, 0, 0, w + 1.1, d + 1.1, 0.11, S.recess, 0.81, 0.04, "Cap reveal")
        button(p, "Key lens", w, d, 0.04, h, frame.material(key, 0), bevel=0.35)
        return True
    spec = c.get("cap_face", {})
    if c.get("style") == "round_icon":
        # Dark CALL mould with a white arrow on all three measured DDJ variants.
        face = Face(w, w, "#242426")
        face.arrow(-1 if c["cap_icon"] == "arrow_left" else 1, 1.78, 1.84, c["light"])
        glow = 0
    elif (key in ("reloop_exit", "beat_sync", "smart_fader") or (dev == "ddj-200" and key == "transition_fx")) and spec:
        radius = spec["dia"] / 2
        if spec.get("icon") == "ring_dot":
            face = Face(w, w, spec["bg"])
            for image in face.surface, face.mask:
                r, a = spec["ring_dia"] / 2, spec["dot_dia"] / 2
                pen = ImageDraw.Draw(image)
                pen.ellipse((*face.point(-r, -r), *face.point(r, r)), outline=spec["icon_color"],
                            width=round(0.74 * face.scale))
                pen.ellipse((*face.point(-a, -a), *face.point(a, a)), spec["icon_color"])
        else:
            light = c["light"]
            face = Face(w, w, light)
            for im, color in [(face.surface, "#141416"), (face.mask, "black")]:
                if im is face.mask:
                    im.paste(light, (0, 0, *im.size))
                ImageDraw.Draw(im).ellipse((*face.point(-radius, -radius), *face.point(radius, radius)), color)
            face.lettering(spec["text"], light, spec["text_mm"], 1.68 * radius)
        glow = 0.58
    else:
        return False
    S.cyl(p, 0, 0, 0.01, w / 2 + 0.17, 0.19, S.recess, 0.07, 96, "Transport seat")
    button(p, "Round actuator", w, None, 0.05, h, face.material(key, glow))
    return True


def search(p, q, w, h):
    # CDJ-3000 top (2178 px/329 mm). The two triangles span 37 x 16 px
    # together. Track search adds a 3 px terminator on the outside edge.
    code = q["cap_icon"]
    sign = -1 if code in ("prev", "rew", "arrow_left") else 1
    col = q["icon_color"]
    metal = code in ("prev", "next", "rew", "ffw")
    face = Face(w, w, "#49494c" if metal else "#222227")
    if metal:
        # Concentric tooling on the four spun search buttons, with the
        # amber optical mask kept independent of the metal.
        y, x = np.mgrid[:face.surface.height, :face.surface.width]
        y, x = y - face.cy, x - face.cx
        radial = np.hypot(x, y)
        theta = np.arctan2(y, x)
        sheen = 0.52 + 1.39 * np.cos(theta - 0.96) ** 14 + 0.085 * np.cos(1.34 * radial)
        face.surface = Image.fromarray(np.uint8(sheen[:, :, None] * np.array([73, 73, 76])))
        for x in (-1.35, 1.35):
            face.arrow(sign, 2.83, 2.4, col, x)
        if code in ("prev", "next"):
            face.bar(sign * 2.62, 0.46, 2.4, col)
    else:
        face.arrow(sign, 2.25, 2.18, col)
    button(p, "Switch", w, None, 0.21, h, face.material(code, 0.63, metal), bevel=0.71)


def step(p, q, w, d, h):
    # 21 x 17 pixels for CDJ BEAT JUMP at 6.62 px/mm and 20 x 15
    # for S11 parameter and beat arrows at 6.72 px/mm.
    framed = q["style"] == "framed"
    color = q.get("light", "#ececec")
    sign = -1 if q["cap_icon"] == "arrow_left" else 1
    size = (3.17, 2.57) if S.dev.id in ("cdj-3000", "cdj-3000x") else (3.0, 2.25)
    base = "#19191c" if framed else q["cap_color"]
    guide = S.gel(color) if framed else S.poly
    tw, td = w - 1.3, d - 1.3
    if framed:
        tw, td = q["face"]["w"], q["face"]["d"]
    face = Face(tw - 0.24, td - 0.24, base)
    face.arrow(sign, *size, color)
    material = face.material(q["id"], 0.75 if framed else 0)
    S.box(p, 0, 0, 0.01, w, d, h - 0.21, guide, 0.59, 0.24, "Guide")
    button(p, "Key", tw, td, h * 0.33, h, material, 0.47, 0.12)


def play(p, w, d, h):
    # Rane Four play triangle and pause bars. Preserve the measured inlay
    # positions and width on the face, inset 0.21 mm from the mould edge.
    face = Face(w - 0.42, d - 0.42, "#19191b")
    white = "#e5e9f1"
    face.arrow(1, 4.93, 6.26, white, -3.405)
    for x in (1.01, 4.72):
        face.bar(x, 1.74, 6.15, white)
    button(p, "Actuator", w, d, 0.42, h + 0.05, face.material("Play", 0.05), 0.51, 0.21)


def strip_support(parent, dev, artwork):
    # The raised rail shares the deck artwork. Project global plate UVs
    # onto the module so its legends stay aligned with the 31 controls.
    module = next(m for m in dev.body["modules"] if m["id"] == "rear_strip")
    x, y, x1, y1 = module["rect"]
    tx, ty = (x + x1 - dev.W) / 2, (dev.D - y1 - y) / 2
    heights = {c["base_z"] for c in dev.data["top_panel"]["controls"] if c.get("base_z")}
    assert len(heights) == 1
    height = heights.pop()
    obj = S.box(parent, tx, ty, 0, x1 - x, y1 - y, height, artwork, dev.radius, 0.34, "Groove rail")
    S.uvMap(obj.data, lambda p: ((p.x + tx) / dev.W + 0.5, (p.y + ty) / dev.D + 0.5))


def strip_key(p, c, w, d, h, bevel=0.39):
    # Light window offsets are drawing coordinates. +dy points towards
    # the player, so the same sign applies in the downward image axis.
    spec = c["lit_strip"]
    corner = c["corner_r"]
    framed = c["style"] == "framed"
    if framed:
        S.box(p, 0, 0, 0.04, w, d, h - 0.17, S.gel(c["light"]), corner, 0.28, "Guide")
        w, d = w - 2.0, d - 2.0
        corner, bevel = 0.35, 0.18
    else:
        hole = c.get("hole", {})
        S.box(p, 0, 0, 0, hole.get("w", w + 0.4), hole.get("d", d + 0.4),
              0.11, S.recess, corner + 0.17, 0.04, "Cap reveal")
    face = Face(w - 2 * bevel, d - 2 * bevel, c.get("cap_color", "#151517"))
    x, y = spec["dx"], spec["dy"]
    a, b = spec["w"] / 2, spec["d"] / 2
    assert abs(x) + a < w / 2 - bevel and abs(y) + b < d / 2 - bevel
    for image in face.surface, face.mask:
        ImageDraw.Draw(image).rounded_rectangle(
            (*face.point(x - a, y - b), *face.point(x + a, y + b)),
            radius=round(0.23 * face.scale), fill=spec["color"]
        )
    name = "Silicone pad" if c["type"] == "performance_pad" else "Key lens"
    button(p, name, w, d, h * 0.34 if framed else 0.05, h, face.material(c["id"], 0.92), corner, bevel)


def release(p, c, w, d, h):
    # Measured pivot well and handle. In the maker 3300 px image, the
    # orange region itself is 40 x 8 px at 4.217 px/mm. The 12.2 x 5.0
    # mm note includes the black shoulder around that region.
    outer, inner = c["well"]["outer"], c["well"]["inner"]
    S.box(p, 0, 0, 0.01, outer["w"], outer["d"], 0.44, S.poly, 1.08, 0.2, "Pocket")
    S.box(p, 0, 0, 0.41, inner["w"], inner["d"], 0.08, S.recess, 0.68, 0.03, "Well")
    arm = S.holder("FX rocker " + c["id"], p, (0, 0, 0.48))
    z = h - 0.48
    S.box(arm, 0, 0, -0.17, w - 1.7, d - 1.4, z - 1.8, S.poly, 0.95, 0.38, "Toggle")
    face = Face(12.2, 5.0, c["cap"]["color"])
    for image in face.surface, face.mask:
        ImageDraw.Draw(image).rounded_rectangle(
            (*face.point(-4.75, -0.95), *face.point(4.75, 0.95)),
            radius=round(0.39 * face.scale), fill=c["light"]
        )
    g = M._Part()
    g.mould([(w - 0.25, d - 0.25, z - 4.3), (w, d, z - 2.0), (w - 1, d - 1, z - 0.41),
             (12.2, 5.0, z)], face.material("Drum release", 0.92), 0.65, 7)
    obj = S.holder("Lever grip", arm, mesh=g.mesh("Lever cap", (12.2, 5.0)))
    obj["printSurface"] = "integral"


def transition(p, c, w, d):
    # Four cells with measured centres on a flush optical window. The
    # 0.4 mm thickness is estimated. Only 0.06 mm sits above the panel.
    face = Face(w - 0.08, d - 0.08, "#141519")
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 120)
    _, top, _, bottom = font.getbbox("8")
    font = font.font_variant(size=round(font.size * 2.6 * face.scale / (bottom - top)))
    for cell in c["leds"]:
        label = cell["text"]
        x, y = face.point(cell["x"] - c["x"], 0)
        left, top, right, bottom = font.getbbox(label)
        for image in face.surface, face.mask:
            ImageDraw.Draw(image).text(
                (x - (left + right) / 2, y - (top + bottom) / 2), label, font=font, fill=c["light"]
            )
    button(p, "Beat length window", w, d, -0.34, 0.06, face.material(c["id"], 0.71), 0.18, 0.04)
