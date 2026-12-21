"""Scale the engraved markings from the inventory. All artwork is generated."""

from PIL import Image, ImageDraw, ImageFont
import re, os
from functools import lru_cache
from math import cos, sin, radians
from datum import v, size, slot
import letterfit, marks, flx4, mixer250
from legends import glyph, wall_label, mixed_legend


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
    # RELOOP is also the transport function printed next to the loop key.
    action = re.fullmatch(r"(OUT ADJUST\s*/\s*)?RELOOP(\s*/\s*EXIT)?", text.strip())
    if not action and re.search(r"\b(rane|pioneer|serato|technics|numark|denon|traktor|reloop)\b", text, re.I):
        return
    if mixed_legend(draw, p, text, fill, sz, width, font):
        return
    f = font(round(sz))
    sw = f.getlength(text)
    if sw > width:
        f = font(round(sz * width / sw))
    if f.getlength(text) > width * 1.2:
        return
    draw.text(p, text, anchor="mm", fill=fill, font=f)


def _panel_lines(img, d, mark, ppm, printed, fill):
    """Fit measured stacks, scales and edge legends into their plate rectangles."""
    rows = mark["text"]
    if (not rows or mark.get("on_cap") or mark.get("kind") != "printed_text"
            or any(not isinstance(t, str) or not t.strip() for t in rows)):
        return
    # Treat a split wordmark as one string for the exclusion check.
    joined = "".join("".join(rows).casefold().split())
    if re.search(r"rane|pioneer|serato|technics|numark|denondj|traktor|alphatheta|rekordbox|reloop", joined):
        return
    x, y, a, b = mark["rect"]
    if a <= x or b <= y:
        return
    cx, cy = (x + a) / 2, (y + b) / 2
    if any(key == joined and abs(px - cx) < 3.1 and abs(py - cy) < 3.9 for key, px, py in printed):
        return
    # Plate artwork must not continue under a button. On AZ the lower
    # half of the measured TALK OVER box intersects its own red key.
    for c in d.deck:
        if c["type"] != "button":
            continue
        w, h = size(c)
        if abs(c["x"] - cx) >= w / 2 or abs(c["y"] - cy) >= (h + b - y) / 2:
            continue
        if abs(c["y"] - cy) < h / 2:
            return
        if c["y"] > cy:
            b = min(b, c["y"] - h / 2 - 0.2)
        else:
            y = max(y, c["y"] + h / 2 + 0.2)

    # The upper tick of the S7 sampler dial enters the measured caption.
    if d.id == "djm-s7" and mark.get("id") == "mixer.sampler_volume_lab":
        b -= 1.1
    # Keep TALK OVER legible in the 2 mm of exposed panel above the AZ key.
    if d.id == "xdj-az" and mark.get("id") == "mic.talk_over_text":
        rows = [" ".join(rows)]
    # A row of meter numbers belongs at the LED centres, including scales
    # with reduced top and bottom margins (Traktor). A9 faders use equal cells.
    n = len(rows)
    step = (b - y) / n
    if step <= 0:
        return
    centers = [y + (j + 0.5) * step for j in range(n)]
    if n >= 5:
        for c in d.deck:
            led = c.get("leds") or {}
            if led.get("count") == n and "y0" in led and abs(c["x"] - cx) < 13:
                ticks = [led["y0"] + j * led["pitch"] for j in range(n)]
                if y < ticks[0] < ticks[-1] < b:
                    centers = ticks
                    break
    # The Ready marks its side ports on a narrow strip parallel to the edge.
    ident = mark.get("id", "")
    edge = d.id == "reloop-ready" and ident.startswith("edge_print_")
    if edge:
        centers = [41, 108] if ident.endswith("left") else [41, 62.5, 77, 91.5, 105.5]
        if ident.endswith("right"):
            rows=rows[:-1]  # Last marking is the headphones symbol in ready.panel

    align = mark.get("align", "center")
    k = 4
    em = round(v(mark.get("text_size"), 2.4) * ppm * k)
    printed.append((joined, cx, cy))
    for j, (t, center) in enumerate(zip(rows, centers)):
        key = "".join(t.casefold().split())
        if n > 1 and any(s == key and abs(px - cx) < 3.1 and abs(py - center) < 2 for s, px, py in printed):
            continue
        start = y if not j else (centers[j-1] + center) / 2
        end = b if j + 1 == n else (center + centers[j+1]) / 2
        left, top, right, bottom = [round(u * ppm) for u in (x, start, a, end)]
        if min(right - left, bottom - top) < 1:
            continue
        # Rasterize on a transparent mask, then use the actual ink bounds.
        # This keeps the small symbols and condensed labels inside the box.
        span = round(font(em).getlength(t)) + em * 3
        mask = Image.new("L", (span, em * 3))
        pen = ImageDraw.Draw(mask)
        # DJM-A9 press top shows laptops for the two computer buses. The
        # separate USB input uses the source rectangle (portrait device).
        if d.id == "djm-a9" and t in ("▯ A", "▯ B"):
            glyph(pen, (0, 0, em, em * 0.78), "laptop", 255)
            pen.text((em * 1.25, 0), t[-1], anchor="lt", fill=255, font=font(em))
        elif t in ("▲", "▼"):
            glyph(pen, (0, 0, em, em), "arrow_up" if t == "▲" else "arrow_down", 255)
        else:
            lettering(pen, (span / 2, em * 1.5), t.replace("●", "•"), 255, em, span)
        bounds = mask.getbbox()
        if not bounds:
            continue
        mask = mask.crop(bounds)
        if edge:
            mask = mask.transpose(Image.Transpose.ROTATE_90 if ident.endswith("left") else Image.Transpose.ROTATE_270)
        factor = min(1 / k, (right - left) / mask.width, max(1, bottom - top - 1) / mask.height)
        w, h = [max(1, round(u * factor)) for u in mask.size]
        px = left if align == "left" else right - w if align == "right" else (left + right - w) // 2
        py = max(top, min(bottom - h, round(center * ppm - h / 2)))
        img.paste(fill, (px, py, px+w, py+h), mask.resize((w, h), Image.Resampling.LANCZOS))
        printed.append((key, cx, center))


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


