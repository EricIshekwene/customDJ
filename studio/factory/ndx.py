"""NDX500 upper plate, crowned front pan, LCD, indexed rotor and media drive."""
import __main__ as S
import cap_print as cap
import mechanics as M
from math import sin,cos,tau,pi
from PIL import Image,ImageDraw
import numpy as np


def shell(d,p,finish,face):
    # Radiused rear corners, flat side walls and circular nose. Two separate
    # edge bands share the side profile with the milled plate.
    arc=[(94+14*cos(t*.1),-113.95-14*sin(t*.1)) for t in range(13)]
    pts=arc+[(x,-146+.001927*x*x) for x in range(96,-97,-3)]+[(-x,y) for x,y in reversed(arc)]
    for sign,start in [(-1,pi),(1,pi/2)]:
        for i in range(10):
            a=start-i*pi/18
            pts.append((sign*99.2+8.8*cos(a),137.2+8.8*sin(a)))
    for name,z,h,m,r in [('Unibody',d.foot-d.H,72.1,finish,1),('Panel seam',-10.6,1.1,S.recess,.993),('Upper shoulder',-9.5,7.5,S.black,.991)]:
        body=S.housings.prism(p,name,[(x*r,y*r,z) for x,y in pts],(0,0,h),m)
        if name=='Unibody':
            for side in [-1,1]:
                tool=S.housings.prism(p,'Side relief',[(side*97,y,z) for y,z in [(-102,-87),(-90,-68),(-87,-66),(79,-66),(82,-68),(94,-87)]],(side*17,0,0),S.recess)
                S.io_housing.F.subtract(body,tool)
    face(d,p,'Rear',172,54,60.9,108,108,-.35,pi)
    for x,y in d.data['top_panel']['screws']:S.screw(p,x-108,146-y,0,4.5)
    for j in range(4):
        S.box(p,-33-j*5,146.35,-70,1.45,.5,8.2,S.recess,.4,.12,'Vent')
    return True


def art(dev,draw,s):
    by={p['id']:p for p in dev.deck}
    def line(x,y,u,v,width=.32):
        draw.line([(x*s,y*s),(u*s,v*s)],'#cccdd4',max(1,round(width*s)))
    f=by['deck.tempo']
    for j in range(-9,10):
        y=f['y']+j*5.66
        for sign in [-1,1]:line(f['x']+sign*2.5,y,f['x']+sign*(11.25 if j%9==0 else 8.25),y,.58 if j%9==0 else .26)
    for key in ['deck.rec','deck.loop_in']:
        u=by[key]
        for j in range(-2,3):line(u['x'],u['y']+j*.82,145,u['y']+j*.82,.22)
    j=by['deck.jog']
    for k in ['brake','reverse','scratch','search']:
        p=by['deck.'+k];dx=j['x']-p['x'];dy=j['y']-p['y'];r=(dx*dx+dy*dy)**.5
        for i in range(-2,3):
            line(p['x']+(8*dx-dy*i)/r,p['y']+(8*dy+dx*i)/r,p['x']+(14*dx-dy*i)/r,p['y']+(14*dy+dx*i)/r)
    for k in ['mode_cd','mode_4']:
        p=by['lamps.'+k];line(p['x'],p['y'],p['x'],p['y']+12)


def transport(p,q,w,d,h):
    k=q['id'].split('.')[-1]
    rnd=q.get('dia')
    fill=q.get('light','#f6f8fe')
    gap=1.6 if 'light' in q else .75
    if rnd:
        S.cyl(p,0,0,.015,w/2,.4,S.recess,.13,72,'Key recess')
        S.tube(p,0,0,.36,w/2-gap,w/2-.36,h-.75,S.gel(fill) if 'light' in q else S.poly,84,'Guide')
    else:
        S.box(p,0,0,.02,w,d,.46,S.recess,1.6,.19,'Switch bed')
        S.box(p,0,0,.44,w-.65,d-.65,h-.69,S.gel(fill) if 'light' in q else S.poly,1.12,.3,'Switch rim')
    size=w-2*gap
    art=cap.Face(size,size if rnd else d-gap*2,'#19191f')
    if k=='play':
        art.arrow(1,4.8,5.7,'white',-2.15)
        for a in (1.9,3.9):art.bar(a,.89,5.4,'white')
    elif k=='eject':
        for img in (art.surface,art.mask):
            draw=ImageDraw.Draw(img)
            draw.polygon([art.point(-2.76,.25),art.point(0,-2.8),art.point(2.76,.25)],'white')
            draw.rectangle([art.point(-2.76,.97),art.point(2.76,1.99)],'white')
    elif q.get('cap_text'):
        art.lettering(q['cap_text'],fill,4.18 if k=='cue' else 3 if k.startswith('pitch_') else 2.38,size*(.86 if not rnd else .79))
    if rnd or gap<=1:z=.39
    else:z=.46
    a=art.material('NDX '+k,.52 if 'light' in q else 0) if q.get('cap_text') or q.get('cap_icon') else S.black
    if not q.get('cap_text') and not q.get('cap_icon'):S.cyl(p,0,0,z,size/2,h-z,a,.29,72,'Mode key')
    else:cap.button(p,'Key mould',size,0 if rnd else d-2*gap,z,h,a,.92,.28)


