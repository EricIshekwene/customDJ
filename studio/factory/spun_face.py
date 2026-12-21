"""Project the ink and its light mask onto the revolved face itself, in mm."""
import __main__ as S
from PIL import Image, ImageDraw, ImageFont, ImageColor
import numpy as np
import mechanics as M

def finish(c, dia, device):
    key = c["id"].split(".")[-1]
    spec = c.get("cap_face", {})
    label = spec.get("text") or c.get("cap_text") or ("CUE" if key == "cue" else "")
    play = key in ("play", "play_pause") and not label
    fallback = "#e9e9e9" if device == "ddj-rev7" else c["light"]
    color = spec.get("icon_color" if play else "text_color",fallback)
    side = 768
    px = side / dia
    y,x = np.mgrid[-side//2:side//2,-side//2:side//2]
    rho = np.hypot(x,y)
    theta = np.arctan2(y,x)
    plastic = device in ("traktor-mx2","ddj-flx2","ddj-200")
    tone = spec.get("bg", "#242427" if plastic else "#191a1d")
    # A soft anisotropic reflection and fine circular tool marks. The ridges
    # and bevel are still geometric, with the same UVs over the whole face.
    light = 1 if plastic else .75 + .9*np.cos(theta-.9)**12 + .095*np.cos(1.34*rho)
    base = np.array(ImageColor.getrgb(tone))[None,None,:]*np.broadcast_to(light,(side,side))[:,:,None]
    surface = Image.fromarray(np.uint8(base))
    glow = Image.new("RGB",surface.size,"black")
    for image in (surface,glow):
        pen=ImageDraw.Draw(image)
        center=side/2
        if play:
            length=spec.get("icon_mm",dia*.264)*px
            def point(a,b):return (center+a*length,center+b*length)
            pen.polygon([point(-.7,-.29),point(-.7,.29),point(-.1,0)],color)
            pen.line([point(-.04,.33),point(.15,-.33)],color,max(2,round(.055*length)))
            for i in (.26,.55):pen.rectangle([point(i,-.28),point(i+.15,.28)],color)
        elif label:
            height=spec.get("text_mm",dia*(.115 if len(label)>5 else .155))
            font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',round(height*px))
            if font.getlength(label)>side*.78:
                font=font.font_variant(size=int(font.size*side*.78/font.getlength(label)))
            l,t,r,b=font.getbbox(label)
            shift=0
            if spec.get("icon")=="cue_return":
                shift=-1.18*px
                white=spec["icon_color"]
                pen.polygon([(center+px*a,center+px*b) for a,b in [(-.8,1.75),(1,1),(1,2.5)]],white)
                pen.line([(center-px,center+px),(center-px,center+2.5*px)],white,max(1,int(px*.26)))
            pen.text((center-(l+r)*.5,center-(t+b)*.5+shift),label,font=font,fill=color)
    name="Radial face " + key
    a=S.mat(name,r=.45 if plastic else .295,m=.06 if plastic else .71,image=lambda:surface)
    # Only the translucent glyph emits light. Never light an opaque rectangular patch.
    tree=a.node_tree
    if not tree.nodes.get("Glyph transmission") and (label or play):
        tex=tree.nodes.new("ShaderNodeTexImage")
        tex.name="Glyph transmission"
        tex.image=M._pack(name+" light",glow)
        tex.extension="EXTEND"
        tex.location=(-700,-180)
        bs=tree.nodes.get("Principled BSDF")
        tree.links.new(tex.outputs["Color"],bs.inputs["Emission Color"])
        bs.inputs["Emission Strength"].default_value=.72 if device!="ddj-rev7" else .15
    return a


def build(p,c,w,h):
    dev = S.dev.id
    spec = c.get("cap_face",{})
    ring=spec.get("ring",{})
    outer=w/2
    plain=dev in ("traktor-mx2","ddj-flx2","ddj-200")
    radius=spec.get("dia", w-(.55 if plain else 3.4))/2
    hole=c.get("hole_dia",w+1.2)/2
    seat=max(outer+.06,hole-.05)
    S.cyl(p,0,0,.012,seat,.185,S.recess,.064,160,"Transport reveal")
    # Distinguish a luminous insert from an actual luminous annulus.
    if ring or dev=="ddj-rev7":
        S.tube(p,0,0,.20,radius+.04,outer,h*.62,S.gel(c["light"]),176,"Illuminated ring")
    elif outer-radius>.48:
        section=M._Part()
        section.turn([(outer,.18),(outer,.29),(outer-.17,.4),(radius+.12,.33),(radius+.12,.18)],S.poly,176,ring=True)
        S.holder("Inset gasket",p,mesh=section.mesh("Inset gasket"))
    if dev=="ddj-rev7":
        S.tube(p,0,0,.16,outer+.02,outer+.51,.48,S.steel,176,"Chrome bezel")
    a=finish(c,radius*2,dev)
    part=M._Part()
    edge=[(radius-.16,.18),(radius,.32),(radius,h-.325),(radius-.09,h-.195),(radius-.33,h-.085)]
    for j in range(1,23):
        t=1-j/23
        edge.append(((radius-.33)*t,h-.082*t*t))
        if not plain:edge.append(((radius-.33)*t-.035,h-.082*t*t-.006))
    edge.append((.18,h))
    part.turn(edge,a,144,seal=True)
    cap=S.holder("Spun metal cap",p,mesh=part.mesh("Turned cap",(2*radius,2*radius)))
    cap['printSurface']='integral'
