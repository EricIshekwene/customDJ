"""The assembler of the measuring kit, extended for units whose working faces are tilted plates (this unit has two: deck and bay).
New here: printing lies on its own plate (`on`, `uv`), ticks and small signs are drawn, the niche has its own print, lamps, displays,
key letters and meter blocks show the state that assembly.json and dossier.json give (`lit`, `shows`, `letter_places`, `lit_blocks`).

Put a unit together in Blender from its packet alone: parts.json says what each piece is, assembly.json where it goes.

  <python with bpy> assemble.py <packet folder> <out folder> [--camera HERO|auto] [--samples 24]
                                [--raw <private folder> --overlay <out.jpg>]
  (or: blender -b -P assemble.py -- <the same arguments>, when Blender's own Python has Pillow)

Writes <id>.blend with one object for each placed piece, named by its id and sharing one mesh for each part, and a picture. With
--camera the picture is taken with the solved camera of that source in references.json (auto: the best one), so it can be laid over
the maker's own picture; --raw and --overlay do that: our unit on top, the maker's picture below it, both mixed at the bottom.
Every size, outline, hole and place comes from the packet; a piece that cannot be made from it is reported. This is the test that a
packet is complete and right, and a starting scene with the right sizes. The fine shapes are still to be modelled.
"""

import hashlib
import json
import math
import re
import struct
import sys
import time
from pathlib import Path

import bpy
import bmesh  # only there once bpy is loaded
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont

WORDS = dict(
    black="#101012",
    white="#e8e8e8",
    silver="#b8babd",
    grey="#77787b",
    gray="#77787b",
    red="#d4202c",
    amber="#f59a1c",
    orange="#f07a1c",
    gold="#c9a14a",
    blue="#2a6fdb",
    green="#58c43c",
    nickel="#a9abae",
    steel="#9b9da1",
    chrome="#c4c6c9",
    brass="#b8923a",
    clear="#d8dade",
    yellow="#e8d22c",
    purple="#7a3fc0",
    pink="#e65a9a",
)
FONTS = (
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
)
SYMBOLS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Apple Symbols.ttf",
    "C:/Windows/Fonts/seguisym.ttf",
)
PX = 10  # printed artwork, pixels for each mm


def number(value):
    while isinstance(value, dict):
        value = value.get("v")
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def hexes(text):
    text = str(text or "")
    found = re.findall(r"#[0-9a-fA-F]{6}", text)
    return found or [WORDS[w] for w in re.findall(r"[a-z]+", text.lower()) if w in WORDS] or ["#1a1a1c"]


def linear(code):
    channel = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(channel(int(code[i : i + 2], 16) / 255) for i in (1, 3, 5)) + (1.0,)


# ---- shapes: each returns vertices and faces in mm, standing on z = 0, centred on x = y = 0 -----------------------------------
def rounded(w, d, r, steps=6, full=False):
    """full: always the same number of points, also where the corner has no radius left"""
    r = max(0.0, min(r, w / 2 - 1e-3, d / 2 - 1e-3))
    if full:
        r = max(r, 0.004)
    elif r < 0.02:
        return [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]
    corners = (
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
        (-w / 2 + r, -d / 2 + r, 180),
        (w / 2 - r, -d / 2 + r, 270),
    )
    return [
        (x + r * math.cos(math.radians(a + 90 * i / steps)), y + r * math.sin(math.radians(a + 90 * i / steps)))
        for x, y, a in corners
        for i in range(steps + 1)
    ]


def stack(rings, loop=False):
    """rings: lists of (x, y, z) with the same count, from the bottom to the top, closed at both ends; loop: the last one
    joins the first again (a ring with a hole)"""
    n = len(rings[0])
    if loop:
        m = len(rings)
        return [p for ring in rings for p in ring], [
            (k * n + i, k * n + (i + 1) % n, (k + 1) % m * n + (i + 1) % n, (k + 1) % m * n + i)
            for k in range(m)
            for i in range(n)
        ]
    faces = [tuple(range(n - 1, -1, -1))]
    for k in range(len(rings) - 1):
        faces += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    faces.append(tuple((len(rings) - 1) * n + i for i in range(n)))
    return [p for ring in rings for p in ring], faces


def box(w, d, h, r=0.0, bevel=0.0, z0=0.0):
    bevel = max(0.0, min(bevel, 0.45 * h, 0.2 * min(w, d)))
    level = lambda inset, z: [(x, y, z) for x, y in rounded(w - 2 * inset, d - 2 * inset, r - inset, full=r >= 0.02)]
    rings = [level(0, z0), level(0, z0 + h - bevel)]
    if bevel:
        rings.append(level(bevel, z0 + h))
    return stack(rings)


def shifted(shape, y):
    return [(a, b + y, c) for a, b, c in shape[0]], shape[1]


def lathe(outline, steps=96):
    """turned shape; an outline that ends where it began is a ring with a hole"""
    outline = [(max(r, 1e-3), z) for r, z in outline]
    loop = len(outline) > 3 and math.dist(outline[0], outline[-1]) < 1e-6
    outline = outline[:-1] if loop else outline
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(outline, outline[1:] + outline[:1])) < 0:
        outline = outline[::-1]
    return stack(
        [
            [(r * math.cos(2 * math.pi * i / steps), r * math.sin(2 * math.pi * i / steps), z) for i in range(steps)]
            for r, z in outline
        ],
        loop,
    )


def cylinder(dia, h, bevel=0.0, z0=0.0):
    bevel = max(0.0, min(bevel, 0.45 * h, 0.2 * dia))
    outline = [(dia / 2, z0), (dia / 2, z0 + h - bevel)] + ([(dia / 2 - bevel, z0 + h)] if bevel else [])
    return lathe(outline, 64)


def prism(points, depth, across):
    """an outline in x and z (or y and z) pulled along the other direction"""
    if points[0] == points[-1]:
        points = points[:-1]
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1]))
    if (area > 0) == across:
        points = points[::-1]
    rings = [[(u, s * depth / 2, z) if across else (s * depth / 2, u, z) for u, z in points] for s in ((-1, 1))]
    return stack(rings)


def flipped(shape):
    """from the packet's plan (y toward the player) to Blender's (y to the rear)"""
    return [(x, -y, z) for x, y, z in shape[0]], [f[::-1] for f in shape[1]]


def aimed(shape, at, axis=None, turn=0.0):
    """stand a shape on a point of the piece; axis = where its height points, turn = clockwise seen against it (packet axes)"""
    m = aim(axis or (0, 0, 1), turn)
    return [tuple(m @ Vector(v) + Vector((at[0], -at[1], at[2]))) for v in shape[0]], shape[1]