def _ring_caption(img, ppm, centre, rho, angle, mark, bg=None):
    """Place tangent text by its baseline angle clockwise from twelve o'clock."""
    text = mark["text"]
    height = ppm * v(mark.get("text_size"), 2)
    f = font(round(height))
    w, h = round(f.getlength(text) + height * 0.9), round(height * 1.38)
    fill = color(mark.get("text_color"), "#141416" if bg else mark.get("color", "#eeeeee"))
    patch = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(patch)
    if bg:
        dr.rounded_rectangle((0, 0, w - 1, h - 1), radius=round(ppm * 0.28), fill=bg)
    dr.text((w * 0.5, h * 0.5), text, anchor="mm", font=f, fill=fill)
    rot = angle if abs(angle) <= 90 else angle - (180 if angle > 0 else -180)
    patch = patch.rotate(-rot, resample=Image.Resampling.BICUBIC, expand=True)
    x, y = centre
    a = radians(angle)
    dest = (
        round((x + rho * sin(a)) * ppm - patch.width / 2),
        round((y - rho * cos(a)) * ppm - patch.height / 2),
    )
    img.paste(patch, dest, patch)


def _rotary_scale(device, c, radius, base, draw, P, s, segment, marks):
    """Use the measured print pattern when provided. Radius includes the skirt."""
    dev, key = device.id, c["id"]
    x, y = c["x"], c["y"]
    if c["type"] == "encoder":
        return
    cfg = c.get("scale") or c.get("dial") or {}
    if not isinstance(cfg, dict):
        cfg = {}
    # The art on these decks already has per-mark scale rectangles. The MX2
    # and FLX6 Merge FX guides have no graduated print in the maker views.
    if dev in {
        "ddj-400",
        "ddj-flx2",
        "ddj-grv6",
        "djm-900nxs2",
        "numark-scratch",
        "reloop-elite",
        "traktor-mx2",
        "djcontrol-inpulse-t7",
    }:
        return
    if dev == "ddj-flx6" and key.endswith(".merge_fx"):
        return
    if dev == "djm-a9" and key.endswith(".color"):
        return
    if dev == "djcontrol-inpulse-300-mk2":
        return  # Five individual rotated rectangles per active scale.
    if dev == "reloop-mixtour-pro" and not cfg:
        return
    if dev == "rane-system-one":
        cfg = c.get("scale_print") or {}
        if not cfg:
            if ".sweep_fx" in key:
                return
            cfg = {"dots": 11, "gap_mm": 1.52}
    if dev == "sc6000-prime" and key.endswith(".wheel_adjust"):
        cfg = {**cfg, "from_deg": -53, "to_deg": 53}
    if dev == "x1850-prime" and ".filter" in key:
        cfg = {"arc": True}
    if dev in ("djm-s7", "djm-s11") and "filter" in key:
        cfg = {"arc": True}
    if dev == "xone-96" and not cfg:
        return
    ink = color(cfg.get("color"), base)
    sweep = v(cfg.get("sweep_deg"), v(cfg.get("span_deg_photo"), 290))
    count = int(v(cfg.get("dots")))
    angle = cfg.get("angles_deg", [])
    if count > 1:
        lo, hi = v(cfg.get("from_deg"), -sweep / 2), v(cfg.get("to_deg"), sweep / 2)
        angle = [lo + (hi - lo) * j / (count - 1) for j in range(count)]
    if dev == "rane-system-one" and c.get("scale_print"):
        # System One specifies clockwise angles measured from three o'clock.
        angle = [a - 270 for a in angle if a not in cfg.get("skip_deg", [])]
    gap = v(cfg.get("gap_mm"), 1.44)
    if angle:
        r = max(radius + 0.58, v(cfg.get("r"), radius + gap))
        dia = v(cfg.get("dot_dia"), v(cfg.get("dot_mm"), 0.86))
        for j, deg in enumerate(angle):
            a = radians(deg)
            xx, yy = x + sin(a) * r, y - cos(a) * r
            sz = (
                v(cfg.get("top_dot_dia"), dia)
                if deg == 0
                else v(cfg.get("end_dots_mm"), dia)
                if j in (0, len(angle) - 1)
                else dia
            ) / 2
            hollow = deg in cfg.get("hollow_deg", [])
            draw.ellipse(
                P(xx - sz, yy - sz, xx + sz, yy + sz),
                fill=None if hollow else ink,
                outline=ink,
                width=max(1, round(s * 0.19)),
            )
    if cfg.get("arc") and dev != "sc6000-prime":
        # Preserve source split arcs, scale breaks and thicknesses already drawn.
        exists = any(
            isinstance(q, dict)
            and q.get("kind") == "printed_arc"
            and isinstance(q.get("centre"), list)
            and len(q["centre"]) == 2
            and abs(q["centre"][0] - x) < 1
            and abs(q["centre"][1] - y) < 1
            for q in marks
        )
        if not exists:
            r = radius + max(gap, 1.25)
            draw.arc(P(x - r, y - r, x + r, y + r), 125, 415, ink, max(1, round(0.71 * s)))
    ticks = int(v(cfg.get("ticks"), 2 if cfg.get("end_ticks") else 0))
    if not cfg:
        ticks = 11
    if ticks > 1:
        # Short two-ended scales and tightly spaced filter gradients start
        # beyond the physical lip. The original generic radius used grip width.
        r = radius + (0.45 if ticks < 6 else max(0.36, gap - 0.6))
        for j in range(ticks):
            a = radians(sweep * (j / (ticks - 1) - 0.5))
            end = j in (0, ticks - 1)
            length = (2.35 if end else 1.36) if ticks <= 5 else (1.55 if ticks >= 40 else 0.84)
            thick = 0.37 if ticks > 20 or dev == "xone-96" else 0.54
            segment(
                x + sin(a) * r,
                y - cos(a) * r,
                x + sin(a) * (r + length),
                y - cos(a) * (r + length),
                ink,
                thick,
            )
    if cfg.get("centre_mark"):
        segment(x, y - radius - 0.16, x, y - radius - 2.1, ink, 0.54)


