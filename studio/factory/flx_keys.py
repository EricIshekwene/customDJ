"""Turned controls and UV-printed FX keys, in local millimetres."""
import __main__ as S
from math import sin, cos, radians, tau
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import mechanics as M
import ink

def transport(p,c,h):
    profile=c.get("key_profile",{})
    rx3=S.dev.id=="xdj-rx3"
    opus=S.dev.id=="opus-quad"
    center_light=S.dev.id=="ddj-grv6"
    narrow=S.dev.id=="xdj-xz"
    # The height comes from the side profile. The guide lip and RX3
    # face radius are estimates from the oblique view.
    if "radius" in profile:
        top=profile["radius"]
        outer=(c["hole_dia"] if center_light else c["dia"])/2
        dark=c["dia"]/2 if center_light else profile.get("shoulder",outer-c["ring_width_mm"])
        outer = profile.get("lightOuter",outer)
    else:
        top=c['cap']['dia']/2
        dark=c['lit_ring']['inner_dia']/2
        outer=c['lit_ring']['outer_dia']/2
    rim=profile.get("rim",.055)
    # The metal shoulder obscures the edge of the flush optical guide.
    def turned(name,profile,material,seal=False,uv=None):
        g=M._Part()
        g.turn(profile,material,144,seal=seal,ring=not seal)
        return S.holder(name,p,mesh=g.mesh(name,uv))
    turned('Transport seat',[(outer+.52,.002),(outer+.52,.09),(outer+.27,.24),(outer+.09,.25),(outer,.18),(outer,.002)],S.recess)
    if center_light:
        turned('Key pocket',[(outer,.003),(outer,.08),(dark,.08),(dark,.003)],S.recess)
    else:
        inner=profile.get('lightInner',dark)
        if inner>dark:
            turned('Guide gasket',[(inner,.003),(inner,.11),(dark,.11),(dark,.003)],S.recess)
        turned('Light guide',[(outer,.008),(outer,rim*.78),(outer-.05,rim),(inner+.04,rim),(inner,rim*.72),(inner,.008)],S.gel('#f2f2f6' if opus else c['light']))
    # Retain a short, non-intersecting shoulder on narrow spun faces.
    lip=min(1.,(dark-top)/1.24)
    turned('Transport shoulder',[(dark,.003),(dark,.12),(dark-.12*lip,.24),(dark-.41*lip,.33),(top+.26*lip,.33),(top+.26*lip,.003)],S.recess)
    turned('Turned bevel',[(dark-.49*lip,.34),(dark-.49*lip,.49),(dark-.56*lip,.63),(top+.51*lip,h-.17),(top+.25*lip,h-.059),(top,h-.034),(top,.34)],S.mat('Graphite turned edge','525357',.225,.88) if rx3 else S.mat('Anthracite edge','202125' if center_light else '393a3e',.215,.82))
    def brushed():
        # Fine circular cuts in the dark insert. The lettering is ink on the
        # turned top face. It has no independent geometry above that face.
        y,x=np.mgrid[-256:256,-256:256]
        r=np.hypot(x,y)
        a=np.array([28,29,32])*(1+.105*np.sin(r*2.37)+.03*np.cos(.683*r))[:,:,None]
        if rx3 or narrow:
            # The RX3 has a graphite insert and the XZ a much darker one.
            # Fine circular cuts and a restrained directional variation in
            # the brushing. The specular response comes from the PBR metal.
            base=np.array([62,63,65] if rx3 else [24,24,26])
            cut=.053*np.sin(r*2.37)+.026*np.cos(.683*r)
            direction=np.cos(4*np.arctan2(y,x)+1.5)
            strength=.24 if rx3 else .34
            a=base*(1+cut+strength*direction)[:,:,None]
        im=Image.fromarray(np.uint8(a))
        dr=ImageDraw.Draw(im)
        fg=c['light'] if center_light else ('#f2f2f4' if narrow else '#e0e2e4')
        if c['id'].endswith('play'):
            dr.polygon([(166,231),(166,281),(232,256)],fg)
            dr.line((244,284,273,228),fg,6)
            for col in [288,324]: dr.rectangle([col,229,col+16,283],fg)
        else:
            f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',72)
            dr.text((256,255),'CUE',font=f,anchor='mm',fill=fg)
        return im
    a=S.mat('Spin face '+c['id'].split('.')[-1],r=.31,m=.68,glow=.35 if center_light else 0,image=brushed)
    turned('Spun key face',[(top,.32),(top,h-.06),(top-.058,h-.015),(top-.143,h)],a,True,(top*2,top*2))

