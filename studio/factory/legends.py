"""Draw pictograms for descriptive dossier labels at millimetre-scale print sizes.

Wall coordinates are supplied by the shell builder. The top-edge callouts
already have independent measured rectangles in panels_and_prints.
"""
import re


def glyph(draw, rect, kind, ink):
    """Paint a small symbol into a pixel rectangle, returning whether it was recognized."""
    left, top, right, bottom = rect
    w, h = right - left, bottom - top
    if min(w, h) < 1:
        return False

    def at(x, y):
        return round(left + w * x), round(top + h * y)

    def area(x, y, x1, y1):
        return (*at(x, y), *at(x1, y1))

    pen = max(1, round(min(w, h) * 0.115))

    def line(*points):
        draw.line([at(*q) for q in points], ink, pen, joint="curve")

    if kind == "power":
        draw.arc(area(.055, .11, .945, .985), 301, 599, fill=ink, width=pen)
        line((.5, 0), (.5, .54))
    elif kind == "headphones":
        draw.arc(area(.03, .045, .97, .925), 180, 360, fill=ink, width=pen)
        for x in (.03, .75):
            draw.rounded_rectangle(area(x, .48, x+.22, .96), pen*.6, fill=ink)
    elif kind == "lock":
        draw.arc(area(.24, .025, .76, .68), 180, 360, fill=ink, width=pen)
        draw.rectangle(area(.12, .36, .88, .91), outline=ink, width=pen)
        line((.5, .55), (.5, .70))
    elif kind == "speaker":
        draw.polygon([at(*p) for p in [(.03,.32),(.24,.32),(.5,.07),(.5,.93),(.24,.68),(.03,.68)]], ink)
        draw.arc(area(.36,.26,.73,.74), -64, 64, fill=ink, width=pen)
        draw.arc(area(.12,.05,.96,.95), -64, 64, fill=ink, width=pen)
    elif kind == "plug":
        for x in (.32, .68):
            line((x, .04), (x, .37))
        draw.rectangle(area(.17, .34, .83, .56), fill=ink)
        draw.pieslice(area(.17, .29, .83, .76), 0, 180, fill=ink)
        line((.5, .68), (.5, .98))
    elif kind in ("phone", "tablet"):
        pad = .23 if kind == "phone" else .12
        draw.rounded_rectangle(area(pad, .02, 1-pad, .98), pen, outline=ink, width=pen)
        draw.point(at(.5, .77), fill=ink)
    elif kind == "laptop":
        draw.rectangle(area(.11, .12, .89, .72), outline=ink, width=pen)
        line((0, .88), (1, .88))
    elif kind == "dot":
        draw.ellipse(rect, fill=ink)
    elif kind in ("arrow_up", "arrow_right", "arrow_down", "arrow_left"):
        triangles = {
            "arrow_up": [(.5, 0), (1, 1), (0, 1)],
            "arrow_right": [(1, .5), (0, 1), (0, 0)],
            "arrow_down": [(.5, 1), (0, 0), (1, 0)],
            "arrow_left": [(0, .5), (1, 0), (1, 1)],
        }
        draw.polygon([at(*p) for p in triangles[kind]], fill=ink)
    else:
        return False
    return True


def wall_tokens(label):
    """Return symbols and literal print, excluding placement notes."""
    if not isinstance(label, str) or re.search(r'\b(?:top edge|top face)\b',label,re.I):
        return []
    if not re.search(r'\bicons?\b',label,re.I):
        return [('text',label)] if label.strip() else []
    tokens=[]
    for m in re.finditer(r'\b(headphones|power|lock|laptop|plug|speaker|phone|tablet|usb|20W|5V 3A)\b',label,re.I):
        s=m.group(0)
        if s.upper() in ('USB','20W','5V 3A'):
            tokens.append(('text',s))
        else:
            tokens.append(('glyph',s.lower()))
    return tokens


def wall_label(draw, center, label, color, size, width, lettering):
    """Lay out a single horizontal wall legend using the caller's font renderer."""
    tokens=wall_tokens(label)
    if not tokens:
        return False
    if len(tokens)==1 and tokens[0][0]=='text':
        lettering(draw,center,tokens[0][1],color,size,width)
        return True
    widths=[1 if kind=='glyph' else len(value)*.52 for kind,value in tokens]
    span=sum(widths)+.31*(len(widths)-1)
    scale=min(size,width/span)
    x,y=center
    x-=span*scale/2
    for (kind,value),factor in zip(tokens,widths):
        w=factor*scale
        if kind=='glyph':
            glyph(draw,(x,y-scale/2,x+w,y+scale/2),value,color)
        else:
            lettering(draw,(x+w/2,y),value,color,scale,w)
        x+=w+.31*scale
    return True
