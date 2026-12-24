"""Put a unit together in Blender from its packet alone: parts.json says what each piece is, assembly.json where it goes.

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
def rounded(w, d, r, steps=6):
    r = max(0.0, min(r, w / 2 - 1e-3, d / 2 - 1e-3))
    if r < 0.02:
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


def stack(rings):
    """rings: lists of (x, y, z) with the same count, from the bottom to the top, closed at both ends"""
    n = len(rings[0])
    faces = [tuple(range(n - 1, -1, -1))]
    for k in range(len(rings) - 1):
        faces += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    faces.append(tuple((len(rings) - 1) * n + i for i in range(n)))
    return [p for ring in rings for p in ring], faces


def box(w, d, h, r=0.0, bevel=0.0, z0=0.0):
    bevel = max(0.0, min(bevel, 0.45 * h, 0.2 * min(w, d)))
    level = lambda inset, z: [(x, y, z) for x, y in rounded(w - 2 * inset, d - 2 * inset, max(0.01, r - inset))]
    rings = [level(0, z0), level(0, z0 + h - bevel)]
    if bevel:
        rings.append(level(bevel, z0 + h))
    return stack(rings)


def shifted(shape, y):
    return [(a, b + y, c) for a, b, c in shape[0]], shape[1]


def lathe(outline, steps=96):
    outline = [(max(r, 1e-3), z) for r, z in outline]
    return stack(
        [
            [(r * math.cos(2 * math.pi * i / steps), r * math.sin(2 * math.pi * i / steps), z) for i in range(steps)]
            for r, z in outline
        ]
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

    def ring(self, centre, r, a0, a1, w0, w1, color):
        for a in np.arange(a0, a1 + 0.25, 0.5):
            w = w0 + (w1 - w0) * (a - a0) / max(1e-6, a1 - a0)
            x, y = centre[0] + r * math.sin(math.radians(a)), centre[1] + (1 if self.flip else -1) * r * math.cos(math.radians(a))
            self.dot(x, y, w, color)

    def dot(self, x, y, dia, color):
        u, v = self.at(x, y)
        self.draw.ellipse([u - dia * PX / 2, v - dia * PX / 2, u + dia * PX / 2, v + dia * PX / 2], fill=color)

    def line(self, points, width, color):
        self.draw.line([self.at(*p) for p in points], fill=color, width=max(1, round(width * PX)), joint="curve")

    def add(self, f):
        kind, r, color = f["kind"], f.get("rect"), hexes(f.get("color") or "#e6e6e6")[0]
        if kind == "printed_text":
            self.text(f["text"], r, color)
        elif kind in ("printed_box", "printed_fill"):
            radius = (f.get("corner_r") or 0.2) * PX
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

    def scale(self, c):
        s, slot = c.get("scale") or {}, c.get("slot") or {}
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
def part_mesh(p, dossier):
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
    if f.get("rz"):
        made = mesh(p["id"], lathe(f["rz"]), mat)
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
    for m in (a.materials[0], b.materials[0]):
        data.materials.append(m)
    for poly in data.polygons[len(a.polygons) :]:
        poly.material_index = 1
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
    if s and "y0" in s:
        yield place(rounded(s["w"], s["y1"] - s["y0"], 0.3), s["x"], (s["y0"] + s["y1"]) / 2)
    elif s and "x0" in s:
        yield place(rounded(s["x1"] - s["x0"], s["w"], 0.3), (s["x0"] + s["x1"]) / 2, s["y"])
    if o and o.get("dia"):
        yield place(rounded(o["dia"], o["dia"], o["dia"] / 2 - 2e-3, 12), item["x"], item["y"])
    elif o and o.get("w") and o.get("d"):
        yield place(rounded(o["w"], o["d"], o.get("corner_r") or 0.5), item["x"], item["y"])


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
    art = {}
    for face, across in (("top", (W, D)), ("rear", (W, H)), ("front", (W, H))):
        panel = dossier.get(face + "_panel") or {}
        prints = panel.get("panels_and_prints") or panel.get("prints") or []
        sheet = Artwork(*across, ground if face == "top" else None, face != "top")
        for module in (dossier["body"].get("engine") or {}).get("modules") or dossier["body"].get("modules") or []:
            if face == "top" and module.get("color") and module.get("x"):
                sheet.draw.rectangle(sheet.rect([module["x"][0], 0, module["x"][1], D]), fill=module["color"])
        order = {"printed_box": 0, "printed_fill": 0, "recess": 1}
        for f in sorted(prints, key=lambda f: order.get(f["kind"], 2)):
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
    root = add(name, None)
    controls = {
        c["id"]: c
        for f in ("top", "front", "rear", "left", "right")
        for c in (dossier.get(f + "_panel") or {}).get("controls") or []
    }
    for item in items["instances"]:
        data, face = meshes.get(item["part"]), item.get("face") or "top"
        if not data:
            continue
        x, y, z = item["x"] - W / 2, D / 2 - item["y"], item["z"]
        o = add(item["id"], data, turned(face, (x, y, z)), root)
        o["part"], o["known"] = item["part"], item.get("c") or ""
        if item.get("rot_deg") is not None:
            o.matrix_basis = o.matrix_basis @ Matrix.Rotation(math.radians(-item["rot_deg"]), 4, "Z")
        c = controls.get(item["id"]) or {}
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
        if c.get("cap_text") and face == "top":
            curve = bpy.data.curves.new(item["id"] + " text", "FONT")
            curve.body, curve.align_x, curve.align_y, curve.extrude = str(c["cap_text"]), "CENTER", "CENTER", 0.01
            curve.materials.append(material(hexes(c.get("light") or "#e6e6e6")[0], glow=1.0))
            t = add(item["id"] + " text", curve, None, root)
            bpy.context.view_layer.update()
            room = 0.72 * (c.get("w") or c.get("dia") or 8)
            k = min(room / max(1e-3, t.dimensions.x), 0.5 * (c.get("d") or c.get("dia") or 8) / max(1e-3, t.dimensions.y))
            t.matrix_basis = Matrix.Translation((x, y, z + (c.get("h") or 1) + 0.1)) @ Matrix.Scale(k, 4)
    for face, y in (("rear", D / 2 + 0.06), ("front", -D / 2 - 0.06)):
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
    size = max(W, D)
    lights(size)
    view = option("--camera")
    view = best_camera(cameras) if view == "auto" else view
    camera(cameras, view, size)
    scene = bpy.context.scene
    scene.render.engine, scene.cycles.samples, scene.cycles.use_denoising = "CYCLES", int(option("--samples", 24)), True
    scene.render.film_transparent = True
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
