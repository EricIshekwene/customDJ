"""Scale the engraved markings from the inventory. All artwork is generated."""

from PIL import Image, ImageDraw, ImageFont
import re, os
from functools import lru_cache
from math import cos, sin
from datum import v, size, slot
from legends import glyph, wall_label


def color(val, fallback):
    if isinstance(val, str) and re.fullmatch("#?[0-9a-fA-F]{6}", val):
        return "#" + val.strip("#")
    return fallback


@lru_cache(None)
def font(sz):
    return ImageFont.truetype(
        os.environ.get("FACTORY_FONT", "/System/Library/Fonts/Supplemental/Arial Narrow Bold.ttf"),
        max(6, int(sz)),
    )


def lettering(draw, p, text, fill, sz, width):
    if not isinstance(text, str) or not text:
        return
    text = text.replace("\n", " ")
    if re.search(r"\b(rane|pioneer|serato|technics|numark|denon|traktor|reloop)\b", text, re.I):
        return
    f = font(round(sz))
    sw = f.getlength(text)
    if sw > width:
        f = font(round(sz * width / sw))
    if f.getlength(text) > width * 1.2:
        return
    draw.text(p, text, anchor="mm", fill=fill, font=f)


def grille(draw, s, rect, fill="#303035", pitch=1.8, hole=1.1):
    # The staggered pattern on the grille is surface artwork.
    x, y, a, b = rect
    draw.rounded_rectangle(
        tuple(round(n * s) for n in rect), s * 1.3, fill, "#090a0c", max(1, round(0.55 * s))
    )
    r = 0.5 * hole * s
    for row in range(1, round((b - y) / (pitch * 0.866))):
        cy = (y + row * pitch * 0.866) * s
        for col in range(1, round((a - x) / pitch)):
            cx = (x + (col - 0.5 * (row % 2)) * pitch) * s
            draw.ellipse((cx - r, cy - r, cx + r, cy + r + 0.17 * s), "#52535a")
            draw.ellipse((cx - r, cy - r, cx + r, cy + r), "#0a0b0c")