def _special_mark(d, mark, img, s, draw, P, ink):
    """The source rectangles here describe tilted legends or scale strokes."""
    key = mark.get("id")
    if d.id == "sc6000-prime" and mark.get("text") == "LIGHT  •  •  •  HEAVY":
        # The seven physical scale stations are drawn around the shaft.
        for x, word in ((244.32, "LIGHT"), (260.22, "HEAVY")):
            lettering(draw, P(x, 189.5), word, ink, 1.8 * s, 6.5 * s)
        return True
    if d.id == "reloop-mixtour-pro" and key in (
        "mixer.back_box",
        "mixer.seek_text",
        "mixer.browse_text",
    ):
        angle = {"mixer.back_box": -125, "mixer.seek_text": 125, "mixer.browse_text": 0}[key]
        _ring_caption(img, s, (64.53, 39.6), 9.35, angle, mark, ink if key == "mixer.back_box" else None)
        return True
    if d.id == "reloop-rp-8000-mk2" and key and key.startswith("nav.lbl_"):
        angles = {"back": 0, "nav": 90, "instdouble": -66, "load": -135, "octave": 180}
        if key[8:] in angles:
            _ring_caption(img, s, (50.5, 68), 14.45, angles[key[8:]], mark, mark.get("box_color"))
            return True
    if d.id == "reloop-rp-8000-mk2" and key in (
        "pitch.lbl_classic", "pitch.lbl_turbo", "pitch.lbl_min", "pitch.lbl_6sec"
    ):
        x, _, a, _ = mark["rect"]
        lettering(draw, P((x + a) / 2, 169.04), mark["text"], ink, 1.6 * s, (a - x + .35) * s)
        return True
    deg = v(mark.get("rot_deg"))
    if (
        deg
        and mark["kind"] == "printed_line"
        and d.id in ("ddj-400", "numark-scratch", "ddj-grv6", "djm-900nxs2", "djcontrol-inpulse-300-mk2")
    ):
        x, y, a, b = mark["rect"]
        divider = d.id == "numark-scratch" and key in ("line.divider_l", "line.divider_r")
        if max(a - x, b - y) < 6 or (divider and abs(deg) == 90):
            u, v0 = (a - x) * 0.5, (b - y) * 0.5
            x += u
            y += v0
            t = radians(deg)
            vertices = [
                P(x + du * cos(t) - dv * sin(t), y + du * sin(t) + dv * cos(t))
                for du, dv in ((-u, -v0), (u, -v0), (u, v0), (-u, v0))
            ]
            draw.polygon(vertices, ink)
            return True
    return False