def sector(p,c,h):
    s=c['sector']
    top=c['cap_text']=='VOCAL'
    r0,r1=s['r0'],s['r1']
    a0={'VOCAL':-90,'INST':30,'DRUMS':150}[c['cap_text']]
    span=59
    x0,y0=s['cx']-c['x'],c['y']-s['cy']
    def art():
        im=Image.new('RGB',(584,344),c['light'])
        dr=ImageDraw.Draw(im)
        f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',147)
        dr.text((292,165),c['cap_text'],font=f,anchor='mm',fill='#0e1015')
        return im
    a=S.mat('FX ink '+c['cap_text'],r=.36,m=.015,glow=.24,image=art)
    # Unwrap by angular distance and radius. The two lower keys read in
    # the opposite direction so all three legends read upright to the DJ.
    g=M._Part()
    uv=[]
    for i in range(49):
        t=i/48
        angle=radians(-a0+(.5-t)*span)
        rows=[]
        k=min(1,min(i,48-i)/3)
        trim=.66*(1-k)**2
        for r,z in [(r0+trim,.015),(r1-trim,.015),(r1-trim,h-.38),(r1-.12-trim,h-.15),(r1-.35-trim,h-.043),(r1-.61-trim,h),(r0+.61+trim,h),(r0+.35+trim,h-.043),(r0+.12+trim,h-.15),(r0+trim,h-.38)]:
            rows.append((x0+cos(angle)*r,y0+sin(angle)*r,z-min(z-.01,.17*(1-k)**3)))
            v=(r-r0)/(r1-r0)
            uv.append((t,v) if top else (1-t,1-v))
        loop=g.loop(rows)
        if i: g.wall(last,loop,a)
        else: g.face(loop[::-1],a)
        last=loop
    g.face(last,a)
    mesh=g.mesh('Part selector')
    layer=mesh.uv_layers.new(name='Angular print')
    for loop in mesh.loops: layer.data[loop.index].uv=uv[loop.vertex_index]
    S.holder('Part selection',p,mesh=mesh)

def key(p,c,w,d,h):
    k=c['id'].split('.')[-1]
    icon=c.get('cap_icon')
    txt=c.get('cap_text','')
    style=c.get('style','')
    if not (icon or k in ('deck_select','drums','vocal','inst') or style.startswith('framed')):return False
    lit=style.startswith('framed') and k!='shift'
    accent=c.get('light','#ececef')
    dark=not (k.startswith('mp_') or k=='shift')
    fg=accent if lit else '#eeeeef' if dark else '#18181b'
    bg='#19191c' if dark else '#c6c6c9' if k=='shift' else '#dedee0'
    if k in ('drums','vocal','inst'):fg,bg='#0a0b0e',accent
    rnd=bool(c.get('dia'))
    margin=.68 if lit else .12
    fw,fd=w-2*margin,d-2*margin
    def art():
        width,height=round(fw*28),round(fd*28)
        im=Image.new('RGB',(width,height),bg)
        draw=ImageDraw.Draw(im)
        cx,cy=width*.5,height*.5
        if icon:
            sign=-1 if icon=='arrow_left' else 1
            scale=min(width,height)*.205
            draw.polygon([(cx+sign*u*scale,cy+v*scale) for u,v in [(-.91,-1),(-.91,1),(1,0)]],fg)
        else:
            size=min(3.55,fd*(.436 if '\n' in txt else .66))*28
            while size>8:
                font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',round(size))
                x,y,a,b=draw.multiline_textbbox((0,0),txt,font=font,spacing=1,align='center')
                if a-x<width*.9 and b-y<height*.91: break
                size-=1
            draw.multiline_text((cx-(x+a)/2,cy-(y+b)/2),txt,font=font,fill=fg,spacing=1,align='center')
        return im
    a=S.mat('Legend '+c['id'],r=.41,glow=.13 if lit else 0,image=art)
    if rnd:
        S.cyl(p,0,0,.01,c['hole_dia']*.5,.135,S.recess,.05,64,'Round seat')
        g=M._Part()
        r=w*.5
        g.turn([(r,.113),(r,h-.31),(r-.12,h-.11),(r-.34,h)],a,72,seal=True)
        S.holder('Round key',p,mesh=g.mesh('Round insert',(fw,fd)))
    else:
        hole=c.get('hole') or {}
        S.box(p,0,0,.01,hole.get('w',w+.55),hole.get('d',d+.55),.13,S.recess,.9,.045,'Key seat')
        # Sidewall and printed crown share one continuous mould. Assign the
        # crown material to the last polygon, never a second floating solid.
        g=M._Part()
        edge=S.gel(accent) if lit else S.poly
        g.mould([(w-.12,d-.12,.075),(w,d,h-.29),(w-.10,d-.10,h-.14),
                 (w-.22,d-.22,h-.068),(fw,fd,h)],edge,min(.72,.4*fd),steps=8)
        g.colors[-1]=a
        obj=S.holder("Printed actuator",p,mesh=g.mesh("Moulded actuator",(fw,fd)))
        obj["printSurface"]="integral"
    return True

