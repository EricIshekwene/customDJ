"""Local corrections from inspection of mounted parts. All dimensions in mm.

The source records stay intact. Panel adjustments affect print only, never a
control datum. Captions below are drawn into the case or actuator texture.
"""

from math import cos, radians, sin
from PIL import Image, ImageDraw

LP = "audio-technica-at-lp140xp"
I200 = "djcontrol-inpulse-200-mk2"
I300 = "djcontrol-inpulse-300-mk2"
SILVER = "djcontrol-inpulse-500-silver-edition"
I500 = (SILVER, "inpulse-500")
T7 = "djcontrol-inpulse-t7"
INPULSE = (I200, I300, T7, *I500)


def panels(d, marks):
    return list(_marks(d, marks))


def _marks(d, marks):
    for q in marks:
        if not isinstance(q, dict):
            yield q
            continue
        k, n = d.id, q.get("id", "")
        if k == I300 and ".mode_box" in n:
            # Dark numerals on the pale strips in the straight-on 300 view.
            q = dict(q, text_color="#26272b")
        if k in I500 and n in ("mixer.energy_arc", "mixer.energy_text",
                                "mixer.xfader_curve_icons"):
            continue
        yield q


def controls(d, deck):
    for c in deck:
        n, k = c["id"], d.id
        if k == LP and n in ("pitch.reverse", "pitch.quartz"):
            # Keep the title outside the full liner, using the measured gap.
            continue
        if k in I500 and (n == "mixer.browse" or n.endswith(".loop_in")):
            c = dict(c, sublabel=None)
        yield c


def extras(d, img, s, draw, P, text, segment, white, dim):
    import ink
    k = d.id
    if k == LP:
        for c in d.deck:
            if c["id"] in ("pitch.reverse", "pitch.quartz"):
                y = c["y"] + c["hole_dia"]/2 + c["sublabel_gap_mm"] + .8
                text(c["x"], y, c["sublabel"], c["legend_mm"], 20)
    if k in I500:
        # The original PUSH icon is a little ring with a return arrow, below
        # the red energy halo. A second PUSH from the knob would mask it.
        fg = "#202124" if k == SILVER else white
        src = {q["id"]:q for q in d.data["top_panel"]["panels_and_prints"]}
        arc = src["mixer.energy_arc"]
        x, y = arc["centre"]
        r = arc["r"]
        for start, stop in [(arc["from_deg"],118), (151,arc["to_deg"])]:
            draw.arc(P(x-r, y-r, x+r, y+r), start, stop, fg, max(1,round(.4*s)))
        ink._ring_caption(img, s, (x,y), r, -135, dict(src["mixer.energy_text"],
                           text_color=fg, text_size=2))
        x, y = 271, 51
        draw.arc(P(x-3,y-3,x+3,y+3), -159, 170, fg, max(1,round(.29*s)))
        draw.polygon([P(x-3.8,y-.7),P(x-2.2,y-.8),P(x-2.85,y+.5)],fg)
        for c in d.deck:
            if c["id"].endswith(".loop_in"):
                text(c["x"], c["y"]+5.49, "4BEAT", 1.86, 10)
    if k in (*I500,T7):
        # Three switch positions, separate from the moving slider. The source
        # uses tiny ramp silhouettes on the T7 and both 500 finishes.
        x, y = (326.3,226.8) if k == T7 else (270.5,243)
        fg = "#202124" if k == SILVER else white
        for i in (-1,0,1):
            a = x + i*3.8
            steps = [(-1,.8),(-.02,-.8),(1,.8)] if i == -1 else (
                [(-1,.8),(-.96,-.8),(.96,-.8),(1,.8)] if i == 0 else
                [(-1,0),(0,-.84),(1,0),(0,.84),(-1,0)])
            draw.line([P(a+u,y+v) for u,v in steps],fg,max(1,round(s*.34)))


def _guide(S, p, c):
    """Measured emitter outlines. 200 supplies all three vertex positions.
    The 300 and 500 give spans and directions. Match the slant of the lens
    in each top photograph and retain the nominal centre of its envelope.
    """
    leds = c["leds"]
    if c.get("triangle_mm"):
        points = [(x-c["x"],c["y"]-y,.019) for x,y in c["triangle_mm"]]
    else:
        w, h = leds["w"], leds["d"]
        direction = leds["points"]
        if direction in ("up","down"):
            sy = h if direction=="up" else -h
            points = [(-w*.5,sy*.5,.019),(-w*.5,-sy*.25,.019),(w*.5,-sy*.5,.019)]
        else:
            sx = w if direction=="down-right" else -w
            points = [(-sx*.5,h*.5,.019),(sx*.39,h*.035,.019),(sx*.5,-h*.5,.019)]
    S.housings.prism(p, "Indicator lens", points, (0,0,.14), S.gel(c["light"]))


def _pad(S, p, c, w, d, h):
    """The same diffuser stock with a printed corner, on the mould itself."""
    import ink, four
    number = str(c.get("pad_number") or c["corner_number"])
    shade = c["photo_color"]
    color = c.get("number_print")
    ink_color = color["color"] if isinstance(color,dict) else "#1e181f"

    def art():
        image = four.diffuser(shade).resize((round((w-1.4)*12),round((d-1.4)*12)),
                                           Image.Resampling.BICUBIC)
        ImageDraw.Draw(image).text((image.width-21,image.height-23),number,
                                   font=ink.font(29), anchor="mm", fill=ink_color)
        return image

    S.surfaces.pad(p,c,w,d,h)
    cap = next(obj for obj in p.children if obj.name.startswith("Silicone pad"))
    cap.material_slots[0].link = "OBJECT"
    cap.material_slots[0].material = S.mat(
        "Diffuser • pad "+shade+" #"+number,r=.46, glow=.6,image=art)
    cap["printSurface"] = "integral"


