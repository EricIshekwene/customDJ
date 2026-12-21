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
MIXTRACK = ("mixtrack-pro-fx", "mixtrack-platinum-fx")
NUMARK = ("mixstream-pro-plus", "ns4fx", *MIXTRACK)


def panels(d, marks):
    batch = list(_marks(d, marks))
    if d.id=="djm-a9":
        # The glass field is a background, behind AUTO, TAP, BEAT and X-PAD.
        batch.sort(key=lambda m: m.get("id") != "beat_fx.glass_panel")
    return batch


def _marks(d, marks):
    for q in marks:
        if not isinstance(q, dict):
            yield q
            continue
        k, n = d.id, q.get("id", "")
        if k=="numark-scratch" and n.startswith(("line.meter_div_","line.xf_end_")):
            # Page 5 gives a horizontal rectangle plus a quarter turn.
            # Transfer its centre and swap the extents before rasterizing.
            x,y,a,b=q["rect"]
            u,v=(x+a)/2,(y+b)/2
            r,l=(b-y)/2,(a-x)/2
            q=dict(q,rect=[u-r,v-l,u+r,v+l],rot_deg=0)
        if k=="mixstream-pro-plus" and n=="scale_text_1":
            # 1920 px overhead, local MIX / VOLUME axis spacing ~86 px
            # per 25 mm. The small left glyph is 23 px left and 25.5 px
            # down from the MIX axis, not under the 11.7 mm skirt.
            q=dict(q,rect=[10.2,23.8,12.8,26.0])
        if k=="ns4fx" and n in ("deck_right.booth_text","deck_right.main_text"):
            q=dict(q,text_color=q["color"])
        if k == I300 and ".mode_box" in n:
            # Dark numerals on the pale strips in the straight-on 300 view.
            q = dict(q, text_color="#26272b")
        if k in I500 and n in ("mixer.energy_arc", "mixer.energy_text",
                                "mixer.xfader_curve_icons"):
            continue
        if k=="djm-s7" and n=="deck_left.fx_sub_2":
            q = dict(q, text="SW FX")  # neutral replacement for software name
        if k=="djm-s5":
            if n.startswith("mixer.sel_pc_"):
                q = dict(q, icon="laptop")
            if n in ("headphones.min","headphones.max","headphones.cue","headphones.master"):
                x,y,a,b = q["rect"]
                q = dict(q, rect=[x,y+1.45,a,b+1.45], text_color=q["color"])
            if n in ("fx.depth_min","fx.depth_max"):
                x,y,a,b = q["rect"]
                q = dict(q,rect=[x,y+1.1,a,b+1.1])
        yield q


def controls(d, deck):
    for c in deck:
        n, k = c["id"], d.id
        if k == LP and n in ("pitch.reverse", "pitch.quartz"):
            # Keep the title outside the full liner, using the measured gap.
            continue
        if k in I500 and (n == "mixer.browse" or n.endswith(".loop_in")):
            c = dict(c, sublabel=None)
        if k in NUMARK and _scaled(c):
            # This family prints the name BELOW the endpoint values.
            # Keep the measured endpoint rectangles, redraw only the title.
            if c["scale"]["ticks"]==2:
                continue
            c=dict(c,sublabel=None)
        if k=="omnis-duo" and c["type"]=="knob" and c.get("style","").startswith("knob_knurled_dot"):
            # Dots and split arcs are already individual marks on this plate.
            c=dict(c,skirt_dia=c["dia"],scale={"ticks":0})
        if _relabel(k, n) or (k,n) in (("djm-s7","mixer.hp_cue_fader"), ("djm-s5","headphones.cue_fader")):
            continue
        yield c


# The measured scales around these knobs are on the plate already. Include
# the full scale in the clearance and never add a second generic set of ticks.
_MIXER_TITLES = {
    "djm-900nxs2": {"scfx.parameter":13.42, "fx.level_depth":13.43},
    "djm-a9": {"mic.fx_parameter":13.24, "mic.reverb_parameter":13.24},
    "djm-s5": {"mixer.filter_1":12.62, "mixer.filter_2":12.62,
               "browse.browse":15.6, "fx.level_depth":12.37,
               "headphones.mix":9.3,"headphones.level":9.3},
}


def _relabel(k,n):
    return _MIXER_TITLES.get(k,{}).get(n)


def _mixer_art(d, P, draw, text, segment, white):
    for c in d.deck:
        n = c["id"]
        dy = _relabel(d.id,n)
        if not dy:
            continue
        x,y = c["x"],c["y"]
        fg = c.get("legend_color",white)
        text(x, y-dy, c["label"], c.get("legend_mm",2.52), 22, fg)
        cfg = c.get("scale",{})
        if cfg.get("ticks"):
            r = c["skirt_dia"]/2+.19
            for angle in ([-149,149] if cfg["ticks"]==2 else [-149,0,149]):
                a = radians(angle)
                b = r + (.89 if r<7 else 1.35)
                segment(x+sin(a)*r,y-cos(a)*r,x+sin(a)*b,y-cos(a)*b,fg,.4)
    for q in d.data["top_panel"]["panels_and_prints"]:
        if q.get("id") in ("headphones.cue_ticks", "headphones.cue_ticks_low"):
            for x in q["x"]:
                segment(x,q["y"][0],x,q["y"][1],q["color"],q["line_mm"])
        if q.get("id")=="mixer.hp_cue_lines":
            for x in q["x"]:
                segment(x,q["y"][0],x,268.2,q["color"],q["line_mm"])
                segment(x,271.5,x,q["y"][1],q["color"],q["line_mm"])