def circular(p,c,w,h):
    k=c['id'].split('.')[-1]
    outer=c.get('hole_dia',w+.5)/2
    if c['id']=='fx.on_off':
        S.cyl(p,0,0,.008,outer,.134,S.recess,.051,104,'FX housing')
        S.tube(p,0,0,.12,w/2-.04,c['bezel_dia']/2,.87,S.poly,96,'FX bezel')
        r=w*.5
        g=M._Part()
        g.turn([(r-.24,.077),(r,h-2.2),(r-.15,h-1.65),(r-.5,h-1.22),(r-1.2,h-.82),
                (r-2,h-.56),(r-3,h-.4),(r-4,h-.26),(r-5,h-.16),(r-6,h-.088),(r-7,h-.039),(r-8,h)],S.gel(c['light']),104,seal=True)
        S.holder('Optical dome',p,mesh=g.mesh('Blue FX key'))
        return True
    if k not in ['loop_in' ,'loop_out','four_beat','tempo_reset','link']:return False
    S.cyl(p,0,0,.013,outer,.155,S.recess,.054,92,'Circular well')
    r=w*.5
    S.tube(p,0,0,.135,r-.38,outer-.27,.61,S.poly,104,'Black surround')
    if k.startswith('loop_'):
        g=M._Part()
        g.turn([(r-.13,.18),(r-.13,.64),(r-.37,.93),(r-1,1.1),(r-1.51,1.17),(r-1.83,h-.44),(r-2,h-.2),(r-2.45,h-.04),(r-2.8,h)],S.gel(c['light']),92,seal=True)
        S.holder('Loop lens',p,mesh=g.mesh('Loop lens'))
        S.tube(p,0,0,.37,r-1.81,r,1.02,S.black,92,'Loop retainer')
    elif k=='tempo_reset':
        S.cyl(p,0,0,.15,r,h-.17,S.poly,.37,80,'Reset key')
        S.cyl(p,0,0,h-.05,c['centre_led_dia']/2,.05,S.gel(c['light']),.019,64,'Reset light')
    else:
        rr=r*(.72 if k=='four_beat' else .9)
        outer=min(r-.04,rr+(.93 if k=='four_beat' else .34))
        def art():
            im=Image.new('RGB',(256,256),'#19191b')
            dr=ImageDraw.Draw(im)
            ink.lettering(dr,(128,126),c['cap_text'],c['light'],119 if k=='four_beat' else 63,216)
            return im
        m=S.mat('Loop '+k,r=.42,glow=.23,image=art)
        g=M._Part()
        g.turn([(r-.18,.15),(r,.32),(r,h-.28),(outer,h-.04),
                (rr,h-.04),(rr-.05,h)],S.poly,128,seal=True)
        g.colors[3*128:4*128]=[S.gel(c['light'])]*128
        g.colors[-1]=m
        obj=S.holder('Loop key',p,mesh=g.mesh('Integral loop key',(2*rr,2*rr)))
        obj["printSurface"]="integral"
    return True

