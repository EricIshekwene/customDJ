"""PX5 top controls and embossed vent details. All lengths in mm."""
import __main__ as S
from math import cos, sin, pi
from PIL import ImageDraw


def art(draw,s):
    draw.rectangle([257.5*s,16.5*s,309.65*s,309.5*s],'#0f1014')
    # Crosshatch printed into the effects strip under the legends.
    for j in range(238):
        y = 17.2 + j*1.227
        if min(abs(y-t) for t in [77.2,153.5,181.2,237.6]) < .57:
            continue
        for i in range(42):
            x = 258.1 + i*1.226 + (j%2)*.61
            draw.polygon([((x+dx)*s,(y+dy)*s) for dx,dy in
                          [(-.56,0),(0,.56),(.56,0),(0,-.56)]],'#24272a')
    for x,ident in zip([43.85,87.35,130.85,174.35,217.85], 'A1234'):
        draw.ellipse(((x-2.9)*s,16*s,(x+2.9)*s,21.8*s),'#eceff5')
        S.ink.lettering(draw,(x*s,18.9*s),ident,'#1c1f22',4.2*s,4.9*s)
    for x in [26.55,70.05,113.55,157.05,200.55]:
        for y in [101.6,128.6,155.6]:
            draw.polygon([((x+dx)*s,(y+dy)*s) for dx,dy in
                          [(-.97,-11.1),(0,-9.1),(.97,-11.1)]],'#eceff4')
    for row in range(2):
        y = (318.4+row*15.45)*s
        for i in range(3):
            x = (276.6+i*6.9)*s
            points = [[(-1.8,-1.1),(1.7,1.23)],[(0,-1.1),(0,1.34)],[(-1.7,1.3),(1.5,-.3),(1.7,-1.3)]][i]
            draw.line([(x+s*dx,y+s*dy) for dx,dy in points],'#f0f1f4',max(2,round(.43*s)))
            draw.line([(x-s*1.56,y-s*2.12),(x+s*1.6,y-s*3.44)],'#f0f1f4',3)


def key(p,c,w,d,h):
    cap = c['cap_text']
    color = '#141823'
    tone = c['light']
    def paint():
        curves = {'HPF':[(.31,.89),(.42,.614),(.68,.614)],
                  'BPF':[(.31,.84),(.42,.84),(.47,.61),(.52,.61),(.58,.84),(.69,.84)],
                  'LPF':[(.31,.62),(.58,.62),(.68,.875)]}
        symbol = cap in ('◀','▶')
        image = S.ink.cap('' if symbol or cap in curves else cap,color,tone,w-.7,d-.7)
        u,v = image.size
        draw = ImageDraw.Draw(image)
        if cap in curves:
            S.ink.lettering(draw,(u/2,v*.28),cap,color,v*.37,u*.65)
            draw.line([(x*u,y*v) for x,y in curves[cap]],color,max(3,round(.046*v)),joint='curve')
        if symbol:
            sign = -1 if cap == '◀' else 1
            draw.polygon([(u*(.5+sign*x),v*y) for x,y in [(-.088,.31),(.1,.51),(-.088,.71)]], color)
            if sign < 0:
                draw.rectangle((u*.8,v*.12,u*.87,v*.24),color)
            else:
                for x in (.72,.78):
                    draw.rectangle((u*x,v*.12,u*(x+.025),v*.25),color)
                draw.polygon([(u*.846,v*.12),(u*.913,v*.183),(u*.846,v*.25)], color)
        return image
    label = f'Cap • {w-.7:.3f}x{d-.7:.3f} {color} {tone} {cap}'
    finish = S.mat(label,r=.44,glow=.16,image=paint)
    S.box(p,0,0,.01,w+.72,d+.72,.14,S.recess,1.2,.04,'Key seat')
    S.box(p,0,0,.07,w,d,h-.07,finish,.97,.35,'Key lens',True)


def component(p,c,w,d,h):
    style = c['style']
    if c['type'] in ('crossfader','channel_fader'):
        fader(p,c)
    elif style == 'px_lens':
        key(p,c,w,d,h)
    elif style == 'px_slide':
        # The pocket stays fixed while the indexed thumb moves in its channel.
        vertical = c['orientation'] == 'vertical'
        support = S.holder('Switch rail',p)
        if vertical:
            support.rotation_euler.z = -pi/2
            w,d = d,w
        S.box(support,0,0,.01,w,d,.19,S.recess,.94,.074,'Slide pocket')
        x = (c['position']/(len(c['positions'])-1)-.5)*5.04
        thumb = S.holder('Thumb',support,(x,0,0))
        S.box(thumb,0,0,.15,7.38,d-.76,h-.31,S.poly,.89,.26,'Slide')
        for j in range(-2,3):
            S.box(thumb,1.32*j,0,h-.19,.58,d-1.43,.19,S.ice if not j else S.black,.22,.069,'Grip rib')
    elif style == 'px_meter':
        S.box(p,0,0,.01,w,d,.19,S.poly,1.4,.06,'Light well')
        leds = c['leds']
        label = c['id'].split('.')[1]
        if label.startswith('main_meter'):
            label = 'main_meter'
        for i,code in enumerate(reversed(leds['colors'])):
            y = (i-5.5)*4
            tone = ''.join('%02x'%round(int(code[j:j+2],16)*.32) for j in (1,3,5))
            S.box(p,0,y,.17,4.57,1.9,h-.17,S.mat('Lens '+code,tone,.25),.29,.09,
                  f'LED.mixer.{label}.0.{i}')
    else:
        return False
    return True


