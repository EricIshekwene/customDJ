"""FLX4 cap artwork and scale details.

The maker top view and Bonedo mixer close-up both show SMART lettering
and thin translucent rims on dark faces, despite the older cap_face note.
The figures below use the dossier cutouts, caps, and slider detents. Lever
rib heights and shoulder profiles are estimates from those photographs.
"""

from PIL import Image, ImageDraw, ImageFont

ARROWS = {"cue_loop_call_back", "cue_loop_call_fwd", "beat_left", "beat_right", "fx_select"}
SMART = {"smart_cfx", "smart_fader"}


def artwork(q, w, d):
    ppm = 48
    size = (round(w * ppm), round(d * ppm))
    tex = Image.new("RGB", size, "#111114")
    light = Image.new("RGB", size, "black")
    x, y = (i / 2 for i in size)
    for image in (tex, light):
        pen = ImageDraw.Draw(image)
        if q.get("cap_icon"):
            symbol = q["cap_icon"]
            direction = 1 if symbol == "arrow_right" else -1
            a, b = (0.96, 0.65) if q.get("dia") else (1.61, 1.05)
            triangle = ((-a, -b), (-a, b), (a, 0))
            points = [(x + u * ppm * direction, y + v * ppm) for u, v in triangle]
            if symbol == "arrow_down":
                points = [(x + v * ppm * 1.63, y + u * ppm * 0.75) for u, v in triangle]
            pen.polygon(points, q["light"])
        else:
            # The ring and lettering are one optical print on the actual cap.
            fill = q["light"]
            margin = 0.26 * ppm
            pen.ellipse(
                (margin, margin, 2 * x - margin, 2 * y - margin), outline=fill, width=round(0.73 * ppm)
            )
            height = q["cap_face"]["text_mm"]
            font = ImageFont.truetype(
                "/System/Library/Fonts/Supplemental/Arial Bold.ttf", round(ppm * height * 1.17)
            )
            for i, line in enumerate(q["cap_text"].splitlines()):
                l, t, r, b = font.getbbox(line)
                pen.text(
                    (x - 0.5 * (l + r), y - 0.5 * (t + b) + (i - 0.5) * ppm * 1.94),
                    line,
                    font=font,
                    fill=fill,
                )
    return tex, light


def control(p, q, w, d, h):
    import __main__ as S

    key = q["id"].split(".")[-1]
    if key == "fx_ch_select":
        # A horizontal slide has a long recessed window, a separate lever
        # and a narrow raised thumb grip. The hero view uses the middle stop.
        window = q["window"]
        lever = q["lever"]
        dx = q["position_x"][1] - q["x"]
        S.box(p, dx, 0, 0.015, window["w"], window["d"], 0.25, S.recess, 0.79, 0.09, "Pivot")
        S.box(p, dx, 0, 0.22, lever["w"], lever["d"], h - 0.22, S.black, 0.4, 0.21, "Slide")
        for u in (-0.76, 0.76):
            S.box(p, dx + u, 0, h - 0.09, 0.39, lever["d"] - 0.65, 0.24, S.poly, 0.14, 0.09, "Rib")
        return True
    if key not in SMART | ARROWS:
        return False
    # Each cap has one solid and one mapped face. No separate printed plane.
    tex, glow = artwork(q, w, d)
    name = "FLX4 key " + key
    a = S.mat(name, r=0.37, image=lambda: tex)
    tree = a.node_tree
    if not tree.nodes.get("Key light"):
        node = tree.nodes.new("ShaderNodeTexImage")
        node.name = "Key light"
        node.image = S.M._pack(name + " glyph", glow)
        node.extension = "EXTEND"
        node.location = (-720, -175)
        bs = tree.nodes.get("Principled BSDF")
        tree.links.new(node.outputs["Color"], bs.inputs["Emission Color"])
        bs.inputs["Emission Strength"].default_value = 0.53
    g = S.M._Part()
    if q.get("dia"):
        r = w / 2
        g.turn(
            [(r, 0.03), (r, h - 0.42), (r - 0.06, h - 0.19), (r - 0.19, h - 0.06), (r - 0.39, h)],
            a,
            96,
            seal=True,
        )
    else:
        hole = q["hole"]
        S.box(p, 0, 0, 0.005, hole["w"], hole["d"], 0.09, S.recess, 0.7, 0.025, "Cap reveal")
        g.mould(
            [
                (w, d, 0.04),
                (w, d, h - 0.41),
                (w - 0.13, d - 0.13, h - 0.16),
                (w - 0.49, d - 0.49, h - 0.03),
                (w - 0.83, d - 0.83, h),
            ],
            a,
            q["corner_r"],
            8,
        )
    S.holder("Key lens", p, mesh=g.mesh(name, (w, d)))
    return True


def mark(q, img, s, draw, P):
    kind = q.get("id")
    if kind == "mixer.xf_marks":
        for x in q["x"]:
            draw.line(P(x, q["y"][0], x, q["y"][1]), q["color"], max(1, round(s * q["line_mm"])))
    elif kind == "mixer.load_1_sub_icon":
        for x, y in ((207.73, 25.31), (209.66, 23.46)):
            draw.ellipse(P(x - 0.52, y - 0.52, x + 0.52, y + 0.52), outline=q["color"], width=round(0.31 * s))
        draw.line(P(208.05, 25, 209.32, 23.8), q["color"], width=round(0.33 * s))
    elif kind in ("deck_left.search", "deck_right.search"):
        # Both legends follow the NW tangent of their own wheel.
        k = 8
        unit = s * k
        w, h = (round(q["frame"][a] * unit) for a in ("w", "d"))
        mask = Image.new("L", (w, h))
        pen = ImageDraw.Draw(mask)
        pen.rounded_rectangle(
            (0, 0, w - 1, h - 1), round(q["frame"]["r"] * unit), outline=255, width=round(0.24 * unit)
        )
        f = ImageFont.truetype(
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf", round(q["text_size"] * unit * 1.12)
        )
        l, t, r, b = f.getbbox(q["text"])
        pen.text(((w - l - r) / 2, (h - t - b) / 2), q["text"], font=f, fill=255)
        mask = mask.rotate(-q["rotate_deg"], Image.Resampling.BICUBIC, expand=True)
        mask = mask.resize(tuple(round(a / k) for a in mask.size), Image.Resampling.LANCZOS)
        x, y = P(*q["centre"])
        left, top = x - mask.width // 2, y - mask.height // 2
        img.paste(q["color"], (left, top, left + mask.width, top + mask.height), mask)
    else:
        return False
    return True