def disc(p,q,w,h):
    S.cyl(p,0,0,.03,w/2,.8,S.black,.24,160,'Bearing well')
    base=S.holder('Rotor:'+q['id'],p)
    S.tube(base,0,0,.78,w/2-2.14,w/2,1.6,S.gel('#147aff'),256,'Blue diffuser')
    lenses=M._Part()
    for j in range(288):
        a=tau*j/288
        def ring(z,half):
            return lenses.loop([(r*cos(a+t),r*sin(a+t),z) for r,t in [(67.39,-half),(68.98,-half),(68.98,half),(67.39,half)]])
        lo,hi=ring(2.26,.0094),ring(2.51,.0086)
        lenses.face(lo[::-1],S.ice);lenses.wall(lo,hi,S.ice,False);lenses.face(hi,S.ice)
    S.holder('Prism inserts',base,mesh=lenses.mesh('Diffusion cells'))
    g=M._Part()
    g.turn([(66.99,1.15),(66.91,2.69),(60.57,11.45),(59.8,12.26),(53.43,12.26),(53.31,10.71)],S.poly,n=216,seal=True)
    S.holder('Sloped grip',base,mesh=g.mesh('Spun crown'))
    for i in range(36):
        a=tau*i/36
        r=S.box(base,63.31*sin(a),63.31*cos(a),6.6,4.5,10.17,1.12,S.black,1.8,.41,'Radial rib')
        r.rotation_euler.x=-.94;r.rotation_euler.z=-a
    def grain():
        a=np.random.default_rng(501).normal(37,9,(768,768))
        return Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGB')
    def spun():
        y,x=np.mgrid[-256:256,-256:256]
        return Image.fromarray((103+145*np.cos(np.arctan2(y,x)-1.52)**12+7*np.sin(np.hypot(x,y)*1.2)).astype('uint8')).convert('RGB')
    for title,r,z,mat in [('Touch disc',53.15,12.45,S.mat('Textured vinyl',r=.72,image=grain)),('Hub',22.7,12.54,S.black),('Turned inset',20.18,h,S.mat('Radial alloy',r=.25,m=.62,image=spun))]:
        inner={'Touch disc':22.83,'Hub':20.3,'Turned inset':0}[title]
        g=M._Part()
        rim=[(r,10.72),(r,z-.22),(r-.19,z)]
        if inner:rim.extend([(inner+.14,z),(inner,z-.12),(inner,10.72)])
        g.turn(rim,mat,n=216,seal=not inner,ring=bool(inner))
        S.holder(title,base,mesh=g.mesh(title,(2*r,2*r)))