def vents(dev,case):
    # The 1:3 case elevations establish the number of columns and the slope.
    # Shallow recessed inserts model the exterior, not the internal air path.
    for wall,loc,rotation in [('Front',(0,-dev.D/2,0),0),
                              ('Left',(-dev.W/2,0,0),-pi/2),
                              ('Right',(dev.W/2,0,0),pi/2)]:
        side = S.holder(wall+' stamping',case,loc)
        side.rotation_euler = (pi/2,0,rotation)
        tone = S.mat('Pressed charcoal panel','17191a',.51,.22)
        if wall == 'Front':
            S.box(side,0,-46.8,-.85,278,45.5,.97,tone,5.8,.39,'Stamped front panel')
            for sign in (-1,1):
                for row in range(2):
                    for j in range(15):
                        x = sign*(12+8.3*j+row*8)
                        vent = S.box(side,x,-17.4+7.8*row,-.22,9.32,1.77,.36,
                                     S.recess,.65,.12,'Vent slot')
                        vent.rotation_euler.z = sign*.535
        else:
            direction = -1 if wall=='Left' else 1
            pts = [(-141,-25),(29,-25),(101,-69),(-141,-69)]
            S.housings.prism(side,'Raised side stamping',
                             [(direction*x,y,-.53) for x,y in pts],(0,0,1.85),tone)
            for x in [-157.5,157.5]:
                S.box(side,x,-47.4,-.49,9.76,44.6,1.99,S.poly,3.9,.91,'Pressed rib')
            for row in range(7):
                for j in range(11 if row<2 else 9):
                    x = direction*(5.4+8.2*j+row*9.2)
                    if abs(x)>145:
                        continue
                    vent = S.box(side,x,-9.85-row*7.1,-.24,9.29,1.7,.32,S.recess,.61,.13,'Vent slot')
                    vent.rotation_euler.z = -direction*.53
                    if row<2:
                        vent = S.box(side,x-direction*113,-9.85-row*7.1,-.24,9.29,1.7,.32,
                                     S.recess,.61,.13,'Vent slot')
                        vent.rotation_euler.z = -direction*.53


def fader(p,c):
    x,y,horizontal,w,d = S.slot(c)
    sw,sd = (d,w) if horizontal else (w,d)
    S.box(p,0,0,.02,sw,sd,.078,S.recess,.42,.03,'Slot opening')
    S.box(p,0,0,.092,sw-.72,sd-.72,.029,S.black,.34,.01,'Dust shield')
    cap=S.holder('Cap:'+c['id'],p,(c['x']-x,y-c['y'],0))
    def shape():
        g=S.M._Part()
        g.mould([(1.58,5.2,-1.3),(1.58,5.2,3.31)],S.steel,.24)
        g.mould([(20.11,9.12,1.37),(20.5,9.6,1.94),(20.31,9.35,12.15),
                 (19.94,8.31,14.88),(19.42,6.91,16.1),(18.76,5.08,16.58)],S.poly,1.32)
        g.mould([(19.77,1.32,15.71),(19.28,1.18,16.57),(18.62,1.12,16.67)],S.ice,.41)
        for sign in [-1,1]:
            for j in range(7):
                x,z = (0,7.55) if j==6 else (3.39*cos(j*pi/3),7.55+3.39*sin(j*pi/3))
                g.turn([(1.03,4.59),(1.12,4.79),(.97,4.89),(.82,4.8)],
                       S.black,32,seal=True,axis=(0,sign,0),origin=(x,0,z))
        return g
    S.turn(cap,'Dimpled grip','PX5 fader cap',shape)
    if horizontal:
        cap.children[0].rotation_euler.z = pi/2


def fastener(case,x,y):
    seat=S.holder('Cross recess screw',case,(x,y,0))
    S.cyl(seat,0,0,-.44,3.24,.54,S.recess,.06,48,'Seat')
    S.cyl(seat,0,0,.09,2.74,.29,S.nickel,.14,48,'Head')
    for j in [0,1]:
        S.box(seat,0,0,.365,2.48,.46,.03,S.recess,.11,.01,'Socket recess').rotation_euler.z=j*pi/2+.16