def aim(axis, turn=0.0):
    """rotation for a piece whose height runs along axis; seen from outside its up is up, as in FACES"""
    out = Vector((axis[0], -axis[1], axis[2])).normalized()
    up = Vector((0, 0, 1)) if abs(out.z) < 0.999 else Vector((0, 1 if out.z > 0 else -1, 0))
    up = (up - up.dot(out) * out).normalized()
    m = Matrix((up.cross(out), up, out)).transposed()
    return m @ Matrix.Rotation(math.radians(-(turn or 0.0)), 3, "Z")


def tube(path, dia, steps=20):
    """a round tube along points; the ring is carried along without twisting"""
    pts = [Vector(p) for p in path]
    way = [(pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized() for i in range(len(pts))]
    side = way[0].orthogonal().normalized()
    rings = []
    for p, w in zip(pts, way):
        side = (side - side.dot(w) * w).normalized()
        other = w.cross(side)
        rings.append(
            [
                tuple(p + dia / 2 * (math.cos(2 * math.pi * i / steps) * side + math.sin(2 * math.pi * i / steps) * other))
                for i in range(steps)
            ]
        )
    return stack(rings)


def stepped(w, d, r, inset):
    """a rounded box whose sides move in by [inset, height]"""
    return stack([[(x, y, z) for x, y in rounded(w - 2 * i, d - 2 * i, r - i, full=True)] for i, z in inset])


def plan(outline, holes, h, z0=0.0):
    """an outline seen from above (x right, y toward the player), pulled up, with holes"""
    curve = bpy.data.curves.new("plan", "CURVE")
    curve.dimensions, curve.fill_mode, curve.extrude = "2D", "BOTH", h / 2
    for points in [outline] + list(holes or []):
        points = points[:-1] if tuple(points[0]) == tuple(points[-1]) else points
        line = curve.splines.new("POLY")
        line.points.add(len(points) - 1)
        for point, (x, y) in zip(line.points, points):
            point.co = (x, -y, 0, 1)
        line.use_cyclic_u = True
    o = bpy.data.objects.new("plan", curve)
    bpy.context.collection.objects.link(o)
    bpy.context.view_layer.update()
    data = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    whole = bmesh.new()
    whole.from_mesh(data)
    bmesh.ops.remove_doubles(whole, verts=whole.verts, dist=1e-4)
    whole.to_mesh(data)
    whole.free()
    shape = [(v.co.x, v.co.y, v.co.z + h / 2 + z0) for v in data.vertices], [tuple(q.vertices) for q in data.polygons]
    bpy.data.meshes.remove(data)
    return shape


def solid(q):
    """one entry of profile.solids as a shape in the piece's own place"""
    at, turn = q.get("at") or (0, 0, 0), q.get("turn") or 0.0
    if q.get("box"):
        w, d, h = q["box"]
        return aimed(box(w, d, h, q.get("r") or 0.0, q.get("bevel") or 0.0), at, q.get("axis"), turn)
    if q.get("cyl"):
        return aimed(cylinder(*q["cyl"], q.get("bevel") or 0.0), at, q.get("axis"), turn)
    if q.get("rz"):
        return aimed(lathe(q["rz"]), at, q.get("axis"), turn)
    if q.get("inset"):
        return aimed(stepped(q["w"], q["d"], q.get("r") or 0.0, q["inset"]), at, q.get("axis"), turn)
    if q.get("xy"):
        return aimed(plan(q["xy"], q.get("holes"), q["h"]), at, None, turn)
    if q.get("pts"):
        return aimed(prism([tuple(v) for v in q["pts"]], q["d"], True), at, q.get("axis"), turn)
    if q.get("path"):
        return aimed(tube([(x, -y, z) for x, y, z in q["path"]], q["dia"]), at)
    r = q["ball"] / 2
    return aimed(lathe([(r * math.cos(a * math.pi / 24), r + r * math.sin(a * math.pi / 24)) for a in range(-12, 13)]), at)


def dots(rows):
    """rows of raised round dots on a cone or a plate (the strobe dots of a platter)"""
    points, faces = [], []
    for row in rows:
        lean = math.radians(row.get("lean_deg") or 0.0)
        for k in range(int(row["count"])):
            a = math.radians((row.get("first_deg") or 0.0) + 360 * k / row["count"])
            out, along = Vector((math.sin(a), math.cos(a), 0)), Vector((math.cos(a), -math.sin(a), 0))
            normal = out * math.sin(lean) + Vector((0, 0, 1)) * math.cos(lean)
            down = normal.cross(along)
            foot, n = len(points), 14
            for rise, dia in ((-0.05, row["dia"]), (row.get("rise") or 0.1, row.get("top_dia") or row["dia"])):
                mid = out * row["r"] + Vector((0, 0, row["z"])) + normal * rise
                points += [
                    tuple(mid + dia / 2 * (math.cos(2 * math.pi * i / n) * along + math.sin(2 * math.pi * i / n) * down))
                    for i in range(n)
                ]
            faces += [(foot + i, foot + (i + 1) % n, foot + n + (i + 1) % n, foot + n + i) for i in range(n)]
            faces.append(tuple(foot + n + i for i in range(n)))
    return points, faces


# ---- Blender helpers ----------------------------------------------------------------------------------------------------------
def material(code, glow=0.0, rough=0.42, metal=0.0, image=None, alpha=1.0):
    name = f"{code} {glow:g} {rough:g} {metal:g} {alpha:g} {Path(image).stem if image else ''}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    shader = m.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = linear(code)
    shader.inputs["Roughness"].default_value = rough
    shader.inputs["Metallic"].default_value = metal
    shader.inputs["Alpha"].default_value = alpha
    if image:
        tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(str(image))
        m.node_tree.links.new(tex.outputs["Color"], shader.inputs["Base Color"])
        m.node_tree.links.new(tex.outputs["Alpha"], shader.inputs["Alpha"])
    if glow:
        shader.inputs["Emission Color"].default_value = linear(code)
        shader.inputs["Emission Strength"].default_value = glow
    return m


def mesh(name, shape, mat):
    m = bpy.data.meshes.new(name)
    m.from_pydata([Vector(v) for v in shape[0]], [], shape[1])
    m.materials.append(mat)
    m.validate()
    m.update()
    return m


def softened(data, radius):
    """the same piece with every sharp edge rounded"""
    o = add("soft", data)
    soft = o.modifiers.new("round", "BEVEL")
    soft.width, soft.segments, soft.limit_method, soft.angle_limit = radius, 3, "ANGLE", math.radians(35)
    bpy.context.view_layer.update()
    result = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    return result


def add(name, data, matrix=None, parent=None):
    o = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(o)
    if parent:
        o.parent = parent
    if matrix is not None:
        o.matrix_basis = matrix
    return o


def both(name, one, two, mat, base=None, how="INTERSECT"):
    """INTERSECT: the body two outlines share, a cap seen from the front and the side. DIFFERENCE: base without two."""
    a, b = add(name + " a", base or mesh(name, one, mat)), add(name + " b", mesh(name + " b", two, mat))
    cut = a.modifiers.new("cut", "BOOLEAN")
    cut.operation, cut.object, cut.solver = how, b, "EXACT"
    bpy.context.view_layer.update()
    result = bpy.data.meshes.new_from_object(a.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    result.name = name
    for o in (a, b):
        bpy.data.objects.remove(o)
    return result


# ---- the printed artwork, drawn at its measured places -------------------------------------------------------------------------
class Artwork:
    def __init__(self, w, d, ground, flip):
        self.image = Image.new("RGBA", (round(w * PX), round(d * PX)), ground or (0, 0, 0, 0))
        self.draw, self.flip, self.d = ImageDraw.Draw(self.image), flip, d

    def at(self, x, y):
        return (x * PX, ((self.d - y) if self.flip else y) * PX)

    def rect(self, r):
        (x0, y0), (x1, y1) = self.at(r[0], r[1]), self.at(r[2], r[3])
        return [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)]

    def text(self, words, r, color):
        words, (x0, y0, x1, y1) = str(words), self.rect(r)
        path = next((f for f in (FONTS if words.isascii() else SYMBOLS) if Path(f).exists()), None)
        if not path or not words.strip() or x1 - x0 < 1 or y1 - y0 < 1:
            return
        font = ImageFont.truetype(path, 160)
        a, b, c, e = font.getbbox(words)
        mask = Image.new("L", (c - a, e - b))
        ImageDraw.Draw(mask).text((-a, -b), words, 255, font=font)
        mask = mask.resize((max(1, round(x1 - x0)), max(1, round(y1 - y0))), Image.LANCZOS)
        self.image.paste(Image.new("RGBA", mask.size, color), (round(x0), round(y0)), mask)

    def round_text(self, f, color):
        """letters that stand on a circle: their foot lies at r_mm; reads "from outside" turns their tops to the middle;
        reads "upright at 270" is for the figures of a dial: middle at r_mm, each upright once it is turned to that place"""
        words, tall, r = str(f["text"]), f["size_mm"], f["r_mm"]
        path = next((q for q in FONTS if Path(q).exists()), None)
        if not path or not words.strip():
            return
        font, out = ImageFont.truetype(path, 160), 0 if "outside" in str(f.get("reads")) else 1
        upright = re.search(r"upright at (-?\d+)", str(f.get("reads")))
        cap = font.getbbox("H")
        wide = [font.getlength(c) * tall / (cap[3] - cap[1]) for c in words]
        a0, a1, mid = f["from_deg"], f["to_deg"], r if upright else r + tall / 2 * (1 if out else -1)
        room = math.radians(abs(a1 - a0)) * mid
        squeeze, at = min(1.0, room / sum(wide)), 0.0
        for c, w in zip(words, wide):
            a = a0 + (a1 - a0) * (at + w / 2) / sum(wide)
            at += w
            box, size = font.getbbox(c), 160 / (cap[3] - cap[1]) * tall * PX / 160
            if box[2] <= box[0]:
                continue
            glyph = Image.new("L", (box[2] - box[0] + 8, cap[3] - cap[1] + 80))
            ImageDraw.Draw(glyph).text((4 - box[0], 40 - cap[1]), c, 255, font=font)
            glyph = glyph.resize((max(1, round(glyph.width * size * squeeze)), max(1, round(glyph.height * size))), Image.LANCZOS)
            turned = a - int(upright[1]) if upright else a if out else a + 180
            glyph = glyph.rotate(-turned, expand=True, resample=Image.BICUBIC)
            u, v = self.at(f["centre"][0] + mid * math.sin(math.radians(a)), f["centre"][1] - mid * math.cos(math.radians(a)))
            self.image.paste(
                Image.new("RGBA", glyph.size, color), (round(u - glyph.width / 2), round(v - glyph.height / 2)), glyph
            )

    def ring(self, centre, r, a0, a1, w0, w1, color):
        for a in np.arange(a0, a1 + 0.25, 0.5):
            w = w0 + (w1 - w0) * (a - a0) / max(1e-6, a1 - a0)
            x, y = centre[0] + r * math.sin(math.radians(a)), centre[1] + (1 if self.flip else -1) * r * math.cos(math.radians(a))
            self.dot(x, y, w, color)

    def dot(self, x, y, dia, color):
        u, v = self.at(x, y)
        self.draw.ellipse([u - dia * PX / 2, v - dia * PX / 2, u + dia * PX / 2, v + dia * PX / 2], fill=color)

    def line(self, points, width, color):
        if len(points) == 2 and points[0] != points[1]:  # exact width also for thin lines
            (x0, y0), (x1, y1) = [self.at(*p) for p in points]
            m = width * PX / 2 / math.hypot(x1 - x0, y1 - y0)
            u, v = -(y1 - y0) * m, (x1 - x0) * m
            self.draw.polygon([(x0 + u, y0 + v), (x1 + u, y1 + v), (x1 - u, y1 - v), (x0 - u, y0 - v)], fill=color)
            return
        self.draw.line([self.at(*p) for p in points], fill=color, width=max(1, round(width * PX)), joint="curve")

    def add(self, f):
        kind, r, color = f["kind"], f.get("rect"), hexes(f.get("color") or "#e6e6e6")[0]
        if kind == "printed_ticks":
            self.ticks(f, color)
        elif kind == "printed_icon" and f.get("outline"):
            self.draw.polygon([self.at(*p) for p in f["outline"]], fill=color)
        elif kind == "printed_text":
            self.text(f["text"], r, color)
        elif kind in ("printed_box", "printed_fill"):
            radius = (0.2 if f.get("corner_r") is None else f["corner_r"]) * PX
            self.draw.rounded_rectangle(self.rect(r), radius, fill=color)
            if f.get("inner"):
                self.draw.rectangle(self.rect(f["inner"]), fill="#101012")
            if f.get("text"):
                q = f["inner"][3] if f.get("inner") else r[1]
                hgt = abs(r[3] - q)
                word = min(0.8 * (r[2] - r[0]), 0.62 * hgt * 0.72 * len(str(f["text"])))
                mid = (r[0] + r[2]) / 2
                self.text(
                    f["text"],
                    [mid - word / 2, q + 0.22 * hgt, mid + word / 2, r[3] - 0.22 * hgt],
                    f.get("text_color") or "#121212",
                )
        elif kind == "printed_arc_text" and f.get("centre"):
            self.round_text(f, color)
        elif kind == "printed_icon" and r:  # only the place and size of a small sign: a screen on its foot
            x0, y0, x1, y1 = r
            low, up = (y0, y1) if self.flip else (y1, y0)
            foot = low + (up - low) * 0.25
            self.line([(x0, foot), (x0, up), (x1, up), (x1, foot), (x0, foot)], 0.25, color)
            self.line([(x0, low), (x1, low)], 0.25, color)
        elif kind == "printed_frame":
            wide = f.get("line_mm") or 0.4
            for a, b in f.get("lower_pieces") or [[r[0], r[2]]]:
                self.line([(a, r[3]), (b, r[3])], wide, color)
            x = r[0]
            for a, b in list(f.get("gaps_top") or []) + [[r[2], r[2]]]:
                self.line([(x, r[1]), (a, r[1])], wide, color)
                x = b
            for x in (r[0], r[2]):
                self.line([(x, r[1]), (x, r[3])], wide, color)
        elif kind == "printed_dots":
            points = [tuple(p) for p in f.get("points") or []]
            up = 1 if self.flip else -1
            turn = lambda a, q: (
                f["centre"][0] + q * math.sin(math.radians(a)),
                f["centre"][1] + up * q * math.cos(math.radians(a)),
            )
            points += [turn(a, f["r_mm"]) for a in f.get("angles_deg") or []]
            for x, y in points:
                self.dot(x, y, f["dot_mm"], color)
            dash = f.get("end_dashes") or {}
            for a in dash.get("angles_deg") or []:
                self.line([turn(a, dash["r0"]), turn(a, dash["r1"])], dash.get("w") or 0.5, color)
        elif kind == "printed_arc" and f.get("centre"):
            for q in f["arcs"]:
                w0, w1 = q.get("w0") or f.get("w_centre") or 0.5, q.get("w1") or f.get("w_ends") or 0.5
                if q["a1"] <= 0 and "w0" not in q:
                    w0, w1 = w1, w0
                radius = f["r_inner"] + max(w0, w1) / 2 if f.get("r_inner") else f["r_outer"] - max(w0, w1) / 2
                self.ring(f["centre"], radius, q["a0"], q["a1"], w0, w1, color)
        elif kind in ("printed_lines", "printed_line"):
            if f.get("points"):
                self.line(f["points"], f.get("line_mm") or 0.4, color)
            elif r:
                self.draw.rectangle(self.rect(r), fill=color)
        elif kind == "recess" and r:
            self.draw.rounded_rectangle(self.rect(r), (f.get("corner_r") or 0.4) * PX, fill="#040404")

    def add_uv(self, f):
        """a print of a tilted plate: its own coordinates take the place of the plan view"""
        g = dict(f, rect=f["uv"])
        for plan_key, own in (("centre", "centre_uv"), ("points", "points_uv"), ("outline", "outline_uv")):
            if f.get(own):
                g[plan_key] = f[own]
        self.add(g)

    def ticks(self, f, color):
        (cx, cy), up = f["centre"], 1 if self.flip else -1
        for a, wide in f["marks"]:
            s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
            self.line([(cx + f["r0"] * s, cy + up * f["r0"] * c), (cx + f["r1"] * s, cy + up * f["r1"] * c)], wide, color)

    def scale(self, c):
        s, slot = c.get("scale") or {}, c.get("slot") or {}
        s = s if isinstance(s, dict) else {}
        if not s.get("ticks") or "x0" not in s or not slot:
            return
        count = s["ticks"]
        for i in range(count):
            u = i / max(1, count - 1)
            major = i % (s.get("major_every") or count - 1 or 1) == 0
            wide = (s.get("major_line_mm") or 0.9) if major else (s.get("line_mm") or 0.4)
            if "y" in slot:
                x = s["x0"] + u * (s["x1"] - s["x0"])
                self.line([(x, s["y0"]), (x, s["y1"])], wide, "#d8d8d8")
            else:
                y = s["y0"] + u * (s["y1"] - s["y0"])
                self.line([(s["x0"], y), (s["x1"], y)], wide, "#d8d8d8")


# ---- one mesh for each part ------------------------------------------------------------------------------------------------------
def lit_colours(p):
    """what changes when the lamp of a piece is on: the pale core glows, clear plastic takes the colour of the rim"""
    light = p.get("light") or {}
    main, rim = hexes(light.get("core") or light.get("colour"))[0], hexes(light.get("edge") or light.get("colour"))[0]
    return main, rim


def part_mesh(p, dossier, lit=False):
    size = {k: v for k, v in (p.get("size") or {}).items() if k != "cap"}
    size.update((p.get("size") or {}).get("cap") or {})
    get = lambda *names: next((number(size[n]) for n in names if n in size and number(size[n]) is not None), None)
    dims = lambda *names: next((number(p["dims"][n]) for n in names if n in (p.get("dims") or {})), None)
    w, d, dia = get("w"), get("d", "hgt"), get("skirt_dia", "dia")
    h = get("h", "protrude") or 0.6
    f, colors, look = p.get("profile") or {}, hexes(p.get("colour")), p.get("look") or {}
    metal = 0.8 if re.search(r"metal|steel|nickel|chrome|alumin|spun", f"{p.get('material')} {p.get('finish')}".lower()) else 0.0
    glow = 0.35 if p.get("light") else 0.0
    if p["kind"] in ("lens", "display", "screen"):
        glow = 0.0
    elif p.get("light"):
        colors = hexes((p["light"] or {}).get("colour")) if hexes((p["light"] or {}).get("colour"))[0] != "#1a1a1c" else colors
    see_through = 0.35 if look.get("type") == "led_meter" else 1.0
    mat = material(colors[0], glow=glow, metal=metal, rough=0.34 if metal else 0.45, alpha=see_through)
    white = lambda *a, y=0.0: mesh("mark", shifted(box(*a), y), material("#efefef", rough=0.5))
    if f.get("solids"):
        made = []
        for q in f["solids"]:
            code = hexes(q.get("colour") or p.get("colour"))[0]
            shiny = metal if not q.get("colour") else 0.8 if q.get("metal") else 0.0
            glow, alpha = q.get("glow") or 0.0, q.get("alpha") or 1.0
            if lit and code != "#101113" and not q.get("cut"):
                main, rim = lit_colours(p)
                see = alpha < 0.5
                code, glow, alpha = (rim, 0.55, 0.6) if see else (main, 1.0, 1.0)
            paint = material(code, glow=glow, metal=shiny, rough=0.34 if shiny else 0.45, alpha=alpha)
            if q.get("cut"):
                made = [both(p["id"], None, solid(q), paint, m, "DIFFERENCE") for m in made]
            else:
                made.append(mesh(p["id"], solid(q), paint))
                for other in [q["within"]] if isinstance(q.get("within"), dict) else q.get("within") or []:
                    made[-1] = both(p["id"], None, solid(other), paint, made[-1], "INTERSECT")
                if q.get("round"):
                    made[-1] = softened(made[-1], q["round"])
        if f.get("dots"):
            made.append(mesh("dots", dots(f["dots"]), material(hexes(look.get("dot_color") or "#d8d8da")[0], rough=0.4)))
        whole = made[0]
        for m in made[1:]:
            whole = join(p["id"], whole, m)
        return whole
    if f.get("inset"):
        return mesh(p["id"], stepped(w, d, number(size.get("corner_r")) or dims("corner_r") or 0.0, f["inset"]), mat)
    if f.get("xy"):
        return mesh(p["id"], plan(f["xy"], f.get("holes"), h), mat)
    if f.get("path"):
        return mesh(p["id"], tube([(x, -y, z) for x, y, z in f["path"]], number(f.get("dia")) or dia), mat)
    if f.get("rz"):
        made = mesh(p["id"], lathe(f["rz"]), mat)
        if f.get("dots"):
            code = hexes(look.get("dot_color") or "#d8d8da")[0]
            made = join(p["id"], made, mesh("dots", dots(f["dots"]), material(code, rough=0.4)))
        if dims("pointer_w") and dims("pointer_len"):
            long, top = dims("pointer_len"), max(z for _, z in f["rz"])
            edge = max(r for r, z in f["rz"] if z > top - 0.1)
            made = join(
                p["id"],
                made,
                white(
                    dims("pointer_w"),
                    long,
                    0.3 + (dims("pointer_rises_above_cap") or 0.1),
                    0.1,
                    0,
                    top - 0.3,
                    y=edge + 0.4 - long / 2,
                ),
            )
        return made
    if f.get("wide") and f.get("narrow") or f.get("pts") and p["kind"] != "chassis":
        if f.get("pts"):
            made = mesh(p["id"], prism(f["pts"], d, True), mat)
        else:
            made = both(p["id"], prism(f["wide"], 2 * d, True), prism(f["narrow"], 2 * w, False), mat)
        lines = [v for v in (dims("line_w"), dims("line_d")) if v]
        if size.get("line") and lines:
            top = max(v.co.z for v in made.vertices)
            made = join(p["id"], made, white(0.84 * w, min(lines), 0.4 + (dims("line_h") or 0.05), 0.1, 0, top - 0.4))
        return made
    if dia:
        made = mesh(p["id"], cylinder(dia, h, dims("top_bevel", "bevel") or 0.3), mat)
        disc = dims("top_print_dia") if p.get("light") else None
        if disc:
            made = join(
                p["id"], made, mesh("disc", cylinder(min(disc, dia - 1), 0.12, 0.03, h - 0.08), material("#0d0d0f", rough=0.3))
            )
        return made
    if w and d:
        shape = box(w, d, h, number(size.get("corner_r")) or dims("corner_r") or 0.5, dims("top_bevel", "bevel") or 0.3)
        made = mesh(p["id"], shape, mat)
        if "framed" in str(look.get("style")) and min(w, d) > 3:
            inset = 0.9
            extra = mesh("inset", box(w - 2 * inset, d - 2 * inset, 0.12, 0.3, 0.03, h - 0.08), material("#0d0d0f", rough=0.3))
            made = join(p["id"], made, extra)
        return made
    return None


def join(name, a, b):
    count = len(a.vertices)
    data = bpy.data.meshes.new(name)
    data.from_pydata(
        [v.co for v in a.vertices] + [v.co for v in b.vertices],
        [],
        [tuple(p.vertices) for p in a.polygons] + [tuple(i + count for i in p.vertices) for p in b.polygons],
    )
    for m in list(a.materials) + list(b.materials):
        data.materials.append(m)
    kinds = [q.material_index for q in a.polygons] + [q.material_index + len(a.materials) for q in b.polygons]
    for poly, kind in zip(data.polygons, kinds):
        poly.material_index = kind
    data.update()
    return data


def cover(p, holes, dossier, art, W, D):
    """the top cover: a flat plate with every slot and opening cut through"""
    curve = bpy.data.curves.new(p["id"], "CURVE")
    h = number(p["size"].get("h")) or 2.0
    curve.dimensions, curve.fill_mode, curve.extrude = "2D", "BOTH", h / 2
    corner = number((dossier["body"].get("silhouette_top") or {}).get("corner_radius_mm")) or 1.0
    wide, deep = number(p["size"].get("w")) or W, number(p["size"].get("d")) or D
    for points in [rounded(wide, deep, corner)] + holes:
        line = curve.splines.new("POLY")
        line.points.add(len(points) - 1)
        for point, (x, y) in zip(line.points, points):
            point.co = (x, y, 0, 1)
        line.use_cyclic_u = True
    o = add("plate", curve)
    bpy.context.view_layer.update()
    data = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    data.transform(Matrix.Translation((0, 0, h / 2)))
    while data.uv_layers:
        data.uv_layers.remove(data.uv_layers[0])
    uv = data.uv_layers.new(name="print")
    for loop in data.loops:
        x, y, _ = data.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = (x / W + 0.5, y / D + 0.5)
    data.materials.clear()
    data.materials.append(material("#1b1b1d", image=art, rough=0.4))
    return data


FACES = {  # columns: right, up and outward of a piece as seen by someone who looks at that side
    "top": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "bottom": ((1, 0, 0), (0, -1, 0), (0, 0, -1)),
    "front": ((1, 0, 0), (0, 0, 1), (0, -1, 0)),
    "rear": ((-1, 0, 0), (0, 0, 1), (0, 1, 0)),
    "left": ((0, -1, 0), (0, 0, 1), (-1, 0, 0)),
    "right": ((0, 1, 0), (0, 0, 1), (1, 0, 0)),
}


def turned(face, at):
    m = Matrix([list(v) + [0] for v in FACES[face]] + [[0, 0, 0, 1]]).transposed()
    m.translation = at
    return m


def hole(item, W, D):
    """outlines cut through the cover for one placed piece"""
    place = lambda pts, x, y: [(u + x - W / 2, v + D / 2 - y) for u, v in pts]
    s, o = item.get("slot"), item.get("opening")
    if (item.get("face") or "top") != "top" or item.get("axis"):
        return
    if s and "y0" in s:
        yield place(rounded(s["w"], s["y1"] - s["y0"], 0.3), s["x"], (s["y0"] + s["y1"]) / 2)
    elif s and "x0" in s:
        yield place(rounded(s["x1"] - s["x0"], s["w"], 0.3), (s["x0"] + s["x1"]) / 2, s["y"])
    if o and o.get("dia"):
        yield place(rounded(o["dia"], o["dia"], o["dia"] / 2 - 2e-3, 12), item["x"], item["y"])
    elif o and o.get("w") and o.get("d"):
        yield place(rounded(o["w"], o["d"], o.get("corner_r") or 0.5), item["x"], item["y"])


def plate_matrix(q, W, D, h=0.0):
    """the place of a tilted plate: x to the right, y up the plate, z out of it; its origin is the rear left corner"""
    turn = lambda v: Vector((v[0], -v[1], v[2]))
    u, v, n = turn(q["u_axis"]), turn(q["v_axis"]), turn(q["normal"])
    o = Vector((q["origin_mm"][0] - W / 2, D / 2 - q["origin_mm"][1], q["origin_mm"][2])) + n * h
    m = Matrix((u, -v, n)).transposed().to_4x4()
    m.translation = o
    return m


def plate_film(name, sheet, wide, deep, where, out, root):
    path = out / f"{name}.png"
    sheet.image.save(path)
    data = bpy.data.meshes.new(name)
    data.from_pydata([(0, -deep, 0), (wide, -deep, 0), (wide, 0, 0), (0, 0, 0)], [], [(0, 1, 2, 3)])
    uv = data.uv_layers.new(name="print")
    for loop, at in zip(data.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[loop.index].uv = at
    data.materials.append(material("#e9e9e7", image=path, rough=0.5))
    add(name, data, where, root)


def wall_film(name, sheet, W, D, H, low, high, out, root):
    """the print of the rear wall, which may lean: low and high = (y, z) of its lower and upper edge"""
    path = out / f"{name}.png"
    sheet.image.save(path)
    data = bpy.data.meshes.new(name)
    corners = [(-W / 2, low), (W / 2, low), (W / 2, high), (-W / 2, high)]
    data.from_pydata([(x, D / 2 - y, z) for x, (y, z) in corners], [], [(3, 2, 1, 0)])
    uv = data.uv_layers.new(name="print")
    for loop in data.loops:
        v = data.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = (v.x / W + 0.5, v.z / H)
    data.materials.append(material("#e9e9e7", image=path, rough=0.5))
    add(name, data, None, root)


def lit_marks(item, piece, c):
    """glowing bars of a display, blocks of a meter, letters on a key: meshes in the piece's own axes, y already turned to Blender's"""
    light, shows = piece.get("light") or {}, str(item.get("shows") or "")
    glow = material(hexes(light.get("colour"))[0], glow=1.0) if light else None
    points, faces = [], []

    def tile(outline, z):
        base = len(points)
        points.extend((x, -y, z) for x, y in outline)
        faces.append(tuple(range(base, base + len(outline))))

    if shows and light.get("segments"):
        for digit, bars in zip(shows, light["segments"]):
            for bar in light["shows"].get(digit, ""):
                tile(bars[bar], 0.05)
    n = c.get("lit_blocks")
    if n:
        led = c["leds"]
        for k in range(led["count"] - n, led["count"]):
            y, w, d = c["leds"]["first_v"] + k * led["pitch"], led["w"] / 2, led["d"] / 2
            tile([(-w, y - d), (w, y - d), (w, y + d), (-w, y + d)], 0.05)
        glow = material(led["colors"][-1], glow=1.0)
    if points:
        data = bpy.data.meshes.new("lit")
        data.from_pydata(points, [], faces)
        data.materials.append(glow)
        data.validate()
        for q in data.polygons:
            if q.normal.z < 0:
                q.flip()
        yield data
    for t in c.get("letter_places") or []:
        curve = bpy.data.curves.new("letter " + t["text"], "FONT")
        path = next((q for q in FONTS if Path(q).exists()), None)
        if path:
            curve.font = bpy.data.fonts.load(path, check_existing=True)
        curve.body, curve.align_x, curve.align_y = t["text"], "CENTER", "CENTER"
        probe = bpy.data.objects.new("probe", curve)
        bpy.context.collection.objects.link(probe)
        bpy.context.view_layer.update()
        data = bpy.data.meshes.new_from_object(probe.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(probe)
        data.name = "letter " + t["text"]
        xs, ys = [v.co.x for v in data.vertices], [v.co.y for v in data.vertices]
        kx, ky = t["w"] / (max(xs) - min(xs)), t["h"] / (max(ys) - min(ys))
        for v in data.vertices:
            x = (v.co.x - (max(xs) + min(xs)) / 2) * kx
            v.co = (x + t["x"], (v.co.y - (max(ys) + min(ys)) / 2) * ky - t["y"], t["z"] + x * x / 70 + 0.03)
        data.materials.clear()
        on = c.get("letters_lit")
        data.materials.append(material(t["colour_lit"] if on and t.get("colour_lit") else t["colour"], glow=0.9 if on else 0.0))
        yield data


def lights(size):
    world = bpy.data.worlds.new("World")
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.8, 0.82, 0.85, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.55
    for x, y, z, power, wide in ((-0.7, 0.9, 1.6, 6.0, 1.2), (1.1, -0.4, 1.4, 3.2, 0.9)):
        lamp = bpy.data.lights.new("Area", "AREA")
        lamp.energy, lamp.size = power * size * size, wide * size
        o = add("Area", lamp)
        o.location = (x * size, y * size, z * size)
        o.rotation_euler = (Vector((0, 0, 0)) - o.location).to_track_quat("-Z", "Y").to_euler()


def camera(rows, key, size):
    data = bpy.data.cameras.new("Camera")
    data.clip_end, data.clip_start = 1e5, 1.0
    o = add("Camera", data)
    scene = bpy.context.scene
    scene.camera = o
    row = next((r for r in rows if r["source"] == key), None) if key else None
    if row:
        wide, high = row["frame"]
        turn = np.array(row["rotation"])
        m = Matrix([[*turn[0], 0], [*(-turn[1]), 0], [*(-turn[2]), 0], [0, 0, 0, 1]]).transposed()
        m.translation = row["camera_position_mm"]
        o.matrix_world = m
        data.sensor_fit, data.sensor_width = "HORIZONTAL", 36
        data.lens = row["focal_px"] * 36 / wide
        cx, cy = row["centre_px"]
        data.shift_x, data.shift_y = -(cx - wide / 2) / wide, (cy - high / 2) / wide
        k = min(1, 1600 / wide)
        scene.render.resolution_x, scene.render.resolution_y = round(wide * k), round(high * k)
        return
    data.lens = 60
    o.location = (0.55 * size, -1.75 * size, 1.45 * size)
    o.rotation_euler = (Vector((0, 0, 0)) - o.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.resolution_x, scene.render.resolution_y = 1600, 1000


# ---- the maker's picture under it ------------------------------------------------------------------------------------------------
def best_camera(rows):
    """the largest solved picture that is not taken from straight above; the smaller error decides between equals"""
    rows = [r for r in rows if r.get("rotation")]
    straight = lambda r: abs(r["camera_position_mm"][0]) + abs(r["camera_position_mm"][1]) < 200
    rows.sort(key=lambda r: (straight(r), -min(r["frame"][0], 1600), r.get("test_mm") or r.get("solve_mm") or 9))
    return rows[0]["source"] if rows else None


def unstamped(raw):
    """The file without the credentials block that shared storage adds to pictures, so that its checksum is the original's."""
    if raw[:8] == b"\x89PNG\r\n\x1a\n":
        out, i = [raw[:8]], 8
        while i + 12 <= len(raw):
            size, kind = struct.unpack(">I4s", raw[i : i + 8])
            if kind != b"caBX":
                out.append(raw[i : i + 12 + size])
            i += 12 + size
        return b"".join(out)
    if raw[:2] == b"\xff\xd8":
        out, i = [raw[:2]], 2
        while i + 4 <= len(raw) and raw[i] == 255 and raw[i + 1] != 0xDA:
            size = struct.unpack(">H", raw[i + 2 : i + 4])[0]
            if raw[i + 1] != 0xEB:
                out.append(raw[i : i + 2 + size])
            i += 2 + size
        return b"".join(out + [raw[i:]])
    return raw


def private_picture(folder, row):
    kinds = (".jpg", ".jpeg", ".png", ".webp", ".avif")
    files = [f for f in sorted(Path(folder).rglob("*")) if f.suffix.lower() in kinds and "overlays" not in f.parts]
    digest = lambda data: hashlib.sha256(data).hexdigest()
    for f in files:
        data = f.read_bytes()
        if row.get("sha256") in (digest(data), digest(unstamped(data))):
            return f
    name = Path((row.get("url") or "").split("?")[0]).stem
    return next((f for f in files if len(name) > 5 and name in f.name), None)


def overlay(render, row, folder, target):
    white = lambda im: Image.alpha_composite(Image.new("RGBA", im.size, "white"), im.convert("RGBA")).convert("RGB")
    ours, picture = white(Image.open(render)), private_picture(folder, row)
    if not picture:
        ours.save(target, quality=88)
        return f"the picture of {row['source']} is not in {folder}, only our side is saved"
    theirs, (wide, high) = white(Image.open(picture)), row["frame"]
    if abs(theirs.width / theirs.height - wide / high) > 0.01:
        board = Image.new("RGB", (wide, high), "white")
        board.paste(theirs, (0, 0))
        theirs = board
    theirs = theirs.resize(ours.size, Image.LANCZOS)
    sheet = Image.new("RGB", (ours.width, 3 * ours.height))
    for i, im in enumerate((ours, theirs, Image.blend(ours, theirs, 0.5))):
        sheet.paste(im, (0, i * ours.height))
    sheet.save(target, quality=88)
    return f"overlay with {row['source']}: {target}"


def main():
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    option = lambda name, default=None: args[args.index(name) + 1] if name in args else default
    folder, out, start = Path(args[0]).resolve(), Path(args[1]).resolve(), time.time()
    out.mkdir(parents=True, exist_ok=True)
    read = lambda name: json.loads((folder / name).read_text(encoding="utf-8"))
    dossier, parts, items, cameras = (
        read("dossier.json"),
        read("parts.json")["parts"],
        read("assembly.json"),
        read("references.json"),
    )
    W, D = items["size_mm"]
    H, name = items["top_face_z"], dossier["id"]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.scale_length = 0.001
    ground = hexes(((dossier["body"].get("engine") or {}).get("top_color")) or "#1b1b1d")[0]
    art, raised = {}, {}
    for face, across in (("top", (W, D)), ("rear", (W, H)), ("front", (W, H))):
        panel = dossier.get(face + "_panel") or {}
        prints = panel.get("panels_and_prints") or panel.get("prints") or []
        sheet = Artwork(*across, ground if face == "top" else None, face != "top")
        for module in (dossier["body"].get("engine") or {}).get("modules") or dossier["body"].get("modules") or []:
            if face == "top" and module.get("color") and module.get("x"):
                sheet.draw.rectangle(sheet.rect([module["x"][0], 0, module["x"][1], D]), fill=module["color"])
        order = {"printed_box": 0, "printed_fill": 0, "recess": 1}
        for f in sorted(prints, key=lambda f: order.get(f["kind"], 2)):
            if face == "top" and f.get("level"):  # printed on a piece that stands above the top face
                level = round(number(f["level"]), 2)
                raised.setdefault(level, Artwork(W, D, None, False)).add(f)
            else:
                sheet.add(f)
        for c in panel.get("controls") or []:
            sheet.scale(c)
        art[face] = out / f"{name}-print-{face}.png"
        sheet.image.save(art[face])
    catalog, meshes, faults, holes = {p["id"]: p for p in parts}, {}, [], []
    for item in items["instances"]:
        holes += list(hole(item, W, D))
    for key, p in catalog.items():
        outline = (p.get("profile") or {}).get("pts")
        if (
            p["kind"] == "plate"
            and "cover" in key + p.get("name", "").lower()
            and not any(k.startswith("cover:") for k in meshes)
        ):
            meshes[key] = cover(p, holes, dossier, art["top"], W, D)
        elif p["kind"] == "chassis" and outline:
            top = number(p["size"].get("d")) or D
            mid = [(x - (max(q[0] for q in outline) + min(q[0] for q in outline)) / 2, z) for x, z in outline]
            paint = material(hexes(p.get("colour"))[0], rough=0.6)
            pocket = [number((p.get("dims") or {}).get("pocket_" + n)) for n in ("w", "d", "depth")]
            meshes[key] = mesh(key, prism(mid, top, True), paint)
            if all(pocket):
                meshes[key] = both(
                    key,
                    None,
                    box(pocket[0], pocket[1], 50, 0.5, 0, max(z for _, z in mid) - pocket[2]),
                    paint,
                    meshes[key],
                    "DIFFERENCE",
                )
        else:
            meshes[key] = part_mesh(p, dossier)
        if not meshes[key]:
            faults.append(f"{key}: no shape can be made from its sizes")
    top = dossier.get("top_panel") or {}
    on_pieces = [f for f in top.get("panels_and_prints") or top.get("prints") or [] if f.get("level") and f.get("rect")]
    root = add(name, None)
    controls = {
        c["id"]: c
        for f in ("top", "front", "rear", "left", "right")
        for c in (dossier.get(f + "_panel") or {}).get("controls") or []
    }
    for item in items["instances"]:
        data, face = meshes.get(item["part"]), item.get("face") or "top"
        piece = catalog[item["part"]]
        if item.get("lit") and piece["kind"] in ("button", "lens", "lamp"):
            if ("lit", item["part"]) not in meshes:
                meshes["lit", item["part"]] = part_mesh(piece, dossier, True)
            data = meshes["lit", item["part"]]
        if not data or item.get("shown") is False and "--all" not in sys.argv:
            continue
        x, y, z = item["x"] - W / 2, D / 2 - item["y"], item["z"]
        where = turned(face, (x, y, z))
        if item.get("axis"):
            where = Matrix.Translation((x, y, z)) @ aim(item["axis"]).to_4x4()
        o = add(item["id"], data, where, root)
        o["part"], o["known"] = item["part"], item.get("c") or ""
        if item.get("rot_deg") is not None:
            o.matrix_basis = o.matrix_basis @ Matrix.Rotation(math.radians(-item["rot_deg"]), 4, "Z")
        c = controls.get(item["id"]) or {}
        for extra in lit_marks(item, piece, c):
            add(item["id"] + " " + extra.name, extra, where, root)
        if c.get("orientation") == "horizontal":
            o.matrix_basis = o.matrix_basis @ Matrix.Rotation(math.pi / 2, 4, "Z")
        for u in (c.get("leds") or {}).get("columns") or []:
            led = c["leds"]
            deep = number((catalog[item["part"]].get("dims") or {}).get("leds_below_window_top")) or 0.3
            for i in range(led.get("count") or 0):
                if led.get("w") and led.get("d") and led.get("pitch"):
                    code = (led.get("colors") or ["#58c43c"])[min(i, len(led.get("colors") or [1]) - 1)]
                    cell = mesh("led", box(led["w"], led["d"], 0.05), material(code, glow=1.0))
                    add(
                        f"{item['id']} led",
                        cell,
                        turned("top", (u - W / 2, D / 2 - led["y0"] - i * led["pitch"], z + (c.get("h") or 0) - deep)),
                        root,
                    )
        if c.get("cap_icon") == "play_pause":
            c["cap_text"] = ">/II"
        printed = any(
            f.get("text")
            and abs(f["rect"][0] + f["rect"][2] - 2 * item["x"]) < 12
            and abs(f["rect"][1] + f["rect"][3] - 2 * item["y"]) < 12
            for f in on_pieces
        )
        if c.get("cap_text") and face == "top" and not printed:
            curve = bpy.data.curves.new(item["id"] + " text", "FONT")
            curve.body, curve.align_x, curve.align_y, curve.extrude = str(c["cap_text"]), "CENTER", "CENTER", 0.01
            curve.materials.append(material(hexes(c.get("light") or "#e6e6e6")[0], glow=1.0))
            t = add(item["id"] + " text", curve, None, root)
            bpy.context.view_layer.update()
            room = 0.72 * (c.get("w") or c.get("dia") or 8)
            k = min(room / max(1e-3, t.dimensions.x), 0.5 * (c.get("d") or c.get("dia") or 8) / max(1e-3, t.dimensions.y))
            t.matrix_basis = Matrix.Translation((x, y, z + (c.get("h") or 1) + 0.1)) @ Matrix.Scale(k, 4)
    for face, y in (("front", -D / 2 - 0.06),):
        if (dossier.get(face + "_panel") or {}).get("prints"):
            sheet = bpy.data.meshes.new("print " + face)
            around = [(-W / 2, 0, 0), (W / 2, 0, 0), (W / 2, 0, H), (-W / 2, 0, H)]
            sheet.from_pydata(around, [], [(3, 2, 1, 0) if face == "rear" else (0, 1, 2, 3)])
            uv = sheet.uv_layers.new(name="print")
            for loop in sheet.loops:
                v = sheet.vertices[loop.vertex_index].co
                uv.data[loop.index].uv = (v.x / W + 0.5, v.z / H)
            sheet.materials.append(material("#121213", image=art[face], rough=0.5))
            add("print " + face, sheet, None, root).location = (0, y, 0)
    for level, sheet in raised.items():
        path = out / f"{name}-print-level-{level:g}.png"
        sheet.image.save(path)
        film = bpy.data.meshes.new(f"print {level:g}")
        u0, v0, u1, v1 = [q / PX for q in sheet.image.getbbox() or (0, 0, 1, 1)]
        x0, x1, y0, y1 = u0 - W / 2, u1 - W / 2, D / 2 - v1, D / 2 - v0
        film.from_pydata([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], [], [(0, 1, 2, 3)])
        uv = film.uv_layers.new(name="print")
        for loop in film.loops:
            v = film.vertices[loop.vertex_index].co
            uv.data[loop.index].uv = (v.x / W + 0.5, v.y / D + 0.5)
        film.materials.append(material("#121214", image=path, rough=0.5))
        add(film.name, film, None, root).location = (0, 0, H + level + 0.05)
    top_prints = top.get("panels_and_prints") or []
    for key, q in items.get("faces", {}).items():
        own = [f for f in top_prints if f.get("on") == key and f["kind"] != "brand_mark"]
        if not isinstance(q, dict) or not own:
            continue
        wide, deep = q["size_uv_mm"]
        sheet = Artwork(wide, deep, None, False)
        for f in sorted(own, key=lambda f: {"printed_line": 0, "printed_box": 1, "printed_fill": 1}.get(f["kind"], 2)):
            sheet.add_uv(f)
        plate_film(f"{name}-print-{key}", sheet, wide, deep, plate_matrix(q, W, D, 0.03), out, root)
    rear = dossier.get("rear_panel") or {}
    zones = {}
    for f in rear.get("prints") or []:
        if f["kind"] != "brand_mark":
            zones.setdefault((f.get("wall_y") or 0) > 10, []).append(f)
    outline = dossier["body"]["outline_yz"]["points"]
    for deep_in, own in zones.items():
        sheet = Artwork(W, H, None, True)
        for f in own:
            sheet.add(f)
        if deep_in:
            y0 = y1 = own[0]["wall_y"] - 0.06
            z0, z1 = 0.0, H
        else:
            (y1, z1), (y0, z0) = outline[5], outline[6]
            y0, y1 = y0 - 0.06, y1 - 0.06
            y0, z0 = y0 - (y1 - y0) * z0 / (z1 - z0), 0.0
        wall_film(f"{name}-print-{'niche' if deep_in else 'wall'}", sheet, W, D, H, (y0, z0), (y1, z1), out, root)
    size = max(W, D)
    lights(size)
    view = option("--camera")
    view = best_camera(cameras) if view == "auto" else view
    camera(cameras, view, size)
    scene = bpy.context.scene
    scene.render.engine, scene.cycles.samples, scene.cycles.use_denoising = "CYCLES", int(option("--samples", 24)), True
    scene.render.film_transparent, scene.cycles.transparent_max_bounces = True, 32
    scene.view_settings.view_transform = "Standard"
    scene.render.filepath = str(out / f"{name}-{(view or 'view').lower()}.png")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / f"{name}.blend"))
    bpy.ops.render.render(write_still=True)
    placed = sum(1 for i in items["instances"] if meshes.get(i["part"]))
    print(
        f"{name}: {sum(1 for m in meshes.values() if m)} of {len(parts)} pieces made, {placed} of {len(items['instances'])} placed, {len(holes)} holes cut, {time.time() - start:.0f} s"
    )
    for fault in faults:
        print("  MISSING", fault)
    row = next((r for r in cameras if r["source"] == view), None)
    if option("--overlay") and row:
        print("  " + overlay(scene.render.filepath, row, option("--raw", folder), option("--overlay")))


main()