def plate(d):
    W, D = d.W, d.D
    hint = d.body.get("engine") or {}
    tone = color(hint.get("top_color"), "#26262a")
    white = color(hint.get("legend_color"), "#e2e3e8")
    dim = color(hint.get("legend_dim_color"), "#bfc1c5")
    s = min(7, 4096 / max(W, D))
    img = Image.new("RGB", (round(W * s), round(D * s)), tone)
    draw = ImageDraw.Draw(img)
    silver = d.id == "djcontrol-inpulse-500-silver-edition"

    def tone_at(x, y, ink):
        if silver and 179.3 < x < 361.7 and not (211.4 < x < 330.1 and 149.3 < y < 180.7):
            return "#17181a"
        return ink

    def P(*a):
        return tuple(round(x * s) for x in a)

    printed = []
    def text(x, y, t, height=3, width=25, col=white):
        # Measured artwork is emitted first. Skip a second label at the same
        # location from the control metadata, keeping labels on other keys.
        if isinstance(t,str):
            key=''.join(t.casefold().split())
            # Four repaints the blue strip after the underlying legends.
            repaint=d.id=="rane-four" and t=="S T E M S"
            if not repaint and len(key)>1 and any(k==key and abs(x-p)<(7 if d.id=='ddj-flx10' else 3.1) and abs(y-q)<3.9 for k,p,q in printed):
                return
            printed.append((key,x,y))
            if d.id=='ddj-flx10':
                if t.isdigit() and 204<y<213 and 300<x<418: height=9
                if 430<x<468 and 261<y<311:
                    # Move the entire legend beyond the selector's collar.
                    cy=274.92 if y<290 else 306.57
                    r=11.07 if y<290 else 10.91
                    dy=max(0,abs(y-cy)-.78*height)
                    delta=max(0,r*r-dy*dy)**.5
                    x=449.64+(1 if x>449.64 else -1)*max(abs(x-449.64),delta+width*.5)
                if 'DISPLAY MODE' in t:t='◀ DISPLAY MODE ▶'
                if 'ADJUST / RELOOP' in t:height=2.22
        lettering(draw, P(x, y), t, tone_at(x, y, col), s * height, s * width)

    def segment(x, y, a, b, col, th=0.35):
        draw.line(P(x, y, a, b), tone_at(x, y, col), max(1, round(s * th)))

    if silver or d.id in (
        "djm-s5",
        "djm-s7",
        "rane-one",
        "rane-seventy",
        "rane-seventy-two-mkii",
        "x1850-prime",
        "djcontrol-inpulse-t7",
        "prime-4-plus",
        "sc-live-2",
        "sc-live-4",
        "mixstream-pro-plus",
        "ddj-flx10",
        "ddj-rev7",
        "ddj-grv6",
    ):
        for panel in d.body.get("modules", []):
            rect = panel["rect"]
            if panel.get("color"):
                draw.rectangle(P(*rect), panel["color"])
            if panel["id"].startswith("speaker_"):
                grille(draw, s, rect)
    marks=d.data["top_panel"].get("panels_and_prints",[]) or []
    if d.id=='ddj-flx10':
        # Multiple source tables can describe the very same box. Draw a single
        # complete rectangle and its text, never a second opaque blank over it.
        records={}
        for mark in marks:
            records[repr(mark)]=mark
        marks=list(records.values())
    for mark in marks:
        if not isinstance(mark, dict):
            continue
        k = mark.get("kind", "")
        if k == "brand_mark":
            continue
        rect = mark.get("rect")
        ink = color(mark.get("color"), dim)
        if isinstance(rect, list) and len(rect) == 4 and all(isinstance(t, (float, int)) for t in rect):
            x, y, a, b = rect
            if a < x or b < y:
                continue
            if k in (
                "printed_frame",
                "removable_plate",
                "raised_inset",
                "printed_box",
                "printed_fill",
                "printed_line",
                "recess",
            ):
                fill = (
                    ink
                    if k in ("printed_box", "printed_fill", "raised_inset", "printed_line")
                    else "#141519"
                    if k == "recess"
                    else None
                )
                line = "#0a0b0d" if k == "removable_plate" else ink
                draw.rounded_rectangle(
                    P(*rect),
                    v(mark.get("r"), 0.3) * s,
                    fill,
                    line,
                    max(1, round(s * (0.7 if k == "removable_plate" else 0.32))),
                )
            if d.id == "mixstream-pro-plus" and mark.get("id", "").endswith(".grille"):
                grille(draw, s, rect, ink, hint["grille_pitch_mm"], hint["grille_hole_mm"])
            if k in ("printed_icon", "printed_icon_x") and mark.get("icon"):
                glyph(draw, P(*rect), mark["icon"], tone_at((x+a)/2, (y+b)/2, ink))
            if mark.get("text") and k in ("printed_text", "printed_box"):
                text(
                    (x + a) / 2,
                    (y + b) / 2,
                    mark["text"],
                    v(mark.get("text_size"), 2.4),
                    (a - x) + 1,
                    color(mark.get("text_color"), color(mark.get("color"),white) if d.id=="ddj-flx10" and k=="printed_text" else white),
                )
        elif k == "printed_arc" and mark.get("centre") and isinstance(mark["centre"], list):
            x, y = mark["centre"]
            r = v(mark.get("r"))
            if r > 0:
                draw.arc(
                    P(x - r, y - r, x + r, y + r),
                    v(mark.get("from_deg")),
                    v(mark.get("to_deg"), 360),
                    ink,
                    max(1, round(v(mark.get("line_mm"), 0.45) * s)),
                )
    if d.id=='ddj-flx10':
        x,y=449.67,183.3
        for radius in (11,13.3,15.7):
            draw.ellipse(P(x-radius,y-radius,x+radius,y+radius),outline=white,width=max(1,round(.48*s)))
        # Mask the spaces under the molded sectors.
        for angle in (30,150,270):
            draw.pieslice(P(x-17.35,y-17.35,x+17.35,y+17.35),angle-30,angle+30,fill='#09090d')
        for a in (30,150,270):
            draw.arc(P(x-4.05,y-4.05,x+4.05,y+4.05),a-48,a+48,white,max(1,round(1.56*s)))
        draw.ellipse(P(x-1.3,y-1.3,x+1.3,y+1.3),fill=white)
    for c in d.deck:
        typ = c["type"]
        if d.id == "plx-1000" and c["id"] == "pitch.reset":
            # The source already gives the printed legend's measured rectangle.
            continue
        if d.id=='ddj-flx10' and c["id"]=='fx.on_off':
            text(c["x"],c["y"]-14.1,'ON/OFF',2.7,19)
            continue
        if d.id=='ddj-flx10' and c.get('sublabel_box'):
            c={**c,'sublabel':None}
        x, y = c["x"], c["y"]
        w, l = size(c)
        if d.id=="ddj-flx10" and c.get("lit_ring") and c.get("cap") and c["style"]=="transport":
            text(x,y-c["lit_ring"]["outer_dia"]/2-4.85,c.get("label"),3.45,31)
            continue
        if typ.endswith("fader"):
            x, y, horiz, sw, length = slot(c)
            half = v(c.get("travel_mm"), length - 5) / 2
            if d.id == "ddj-flx10":
                # All the tick marks are already present as printed_line records.
                continue
            if d.id == "ddj-rev7":
                scale = c.get("scale")
                if not scale:
                    continue
                n = scale["ticks"]
                for i in range(n):
                    t = i / (n - 1)
                    if horiz:
                        xx = scale["x0"] * (1 - t) + scale["x1"] * t
                        if n == 3:
                            segment(xx, scale["y0"], xx, y - 3, dim, 0.38)
                            segment(xx, y + 3, xx, scale["y1"], dim, 0.38)
                        else:
                            segment(xx, scale["y0"], xx, scale["y1"], dim, 0.39)
                    else:
                        yy = scale["y0"] * (1 - t) + scale["y1"] * t
                        segment(scale["x0"], yy, x - 2.63, yy, dim, 0.39)
                        segment(x + 2.63, yy, scale["x1"], yy, dim, 0.39)
                continue
            if d.id == "djm-s11":
                if c["id"] == "mixer.hp_cue_fader":
                    continue
                scale = c["scale"]
                if horiz:
                    for xx in scale["x_list"]:
                        segment(xx, scale["y0"], xx, y - 3, dim, 0.48)
                        segment(xx, y + 3, xx, scale["y1"], dim, 0.48)
                else:
                    for i in range(scale["lines"]):
                        yy = scale["y0"] + scale["pitch_mm"] * i
                        segment(scale["x0"], yy, x - 2.4, yy, dim, 0.44)
                        segment(x + 2.4, yy, scale["x1"], yy, dim, 0.44)
                continue
            if d.id == "cdj-3000":
                draw.rounded_rectangle(
                    P(*c["well"]["rect"]), s * 2.52, "#171719", "#0e0e10", max(1, round(0.82 * s))
                )
            n = 50 if d.id == "cdj-3000" else 20 if half >= 34 else 10
            for i in range(n + 1):
                t = half * (2 * i / n - 1)
                a = 3
                b = 9.6 if i % 5 == 0 else 7.3
                for sign in (-1, 1):
                    if horiz:
                        segment(x + t, y + sign * a, x + t, y + sign * b, dim, 0.42)
                    else:
                        segment(x + sign * a, y + t, x + sign * b, y + t, dim, 0.42)
            if not horiz:
                text(x, y - half - 6, c.get("label"), 3.1, 22)
            continue
        if typ in (
            "jog_wheel",
            "turntable_platter",
            "display",
            "led_meter",
            "performance_pad",
            "paddle_lever",
        ):
            continue
        if typ in ("knob", "rotary_switch", "encoder"):
            if d.id=='ddj-flx10' and c.get('side_label'):
                for sign,name in zip((-1,1),c['side_label']):text(x+sign*6.35,y+9.45,name,2.54,9)
            if d.id=='ddj-flx10':
                rr=max(w,v(c.get('skirt_dia')),v(c.get('ring_dia')))*.5
                if c.get('scale',{}).get('dots') and 'color_ch' not in c['id']:
                    count=c['scale']['dots']
                    r=rr+v(c['scale'].get('gap_mm'),1.5)
                    for a in [(j/(count-1)-.5)*4.95 for j in range(count)]:
                        xx=x+sin(a)*r;yy=y-cos(a)*r
                        dot=.49 if abs(a)<.01 else .35
                        draw.ellipse(P(xx-dot,yy-dot,xx+dot,yy+dot),fill=white)
                text(x,y-rr-4.6,c.get('label'),3.04,max(w+5,20))
                text(x,y+rr+2.8,c.get('sublabel'),2.85,max(w+5,28))
                continue
            if typ != "encoder":
                r = w / 2 + 1.65
                for j in range(-5, 6):
                    a = j * 0.48
                    segment(
                        x + sin(a) * r,
                        y - cos(a) * r,
                        x + sin(a) * (r + (1.25 if j == 0 else 0.75)),
                        y - cos(a) * (r + (1.25 if j == 0 else 0.75)),
                        dim,
                        0.55,
                    )
            text(x, y - l / 2 - 4.6, c.get("label"), 2.9, max(w + 5, 20))
            text(x, y + l / 2 + 3.6, c.get("sublabel"), 2.85, max(w + 5, 20))
        else:
            text(x, y - l / 2 - 2.6, c.get("label"), 2.9, max(w + 5, 15))
            text(
                x,
                y + l / 2 + 2.64,
                c.get("sublabel"),
                2.65,
                max(w + 5, 14),
                color(c.get("sublabel_color"), dim),
            )
    if d.id == "rane-four":
        import four

        four.deck_print(text, segment, draw, P)
    return img