def plate(d):
    if d.id=="numark-dj2go2-touch":
        import dj2go
        return dj2go.plate(d)
    if d.id == "denon-dj-lc6000-prime":
        import lc6000
        return lc6000.plate(d)
    if d.id=="xdj-700":
        import xdj700
        return xdj700.plate(d)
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
            if d.id in mk3_review.TRAKTOR:
                t = t.replace("∩", "🎧")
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
        "ddj-flx4",
        "djm-s5",
        "djm-s7",
        "rane-one",
        "rane-seventy",
        "rane-seventy-two-mkii",
        "x1850-prime",
        "djcontrol-inpulse-t7",
        "denon-dj-prime-4",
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
    if d.id=="ddj-flx4":
        panel=next(p["rect"] for p in d.body["modules"] if p["id"]=="mixer")
        for x in panel[::2]:
            segment(x,panel[1]+1,x,panel[3]-1,"#0b0b0e",.61)
    if d.id=='numark-ndx500':
        import ndx
        ndx.art(d,draw,s)
    if d.id=="ddj-200":
        import ddj200
        ddj200.panel(draw,s,white)
    mixer250.pattern(d,draw,s)
    if d.id == "djs-1000":
        import djs
        djs.plate(draw,s)
    if d.id == "xdj-1000mk2":
        import xdj1000
        xdj1000.plate(draw,s)
    if d.id == "cdj-2000nxs2":
        import nxs
        nxs.plate(draw,s)
    marks=d.data["top_panel"].get("panels_and_prints",[]) or []
    import review_fit, turntable_review, mk3_review
    marks = review_fit.panels(d, marks)
    marks = mk3_review.panels(d, marks)
    marks = turntable_review.panels(d, marks)
    if d.id=='ddj-flx10':
        # Multiple source tables can describe the very same box. Draw a single
        # complete rectangle and its text, never a second opaque blank over it.
        records={}
        # The right recess and keyline were both centred on BACK alone.
        # The top press render centres them on the pair.
        pair = [c["x"] for c in d.deck if c["id"] in ("deck_right.beat_jump_back","deck_right.beat_jump_fwd")]
        for mark in marks:
            if len(pair)==2 and mark.get("id") in ("deck_right.beat_jump_frame","deck_right.beat_jump_frame_edge"):
                x0,y0,x1,y1=mark["rect"]
                dx=(sum(pair)-x0-x1)/2
                mark={**mark,"rect":[x0+dx,y0,x1+dx,y1]}
            records[repr(mark)]=mark
        marks=list(records.values())
    if d.id == "rane-seventy":
        import seventy
        marks = list(seventy.marks(marks))
    if d.id == "ddj-rev5":
        # Numerals are integral to the four-cell optical window.
        marks = [m for m in marks if not m.get("id", "").endswith((".bpm_1", ".bpm_2", ".bpm_4", ".bpm_8"))]
    stacks = []
    for mark in marks:
        if not isinstance(mark, dict):
            continue
        if d.id=="reloop-ready" and mark.get("id","").endswith(".fx_rule"):
            continue
        if d.id=="ddj-flx4" and flx4.mark(mark,img,s,draw,P):
            continue
        k = mark.get("kind", "")
        if k == "brand_mark":
            continue
        rect = mark.get("rect")
        ink = color(mark.get("color"), dim)
        if isinstance(rect, list) and len(rect) == 4 and all(isinstance(t, (float, int)) for t in rect):
            if _special_mark(d, mark, img, s, draw, P, ink):
                continue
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
                if isinstance(mark["text"], list):
                    stacks.append(mark)
                    continue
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
            if r > 0 and d.id=="ddj-flx4" and mark.get("id","").endswith((".cue_bezel",".play_bezel")):
                # Actual printed arc. Calculate subpixel coverage locally so a
                # 0.45 mm edge survives close inspection without stepping.
                pad=round(r*s)+4
                cx,cy=P(x,y)
                k=8
                mask=Image.new("L",(2*pad*k,2*pad*k))
                pen=ImageDraw.Draw(mask)
                tx,ty=(x*s-cx+pad)*k,(y*s-cy+pad)*k
                half=mark["line_mm"]*.5
                for radius,value in ((r+half,255),(r-half,0)):
                    rad=radius*s*k
                    pen.ellipse((tx-rad,ty-rad,tx+rad,ty+rad),value)
                img.paste(ink,(cx-pad,cy-pad,cx+pad,cy+pad),mask.resize((2*pad,2*pad),Image.Resampling.LANCZOS))
            elif r > 0:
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
    if d.id == "rane-seventy":
        seventy.print_panel(d, draw, P, text, segment, white, dim)
    if d.id in mixer250.XONE:
        import xone
        xone.scales(d,draw,s)
    if d.id == "cdj-3000x":
        import cdjx
        cdjx.plate(draw, s)
    if d.id == "sc6000m-prime":
        import sc6m
        sc6m.graphics(draw, s)
    if d.id == "sc5000-prime":
        import sc5
        sc5.graphics(draw,s)
    for c in review_fit.controls(d, d.deck):
        if d.id in ("sc6000m-prime", "sc5000-prime"):
            continue
        if d.id in ("cdj-3000x","cdj-2000nxs2","djs-1000","ddj-200","xdj-1000mk2"):
            continue
        if mk3_review.print_control(d, c, text, segment, white, dim):
            continue
        if turntable_review.print_control(d, c, draw, P, text, segment, white, dim):
            continue
        typ = c["type"]
        if d.id == mixer250.XONE23:  # The whole scale is printed by mixer23.art.
            continue
        if d.id == "rane-seventy" and (typ in ("knob","rotary_switch","joystick") or typ.endswith("fader")):
            continue
        if d.id=="reloop-ready":
            if c["id"].endswith((".param_left",".param_right",".fx1_on",".fx2_on",".fx3_on")):
                continue
            if c["id"].endswith(".loop"):
                c={**c,"sublabel":None}
        if d.id == "rane-four":
            if c["id"]=="mixer.fx_joystick" or (c["id"].startswith("mixer.ch") and c["id"].endswith("_fx")):
                continue
            if c["id"]=="mixer.mic1_echo_switch":
                c={**c,"label":"ON"}
            # Four prints one shared legend between the Beat Jump pair and
            # larger numbers at individual channel datums in deck_print.
            if c["id"].endswith(".beat_jump_back"):
                c = {**c, "sublabel": None}
            if c["id"].startswith("mixer.fader_ch"):
                c = {**c, "label": None}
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
        if d.id == "ddj-rev1" and c["id"] in ("mixer.load_1", "mixer.load_2"):
            # 46 source pixels inward at 3.02 px/mm. The keys themselves
            # are plain rubber, with LOAD between each key and the encoder.
            for sign, word in zip((-1, 1), c["side_label"]):
                if word:
                    text(x + sign * 15.15, y, word, 3.1, 10.1)
            continue
        if d.id=="ddj-flx10" and c.get("lit_ring") and c.get("cap") and c["style"]=="transport":
            text(x,y-c["lit_ring"]["outer_dia"]/2-4.85,c.get("label"),3.45,31)
            continue
        if typ.endswith("fader"):
            if d.id == "djm-750mk2":
                continue  # Full scale marks are included in the device artwork.
            if d.id in (*mixer250.XONE,*mixer250.V10,mixer250.MODEL1):
                continue  # Separate scales for 45 and 60 mm line faders.
            x, y, horiz, sw, length = slot(c)
            half = v(c.get("travel_mm"), length - 5) / 2
            if d.id == "djm-a7":  # Plate paths 1912–1917 show only three crossfader marks.
                continue
            if d.id=="ddj-flx4" and c["id"]=="mixer.crossfader":
                continue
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
            skirt = max(w, v(c.get("skirt_dia")), v(c.get("ring_dia"))) / 2
            if c.get("skirt_dia") or d.id == "reloop-mixtour-pro":
                _rotary_scale(d, c, skirt, tone_at(x, y, dim), draw, P, s, segment, marks)
            elif typ != "encoder":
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
            # Preserve existing measured positions if visible. Otherwise move
            # the center of the word just beyond the lip and the upper tick.
            above = max(l / 2 + 4.6, skirt + (2.25 if typ == "encoder" else 3.62))
            below = max(l / 2 + 3.6, skirt + 2.22)
            if d.id == "djm-a9" and c["id"].endswith(".color"):
                above = 16.83  # the 2.3 mm LOCK box sits between COLOR and the arc
            if d.id == "x1850-prime":
                below = max(below, v(c.get("sublabel_gap_mm")) + l / 2, skirt + 3.05)
                text(x, y + below, c.get("sublabel"), v(c.get("legend_mm"), 2.85), max(w + 5, 20))
                text(x, y - above, c.get("label"), 2.9, max(w + 5, 20))
                continue
            if d.id == "rane-system-one" and ".sweep_fx" in c["id"]:
                below = 13.1
            text(x, y - above, c.get("label"), 2.9, max(w + 5, 20))
            text(x, y + below, c.get("sublabel"), 2.85, max(w + 5, 20))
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
    if d.id=="reloop-ready":
        import ready
        ready.panel(d,draw,P,text,segment,white)
    if d.id == "rane-four":
        import four

        four.deck_print(text, segment, draw, P)
    for mark in stacks:
        _panel_lines(img, d, mark, s, printed, color(mark.get("color"), white))
    review_fit.extras(d, img, s, draw, P, text, segment, white, dim)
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