def _fx_key(S, p, c, w, d, h):
    import ink
    bar = c["lit_bar"]
    def art():
        image = Image.new("RGB",(round((w-.8)*24),round((d-.8)*24)),c["cap_color"])
        pen = ImageDraw.Draw(image)
        x,y = image.width*.5,image.height*.5
        pen.text((x,y-16),c["cap_text"],font=ink.font(79),fill="#f2f2f2",anchor="mm")
        y += bar["dy"]*24
        a,b = 12*bar["w"],12*bar["d"]
        pen.rounded_rectangle((x-a,y-b,x+a,y+b), b*.45, fill=bar["color"])
        return image
    S.box(p,0,0,.01,c["hole"]["w"],c["hole"]["d"],.15,S.recess,1,.05,"Key opening")
    surface = S.mat("Cap • T7 light bar "+c["cap_text"], r=.47, glow=.18, image=art)
    key = S.box(p,0,0,.04,w,d,h-.04,surface,c["corner_r"],.4,"Key",True)
    key["printSurface"]="integral"


def _inpulse(S, p, c, w, d, h):
    kind, n = c["type"], c["id"]
    if c.get("style") == "indicator_triangle":
        _guide(S,p,c)
    elif kind=="performance_pad" and ("pad_number" in c or "corner_number" in c):
        _pad(S,p,c,w,d,h)
    elif kind=="switch" and c.get("rotation_deg")==90:
        S.box(p,0,0,.01,d,w,.32,S.recess,.51,.12,"Pivot")
        S.box(p,0,0,.24,d*.37,w*.86,h-.52,S.black,.34,.11,"Slide")
        for i in range(-2,3):
            S.box(p,i*d*.054,0,h-.3,.21,w*.72,.3,S.poly,.1,.065,"Rib")
    elif S.dev.id in I500 and n=="mixer.browse":
        S.dial(p,c,w,h)
        a,b = c["silver_ring"],c["energy_ring"]
        S.tube(p,0,0,.02,a["inner_dia"]/2,a["outer_dia"]/2,.51,S.steel,96,"Steel trim")
        S.tube(p,0,0,.02,b["inner_dia"]/2,b["outer_dia"]/2,.2,S.gel(b["color"]),112,"Energy ring")
    elif S.dev.id == T7 and c.get("lit_bar"):
        _fx_key(S,p,c,w,d,h)
    elif S.dev.id == T7 and kind=="paddle_lever":
        # Stock opening 27.38 x 30.81. Keep inside that printed outline.
        # Three ridges are moulded into each grey 19 x 20 mm handle.
        S.box(p,0,0,.01,25.1,28.6,.29,S.recess,1.4,.085,"Pocket")
        rocker = S.holder("FX rocker "+n,p,(0,0,.31))
        material = S.mat("T7 paddle",c["cap"]["color"],.47)
        S.box(rocker,0,0,-.07,w*.73,d*.72,h*.44,S.black,.58,.22,"Rocker shaft")
        S.box(rocker,0,0,h*.35,w,d,h*.65-.7,material,1.4,.62,"Lever grip")
        for j in (-1,0,1):
            S.box(rocker,0,j*4.2,h-.74,w-1,1.5,.43,material,.71,.2,"Grip ridge")
    else:
        return False
    return True


def component(dev, p, c, w, d, h):
    import __main__ as S
    if dev.id == "djm-s11" and c["id"] == "front.mic_on_off":
        # Front photograph shows a cylindrical lever in a long slot.
        frame = c["frame"]
        S.box(p,0,0,.01,frame["w"],frame["hgt"],.22,S.recess,3.2,.08,"Slide slot")
        S.cyl(p,0,7.85,.17,w/2,h-.17,S.nickel,.19,56,"Microphone switch")
        return True
    if dev.id in INPULSE:
        return _inpulse(S,p,c,w,d,h)
    if dev.id == LP and c["id"] == "deck.target_light_post":
        # LP140XP manual p5. The adjoining feature is concentric, not square.
        S.cyl(p,0,0,.012,c["ring_dia"]/2,.27,S.recess,.11,72,"Post recess")
        S.tube(p,0,0,.18,c["inner_dia"]/2,w/2,.6,S.black,72,"Post ferrule")
        S.cyl(p,0,0,.22,c["inner_dia"]/2,h-.22,S.nickel,.33,72,"Post")
        return True
    return False


def wall_rows(dev, face, rows):
    for r in rows:
        t = r.get("text")
        if dev.id == "djm-s11":
            if face == "front" and t == "OFF" and r.get("x") == 37.5:
                r = dict(r, z=42.4)
            if face == "rear" and t in ("L", "R"):
                # The letters sit on the upper right of each XLR and upper
                # left of each AUX jack in the outside view of the rear.
                if r.get("x_rear_view")==239.5:
                    r = dict(r, x_rear_view=239.14, z=r["z"]+5.08)
                elif r.get("z")==33.5:
                    r = dict(r, x_rear_view=125.3 if t=="R" else 151.3, z=34.3)
            if face=="rear" and t=="MASTER 1":
                r = dict(r,rect_xz_rear_view=[100,38.25,155,40.7])
        yield r


def wall(dev, face, mark, draw, xy, fg):
    if dev.id=="djm-s11" and face=="rear":
        mark(136.9,12.3,"1 GND",1.77)
        mark(147.7,13.2,"2 HOT",1.77)
        mark(147.7,11.25,"3 COLD",1.7)