def part(p,q,w,d,h):
    k=q['id'];kind=q['type']
    if k=='front.slot':
        # Frame follows the radius to both ends, towards the centre of the drive.
        S.io_housing.open_well(p,164,24,2,18)
        def rail(name,span,profile,m):
            g=M._Part(); previous=None
            for x in np.linspace(-span,span,65):
                row=g.loop([(x,y,z-.001927*x*x) for y,z in profile])
                if previous is None:g.face(row[::-1],m)
                else:g.wall(previous,row,m,False)
                previous=row
            g.face(row,m)
            S.holder(name,p,mesh=g.mesh(name))
        rail('Drive lining',83,[(-13,-5),(13,-5),(13,-4),(-13,-4)],S.recess)
        for side in (-1,1):
            path=[(1.96,-3.99),(12.42,-3.99),(12.42,.6),(11.95,1),(11.36,.95),(10.8,-.43),(2.65,-.43),(1.96,-1)]
            rail('Disc guide',81.9,[(side*y,z) for y,z in path[::side]],S.poly)
            rail('Felt',65.4,[(side*y,z) for y,z in [(1,-3.9),(2.4,-3.9),(2.4,-2.3),(1,-2.3)][::side]],S.rubber)
            x=side*73.7
            sidewall=S.box(p,x,0,-12.49,16.49,5.7,1.7,S.poly,.67,.23,'End stop')
            sidewall.rotation_euler.y=side*.277
            post=S.box(p,side*82,0,-13.5,1.85,23.9,1.48,S.black,.8,.4,'Side trim')
            post.rotation_euler.y=side*.31
        S.box(p,0,15,.01,8.12,3.37,.63,S.black,1.55,.24,'Drive status trim')
        S.box(p,0,15,.55,5.41,1.73,.38,S.ice,.76,.17,'Drive status lens')
        return True
    if k=='rear.ac':
        S.io_housing.F.frame(p,'IEC C8 flange',[(w,d,1.5,.05),(w,d,1.5,.92),(w-.4,d-.4,1.4,1.1),(21.3,13.5,5.9,1.1),(21.3,13.5,5.9,.05)],S.black)
        S.io_housing.iec(p,dict(style='iec c8'))
        return True
    if k in ('rear.voltage','rear.power'):
        S.box(p,0,0,.04,w,d,.41,S.recess,.74,.1,'Switch mount')
        if k=='rear.voltage':S.box(p,-2,0,.29,7.4,4.82,.25,S.mat('Vermilion','c72721'),.49,.1,'Voltage selector')
        else:
            o=S.box(p,0,0,.4,w-1.41,d-1.3,h-.4,S.black,1,.35,'Power rocker')
            o.rotation_euler.y=.067
            S.box(p,-4.7,0,3.21,2.4,.43,.12,S.ice,.09,.04,'On index')
        return True
    if q['surface']!='top':return False
    if kind=='display':
        S.box(p,0,0,.04,w,d,2.8,S.black,7,.74,'LCD surround')
        S.io_housing.F.frame(p,'Display trim',[(w-2,d-2,6,2.78),(w-2,d-2,6,4.66),(w-3,d-3,5.7,5.39),(w-9,d-10,3,5.39),(w-10,d-11,3,5.04),(w-10,d-11,3,2.78)],S.mat('Graphite reveal','414249',.27,.31))
        S.io_housing.F.frame(p,'Smoked lens border',[(w-10,d-11,3,2.78),(w-10,d-11,3,5.06),(w-11,d-12,2.6,5.8),(106,28,1.4,5.8),(103,25.3,.43,3.72),(103,25.3,.43,2.78)],S.mat('Smoked glass','0e1018',.13))
        S.glass(p,q,103,25.3,3.75)
    elif kind=='encoder':
        S.cyl(p,0,0,.02,w/2,1.63,S.poly,.48,72,'Track collar')
        S.cyl(p,0,0,1.4,6.7,h-1.4,S.black,.56,72,'Selection dial')
        S.cyl(p,0,0,h-.27,5.4,.27,S.poly,.13,64,'Thumb rest')
        for i in range(24):
            a=tau*i/24;S.cyl(p,6.68*sin(a),6.68*cos(a),2.83,.29,12.24,S.black,.1,12,'Rib')
    elif kind=='jog_wheel':disc(p,q,w,h)
    elif kind=='button':transport(p,q,w,d,h)
    elif k=='media.usb':
        S.box(p,0,0,.03,w,d,.88,S.black,3.5,.26,'Host rim')
        S.box(p,0,0,.88,15.91,7.7,.86,S.nickel,1.15,.23,'Host sleeve')
        S.box(p,0,0,1.73,14.8,6.51,.08,S.recess,.67,.03,'Host pocket')
        S.box(p,0,-1,1.8,12.52,1.82,.09,S.ice,.45,.03,'Connector tongue')
    elif kind=='led':
        S.cyl(p,0,0,.08,1.55,.61,S.gel('#f83730') if k.endswith(('cd','_4')) else S.mat('Ruby lens','4f1016',.19),.23,40,'Indicator')
    else:return False
    return True