def extras(d, img, s, draw, P, text, segment, white, dim):
    import ink
    k = d.id
    if k in NUMARK:
        _scales(d,text,segment,white)
    if k in _MIXER_TITLES or k=="djm-s7":
        _mixer_art(d, P, draw, text, segment, white)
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
    if dev.id in (*MIXTRACK,"ns4fx") and c["id"].endswith(".pitch_bend_down"):
        S.keys(p,dict(c,cap_text="−"),w,d,h)
        return True
    if dev.id=="omnis-duo" and c.get("style")=="pill_navy_framed":
        _shift(S,p,c,w,d,h)
        return True
    if dev.id=="numark-scratch" and c["id"].endswith("_line_phono"):
        frame=c["frame"]
        S.box(p,0,0,.014,frame["w"],frame["hgt"],.32,S.recess,3.51,.11,"Slide frame")
        S.cyl(p,0,2.1,.19,w/2,h-.19,S.poly,.52,52,"Source switch")
        return True
    if dev.id in ("djm-a9","djm-900nxs2","djm-s5"):
        return _mixers(S,p,c,w,d,h)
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
        if dev.id=="numark-scratch" and face=="rear" and t=="LINE":
            r=dict(r,z=36.12,size=1.35)
        if dev.id=="ns4fx" and face=="rear" and t=="LEFT":
            r=dict(r,x_rear_view=164.75)
        if dev.id=="mixstream-pro-plus" and face=="front" and r.get("rect_xz")==[223.6,36.0,228.0,38.8]:
            yield dict(kind="printed_text",x=225.83,z=37.04,size=3.12,text="headphones icon")
            r=dict(r,rect_xz=[222.63,35.15,229.0,39.0])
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
        if dev.id=="djm-s7" and face=="rear" and t in ("3 COLD","BALANCED"):
            continue  # frame edge is broken behind both captions in rear view
        yield r


def wall(dev, face, mark, draw, xy, fg):
    if dev.id=="ns4fx" and face=="front":
        mark(65.72,26.02,"headphones icon",3.81)
    if dev.id=="omnis-duo" and face=="rear":
        # Functional pictograms from DRI1882B, p.27.
        for x,z,symbol in [(60,34.5,"plug"),(166.5,34,"laptop"),(254.9,16.5,"lock")]:
            mark(x,z,symbol+" icon",4.4)
    if dev.id=="djm-s7" and face=="rear":
        import ink
        bg = ink.color(dev.body.get("engine",{}).get("face_color"), "#1a1b1f")
        for x,z,t,half in [(147.12,9.94,"3 COLD",4.49),(177.74,10.28,"BALANCED",7.35)]:
            draw.rectangle((*xy(x-half,z+.75),*xy(x+half,z-.75)), fill=bg)
            mark(x,z,t,1.92,fg,2*half-.3)
    if dev.id=="djm-s11" and face=="rear":
        mark(136.9,12.3,"1 GND",1.77)
        mark(147.7,13.2,"2 HOT",1.77)
        mark(147.7,11.25,"3 COLD",1.7)


def _touch(S,p,c,w,d):
    """UV on the physical touch strip. NXS2 has two rows of eight targets
    in total. A9 uses 40 blue indicators along its upper edge instead.
    """
    import ink
    ppm = 21
    a,b = w-.4,d-.4
    def art():
        image=Image.new("RGB",(round(ppm*a),round(ppm*b)),"#151519")
        pen=ImageDraw.Draw(image)
        def point(x,y):
            return round(ppm*(x+a/2)),round(ppm*(y+b/2))
        def dot(x,y,r,fill):
            pen.ellipse((*point(x-r,y-r),*point(x+r,y+r)),fill)
        if c.get("legends"):
            f="#ededf1"
            for item in c["legends"]:
                x,y=item["x"]-c["x"],item["y"]-c["y"]
                pen.text(point(x,y),item["text"],font=ink.font(round(item["size"]*ppm*1.23)),fill=f,anchor="mm")
                for i in range(-7,8):
                    for j in range(-6,7):
                        if abs(i)>=6 or abs(j)>=5:
                            dot(x+i*.74,y+j*.70,.18,"#c3c4c9")
            pen.rounded_rectangle((*point(-22.7,-1),*point(22.7,1)),.85*ppm,f)
            for sign in (-1,1):
                pen.line([point(sign*x,y) for x,y in [(23,-1.15),(24.4,0),(23,1.15)]],f,round(.46*ppm))
        else:
            count=c["leds"]["count"]
            for i in range(count):
                dot((i-(count-1)*.5)*1.51,-3.12,.39,c["light"])
            for i in range(-2,3):
                x=12*i
                pen.line((point(x,-2),point(x,-.09 if i else 1.34)),"#cfd0d5",round(ppm*.31))
        return image
    S.box(p,0,0,.005,w+.62,d+.62,.12,S.recess,.69,.034,"Touch recess")
    coating=S.mat("Touch field • "+S.dev.id,r=.29,glow=.16,image=art)
    key=S.box(p,0,0,.053,w,d,.62,coating,.62,.2,"Touch strip",True)
    key["printSurface"]="integral"