def cap_colors(device, control, text_ink, base):
    # These are measured cap finishes. The generic button styles use a dark
    # legend and otherwise risk putting that same ink on a dark substrate.
    if device == "reloop-rp-8000-mk2" and control.get("style") == "rubber unlit":
        return "#e3e4e8", color(control.get("cap_color"), base)
    if device == "djcontrol-inpulse-200-mk2" and control["id"].endswith(".shift"):
        return color(control.get("light"), text_ink), color(control.get("cap_color"), base)
    return text_ink, base


def cap(text, ink, base, width_mm, depth_mm):
    """Print at a single texel density in X and Y, including on round keys."""
    ppm = min(24, 640 / max(width_mm, depth_mm))
    w = max(16, round(width_mm * ppm))
    d = max(16, round(depth_mm * ppm))
    im = Image.new("RGB", (w, d), base)
    if text == "∩ CUE":
        text = "🎧 CUE"
    if marks.print_icon(im, text, ink, width_mm, depth_mm, font):
        return im
    if letterfit.paint(im, text, ink, base, width_mm, depth_mm):
        return im
    dr = ImageDraw.Draw(im)
    cx, cy = w / 2, d / 2
    if text in (">||", "▶Ⅱ", "▶/Ⅱ", "▶❚❚", "▶ ||", "▶/II", "►/II", "▶/||"):
        r = min(w * .18, d * .24, ppm * 3)
        dr.polygon([(cx - 1.6*r, cy - r), (cx - 1.6*r, cy + r), (cx - .15*r, cy)], ink)
        for dx in (.26, 1.06):
            dr.rectangle((cx + dx*r, cy - r, cx + (dx+.4)*r, cy + r), ink)
    else:
        lines = text.split("\n")
        line_height = min(d * .73 / len(lines), ppm * 4.6)
        size = min(line_height * .86, d * .57, ppm * 3.8)
        max_length = max((font(round(size)).getlength(line) for line in lines),default=0)
        if max_length > w * .86:
            size *= w * .86 / max_length
        for i, line in enumerate(lines):
            lettering(dr,(cx,cy+(i-(len(lines)-1)/2)*line_height),line,ink,size,w*.88)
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