def jog(p,rotor,c,h,hub,top):
    radius=c['display_dia']/2
    def grain():
        # Radial tool marks follow the object. Broad light moves with the view.
        x,y=np.meshgrid(np.linspace(-top,top,1792),np.linspace(-top,top,1792))
        r=np.hypot(x,y)
        value=1+.256*np.cos(r*2*np.pi/.74)+.036*np.cos(r*2*np.pi/.21)
        return Image.fromarray(np.uint8(np.array([21,22,24])*value[:,:,None]))
    metal=S.mat('Spun jog face',r=.37,m=.64,image=grain)
    g=M._Part()
    g.turn([(top,16.87),(top,17.24),(82.2,h),(81.91,h),(hub+1.03,h),(hub+.63,h),(hub+.16,h-.57),(hub+.16,h-1.2)],metal,206,ring=True)
    S.holder('Touch surface',rotor,mesh=g.mesh('Touch surface',(2*top,2*top)))
    a=S.mat('Display base','08090b',.17,.12)
    S.cyl(p,0,0,.27,hub-.12,h-1.11,a,.46,176,'Fixed inner hub')
    def surround():
        im=Image.new('RGB',(1000,1000),'#101012')
        dr=ImageDraw.Draw(im)
        def text(t,angle,r,sz,col):
            font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',sz)
            # Follow the local baseline along the annulus.
            sign=1 if angle<0 else -1
            step=sz*.633*57.296/r
            for j,char in enumerate(t):
                a=angle+(j-(len(t)-1)/2)*step*sign
                label=Image.new('RGBA',(72,72))
                ImageDraw.Draw(label).text((36,35),char,anchor='mm',font=font,fill=col)
                label=label.rotate(-a-90*sign,resample=Image.Resampling.BICUBIC)
                im.paste(label,(round(464+r*cos(radians(a))),round(464+r*sin(radians(a)))),label)
        text('DECK',-90,450,30,'#b5b6b9')
        text('SYNC',131,452,30,'#c4c7cf')
        text('BEAT SYNC',90,452,30,'#8a8c91')
        text('MASTER',48,452,29,'#cf9444')
        left='left' in c['id']
        text('3' if left else '4',-120,454,47,'#404147')
        text('1' if left else '2',-60,454,47,'#e4e6e9')
        for lo,hi in ((-116,-99),(-81,-64),(62,75),(105,118)):
            dr.arc((50,50,950,950),lo,hi,'#898b8e',3)
        return im
    surroundMat=S.mat('Jog bezel '+c['id'],r=.205,m=.16,image=surround)
    g=M._Part()
    g.turn([(hub-.09,h-1.24),(hub-.09,h-.69),(hub-.29,h-.57),(radius+.11,h-.57),(radius-.06,h-.82),(radius-.06,h-1.2)],surroundMat,196,ring=True)
    S.holder('Lens gasket',p,mesh=g.mesh('Annular print',(2*hub,2*hub)))
    from surfaces import deck_image
    n='Pixels:'+c['id']
    f=S.mat('Display • '+c['id'],r=.18,m=.02,glow=.65,image=lambda:deck_image(2*radius,2*radius,'L' if 'left' in c['id'] else 'R'))
    g=M._Part()
    g.face(g.loop([(radius*cos(i*tau/180),radius*sin(i*tau/180),0) for i in range(180)]),f)
    o=S.holder(n,p,(0,0,h-.72),g.mesh(n,(2*radius,2*radius)))
    o['screen']=True
    lens=S.mat('Clear jog lens','fcfcff',.107,.0)
    bs=lens.node_tree.nodes['Principled BSDF']
    bs.inputs['Transmission Weight'].default_value=1.0
    bs.inputs['IOR'].default_value=1.47
    bs.inputs['Specular IOR Level'].default_value=.14
    S.cyl(p,0,0,h-.55,hub-.2,.46,lens,.149,194,'Lens.'+c['id'])