def face(d, which):
    s = 5
    tone = "#1a1b1f"
    legend = "#c3c4ca"
    if d.id in ("rane-one-mkii", "prime-go-plus", "omnis-duo"):
        tone = d.body["engine"].get("face_color", tone)
        legend = d.body["engine"].get("legend_color", legend)
    im = Image.new("RGB", (round(d.W * s), round((d.H - d.foot) * s)), tone)
    draw = ImageDraw.Draw(im)
    if d.id == "mixstream-pro-plus" and which == "front":
        hint = d.body["engine"]
        for x, y, a, b in hint["front_grilles"]:
            grille(
                draw,
                s,
                (x, d.H - b, a, d.H - y),
                hint["front_grille_color"],
                hint["grille_pitch_mm"],
                hint["grille_hole_mm"],
            )
    for k, q in d.ctrls:
        if k != which:
            continue
        x = (d.W - q["x"]) if which == "rear" else q["x"]
        y = d.H - q["z"]
        w, l = size(q)
        wall_label(
            draw, (x * s, (y - l / 2 - 3.1) * s), q.get("label"), legend, 3.1 * s,
            max(16, w + 3) * s, lettering
        )
    return im


def cap(text, ink, base):
    im = Image.new("RGB", (128, 64), base)
    dr = ImageDraw.Draw(im)
    if text in (">||", "▶Ⅱ", "▶/Ⅱ", "▶❚❚", "▶ ||", "▶/II"):
        dr.polygon([(42, 20), (42, 44), (64, 32)], ink)
        for x in (72, 84):
            dr.rectangle((x, 20, x + 5, 44), ink)
    else:
        lines = text.split("\n")
        for i, line in enumerate(lines):
            lettering(
                dr,
                (64, 32 + (i - (len(lines) - 1) / 2) * 20),
                line,
                ink,
                26 if len(lines) == 1 else 18,
                112,
            )
    return im


def idle(w, h, jog=False):
    # Standby UI. The browser maps its own waveform into this plane.
    W = 384
    H = min(640, max(60, round(W * h / w)))
    im = Image.new("RGB", (W, H), "#0e1016")
    dr = ImageDraw.Draw(im)
    if jog:
        dr.arc((12, 12, W - 12, H - 12), -90, 266, "#2c303b", 14)
        dr.arc((12, 12, W - 12, H - 12), -90, 11, "#306bdd", 14)
    lettering(dr, (W * 0.5, H * 0.36), "124.0   BPM", "#f2f2f5", min(51, H * 0.33), W * 0.7)
    lettering(dr, (W * 0.5, H * 0.64), "00:00.0    CUE", "#40b7ec", min(35, H * 0.23), W * 0.7)
    dr.line((W * 0.22, H * 0.511, W * 0.78, H * 0.511), "#ac69dc", 3)
    return im