def _mixers(S,p,c,w,d,h):
    n=c["id"]
    if n in ("fx.x_pad","beat_fx.x_pad"):
        _touch(S,p,c,w,d)
    elif n in ("beat_fx.quantize","beat_fx.auto_tap") and S.dev.id=="djm-a9":
        S.cyl(p,0,0,.021,c["ring"]["dia"]/2,.155,S.poly,.044,52,"Annulus")
        S.cyl(p,0,0,.14,c["hole_dia"]/2,.125,S.recess,.043,52,"Opening")
        dot=c.get("led_dot")
        if dot:
            r=dot["dia"]/2
            S.tube(p,0,0,.16,r,w/2,h-.16,S.black,48,"Key")
            S.cyl(p,0,0,.17,r,h-.18,S.gel(dot["color"]),.11,48,"Status lens")
        else:
            S.cyl(p,0,0,.16,w/2,h-.16,S.black,.31,48,"Key")
    elif S.dev.id=="djm-s5" and n.startswith("mixer.input_select_"):
        frame=c["housing"]
        a,b=frame["window"]
        S.box(p,0,0,.019,frame["w"],frame["d"],.39,S.poly,.48,.17,"Selector housing")
        S.box(p,0,0,.34,a,b,.16,S.recess,.39,.044,"Selector recess")
        x=-a/2+2.21
        S.box(p,x,0,.48,4.04,b-.62,h-.75,S.black,.38,.2,"Selector slide")
        for i in range(-2,3):
            S.box(p,x+i*.71,0,h-.28,.42,b-.94,.28,S.poly,.18,.09,"Grip rib")
    elif S.dev.id=="djm-s5" and n=="browse.browse":
        S.dial(p,c,w,h)
        q=c["bezel"]
        S.tube(p,0,0,.02,q["inner_dia"]/2,q["outer_dia"]/2,.42,S.nickel,72,"Encoder trim")
    else:
        return False
    return True


def _scaled(c):
    return c["type"]=="knob" and (c.get("scale") or {}).get("ticks") in (2,41,45)


def _scales(d,text,segment,fg):
    for c in d.deck:
        if not _scaled(c):
            continue
        x,y = c["x"],c["y"]
        r = c["skirt_dia"]*.5
        cfg=c["scale"]
        if cfg["ticks"]==2:
            # The little radial dashes stop well before MIN/MAX on the
            # straight-on reference. The top mark is present only on EQ.
            end=155 if c["id"] in ("mixer.cue_gain","mixer.cue_mix") and d.id in MIXTRACK else 145
            for angle in (-end,end):
                a=radians(angle)
                segment(x+sin(a)*(r+.24),y-cos(a)*(r+.24),
                        x+sin(a)*(r+1.25),y-cos(a)*(r+1.25),fg,.38)
            if cfg.get("centre_mark"):
                segment(x,y-r-.23,x,y-r-1.58,fg,.49)
            gap=4.44 if d.id in MIXTRACK or d.id=="ns4fx" else 4.11
        else:
            gap=4.83 if d.id in MIXTRACK else 5.69 if d.id=="mixstream-pro-plus" else 4.58
        if c.get("sublabel"):
            text(x,y+r+gap,c["sublabel"],2.24,16.5,fg)


def _shift(S,p,c,w,d,h):
    """The small pill uses a physical millimetre aspect ratio for letterforms."""
    import ink
    b=.23*h
    frame=c["inner_frame"]
    def art():
        ppm=27
        a,t=round((w-2*b)*ppm),round((d-2*b)*ppm)
        image=Image.new("RGB",(a,t),c["cap_color"])
        pen=ImageDraw.Draw(image)
        rx,ry=frame["w"]*ppm/2,frame["d"]*ppm/2
        pen.rounded_rectangle((a/2-rx,t/2-ry,a/2+rx,t/2+ry),ry,outline=frame["color"],width=round(.29*ppm))
        ink.lettering(pen,(a/2,t/2),c["cap_text"],"#dfe4ea",2.98*ppm,11.3*ppm)
        return image
    S.box(p,0,0,.018,c["hole"]["w"],c["hole"]["d"],.104,S.recess,c["corner_r"]+.4,.039,"Aperture")
    a=S.mat("Inset • SHIFT",r=.49,glow=.14,image=art)
    key=S.box(p,0,0,.046,w,d,h-.046,a,c["corner_r"],b,"Navy pad",True)
    key["printSurface"]="integral"
